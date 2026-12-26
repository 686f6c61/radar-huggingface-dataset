# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo Mistral 5 Flash Preview, un modelo de mezcla de expertos (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition. El modelo original cuenta con 422,1 mil millones de parametros totales y 24,1 mil millones activos, con una ventana de contexto de 1 millon de tokens y capacidad multimodal de entrada (texto e imagen) a salida de texto.

Esta variante, publicada por Xylolabs, reduce el peso a 236,54 GB mediante una mezcla de cuantizacion: los expertos enrutados se mantienen en OCP MXFP4 nativo (group_size=32), las proyecciones de texto no enrutadas usan 8 bits afines calibrados (group_size=64) y los pesos de vision permanecen en BF16. Es relevante porque permite ejecutar un modelo frontier de 422B en hardware Apple Silicon con Metal, algo inviable con los pesos completos.

El modelo base esta orientado a cargas de trabajo agenticas y de programacion, con esfuerzos de razonamiento configurables (low, high, max) y soporte de tool calling multi-paso. La libreria mlx-lm aun no soporta `mistral_large5`, por lo que el repositorio incluye un loader Metal independiente (`mlx_mistral_large5.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Mistral Large 5 / `mistral_large5`), multimodal texto+imagen |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (group_size=32), 8-bit afines calibrados en proyecciones de texto no enrutadas (group_size=64), BF16 en vision; 4,48 bits por peso (bpw) |
| Idiomas soportados | no disponible (campo `languages` no informado en el repo) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | MLX safetensors + `tekken.json` (tokenizer n4-v6, ~262k vocabulario) |
| Tamano del repositorio | 236,6 GB (236,54 GB de pesos) |
| Modo de razonamiento | low / high / max (por defecto: high) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es una arquitectura transformer con mezcla de expertos (MoE) que combina 422,1B de parametros totales con 24,1B activos por token, lo que reduce el coste computacional por inferencia respecto a modelos densos de tamano comparable. Fue preentrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. El tokenizer es n4-v6 con un vocabulario de unos 262k tokens. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Esta variante concretamente aplica una cuantizacion hibrida: los expertos enrutados conservan MXFP4 nativo, las proyecciones de texto no enrutadas pasan a 8 bits afines calibrados y los pesos de vision se mantienen en BF16. Se mide frente a la referencia nativa MXFP4 + BF16 sobre WikiText-2, Mistral v15 chat y texto retenido (160x512 tokens), obteniendo un KL medio de 0,00271 y un acuerdo top-1 del 98,16%. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo (low, high, max) seleccionables por peticion.
- Programacion y tareas agenticas de largo horizonte, incluyendo uso de herramientas multi-paso.
- Tool calling / function calling.
- Razonamiento multi-paso y flujos de agente extendidos gracias a la ventana de 1M tokens.
- Entrada multimodal (texto + imagen), salida solo de texto.
- Capacidades multilingues: el modelo base las declara implicitamente, pero los idiomas concretos no estan disponibles en el repositorio.
- Modo de razonamiento configurable y guia de prompting con mensaje de sistema y few-shot.

## Casos de uso

- Copilotos de programacion: el modelo puede generar y revisar codigo con tool calling integrado en IDE, ajustando el esfuerzo de razonamiento (low para autocompletado, max para refactorizaciones complejas).
- Agentes autonomos de largo horizonte: la ventana de 1M tokens permite mantener sesiones extensas con multiples pasos de planificacion y llamadas a herramientas sin perder contexto.
- Analisis de documentos extensos: procesar informes, contratos o bases de codigo completas en una sola pasada gracias al contexto de 1M tokens.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y capacidad multimodal para adjuntar capturas o imagenes.
- Extraccion estructurada y pipelines de datos: generar JSON/salidas estructuradas con few-shot y mensajes de sistema para integrarlo en pipelines de CI/CD.
- Analisis de imagenes con texto asociado: tickets, capturas de pantalla o diagramas combinados con preguntas en lenguaje natural para soporte tecnico o triaje.
- Razonamiento financiero o tecnico asistido: con esfuerzo `max` y revision humana, para sintesis de informes y comparativas documentales.

## Benchmarks y rendimiento

Resultados de calidad de la cuantizacion frente a la referencia nativa MXFP4 + BF16 (160x512 tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 236,54 GB | 4,48 | 0,00271 | 0,00268 | 0,00169 | 0,00375 | 98,16% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) del modelo base en la informacion disponible.

## Requisitos de hardware

- Hardware recomendado por Mistral para el modelo base (sin cuantizar): 8xH100, 4xH200, 2xB200 o 2xB300.
- Esta variante MLX-4bit pesa 236,54 GB en disco; requiere un Mac con Apple Silicon y memoria unificada suficiente para cargar los pesos (no se especifica el minimo exacto, pero debe exceder holgadamente 236 GB).
- No cabe en GPU consumer (RTX 4090 de 24 GB ni similares) ni en configuraciones de Apple Silicon de gama base; es necesario un Mac Studio/Pro con memoria unificada muy alta.
- Despliegue: exclusivamente via MLX (Metal) con el loader incluido `mlx_mistral_large5.py`, ya que `mlx-lm` aun no soporta `mistral_large5`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-MLX-4bit (esta ficha) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face, MLX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Otros modelos frontier open-weight | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo base y de esta cuantizacion; no se proporcionan benchmarks comparativos con modelos de terceros.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia no nula frente al modelo base (Mean KL 0,00271, Top-1 98,16%); para tareas sensibles a la precision puede ser preferible el modelo sin cuantizar.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran tamano; no se ofrecen tasas medidas.
- No esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- El campo de idiomas no esta informado, por lo que el soporte multilingue concreto no esta verificado para esta variante.
- Licencia "Mistral 5 Ecosystem Open-Weight License": hay que revisar los terminos en `LICENSE.md` antes de uso comercial, ya que no es una licencia permisiva estandar.
- La ausencia de soporte en `mlx-lm` obliga a usar el loader incluido y la libreria `mistral-common`, lo que limita la integracion con ecosistemas estandar (vLLM, TGI, llama.cpp).
- El repositorio pesa 236,6 GB, lo que exige almacenamiento y memoria unificada muy elevados; es inviable en la mayoria de estaciones de trabajo.
- El sufijo "Preview" implica que tanto el modelo base como esta cuantizacion son versiones preliminares, sujetas a cambios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-mlx-4bit/
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio Xylolabs (assets del README): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (en la propia ficha del repo): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit/blob/main/BENCHMARKS.md
