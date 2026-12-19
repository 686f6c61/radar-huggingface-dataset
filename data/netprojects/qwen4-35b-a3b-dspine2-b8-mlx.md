# netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX

## Resumen

`netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX` es la conversión a MLX del drafter DSpine2 de Tencent para el modelo Qwen4-35B-A3B, publicada por NetProjects (Paris Michalas) para ejecución en Apple Silicon. No es un modelo generativo completo: es el componente de decodificación especulativa que propone hasta 7 tokens por paso para que el modelo objetivo (Qwen4-35B-A3B) los verifique en una sola pasada. Su relevancia radica en que acelera la inferencia en Mac entre 1,3x y 2,1x según el tipo de tarea, manteniendo respuestas idénticas en modo greedy.

El repositorio contiene los pesos bf16 originales de Tencent (revisión `52c91fb`) en formato safetensors compatible con MLX, con 608.683.518 parámetros según los metadatos del Hub. Se usa junto a un modelo objetivo Qwen4-35B-A3B (por defecto `netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit`) a través del paquete `dspine2-mlx`, que expone una API compatible con OpenAI en local.

La ficha se publica con licencia Apache-2.0 y está orientada exclusivamente a macOS 15+ sobre Apple Silicon con Python 3.11, 3.12 o 3.13. No está afiliada a Tencent ni a Alibaba/Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa (DSpine2) para un modelo objetivo Qwen4-35B-A3B; arquitectura interna no detallada en la información disponible |
| Parametros totales | 608.683.518 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el drafter acompaña al objetivo; en las pruebas se usaron prompts de hasta 123K tokens) |
| Tipos de cuantizacion | Pesos publicados en bf16; `dspine2-mlx` convierte las proyecciones grandes a 4-bit al cargar (`--bits 0` / `--draft-bits 0` mantiene bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1,2 GB), cargable directamente por MLX |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa DSpine2 desarrollado por Tencent, aquí redistribuido sin cambios en los pesos (bf16, revisión `52c91fb`) en el layout que MLX carga directamente. Su función es proponer bloques de hasta 7 tokens que el modelo objetivo Qwen4-35B-A3B valida en una única pasada, reduciendo el número de pasos de decodificación necesarios. El repositorio no detalla la arquitectura interna del drafter (número de capas, dimensiones, mecanismo de atención) ni los datos de entrenamiento utilizados por Tencent.

La innovación destacable es el propio mecanismo DSpine2: según la model card, propone más tokens por verificación que el drafter DFlash2 (1,12x en conjunto, 1,55x en tool calls y aproximadamente 1,2x en prompts de más de 4K tokens en un test de 83 prompts y hasta 123K tokens con thinking activado). Además, la implementación de NetProjects reproduce fielmente el código de Tencent: los borradores coincidieron con la implementación de referencia en 61 de 62 casos reales. El paquete incluye la opción `--copy-rows` para proponer directamente texto repetido del prompt, útil en edición de código.

## Capacidades

- Decodificación especulativa para Qwen4-35B-A3B en Apple Silicon: propone hasta 7 tokens por paso de verificación.
- Aceleración medida de hasta 2,1x en edición de código, 1,7x en matemáticas, 1,5x en generación de código y 1,4x–1,5x en prompts largos (12K–26K tokens).
- Fidelidad en modo greedy: respuestas idénticas al decodificado plano en 20 de 20 prompts cortos y 8 de 8 ediciones de código.
- Soporte de tool calls optimizado: 1,55x más tokens por verificación que DFlash2 en llamadas a herramientas.
- Modo de copia de filas del prompt (`--copy-rows`) para tareas de edición donde la respuesta repite texto de entrada.
- Servidor local con API compatible con OpenAI (`http://127.0.0.1:8811/v1`, nombre de modelo `qwen4-dspine2`).
- No es un modelo de propósito general: no genera respuestas por sí solo, requiere un modelo objetivo Qwen4-35B-A3B.

## Casos de uso

- Edición de código asistida en local: con `--copy-rows 7`, el drafter propone directamente fragmentos del prompt, logrando 279 tok/s frente a 135 tok/s en ediciones de 8 archivos. Adecuado para asistentes de refactorización en Mac sin GPU dedicada.
- Generación de código en un IDE o pipeline de revisión: el modo greedy garantiza respuestas idénticas al decodificado plano, por lo que puede sustituir al decodificado estándar sin cambiar la salida esperada.
- Razonamiento matemático interactivo: 227 tok/s frente a 136 tok/s en tareas de matemáticas, útil para notebooks o herramientas de resolución paso a paso.
- Procesamiento de prompts largos (12K–26K tokens): 169 tok/s frente a 113 tok/s en un prompt de 26K tokens, adecuado para análisis de documentos extensos o resúmenes de repositorios.
- Agentes con tool calling: el drafter rinde especialmente bien en llamadas a herramientas (1,55x más tokens por verificación que DFlash2), lo que lo hace apto para flujos multi-paso con funciones externas.
- Servicio local compatible con OpenAI: `dspine2-serve` levanta una API en `127.0.0.1:8811/v1` que permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI.
- Evaluación comparativa de drafters: útil para investigadores que quieran medir aceptación de borradores frente a DFlash2 o al decodificado plano en su propio hardware.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos el 18 y 19 de diciembre de 2026 en un MacBook Pro M5 Max (128 GB) con Qwen4-35B-A3B LayerFit 4-bit, drafter 4-bit, thinking desactivado, oMLX 0.8.7 y mlx 0.32.5:

| Tarea (una petición, greedy) | Qwen4 plano | Con DSpine2 | Aceleración |
|---|---|---|---|
| Edición de código (8 archivos, con copia de prompt) | 135 tok/s | 279 tok/s | 2,1x |
| Matemáticas | 136 tok/s | 227 tok/s | 1,7x |
| Escritura de código | 136 tok/s | 209 tok/s | 1,5x |
| Respuesta a prompt de 26K tokens | 113 tok/s | 169 tok/s | 1,5x |
| Respuesta a prompt de 12K tokens | 115 tok/s | 165 tok/s | 1,4x |
| Media de 20 prompts cortos | 136 tok/s | 173 tok/s | 1,3x |

Datos adicionales de la model card: coincidencia exacta con el decodificado plano en 20/20 prompts cortos y 8/8 ediciones de código; 1,12x más tokens por verificación que DFlash2 en conjunto y 1,55x en tool calls; fidelidad a la implementación de referencia de Tencent en 61/62 casos. El chat abierto y las reescrituras cortas rinden ligeramente por debajo del decodificado plano (129 y 109 tok/s), y los motores DFlash2 son más rápidos en prompts cortos de chat.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Entorno obligatorio: Apple Silicon con macOS 15 o superior y Python 3.11, 3.12 o 3.13.
- VRAM/memoria unificada: el drafter ocupa 1,2 GB en bf16; convertido a 4-bit al cargar, el consumo es menor. El modelo objetivo Qwen4-35B-A3B LayerFit 4-bit requiere memoria adicional no cuantificada en la información disponible.
- Hardware de referencia: MacBook Pro M5 Max con 128 GB de memoria unificada.
- No cabe en GPU consumer NVIDIA: el paquete es exclusivamente MLX y no se distribuyen pesos GGUF ni safetensors para CUDA.
- Despliegue: `dspine2-mlx` (instalación vía pip desde GitHub, etiqueta `v0.1.0`), servidor `dspine2-serve` con API OpenAI-compatible y CLI `dspine2-generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 165–279 tok/s según tarea en el hardware de referencia; latencia no publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DSpine2-b8-MLX (este) | Drafter DSpine2 para MLX | 608,7 M | no disponible | Hasta 2,1x sobre decodificado plano en M5 Max | Apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-DSpine2-b8 (Tencent) | Drafter DSpine2 original | no disponible | no disponible | Referencia de fidelidad (61/62 casos) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-DSpine-b16-MLX (NetProjects) | Drafter DSpine 1 para MLX | no disponible | no disponible | Acelera Qwen3.8-27B | Apache-2.0 | Hugging Face |
| DFlash2 | Drafter de decodificación especulativa | no disponible | no disponible | Más rápido en prompts cortos de chat; menor en tool calls (1,55x a favor de DSpine2) | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: sin un modelo objetivo Qwen4-35B-A3B no produce respuestas.
- Exclusivo de Apple Silicon y macOS 15+: no hay soporte para CUDA, Linux ni Windows.
- En chat abierto y reescrituras cortas el rendimiento cae por debajo del decodificado plano (129 y 109 tok/s), y DFlash2 es más rápido en prompts cortos de chat.
- Las mediciones se realizaron con oMLX 0.8.7 compilado desde fuente sin kernels compilados opcionales y mlx 0.32.5; el rendimiento puede variar en otras configuraciones.
- Los pesos publicados son bf16; la cuantización a 4-bit se aplica en tiempo de carga, por lo que el pico de memoria durante la carga es mayor.
- Idiomas soportados no disponibles: la cobertura lingüística depende del modelo objetivo.
- Riesgo de alucinación: no evaluado en la información disponible; el modo greedy reproduce la salida del decodificado plano, pero no elimina los sesgos del modelo objetivo.
- Licencia Apache-2.0 con avisos de copyright de Tencent (DSpine2) y NetProjects; no afiliado a Tencent ni a Alibaba/Qwen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX
- Modelo base: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Modelo objetivo por defecto: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Repositorio `dspine2-mlx`: https://github.com/internet-projects/dspine2-mlx
- Repositorio `dspine-hybrid-mlx`: https://github.com/internet-projects/dspine-hybrid-mlx
- Drafter DSpine 1 para Qwen3.8-27B: https://huggingface.co/netprojects/Qwen3.8-27B-DSpine-b16-MLX
- Repositorio oficial de Tencent DSpine: https://github.com/Tencent/DSpine (PRs #3 y #21 con el trabajo de NetProjects para Mac)
- Sitio del autor: https://netprojects.com
