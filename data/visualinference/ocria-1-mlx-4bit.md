# VisualInference/OCRia-1-MLX-4bit

## Resumen

OCRia-1-MLX-4bit es una cuantizacion de 4 bits del modelo OCRia-1 de LlamaIndex, un modelo vision-lenguaje de 4B parametros especializado en el parseo de documentos. El modelo lee la imagen de una pagina y la transcribe a Markdown, representando las tablas en HTML. Esta version concreta, publicada por VisualInference, convierte los pesos originales al formato mlx-vlm para su ejecucion en Apple Silicon, manteniendo la torre de vision en bf16 y cuantizando las capas lineales y los embeddings del modelo de lenguaje a 4 bits afines con grupos de 64.

El modelo base es un fine-tune de Qwen3.5-4B, con 4.539.265.536 parametros totales (4.54B). Esta build ocupa 2,83 GiB de pesos y alcanza un pico de memoria de 4,5 GiB al procesar una pagina completa, lo que la hace apta para Macs con 8 GB de memoria o superior. El repositorio completo pesa 3,1 GB.

La relevancia de esta ficha radica en que permite ejecutar localmente en hardware de consumo Apple una tarea de OCR y parseo estructurado de documentos que normalmente requiere GPUs de datacenter. La licencia, sin embargo, es restrictiva: se trata de una licencia modificada tipo OpenRAIL-M con restricciones de uso comercial que conviene revisar antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (fine-tune de Qwen3.5-4B); runtime mlx-vlm |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afines (grupos de 64) en capas lineales y embeddings del LM; torre de vision en bf16 |
| Idiomas soportados | no disponible (la model card menciona una pagina de matematicas manuscritas en checo como ejemplo de prueba) |
| Licencia | ocria-1-license (OpenRAIL-M modificada, con restricciones de uso) |
| Formato de pesos | safetensors (formato mlx-vlm) |
| Tamano de pesos | 2,83 GiB |
| Pico de memoria | 4,5 GiB (pagina completa) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base OCRia-1 es un fine-tune de Qwen3.5-4B, un transformer vision-lenguaje que combina una torre de vision con un modelo de lenguaje. La tarea para la que fue entrenado es la transcripcion de imagenes de pagina a Markdown, con tablas convertidas a HTML. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta build concreta no reentrena el modelo: aplica cuantizacion de 4 bits afines con grupos de 64 sobre las capas lineales y los embeddings del modelo de lenguaje, y convierte el resto de tensores de float32 a bf16. La torre de vision se mantiene en bf16 para preservar la calidad de la extraccion visual. El codigo de grounding por cajas de layout (`ocria_grounding/`) del repositorio original depende de mapas de atencion de Transformers y no esta disponible en MLX, por lo que esta build no ofrece esa funcionalidad. El template de Qwen3.5 activa el modo de razonamiento por defecto (etiquetas think), pero para esta tarea debe desactivarse, ya que con el activo el modelo responde en un formato incorrecto.

## Capacidades

- Transcripcion de imagenes de pagina a Markdown, con tablas representadas en HTML.
- Lectura de tablas densas (la model card cita una tabla de 163 celdas transcrita de forma identica al modelo bf16).
- Interpretacion de graficos: extraccion de datos a partir de un grafico de lineas.
- Reconocimiento de texto manuscrito (ejemplo de matematicas manuscritas en checo).
- Transcripcion de texto formateado (negritas, subrayados, avisos legales).
- Salida de LaTeX para formulas, aunque la model card senala diferencias menores de estilo en corchetes respecto al bf16.
- Procesamiento de una pagina por peticion, con un prompt de sistema fijo (`prompt.txt`) y sin texto de usuario.
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agente ni de razonamiento multi-paso.
- No se documentan capacidades de audio.

## Casos de uso

- Digitalizacion de archivos administrativos: el modelo transcribe formularios e impresos (como el formulario de seguros con tabla de 163 celdas del ejemplo) a Markdown estructurado, listo para indexar o almacenar en un repositorio documental.
- Extraccion de tablas financieras o tecnicas: convierte tablas de imagenes de pagina a HTML, lo que facilita su post-proceso y carga en bases de datos o hojas de calculo.
- Procesamiento local en Mac: al requerir solo 4,5 GiB de pico de memoria, permite montar un pipeline de OCR en un Mac mini o MacBook con 8 GB o mas, sin depender de servicios en la nube.
- Conversion de PDFs escaneados a Markdown para RAG: renderizando cada pagina a 200-300 DPI (unos 4,1 megapixeles), el modelo produce Markdown que puede alimentar un indice vectorial para busqueda semantica.
- Lectura de graficos en informes: la capacidad de extraer los datos de un grafico de lineas permite recuperar series numericas que de otro modo requeririan revision manual.
- Transcripcion de manuscritos y apuntes: el ejemplo de matematicas manuscritas en checo sugiere utilidad para digitalizar notas tecnicas o cientificas con formulas.
- Preprocesado de documentos legales o notificaciones: la transcripcion de texto formateado con negritas y subrayados conserva la estructura visual del original.

