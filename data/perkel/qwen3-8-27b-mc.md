# perkel/Qwen3.8-27B-MC

## Resumen

Qwen3.8-27B-MC es una conversión cuantizada del modelo Qwen3.8-27B de Qwen (publicado en BF16), realizada por el desarrollador independiente perkel. El resultado son cinco variantes de pesos en formatos MX (MXFP4 y MXFP6) pensadas específicamente para exprimir los tensor cores de las GPU NVIDIA Blackwell, con la RTX 5090 como objetivo declarado. El modelo conserva la naturaleza multimodal image-text-to-text del original y está empaquetado para ejecutarse en MegaCapybara, un motor de inferencia del mismo autor.

La propuesta de valor no está en el modelo base sino en el proceso de cuantización: cada tamaño ofrece un compromiso medido y documentado entre precisión (divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia) y huella en VRAM, desde 12,70 GiB del tamaño Tiny hasta 23,58 GiB del XXL. Se incluyen además un drafter de decodificación especulativa (DFlash2), la capa MTP nativa de Qwen como alternativa más ligera y la torre de visión en FP8 o BF16.

Es relevante ahora porque demuestra una vía práctica de servir un modelo de 27B con capacidades de agente y visión en una única GPU de consumo, con velocidades declaradas de hasta 540 tokens/s en una conversación de código y 1.890 tokens/s agregados con ocho conversaciones simultáneas. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.8-27B; incluye torre de visión y capa MTP |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla el desglose en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona prompts de 8K tokens y calibración con secuencias de 2K y 16K, pero no declara la ventana máxima) |
| Tipos de cuantizacion | MXFP4 y MXFP6 (mezclas por capa); variante XXL con cabeza y entradas MLP de capas 24-39 a ~16 bits; torre de visión en FP8 o BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mcapy` (formato propietario de MegaCapybara); no se publican safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, revisión `1d4bf0f`, y no ha sido reentrenado: la model card describe únicamente el proceso de cuantización. La conversión se hizo capa por capa con GPTQ usando escalas de bloque MX (32 pesos comparten una escala potencia de dos), sobre 514.000 tokens de calibración compuestos por secuencias de 2K y 16K tokens de razonamiento, matemáticas, código, chat y wiki. Los pesos BF16 del original sirven como referencia para todas las métricas de fidelidad publicadas.

La innovación principal es el empaquetado por capas según su sensibilidad: los tamaños Small, Medium y XXL mezclan MXFP4 y MXFP6 de forma selectiva (cabeza, salidas del mixer, MLPs de las últimas capas), mientras que Tiny es todo MXFP4 y Large es todo MXFP6. El repositorio incluye además un drafter especulativo DFlash2 convertido desde incoai/Qwen3.8-27B-DFlash2 (1,3 GB) y la capa MTP propia de Qwen como drafter alternativo más pequeño y lento (0,28 GB). La torre de visión se ofrece en FP8 (0,57 GB, descrita como casi exacta) y en BF16 original (1,0 GB).

## Capacidades

- Generación de texto y razonamiento: el conjunto de evaluación incluye trazas de razonamiento y matemáticas, lo que confirma soporte de modo thinking (etiquetas think en el modelo base).
- Generación de código: la model card reporta velocidades específicas para conversaciones de código y menciona que Claude Code funciona sobre el servidor.
- Procesamiento de imágenes: pipeline image-text-to-text con torre de visión incluida en el repositorio.
- Tool calling y function calling: compatible con las APIs de OpenAI y Anthropic expuestas por MegaCapybara; la model card advierte que las llamadas a herramientas no se puntúan porque difieren incluso entre BF16 y FP32.
- Uso como agente: soporte de conversaciones multi-turno y de equipos de agentes concurrentes (hasta 8 conversaciones simultáneas en las pruebas de velocidad).
- Multilingüe limitado: solo inglés y chino declarados.
- Decodificación especulativa: DFlash2 o MTP, seleccionables.

## Casos de uso

- Agente de código en local: servir el tamaño Medium o Large en una RTX 5090 y apuntar Claude Code u otro cliente compatible con la API de Anthropic a `http://127.0.0.1:8080/v1`; los 440 tokens/s declarados en código con una conversación lo hacen viable para edición iterativa.
- Equipos de agentes concurrentes: con el tamaño Tiny y ocho conversaciones simultáneas se alcanzan 1.890 tokens/s agregados, adecuado para orquestadores que lanzan varios subagentes en paralelo sobre la misma GPU.
- Análisis de documentos con imágenes: la torre de visión en FP8 permite extraer y razonar sobre capturas, diagramas o páginas escaneadas sin salir del equipo local.
- Asistencia de razonamiento y matemáticas offline: los tamaños Large y XXL mantienen una divergencia KL de 0,0009 y 0,0007 en texto de razonamiento, lo que los hace apropiados para cadenas de razonamiento largas donde la fidelidad al modelo original importa.
- Procesamiento por lotes de prompts largos: la lectura de un prompt de 8K tokens a 6.178-7.789 tokens/s según tamaño permite clasificación, resumen o extracción sobre documentos extensos en pipelines batch.
- Prototipado con restricciones de VRAM: el tamaño Tiny ocupa 12,70 GiB, dejando margen en una GPU de 32 GB para caché KV y contexto amplio en pruebas de concepto.
- Entornos sin conectividad: al ejecutarse íntegramente en local con un servidor compatible con OpenAI, encaja en despliegues con requisitos de confidencialidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card publica métricas de fidelidad frente a los pesos BF16 originales y velocidades medidas en una RTX 5090 con memoria overclockeada a 16,8 GHz (+20%), greedy, thinking desactivado, respuestas de hasta 2.000 tokens, activaciones FP8 y DFlash2.

