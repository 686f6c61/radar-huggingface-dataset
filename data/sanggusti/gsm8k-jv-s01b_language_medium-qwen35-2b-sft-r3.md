# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3` es un ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario sanggusti, construido a partir de un modelo base de la familia Qwen 3.5 de aproximadamente 2B parametros (la arquitectura declarada en los metadatos es `qwen3_5_text`). El nombre del repositorio sugiere que el entrenamiento se ha orientado a tareas de razonamiento matematico sobre GSM8K, con alguna variante linguistica identificada como "jv" (posiblemente javanes) y un nivel de dificultad "medium", aunque la model card no confirma ninguno de estos extremos.

El modelo pesa 1.881.825.088 parametros segun los tensores en safetensors, lo que lo situa en la franja de modelos pequenos desplegables en hardware de consumo. El repositorio ocupa 3,9 GB y se distribuye en formato safetensors con la libreria transformers. La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros, evaluacion o licencia.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino de un autor individual, sin descargas ni likes en el momento de la consulta, sin benchmarks publicados y sin documentacion tecnica. Resulta util unicamente como referencia para quienes sigan la experimentacion comunitaria con la familia Qwen 3.5 o quieran reproducir ajustes SFT sobre GSM8K en modelos de 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen 3.5 (tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (el identificador "jv" sugiere javanes, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Metodo de entrenamiento | SFT (segun tag `sft` y `trl`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5, segun el tipo declarado en los metadatos (`qwen3_5_text`). No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion, mecanismo de atencion (estandar o lineal) ni sobre la ventana de contexto nativa. El modelo base exacto del que parte el ajuste no se especifica en la model card.

El entrenamiento consistio en un ajuste fino supervisado (SFT) mediante la libreria TRL, segun los tags del repositorio. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO posterior, la precision numerica usada (fp16, bf16, fp32) ni los hiperparametros. El nombre del repositorio apunta a GSM8K como dataset de referencia y a una variante linguistica "jv" con dificultad "medium", pero estos extremos no estan confirmados por el autor.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Razonamiento matematico de tipo GSM8K, inferido del nombre del repositorio y no verificado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no confirmadas; el identificador "jv" podria indicar javanes, sin documentacion al respecto.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Capacidad de seguir instrucciones conversacionales multi-turno: no verificada.

## Casos de uso

- Experimentacion academica con ajuste fino SFT: el modelo sirve como punto de partida reproducible para estudiar como afecta un SFT sobre GSM8K a un modelo base de 2B, dado su tamano manejable y su formato estandar en transformers.
- Evaluacion comparativa de variantes linguisticas: si el identificador "jv" se confirma como javanes, el modelo permitiria comparar el rendimiento en razonamiento matematico entre una variante linguistica regional y el modelo base multilingue.
- Prototipado rapido en entornos con GPU de consumo: con 1,88B parametros cabe en GPUs de 8-16 GB en cuantizacion de 8 o 4 bits, lo que facilita experimentos locales sin infraestructura dedicada.
- Base para ajustes posteriores (continuar el SFT): al estar en safetensors y con transformers, se puede reentrenar con TRL sobre otros datasets sin conversion previa.
- Generacion de soluciones paso a paso en problemas aritmeticos simples: util como referencia para comparar con modelos mas grandes en tareas de un solo paso de razonamiento.
- Docencia y formacion: sirve como ejemplo practico de pipeline SFT con TRL y publicacion en el Hub, util en cursos de ajuste fino de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en fp16 (1,88B x 2 bytes), unos 7,5 GB en fp32 y alrededor de 1-1,2 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070); en 4 bits cabe en GPUs de 4-6 GB (GTX 1650 Super, RTX 3050). Para entrenamiento SFT completo se recomienda al menos 16-24 GB (RTX 4090, A5000) o usar LoRA/QLoRA en GPUs de 8-12 GB.
- Cabe en consumer GPU: si, en la mayoria de GPUs modernas con 8 GB o mas en fp16, y en GPUs de 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (nativo), vLLM (soporte de `qwen3_5_text` a confirmar), llama.cpp/Ollama (requiere conversion a GGUF, no publicada por el autor), TGI (soporte a confirmar).
- Latencia y throughput estimados: no disponibles. Como referencia orientativa, un modelo de 1,88B en una RTX 4090 suele generar decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3 | 1,88B | no disponible | no disponible | Hugging Face, 0 descargas | SFT comunitario sobre Qwen 3.5, sin benchmarks |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados y soporte multilingue |
| Qwen2.5-Math-1.5B-Instruct | 1,54B | 4.096 tokens | Apache 2.0 | Hugging Face | Especializado en matematicas, con evaluacion publica en GSM8K/MATH |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa oficial con contexto largo y benchmarks publicados |

La comparativa con modelos oficiales es desfavorable en cuanto a documentacion, licencia y evaluacion, dado que este checkpoint no publica ninguno de esos datos. Su interes es fundamentalmente experimental.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado para produccion.
- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en GSM8K ni en otras tareas, por lo que las capacidades matematicas son una inferencia del nombre del repositorio.
- Model card autogenerada y vacia: no documenta datos de entrenamiento, hiperparametros, sesgos ni evaluacion.
- Riesgo de alucinacion y de sobreajuste al dataset GSM8K: al ser un SFT especifico, puede degradar capacidades generales del modelo base.
- Idiomas no confirmados: si el ajuste se hizo en javanes u otra lengua, el rendimiento en castellano puede ser pobre.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Sin cuantizaciones publicadas: el despliegue en llama.cpp/Ollama requiere conversion manual a GGUF.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.
- Fecha de creacion atipica (2026-12-08): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r3
- Repositorio TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- Paper de TRL referenciado en los tags (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
