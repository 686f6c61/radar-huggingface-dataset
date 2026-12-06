# TyroneNel/Swift-Qwen3.8-27B-Uncensored-W4A16

## Resumen

Swift-Qwen3.8-27B-Uncensored-W4A16 es una cuantización de 4 bits (esquema W4A16) del checkpoint BF16 d0xin/Swift-Qwen3.8-27B-Uncensored-BF16, publicado por el usuario TyroneNel. El modelo original deriva de Qwen/Qwen3.8-27B (licencia Apache 2.0), al que UkisAI aplicó un LoRA de eficiencia de razonamiento (linaje Swift) y sobre el que d0xin practicó una ablación direccional de rango 1 en la capa 38 para eliminar la dirección de rechazo. El resultado es un modelo multimodal (image-text-to-text) sin mecanismos de rechazo, pensado para servirse en una única GPU de 24 GB.

La relevancia de esta ficha está en el empaquetado: mantiene la torre de visión, la cabeza de decodificación especulativa MTP y el soporte de function calling, mientras comprime las 64 capas lineales del decodificador a int4 con grupos de 128 y simetría (Intel AutoRound, formato compressed-tensors con kernels Marlin en Ampere). El repositorio ocupa 16,7 GB en disco, distribuidos en 67 archivos safetensors y 2.022 tensores.

Conviene señalar una discrepancia importante: la model card describe el modelo como "27B", pero el recuento real de parámetros en safetensors es de 4.537.038.374 (aproximadamente 4,5 mil millones). Los datos de rendimiento publicados (throughput, TTFT, calidad) proceden de mediciones del autor sobre una RTX 3090 y no han sido replicados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas GatedDeltaNet, cabeza MTP de decodificación especulativa y torre de visión; linaje Qwen3.8 |
| Parametros totales | 4.537.038.374 (según safetensors); la model card lo denomina "27B" |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | hasta 49.152 tokens en la configuración de benchmark del autor (MAX_LEN=49152); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | W4A16: int4 grupo 128 simétrico en capas lineales del decodificador (AutoRound, compressed-tensors, kernels Marlin); int8 grupo 128 en lm_head, embed_tokens y módulo MTP; BF16 en torre de visión, in_proj_a/in_proj_b de GatedDeltaNet y normas |
| Idiomas soportados | en, zh |
| Licencia | swift-open-license-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (67 archivos, 16,7 GB), compatible con compressed-tensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que conserva la torre de visión (333 tensores en BF16 sin cambios) y una cabeza MTP (multi-token prediction) para decodificación especulativa, con 8 capas lineales cuantizadas a int8. El cuerpo del decodificador son 64 capas lineales en int4 con grupo 128 simétrico, exportadas mediante Intel AutoRound con 128 muestras de calibración de 2.048 tokens cada una. La cabeza de borrador MTP se construye a partir de un vocabulario reducido de 40.960 ids, extraídos de las 6.761 generaciones más frecuentes del propio modelo (4,59 millones de tokens de salida); sobre el 10 % reservado de esas generaciones cubre el 97,68 % de los tokens, frente al 98,18 % de la lista genérica del checkpoint oficial Qwen3.8-27B-W4A16-AutoRound.

El ajuste de comportamiento proviene del checkpoint BF16 de origen: ablación direccional de rango 1 sobre el residual stream en la capa 38, que modifica 131 de 1.199 tensores y deja intactos los tensores de visión. Según el autor del modelo base, sobre un conjunto fijo de 100 prompts se obtuvieron 88 respuestas directas, 10 con nota de seguridad y 0 rechazos; en capacidad, un conjunto fijo de 298 ejemplos dio 39,93 % frente a 38,26 % del Swift BF16 original (+1,68 puntos, McNemar p = 0,44). No se detalla la composición del dataset de entrenamiento original ni el volumen de tokens.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento ("thinking") desactivable; el linaje Swift está entrenado para evitar el sobre-razonamiento (356 tokens de respuesta de media en GSM8K frente a 379 del AutoRound oficial y 384 del cuantizado OrcaRouter ablacionado, con thinking off).
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre de visión en BF16.
- Function calling y tool calling, preservados en la cuantización.
- Decodificación especulativa mediante cabeza MTP y vocabulario de borrador propio.
- Razonamiento multi-paso y uso como agente, según los tags del repositorio.
- Comportamiento sin rechazos (abliterated/uncensored): responde directamente a prompts que el modelo base rechazaría.