| Tamano | Disco | VRAM | KL | Top-1 | Codigo 1 conv. (tok/s) | Prosa 1 conv. (tok/s) | Codigo 8 conv. (tok/s total) | Prompt 8K (tok/s) |
|---|---|---|---|---|---|---|---|---|
| Tiny | 16,6 GB | 12,70 GiB | 0,0582 | 92,7% | 540 | 248 | 1.890 | 7.789 |
| Small | 17,6 GB | 13,67 GiB | 0,0478 | 93,8% | 495 | 232 | 1.754 | 7.619 |
| Medium | 19,5 GB | 15,39 GiB | 0,0298 | 95,2% | 440 | 208 | 1.638 | 7.377 |
| Large | 22,9 GB | 18,66 GiB | 0,0081 | 97,7% | 377 | 176 | 1.427 | 6.955 |
| XXL | 28,2 GB | 23,58 GiB | 0,0051 | 98,3% | 313 | 148 | 1.254 | 6.178 |

Desglose de KL por tipo de texto (Tiny a XXL): razonamiento 0,0138 / 0,0107 / 0,0058 / 0,0009 / 0,0007; matemáticas 0,0156 / 0,0138 / 0,0078 / 0,0010 / 0,0008; código 0,0471 / 0,0424 / 0,0290 / 0,0075 / 0,0069; chat 0,1750 / 0,1456 / 0,0874 / 0,0283 / 0,0151; wiki 0,0395 / 0,0262 / 0,0190 / 0,0026 / 0,0021. El conjunto de evaluación son 81.880 tokens reservados, disjuntos del texto de calibración. Como verificación cruzada, el GGUF UD-Q4_K_XL de Unsloth obtiene 96,2% en este mismo test frente al 96,4% que publica el propio Unsloth.

## Requisitos de hardware

- VRAM de inferencia: entre 12,70 GiB (Tiny) y 23,58 GiB (XXL), sin contar caché KV ni activaciones; a ello se suman 1,3 GB del drafter DFlash2 y 0,57-1,0 GB de la torre de visión.
- GPU objetivo: NVIDIA RTX 5090 (Blackwell), única tarjeta para la que se publican medidas y presets. Los formatos MXFP4/MXFP6 requieren tensor cores Blackwell para rendir a plena velocidad.
- GPU de consumo: sí, en RTX 5090. En tarjetas de 24 GB solo cabrían con holgura los tamaños Tiny a Large; el XXL (23,58 GiB) dejaría un margen mínimo para contexto. No hay datos para GPUs Ampere o Ada.
- Despliegue: MegaCapybara (Windows 11 y Linux), con lanzador gráfico o colocando los ficheros en la carpeta `model`. Expone API compatible con OpenAI y Anthropic en el puerto 8080. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.mcapy`.
- Latencia y throughput: los de la tabla anterior; el rendimiento está limitado por ancho de banda de memoria, por lo que una tarjeta sin overclock de memoria será más lenta que las cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MC (este) | 27B | no disponible | MXFP4/MXFP6 en `.mcapy` | Apache 2.0 | Hugging Face, motor MegaCapybara |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B GGUF de Unsloth | 27B | no disponible | GGUF (p. ej. UD-Q4_K_XL) | Apache 2.0 | Hugging Face, llama.cpp |
| perkel/Qwen3.8-27B-Uncensored-MC | 27B | no disponible | MXFP4/MXFP6 en `.mcapy` | Apache 2.0 | Hugging Face |

La comparación cuantitativa disponible se limita a la fidelidad: el UD-Q4_K_XL de Unsloth logra un top-1 del 96,2% en el test del autor, situándose entre los tamaños Medium (95,2%) y Large (97,7%) de esta conversión. No hay datos de benchmarks de tarea que permitan comparar calidad absoluta entre alternativas.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está evaluado ni garantizado.
- Formato propietario: los pesos `.mcapy` solo se ejecutan en MegaCapybara, un motor de un único desarrollador; no hay conversión a GGUF ni soporte en ecosistemas estándar.
- Dependencia de hardware: las ventajas de los formatos MX dependen de tensor cores Blackwell; en otras arquitecturas el rendimiento y posiblemente el soporte no están documentados.
- Fidelidad degradada: incluso el tamaño XXL presenta divergencia KL de 0,0151 en texto de chat, y Tiny llega a 0,1750; en conversación la pérdida es notablemente mayor que en razonamiento o matemáticas.
- Alucinación: no se publican evaluaciones de veracidad; al ser una cuantización del base, hereda sus sesgos y tasas de alucinación sin mitigación adicional.
- Cifras de velocidad condicionadas: medidas con la memoria de la GPU overclockeada un 20%, sin otra carga en la tarjeta y con ajustes concretos (FP8, DFlash2, greedy); en producción serán inferiores.
- Tool calling no evaluado: la model card excluye explícitamente las llamadas a herramientas de la evaluación de fidelidad.
- Contexto no declarado: la longitud máxima de contexto no aparece en la información disponible, lo que dificulta dimensionar la caché KV en despliegues reales.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter DFlash2 de terceros (incoai) por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/perkel/Qwen3.8-27B-MC
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor MegaCapybara: https://github.com/perkel666/MegaCapybara
- Releases de MegaCapybara: https://github.com/perkel666/MegaCapybara/releases/latest
- Guía de uso: https://github.com/perkel666/MegaCapybara/blob/main/docs/USAGE.md
- Versión sin censura: https://huggingface.co/perkel/Qwen3.8-27B-Uncensored-MC
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
