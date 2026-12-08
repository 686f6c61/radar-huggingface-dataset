# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.27bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-3.27bpw es una cuantizacion EXL3 de precision mixta del modelo multimodal Qwen4-35B-A3B, publicada por el usuario vcruz305. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer MoE hibrido de 40 capas que combina Gated DeltaNet con atencion dispersa QSA, con 256 expertos enrutados top-8 mas un experto compartido, un encoder de vision ViT, una cabeza especulativa MTP integrada y una tabla de n-gramas hasheada en BF16 sin cuantizar.

Esta version comprime los pesos residentes en GPU a 3,27 bits por peso, logrando un footprint de 16,16 GiB que cabe en una unica GPU de 24 GB (RTX 4090 o 3090) manteniendo el contexto nativo completo de 262.144 tokens. La tabla de n-gramas permanece en BF16 y se transmite desde NVMe o se mantiene en RAM de host, sin consumir VRAM.

El interes practico es claro: permite ejecutar localmente un modelo multimodal de arquitectura MoE con contexto de 262K en hardware de consumo, con una calidad medida de 91,06% de acuerdo top-1 y una divergencia KL media de 0,0581 frente al checkpoint BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (40 capas, hibrido Gated DeltaNet + QSA sparse full-attention, MoE, encoder ViT, cabeza MTP especulativa) |
| Parametros totales | 8.674.191.856 (dato real de safetensors del repo cuantizado); el nombre del modelo base indica 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base); 256 expertos enrutados top-8 + 1 experto compartido |
| Longitud de contexto | 262.144 tokens nativo |
| Tipos de cuantizacion | EXL3 con 3,27 bits por peso (metodo SAGE, precision mixta, distintos valores de K por tensor); tabla de n-gramas en BF16 sin cuantizar |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida de 40 capas que alterna capas Gated DeltaNet (GDN) con capas de atencion completa dispersa QSA. El MoE cuenta con 256 expertos enrutados con activacion top-8 y un experto compartido, lo que da lugar a los 3B de parametros activos que justifican el sufijo A3B. Incluye ademas un encoder de vision ViT para entrada image-text-to-text, una cabeza de decodificacion especulativa MTP (multi-token prediction) y una tabla de n-gramas hasheada que actua como embedding de n-gramas (PLE).

La cuantizacion SAGE es un metodo propio del autor, no publicado, que aplica precision mixta sobre EXL3. Los tensores usan distintos valores de K en la trellis, autodescriptivos en cada tensor, y los kernels los leen en tiempo de carga. El pack incluye tres shards del tronco, un parche del mezclador de hiperconexion MTP y el sidecar `ngram_embedding.safetensors` en BF16 sin cuantizar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Procesamiento multimodal image-text-to-text mediante el encoder ViT integrado.
- Razonamiento multi-paso y soporte de agentes (arquitectura con cabeza MTP para decodificacion especulativa).
- Capacidades multilingues (ingles y otros idiomas, segun etiqueta multilingual).
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificacion especulativa integrada (MTP) para acelerar la generacion.
- Soporte de tool calling: no confirmado en la informacion disponible para esta cuantizacion.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de consumo: el footprint de 16,16 GiB permite ejecutar un modelo MoE multimodal con contexto completo de 262K en una RTX 4090 o 3090 de 24 GB, sin necesidad de infraestructura en la nube.
- Analisis de documentos extensos: con 262.144 tokens de contexto se pueden procesar libros completos, expedientes o bases de codigo en una sola pasada, manteniendo coherencia entre secciones distantes.
- Asistentes conversacionales de larga duracion: la ventana de contexto completa permite mantener historiales de conversacion muy extensos sin truncamiento, con un coste de KV cache de aproximadamente 6.195 B/token en Q4.
- Procesamiento de imagenes y texto combinados: el encoder ViT permite tareas de descripcion de imagenes, respuesta a preguntas sobre documentos escaneados o extraccion de informacion de capturas.
- Prototipado e investigacion en estaciones de trabajo: investigadores con una sola GPU pueden evaluar un modelo de arquitectura Qwen4 sin depender de APIs externas, con licencia Apache 2.0 para uso comercial.
- Inferencia en DGX Spark: el autor proporciona una receta de serving especifica para este dispositivo, lo que facilita el despliegue en entornos de borde con 48 GB o mas de memoria unificada.
- Generacion asistida con decodificacion especulativa: la cabeza MTP integrada acelera la generacion en escenarios de alto throughput donde la latencia por token es critica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo top-1 (greedy) frente a BF16 | 91,06% |
| Divergencia KL media (forward, float64, vocabulario completo) | 0,0581 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden la fidelidad de la cuantizacion respecto al checkpoint BF16 original, no el rendimiento en tareas.

