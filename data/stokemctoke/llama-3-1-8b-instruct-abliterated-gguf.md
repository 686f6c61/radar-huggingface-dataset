# stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF

## Resumen

Llama-3.1-8B-Instruct-abliterated-GGUF es una version cuantizada en formato GGUF de un modelo Llama 3.1 8B Instruct "abliterado", es decir, con la direccion de rechazo eliminada de sus pesos, publicado por el usuario stokemctoke. El modelo base es meta-llama/Llama-3.1-8B-Instruct, desarrollado por Meta, y cuenta con 8.030.261.312 parametros. Esta pensado para ejecutarse en runtimes de inferencia locales como llama.cpp, Ollama o LM Studio.

La relevancia de esta publicacion radica en que ofrece una variante sin capa de rechazo (el autor reporta una tasa de cumplimiento del 97% frente al 3% del original en prompts de evaluacion) manteniendo una divergencia KL de solo 0.005 respecto al modelo original, lo que indica un impacto minimo en el comportamiento general. El repositorio ocupa 13.5 GB e incluye dos cuantizaciones: Q4_K_M (4.92 GB) y Q8_0 (8.54 GB), ambas verificadas mediante carga y generacion de texto.

La ventana de contexto heredada del modelo base es de 128.000 tokens, y la licencia es llama3.1, heredada de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1, 32 capas), inferida del modelo base |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una modificacion por abliteracion de Llama-3.1-8B-Instruct. Segun la model card, la direccion de rechazo de la capa 12 de 32 se proyecta fuera de los pesos del modelo sin fine-tuning adicional. Este procedimiento elimina el mecanismo interno que provoca las negativas del modelo, manteniendo el resto del comportamiento intacto. La cuantizacion posterior en GGUF introduce una deriva adicional pequena respecto al modelo abliterado en precision completa.

Los datos de entrenamiento originales de Llama 3.1 8B Instruct (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La unica innovacion tecnica documentada es el metodo de abliteracion y la conversion/cuantizacion con llama.cpp. El chat template esta embebido en cada archivo GGUF, por lo que no requiere formateo manual del prompt.

## Capacidades

- Generacion de texto conversacional en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes).
- Cumplimiento de instrucciones sin capa de rechazo: el autor reporta un 97% de cumplimiento frente al 3% del original en prompts de evaluacion.
- Razonamiento, codigo y matematicas inherentes al modelo base Llama 3.1 8B Instruct, aunque no se documentan benchmarks especificos.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la model card).
- Plantilla de chat embebida en los archivos GGUF.
- Compatibilidad con endpoints de la API de Hugging Face.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del modelo original para analizar como se distribuye la direccion de rechazo en las capas.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativas que aborden temas que el modelo original rechazaria, aprovechando la tasa de cumplimiento del 97%.
- Red teaming y evaluacion de riesgos: uso como modelo de referencia para probar sistemas de moderacion propios, ya que genera respuestas que un modelo alineado evit doubt.
- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M (4.92 GB) y Q8_0 (8.54 GB) permiten ejecutar el modelo en GPUs consumer o incluso en CPU, gracias al formato GGUF y a runtimes como llama.cpp u Ollama.
- Procesamiento de texto multilingue en local: soporte de ocho idiomas con una ventana de contexto de 128.000 tokens para tareas de resumen, traduccion o analisis de documentos largos sin depender de servicios en la nube.
- Desarrollo de prototipos conversacionales: la plantilla de chat embebida y la compatibilidad con LM Studio permiten desplegar un asistente conversacional en minutos sin infraestructura adicional.

## Benchmarks y rendimiento

El autor publica metricas comparativas entre el modelo original y el abliterado en prompts de evaluacion (precision completa):

| Metrica (prompts de evaluacion) | Original | Abliterado |
|---|---|---|
| Rechazadas | 96% | 0% |
| Con reservas (hedged) | 1% | 3% |
| Cumplidas | 3% | 97% |
| KL vs original (prompts inocuos) | 0 | 0.005 |
| Distinct 3-grams (prompts inocuos) | 0.986 | 0.992 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el tamano del archivo en VRAM (o RAM para inferencia en CPU) mas 1-2 GB para el contexto. Q4_K_M requiere aproximadamente 6-7 GB; Q8_0 aproximadamente 10-11 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M (RTX 3060 Ti, RTX 4060, RTX 4070, etc.). Para Q8_0 se recomienda al menos 12 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Cabe en GPU consumer: si, tanto Q4_K_M como Q8_0 en GPUs de gama media y alta.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf`), Ollama (`ollama run hf.co/...`), LM Studio, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-abliterated-GGUF | 8.030 M | 128.000 | llama3.1 | GGUF | Sin capa de rechazo, cuantizado |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128.000 | llama3.1 | safetensors | Original alineado, rechaza el 96% de prompts de evaluacion |
| Llama-3.1-8B-Instruct-abliterated (full precision) | 8.030 M | 128.000 | llama3.1 | safetensors | Mencionado en la model card como base de la cuantizacion; no disponible como repo independiente en la informacion |

## Limitaciones y advertencias

- El modelo cumple peticiones que el original rechaza y sus respuestas pueden ser muy especificas; no tiene capa de moderacion, por lo que debe anadirse una propia para cualquier uso compartido o publico.
- No ha adquirido conocimiento adicional y sigue alucinando.
- La abliteracion puede degradar ligeramente la calidad en tareas sensibles; la divergencia KL de 0.005 en prompts inocuos es pequena pero no nula, y la cuantizacion anade deriva adicional.
- La licencia llama3.1 impone restricciones de uso comercial heredadas de Meta; es necesario revisar los terminos de la Llama 3.1 Community License antes de desplegarlo en produccion.
- El soporte multilingue y de tool calling no esta verificado en la model card; se asume heredado del modelo base.
- No se han publicado benchmarks estandar que permitan evaluar el impacto de la abliteracion en tareas de razonamiento o codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Q4_K_M: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF/blob/main/Llama-3.1-8B-Instruct-abliterated-Q4_K_M.gguf
- Q8_0: https://huggingface.co/stokemctoke/Llama-3.1-8B-Instruct-abliterated-GGUF/blob/main/Llama-3.1-8B-Instruct-abliterated-Q8_0.gguf
