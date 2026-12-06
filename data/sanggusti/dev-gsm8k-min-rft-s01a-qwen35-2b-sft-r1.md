# sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1` es un ajuste fino (SFT) de un modelo de la familia Qwen 3.5, concretamente una variante de aproximadamente 2.000 millones de parametros, publicado por el usuario sanggusti en Hugging Face. El identificador sugiere un entrenamiento orientado a razonamiento matematico sobre el conjunto de datos GSM8K, con una etapa de "RFT" (rejection fine-tuning o reinforcement fine-tuning) seguida de un SFT supervisado, y con la etiqueta "r1" que apunta a un formato de razonamiento estilo DeepSeek-R1.

Se trata de un modelo de generacion de texto con arquitectura transformer, entrenado con la libreria TRL (tag `trl` y `sft`), con pesos en formato safetensors y compatible con la libreria `transformers` bajo el tipo de modelo `qwen3_5_text`. El repositorio ocupa 3,9 GB y el recuento real de parametros en safetensors es de 1.881.825.088.

La relevancia de este modelo es limitada y de nicho: es un experimento de ajuste fino de un modelo pequeno sobre una tarea concreta (problemas matematicos de primaria, GSM8K), con cero descargas y cero likes en el momento de la consulta, y con una model card autogenerada que no aporta informacion sustantiva sobre entrenamiento, datos o evaluacion. Debe tratarse, por tanto, como un artefacto de investigacion o prueba, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `qwen3_5_text`), segun tags de Hugging Face |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Tipo de modelo (config) | `qwen3_5_text` |
| Fecha de creacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de un modelo de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), con aproximadamente 1,88 mil millones de parametros y pesos en safetensors. No se especifica si emplea atencion completa, atencion lineal, mezcla de expertos (MoE) ni ninguna otra innovacion arquitectonica; la model card autogenerada deja todos estos campos como "[More Information Needed]".

En cuanto al entrenamiento, los tags `trl` y `sft` indican que se uso la libreria TRL de Hugging Face para un ajuste fino supervisado. El nombre del repositorio (`dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1`) sugiere una etapa previa de RFT sobre GSM8K y una posterior de SFT, con formato de razonamiento tipo R1, pero no hay documentacion que confirme el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni los hiperparametros. No se dispone de informacion sobre la infraestructura de computo ni sobre el impacto ambiental.

## Capacidades

- Generacion de texto conversacional (tag `conversational`), en principio orientada a instrucciones y dialogos multi-turno.
- Razonamiento matematico basico: el identificador apunta a GSM8K, por lo que cabe esperar cierta especializacion en problemas aritmeticos de primaria.
- Razonamiento en formato de cadenas de pensamiento estilo R1 (etiquetas think), segun el sufijo `r1` del nombre.
- Generacion de codigo y matematicas: capacidad esperable por herencia de la familia Qwen, aunque no confirmada por el autor.
- Soporte multilingue: no disponible; no se documentan idiomas.
- Tool calling / function calling: no disponible; no se documenta.
- Capacidades de agente y razonamiento multi-paso: no disponible; no se documenta.
- Vision, audio u otras modalidades: no disponible; el tipo `qwen3_5_text` sugiere solo texto.

## Casos de uso

- Evaluacion de tecnicas de ajuste fino: el modelo sirve como referencia para comparar pipelines de SFT y RFT sobre un modelo base pequeno, dado que su nombre codifica la receta de entrenamiento.
- Experimentos academicos con GSM8K: util para reproducir o contrastar resultados de razonamiento aritmetico en un modelo de ~2B parametros, siempre que se valide su calidad real.
- Prototipado de asistentes matematicos: puede emplearse en demos de resolucion de problemas de primaria con explicacion paso a paso, gracias al formato de razonamiento heredado.
- Pruebas de inferencia en hardware modesto: con ~1,88B parametros y 3,9 GB de pesos, es viable en GPU de consumo para experimentacion, no para produccion critica.
- Investigacion sobre alineacion y formato de pensamiento: permite estudiar como el formato R1 afecta a la salida de un modelo pequeno tras SFT.
- Base para nuevos ajustes finos: al estar en safetensors y ser compatible con `transformers`, puede servir como punto de partida para tareas derivadas (clasificacion, extraccion, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 5-7 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB (cuantizaciones no publicadas por el autor, requeririan conversion manual).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 de 12 GB o superiores en fp16, y en GPUs de 6-8 GB con cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo), y previsiblemente vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF, aunque no hay confirmacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1 | ~1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 4K (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 128K (segun model card oficial) | MIT (segun model card oficial) | Hugging Face |

La comparativa es aproximada: los datos de los modelos alternativos provienen de sus model cards publicas y pueden variar; para este modelo concreto no hay datos de contexto, licencia ni rendimiento.

## Limitaciones y advertencias

- Model card autogenerada: no documenta datos de entrenamiento, hiperparametros, evaluacion ni limitaciones; cualquier uso en produccion requiere validacion propia.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor o asumir el riesgo legal.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa de su calidad.
- Riesgo de alucinacion: al ser un ajuste fino sobre GSM8K, puede sobreajustar al formato de problemas aritmeticos y degradar en otras tareas.
- Idiomas no documentados: probablemente herede el multilingue de Qwen, pero sin garantia.
- Contexto no documentado: no se puede planificar su uso en conversaciones largas o documentos extensos.
- Formato de razonamiento R1: puede generar cadenas de pensamiento largas que incrementan latencia y coste, y requerir post-procesado.
- Fecha de creacion futura (2026-12-06): inconsistencia en los metadatos que sugiere que el repositorio puede ser un artefacto de prueba.
- No apto para produccion sin evaluacion exhaustiva en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-rft-s01a-qwen35-2b-sft-r1
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Libreria TRL: https://github.com/huggingface/trl
- Libreria transformers: https://github.com/huggingface/transformers