## Requisitos de hardware

- VRAM para pesos residentes en GPU: 16,16 GiB (17,36 GB) en tres shards del tronco mas parche MTP.
- Sidecar de n-gramas: 38,15 GiB (40,96 GB) en BF16, transmitido desde NVMe por defecto o retenido en RAM de host con 64 GB o mas (variable `EXL3_NGRAM_STREAM=0`); no consume VRAM discreta.
- KV cache de atencion completa (10 capas QSA mas 1 capa MTP): aproximadamente 6.195 B/token en Q4, 11.827 B/token en Q8 y 22.528 B/token en FP16, mas unos 0,25 GiB fijos de estado GDN/conv y 1,5 GiB de scratch de runtime.
- VRAM total estimada a contexto completo de 262K: unos 19,4 GiB con KV Q4, 20,8 GiB con Q8 y 23,4 GiB con FP16.
- GPU de 24 GB (RTX 4090, RTX 3090): contexto completo con KV Q4 o Q8.
- GPU de 32 GB (RTX 5090): contexto completo con KV Q4, Q8 o FP16.
- GPU de 48 GB o mas, o una DGX Spark: contexto completo con cualquier precision de KV.
- Opciones de despliegue: exllamav3 (libreria nativa del pack); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion EXL3 requiere exllamav3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SAGE-REXL3-3.27bpw (esta ficha) | 8,67B en safetensors (base 35B-A3B) | 262.144 | EXL3 3,27 bpw | Apache 2.0 | Hugging Face, 57 descargas |
| Qwen4-35B-A3B (BF16 original) | 35B totales, 3B activos | 262.144 | BF16 | Apache 2.0 | Hugging Face, compatible con Transformers, vLLM, SGLang, TokenSpeed |
| Otras cuantizaciones del mismo modelo base | no disponible | 262.144 | no disponible | Apache 2.0 (presumible) | no disponible |

No se dispone de datos de rendimiento en tareas que permitan comparar esta cuantizacion con alternativas de la misma categoria mas alla de la fidelidad frente al BF16.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE no esta publicado; no es posible auditar ni reproducir el proceso de compresion.
- La fidelidad medida es del 91,06% de acuerdo top-1 y KLD media de 0,0581, lo que implica divergencias respecto al BF16 original que pueden acumularse en generaciones largas o tareas sensibles.
- La tabla de n-gramas en BF16 (38,15 GiB) requiere almacenamiento NVMe rapido o 64 GB o mas de RAM de host; sin ello el rendimiento se degrada.
- Requiere exllamav3; no es directamente compatible con vLLM, SGLang ni llama.cpp, a diferencia del modelo base.
- El autor declara solo ingles y multilingue sin detallar la lista completa de idiomas cubiertos.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de sesgo o alucinacion para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B en su model card original.
- El repositorio tiene muy pocas descargas (57) y cero likes; el soporte de la comunidad es limitado.
- No se han publicado benchmarks de tareas en la informacion disponible, por lo que el rendimiento real en MMLU, HumanEval o GSM8K es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-3.27bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de serving (RTX 4090 y DGX Spark): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
- Qwen Cloud (servicio gestionado del modelo base): https://www.qwencloud.com