## Benchmarks y rendimiento

La model card no incluye puntuaciones de ParseBench ni de olmOCR-bench para esta build (no se ejecutaron). Si se incluye una prueba de humo comparando esta build con los pesos bf16 originales en mlx-vlm, sobre un Mac mini M4 Pro con 48 GB:

| Pagina | Tokens de salida | Similitud con bf16 | Decodificacion (esta build) | Decodificacion (bf16) |
|---|---|---|---|---|
| Formulario de seguros con tabla de 163 celdas | 1977 | 1.000 | 79,9 tok/s | 27,2 tok/s |
| Grafico de lineas | 467 | 0,922 | 81,7 tok/s | 27,3 tok/s |
| Matematicas manuscritas (checo) | 302 | 0,910 | 82,2 tok/s | 26,6 tok/s |
| Aviso de audiencia con texto formateado | 1060 | 0,995 | 82,2 tok/s | 26,5 tok/s |

El procesamiento del prompt ronda los 500 tok/s en esa maquina, con unas 1.300 tokens de prompt por imagen de pagina. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria: 2,83 GiB de pesos y un pico de 4,5 GiB al procesar una pagina completa; la model card indica que sirve para Macs con 8 GB de memoria o mas.
- GPU: exclusivamente Apple Silicon (runtime MLX); no hay version para CUDA en esta build.
- Equipo de prueba: Mac mini con M4 Pro y 48 GB de memoria.
- Despliegue: mediante `mlx-vlm`, tanto por linea de comandos (`mlx_vlm.generate`) como desde Python (`load` y `generate`).
- Rendimiento medido: entre 79,9 y 82,2 tok/s de decodificacion en el equipo de prueba, frente a 26,5-27,3 tok/s del bf16.
- Las paginas densas pueden requerir mas de 20.000 tokens de salida, por lo que conviene fijar un limite alto (`--max-tokens 24576`) y decodificacion greedy con temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRia-1-MLX-4bit (esta ficha) | 4,54B | no disponible | mlx-vlm, 4 bits | ocria-1-license (restrictiva) | Hugging Face |
| OCRia-1-MLX-8bit | 4,54B | no disponible | mlx-vlm, 8 bits | ocria-1-license (restrictiva) | Hugging Face |
| OCRia-1 (original) | 4B aprox. | no disponible | Transformers/CUDA, bf16 | ocria-1-license (restrictiva) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes mas alla de la similitud de transcripcion recogida en la prueba de humo. No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos se distribuyen bajo la OCRia-1 Model and Code License (OpenRAIL-M modificada). Es gratuito para investigacion, uso personal y organizaciones con menos de 2 millones de dolares de ingresos anuales y de financiacion; por encima de esos umbrales se necesita una licencia comercial de LlamaIndex, y tambien para cualquier producto de parseo de documentos, OCR o extraccion que compita con LlamaParse o LlamaCloud.
- Esta build no esta hecha ni respaldada por LlamaIndex; los cambios respecto al original son la cuantizacion y la conversion a bf16, y no incluye el codigo de grounding por cajas de layout.
- El modo de razonamiento (etiquetas think) debe desactivarse; con el activo el modelo responde en un formato incorrecto.
- Requiere un prompt de sistema fijo (`prompt.txt`) y una sola imagen por peticion, sin texto de usuario.
- Riesgo de alucinacion en tablas y graficos densos: aunque la similitud con bf16 es alta, la model card documenta diferencias en el estilo de corchetes LaTeX y en un titulo de grafico.
- Solo probado en una maquina (Mac mini M4 Pro); no hay mediciones en otros equipos.
- No hay puntuaciones de benchmarks estandar (ParseBench, olmOCR-bench) para esta build.
- Idiomas soportados no documentados; la unica evidencia multilingue es un ejemplo en checo.
- No disponible la longitud de contexto maxima del modelo.
- No soporta tool calling ni agentes segun la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/OCRia-1-MLX-4bit
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Build de 8 bits: https://huggingface.co/VisualInference/OCRia-1-MLX-8bit
- Runtime mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Contacto de licencias de LlamaIndex: https://www.llamaindex.ai/contact