## Casos de uso

- Asistencia conversacional sin filtrado de contenido: el modelo responde de forma directa a consultas que el Qwen3.8 original declinaría, gracias a la ablación de la dirección de rechazo en la capa 38, manteniendo el formato conversacional multi-turno.
- Servicio en una sola GPU de 24 GB: con 16,7 GB de pesos en disco y cuantización W4A16, cabe en una RTX 3090 junto con caché KV de 4,22 GiB, lo que permite desplegar un modelo multimodal en hardware de gama alta de consumo.
- Procesamiento de documentos con imagen: al conservar la torre de visión en BF16, puede extraer y razonar sobre texto en capturas, escaneos o diagramas dentro de un pipeline image-text-to-text.
- Agentes con llamadas a herramientas: el soporte de function calling permite integrarlo en flujos que consulten APIs, bases de datos o servicios externos y encadenen varios pasos de razonamiento.
- Generación de código y análisis de repositorios: el benchmark de calidad incluye perplejidad sobre código Python, y la ventana de hasta 49.152 tokens permite procesar archivos y contextos de proyecto extensos.
- Inferencia de alto rendimiento en producción: con vLLM 0.28.0 y el stack HyperQwen alcanza 948,9 tok/s en 64 peticiones concurrentes (128 entrada / 512 salida) y 1.831 tok/s de prefill con 1.024 tokens, adecuado para servicios con carga agregada.
- Investigación sobre alineación y seguridad: sirve como caso de estudio reproducible de ablación direccional y de su impacto medido en rechazos y capacidad.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 3090 (24 GB), vLLM 0.28.0, stack HyperQwen, thinking off. Throughput extremo a extremo en tok/s (T=default / T=0):

| Concurrencia | Este modelo | Variante fast | AutoRound oficial |
|---|---|---|---|
| C1 | 118,0 / 116,7 | 123,5 / 121,7 | 116,6 / 118,9 |
| C2 | 169,5 / 178,5 | 175,5 / 190,2 | 175,7 / 169,6 |
| C4 | 235,8 / 237,1 | 242,9 / 248,8 | 229,4 / 237,6 |
| C8 | 227,5 / 245,7 | 214,4 / 254,9 | 223,6 / 207,4 |

En C1 acepta 3,72 / 3,81 tokens por paso de verificación, con 188 ms de tiempo medio hasta el primer token. Servicio por lotes (KV fp8, sin especulación):

| Escenario | Este modelo | Variante fast |
|---|---|---|
| 64 concurrentes, 128 in / 512 out | 948,9 tok/s | 1.045,2 tok/s |
| 64 concurrentes, 256 in / 256 out | 701,4 tok/s | 751,7 tok/s |
| Prefill 1.024 tokens | 1.831 tok/s | 1.824 tok/s |
| Prefill 102.400 tokens | 1.065 tok/s | 1.065 tok/s |
| 1 prompt de 100k: TTFT / TPOT | 92,8 s / 25,3 ms | 92,8 s / 24,7 ms |
| 4 prompts de 60k, 1.024 out | 17,2 tok/s | 17,4 tok/s |

Calidad: perplejidad sobre ventanas de ~300 tokens de wikitext-2 (en), fineweb-2 danés (da) y código Python, más exact match en GSM8K (primeras 200 preguntas, greedy, thinking off). La información disponible trunca la tabla de resultados de calidad, por lo que los valores numéricos de perplejidad y GSM8K de este checkpoint no están disponibles.

