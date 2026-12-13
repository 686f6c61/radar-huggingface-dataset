# OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF

## Resumen

OpenInline Go FIM 7B es un modelo especializado en autocompletado de código Go mediante *fill-in-the-middle* (FIM), desarrollado por OpenInline. Se construye como un ajuste fino con LoRA sobre Qwen2.5-Coder-7B Base, entrenado específicamente para insertar texto en el hueco del cursor cuando el editor proporciona contexto a ambos lados. La versión aquí descrita es la cuantización GGUF, publicada en formato Q4_K_M (4,68 GB) y Q8_0 (8,10 GB), pensada para su uso con llama.cpp y editores que implementan FIM.

El modelo resuelve un problema muy concreto: la finalización de expresiones y fragmentos Go en entornos de edición, donde el contexto anterior y posterior al cursor es conocido. No está pensado como modelo conversacional ni como asistente general, sino como motor de inserción determinista. La model card recomienda decodificación greedy, sin plantilla de chat y usando los tokens FIM de Qwen.

Con 7.615.616.512 parámetros totales, licencia Apache 2.0 y un conjunto de evaluación propio sobre huecos de proyectos Go reales, el modelo se posiciona como una alternativa ligera y desplegable en hardware de consumo para herramientas de autocompletado especializadas en Go. La versión es experimental (v0.1.0-rc1).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B) con adaptador LoRA fusionado en FP32 y redondeado a BF16 |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q8_0 (8,10 GB), Q4_K_M (4,68 GB); también existen BF16, MLX-8bit y MLX-4bit en repos separados |
| Idiomas soportados | no disponible (especializado en código Go; el texto natural hereda las capacidades del base Qwen2.5-Coder) |
| Licencia | Apache 2.0 (con aviso de licencia original Qwen y NOTICE de atribución) |
| Formato de pesos | GGUF (también safetensors BF16 y MLX en repos hermanos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base, un transformer decoder-only de 7,6 mil millones de parámetros. Sobre esa base congelada en BF16 se entrenó un adaptador LoRA que afecta a las proyecciones query, key, value y output de las capas 16 a 27, con rango 16 y alpha 32, lo que supone 4.325.376 parámetros entrenables en FP32. El entrenamiento consistió en una pasada sobre 20.000 huecos seleccionados del dataset Go Fix SFT, con microbatches de dos, atención eager, semilla 702 y validación en los pasos 0, 160 y 320 sobre 453 huecos; se seleccionó el paso 320.

Posteriormente, OpenInline fusionó el adaptador en FP32, redondeó a BF16 y convirtió ese modelo a GGUF BF16. Las cuantizaciones Q8_0 y Q4_K_M se generaron de forma independiente desde el intermedio BF16 con llama.cpp 1.1.1. El modelo utiliza los tokens FIM de Qwen (prefijo, sufijo y medio) y está diseñado para decodificación greedy sin plantilla de chat. La especialización es de una sola pasada: aplicar el adaptador sobre un checkpoint ya fusionado duplicaría la especialización, y los pesos Instruct y 1.5B son incompatibles.

## Capacidades

- Relleno de huecos (*fill-in-the-middle*) en código Go: inserta la expresión o fragmento que falta entre un prefijo y un sufijo dados.
- Completado de expresiones y fragmentos en editores que envían contexto a ambos lados del cursor.
- Generación de código Go determinista con decodificación greedy (temperatura 0).
- Soporte de los tokens FIM de Qwen para delimitar prefijo, sufijo y zona media.
- No está diseñado como modelo conversacional: la model card indica usar `--no-conversation` en llama.cpp.
- Capacidades multilingües: no documentadas específicamente; hereda el comportamiento del base Qwen2.5-Coder, pero la especialización es exclusivamente Go.
- No se documenta soporte de tool calling, agentes, visión ni audio en esta variante.

## Casos de uso

- Autocompletado en el editor para proyectos Go: el modelo recibe el texto anterior y posterior al cursor y devuelve la inserción exacta, integrándose en extensiones tipo OpenInline mediante peticiones serie.
- Relleno de expresiones en refactorizaciones: al cambiar la firma de una función, el modelo puede completar los operandos o llamadas que faltan en el hueco, manteniendo el espaciado original.
- Reparación de código incompleto en pipelines de CI: dado un fragmento con un hueco marcado, el modelo genera la inserción candidata para revisión automática o humana.
- Asistencia en entornos con recursos limitados: la cuantización Q4_K_M (4,68 GB) permite desplegar el modelo en estaciones de trabajo con GPU de consumo o incluso en CPU, manteniendo una precisión cercana a Q8_0 según la evaluación del autor.
- Generación de tests o fragmentos repetitivos en Go: el modelo completa patrones comunes (por ejemplo, el segundo operando de una suma) de forma determinista, útil para scaffolding.
- Herramientas de edición locales y privadas: al ejecutarse con llama.cpp sobre GGUF, puede desplegarse sin conexión, lo que encaja en entornos con requisitos de confidencialidad del código.
- Integración en flujos de revisión de código: las sugerencias FIM pueden compararse contra el código existente para detectar duplicaciones o APIs inventadas antes de aceptarlas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (inserciones exactas sobre 200 y 582 huecos, pases confirmados en behavioral y HumanEval-X Go):

| Modelo | Exact /200 | Exact /582 | Behavioral /107 | HumanEval-X /146 |
|---|---:|---:|---:|---:|
| Q8 base | 115 | 303 | 61 | 138 |
| Q8 base + LoRA | 130 | 345 | 69 | 139 |
| GGUF Q8_0 | 130 | 362 | 67 | 139 |
| GGUF Q4_K_M | 128 | 357 | 71 | 139 |

La primera columna cubre dos huecos cortos de cada uno de 100 proyectos Go; la segunda, 582 huecos de regresión fijos. Ambas miden inserciones exactas, incluido el espaciado. Las comparaciones entre runtimes reflejan diferencias de servicio y decodificación además de precisión. El autor advierte que estas puntuaciones no miden la aceptación por parte de desarrolladores.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 4,68 GB de pesos más overhead de contexto; Q8_0, unos 8,10 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o RTX 3090 permiten Q8_0 con contexto amplio; GPUs de 8 GB pueden alojar Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 8 GB o superiores; Q8_0 en GPUs de 12 GB o superiores.
- Despliegue: llama.cpp (versión 1.1.1 usada por el autor) mediante `llama-completion`; también existen pesos BF16 y MLX para otros runtimes.
- Latencia y throughput: no disponibles; el autor solo indica que usó peticiones serie en un Mac Studio para la evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B (GGUF) | 7,6 B | no disponible | FIM en Go | Apache 2.0 | GGUF, BF16, MLX |
| Qwen2.5-Coder-7B Base | 7,6 B | no disponible | Código general | Apache 2.0 (Qwen) | safetensors, GGUF |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | no disponible | Chat e instrucciones | Apache 2.0 (Qwen) | safetensors, GGUF |

El modelo se distingue del base por el ajuste específico para FIM en Go, que según la evaluación del autor mejora las inserciones exactas (130 frente a 115 en /200 y 345 frente a 303 en /582 con LoRA). Frente a la variante Instruct, la model card indica que los pesos Instruct son incompatibles con este adaptador; no se han publicado comparativas directas con otros modelos FIM de Go en la información disponible.

## Limitaciones y advertencias

- Modelo experimental (v0.1.0-rc1): no debe tratarse como versión estable para producción sin validación propia.
- Riesgo de duplicación de texto, APIs inventadas y comportamiento incorrecto; la model card recomienda revisar las sugerencias.
- El código generado puede reproducir material de terceros y requerir atribución.
- Riesgo de memorización: en una comparación BF16 separada, 79 de 1.818 salidas del adaptador y 93 del base coincidieron con ventanas de entrenamiento; las pruebas de cribado no pueden descartar memorización.
- No es un modelo conversacional: requiere tokens FIM, decodificación greedy y ausencia de plantilla de chat.
- Aplicar el adaptador sobre un checkpoint ya fusionado duplica la especialización; los pesos Instruct y 1.5B son incompatibles.
- Idiomas y longitud de contexto no documentados en la información proporcionada.
- Las comparaciones entre runtimes (MLX, BF16, GGUF) mezclan diferencias de servicio, decodificación y precisión, por lo que no son estrictamente equivalentes.
- Licencia Apache 2.0 con aviso de la licencia original Qwen y NOTICE de atribución; conviene revisar ambos documentos antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft
- Qwen2.5-Coder-7B Base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Selección de fuentes: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/DATASETS.md
- Guía de entrenamiento: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/TRAINING.md
- Herramientas de benchmark: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/benchmarks/README.md
- Editor OpenInline: https://github.com/OpenInline/OpenInline
