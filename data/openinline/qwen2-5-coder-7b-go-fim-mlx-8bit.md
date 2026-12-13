# OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit

## Resumen

OpenInline Go FIM 7B MLX-8bit es una cuantización de 8 bits del modelo OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16, un ajuste fino especializado en rellenar huecos de código Go (fill-in-the-middle) partiendo de Qwen2.5-Coder-7B Base. Lo desarrolla OpenInline, un proyecto orientado a la integración de modelos de código en editores con soporte de texto a ambos lados del cursor. El modelo resuelve el problema de la autocompletación contextual en Go: dado un prefijo y un sufijo, genera la inserción intermedia exacta, incluyendo espacios en blanco.

La relevancia de esta variante es práctica: empaqueta el modelo en formato MLX con cuantización afín de 8 bits en grupos de 64 pesos, de modo que puede ejecutarse en Apple silicon mediante MLX-LM. El repositorio ocupa 8,1 GB y contiene 7.615.616.512 parámetros. Se publica como versión experimental v0.1.0-rc1, alineada con el editor OpenInline y con el resto de formatos del mismo modelo (LoRA, BF16, MLX-4bit y GGUF).

La arquitectura subyacente es Qwen2 (transformer denso de 7B), con licencia Apache 2.0 para las contribuciones de OpenInline y la licencia original de Qwen para el modelo base. El contexto nativo de la familia Qwen2.5-Coder es de 32.768 tokens, aunque la model card no lo declara explícitamente para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (base Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (familia Qwen2.5-Coder: 32.768 tokens) |
| Tipos de cuantizacion | MLX 8-bit con cuantizacion afin, grupos de 64 pesos (existe variante MLX-4bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (contribuciones OpenInline) + licencia original Qwen |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B Base, un transformer denso de 7B parámetros. Sobre él se entrenó un adaptador LoRA dirigido a las proyecciones query, key, value y output de las capas 16 a 27, con rango 16 y alpha 32. El entrenamiento consistió en una pasada sobre 20.000 huecos seleccionados del dataset sumpterc/go-fix-sft, congelando la base BF16 y entrenando 4.325.376 parámetros en FP32. La validación sobre 453 huecos seleccionó el paso 320; se usó atención eager, microbatches de 2 y semilla 702, con validación en los pasos 0, 160 y 320.

La construcción del artefacto final fusionó el adaptador en FP32, redondeó a BF16 y aplicó después cuantización afín de 8 bits en grupos de 64 pesos mediante MLX-LM. El modelo está especializado en fill-in-the-middle usando los tokens especiales de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), sin plantilla de chat y con decodificación greedy. Un detalle técnico relevante: la decodificación en streaming por defecto puede perder el espacio inicial de la inserción, por lo que la model card recomienda decodificar los IDs de token juntos para preservar el espacio en blanco.

## Capacidades

- Relleno de huecos (fill-in-the-middle) en código Go: genera la expresión o sentencia que falta entre un prefijo y un sufijo dados.
- Preservación de espacios en blanco y formato del código insertado.
- Especialización en corrección y completado de fragmentos Go mediante el dataset go-fix-sft.
- Decodificación greedy determinista, adecuada para autocompletado en editor.
- Integración con MLX-LM en Apple silicon.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles (el ajuste está orientado a Go).

## Casos de uso

- Autocompletado en editor para Go: el modelo recibe el texto antes y después del cursor con los tokens FIM y devuelve la inserción exacta; encaja en editores que ya envían contexto a ambos lados del cursor, como OpenInline.
- Corrección de huecos en revisiones de código: dado un fragmento con una parte eliminada o pendiente, el modelo propone la sentencia que falta respetando el estilo del fichero.
- Asistencia en refactorizaciones locales: al sustituir una expresión por un hueco delimitado por prefijo y sufijo, el modelo genera el reemplazo coherente con el resto del bloque.
- Generación de operandos y expresiones en funciones matemáticas o de agregación en Go, como el ejemplo de la model card (`return a + [hueco]`).
- Relleno de cuerpos de funciones en proyectos con muchos ficheros pequeños: útil en pipelines de edición por lotes sobre Apple silicon, donde MLX-8bit reduce el coste de memoria frente a BF16.
- Prototipado local en Mac Studio o portátiles Apple: permite probar el flujo FIM sin GPU dedicada, usando MLX-LM y el snapshot del repositorio.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de exactitud entre BF16, MLX-8bit y MLX-4bit en la misma tarea de inserción.

## Benchmarks y rendimiento

Resultados publicados en la model card (inserciones exactas sobre conjuntos de huecos Go y tareas HumanEval-X Go):

| Modelo | Exacto /200 | Exacto /582 | Behavioral /107 | HumanEval-X /146 |
|---|---:|---:|---:|---:|
| Q8 base | 115 | 303 | 61 | 138 |
| Q8 base + LoRA | 130 | 345 | 69 | 139 |
| MLX 8-bit | 129 | 342 | 69 | 139 |

Las dos primeras columnas miden inserciones exactas, incluido el espacio en blanco: la primera sobre dos huecos cortos de cada uno de 100 proyectos Go, la segunda sobre 582 huecos fijos de regresión. Las dos últimas cuentan casos superados; la base Q8 tuvo 2 casos behavioral sin resolver y 0 en HumanEval-X. Los 146 tareas HumanEval-X Go proceden de un conjunto de 164. Las comparaciones entre runtimes reflejan diferencias de servicio y decodificación además de precisión. El autor advierte que estas puntuaciones no miden la aceptación por parte de desarrolladores.

## Requisitos de hardware

- Inferencia en Apple silicon mediante MLX-LM; el repositorio pesa 8,1 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre más el overhead del runtime.
- GPU recomendadas: no aplica GPU CUDA; el formato MLX está pensado para chips Apple (M-series). Para CUDA habría que usar la variante GGUF o BF16.
- Cabe en equipos Apple con 16 GB de memoria unificada en adelante; 8 GB resulta ajustado por el overhead.
- Despliegue: MLX-LM (`mlx_lm.load` y `stream_generate`) con `huggingface_hub.snapshot_download`; la model card cita además oMLX para BF16/MLX y llama.cpp 1.1.1 para GGUF.
- Latencia y throughput: no disponibles; las pruebas se hicieron con peticiones seriales en un Mac Studio sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM MLX-8bit | 7,6B | No disponible (familia: 32.768) | FIM especializado en Go, MLX 8-bit | Apache 2.0 + Qwen | Hugging Face, MLX |
| OpenInline Go FIM BF16 | 7,6B | No disponible | Mismo ajuste en BF16 | Apache 2.0 + Qwen | Hugging Face |
| OpenInline Go FIM GGUF | 7,6B | No disponible | Mismo ajuste para llama.cpp | Apache 2.0 + Qwen | Hugging Face |
| Qwen2.5-Coder-7B Base | 7,6B | 32.768 | Modelo general de código | Apache 2.0 | Hugging Face |

Las tres variantes OpenInline comparten el mismo ajuste y difieren en formato y precisión; los benchmarks de la model card muestran que MLX-8bit queda a 1 inserción exacta de Q8 base + LoRA en el conjunto de 200 y a 3 en el de 582.

## Limitaciones y advertencias

- Modelo experimental (v0.1.0-rc1); la API y los artefactos pueden cambiar.
- Riesgo de texto duplicado, APIs inventadas y comportamiento incorrecto en las sugerencias; el autor recomienda revisarlas.
- El código generado puede reproducir material de terceros y requerir atribución.
- Riesgo de memorización: en una comparación BF16 aparte, 79 de 1.818 salidas del adaptador y 93 de la base coincidieron con ventanas de entrenamiento; los filtros aplicados no descartan memorización.
- La decodificación en streaming por defecto puede perder el espacio inicial de la inserción; hay que decodificar los IDs juntos.
- Usar el adaptador una sola vez; aplicarlo sobre un checkpoint ya fusionado duplica la especialización. Los pesos Instruct y 1.5B son incompatibles.
- Especializado en Go; no se documentan capacidades multilingües ni de otros lenguajes.
- Licencia Apache 2.0 para las contribuciones de OpenInline, con la licencia original de Qwen aplicable al modelo base; revisar NOTICE y QWEN-LICENSE antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Modelo base Qwen2.5-Coder-7B: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Editor OpenInline: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento: https://github.com/OpenInline/training/tree/06e350060dd1091a928d5b307e56606481af6dc6
- Selección de fuentes: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/DATASETS.md
- Guía de entrenamiento: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/TRAINING.md
- Herramientas de benchmark: https://github.com/OpenInline/training/blob/06e350060dd1091a928d5b307e56606481af6dc6/benchmarks/README.md