## Requisitos de hardware

- VRAM estimada: 16,7 GB de pesos más caché KV; el autor configura KV_MEM=4.529.848.320 bytes (4,22 GiB) con MAX_LEN=49.152, lo que encaja en 24 GB.
- GPU recomendada por el autor: RTX 3090 (24 GB, arquitectura Ampere, kernels Marlin). Clases equivalentes de 24 GB son suficientes; no se documentan pruebas en A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 3090 y previsiblemente en RTX 4090 (24 GB); no se han publicado pruebas en tarjetas de 16 GB o menos.
- Despliegue: vLLM 0.28.0 con el stack HyperQwen (WSL2 + Docker en las pruebas). El formato compressed-tensors con kernels Marlin está orientado a vLLM; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 188 ms de TTFT en C1, 3,72-3,81 tokens aceptados por paso especulativo, 118 tok/s en decodificación de un usuario y 948,9 tok/s en lote de 64 concurrentes. El autor advierte una variación del 3-5 % entre sesiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (W4A16) | 4.537.038.374 (según safetensors) | hasta 49.152 en benchmark | 118 tok/s C1; 948,9 tok/s lote 64 | swift-open-license-1.0 | Hugging Face, 101 descargas |
| Swift-Qwen3.8-27B-Uncensored-W4A16-fast | mismo cuerpo, cabezas int4 GPTQ | no disponible | 123,5 tok/s C1; 1.045,2 tok/s lote 64 | swift-open-license-1.0 | Hugging Face |
| Qwen3.8-27B-W4A16-AutoRound (oficial) | no disponible | no disponible | 116,6 tok/s C1; 229,4-237,6 tok/s C4 | derivada de Apache 2.0 | Hugging Face |
| d0xin/Swift-Qwen3.8-27B-Uncensored-BF16 | no disponible | no disponible | no disponible (referencia de capacidad: 39,93 %) | swift-open-license-1.0 | Hugging Face |

## Limitaciones y advertencias

- Discrepancia de tamaño: la model card lo presenta como 27B, pero safetensors registra 4.537.038.374 parámetros; conviene verificar el recuento antes de dimensionar infraestructura.
- Modelo "uncensored"/abliterated: la eliminación de la dirección de rechazo implica que puede producir contenido dañino o inapropiado sin advertencia; no es apto para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasa de alucinación; el ajuste de razonamiento eficiente reduce los tokens de pensamiento, lo que puede aumentar errores en tareas de razonamiento largo.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está evaluado.
- Licencia: swift-open-license-1.0 (etiquetada "other"), distinta de la Apache 2.0 del Qwen3.8 original; hay que revisar los términos comerciales antes de usarla en producción.
- Cobertura del vocabulario de borrador: 97,68 % frente al 98,18 % de la lista genérica, una ligera desventaja que solo afecta al modo SPEC=mtp.
- Compatibilidad: orientado a vLLM con kernels Marlin en Ampere; no se documenta funcionamiento en otras arquitecturas de GPU ni en otros motores de inferencia.
- Validación: los benchmarks y las métricas de calidad son mediciones del autor, con una sola ejecución por checkpoint tras un calentamiento y sin replicación independiente; la tabla de calidad está truncada en la información disponible.
- Repositorio con 0 likes y 101 descargas: ecosistema pequeño, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/TyroneNel/Swift-Qwen3.8-27B-Uncensored-W4A16
- Variante fast: https://huggingface.co/TyroneNel/Swift-Qwen3.8-27B-Uncensored-W4A16-fast
- Modelo base BF16: https://huggingface.co/d0xin/Swift-Qwen3.8-27B-Uncensored-BF16
- Modelo Swift original: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Stack HyperQwen: https://github.com/syv-ai/HyperQwen
