# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.5000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.5000.5297 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio extraido en el paso 5.000 de un entrenamiento programado para 5.297 pasos, dentro de un experimento denominado imagined-experience (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, run srrwsmemo_s1, brazo SRmemo). El nombre del modelo sugiere un entrenamiento orientado a la tarea WebShop, un entorno de compra simulada empleado habitualmente en investigacion sobre agentes.

El modelo conserva la arquitectura del Llama 3.2 3B Instruct original: un transformer denso de aproximadamente 3.600 millones de parametros con una ventana de contexto de 128.000 tokens y pesos en formato safetensors. El repositorio ocupa 7,2 GB e incluye unicamente los pesos finales del paso 5.000; el estado del optimizador permanece en la maquina de entrenamiento y el directorio resume/ contiene la configuracion exacta, los hashes del dataset y el commit de git.

Su relevancia es fundamentalmente de investigacion: se publica como artefacto reproducible de un experimento sobre memoria y experiencia en agentes, no como modelo de proposito general listo para produccion. No registra descargas ni interacciones en el momento de redactar esta ficha, y la model card no documenta evaluaciones, composicion del dataset ni hiperparametros mas alla de los metadatos del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 5.000 de 5.297 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, disenado por Meta para instrucciones multilingues. El fine-tune no modifica la topologia: se parte de los pesos Instruct y se continua el entrenamiento supervisado sobre el dataset del experimento imagined-experience, en la configuracion srrwsmemo_s1 con el brazo SRmemo y tamano de batch 4 (bs4-s1 en el nombre).

La model card solo aporta metadatos de reproducibilidad: el paso exacto (5.000 de 5.297), la rama del repositorio (repro/srreal), el commit de git y los hashes del dataset, que se guardan en resume/. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. El nombre del checkpoint apunta a WebShop, un entorno de comercio electronico simulado usado en investigacion de agentes, pero la model card no lo confirma de forma explicita.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del Llama 3.2 3B Instruct base.
- Razonamiento multi-paso y uso como policy en entornos de agente, presumiblemente WebShop segun el nombre del checkpoint (no confirmado en la model card).
- Soporte de tool calling y function calling heredado del modelo Instruct original.
- Capacidades multilingues heredadas del modelo base (ocho idiomas oficiales en Llama 3.2), aunque el fine-tune puede haber degradado idiomas no representados en su dataset.
- Capacidad de continuar un entrenamiento desde el paso 5.000 gracias a los metadatos de resume/.
- No se documentan modos de razonamiento extendido (thinking), vision ni audio.

## Casos de uso

- Reproduccion de experimentos de agentes: cargar el checkpoint en el pipeline imagined-experience para verificar los resultados del run srrwsmemo_s1 en el paso 5.000, usando los hashes y el commit guardados en resume/.
- Investigacion sobre memoria en agentes: comparar el brazo SRmemo con otras variantes del mismo estudio para aislar el efecto de la estrategia de memoria en tareas de decision secuencial.
- Baseline para fine-tuning posterior: partir de este checkpoint como inicializacion en nuevos experimentos de agentes conversacionales, dado que ya incorpora senal de entrenamiento especifica de la tarea.
- Evaluacion de politicas en WebShop: ejecutar el modelo como policy en el entorno simulado de compra para medir tasas de exito y recompensa acumulada.
- Estudio de degradacion por fine-tuning: analizar como un ajuste de 5.000 pasos sobre un dataset de dominio estrecho afecta a las capacidades generales del Llama 3.2 3B Instruct, comparando ambos checkpoints en benchmarks estandar.
- Prototipado de agentes de compra en local: desplegar el modelo en una GPU de consumo para pruebas de concepto de asistentes que navegan catalogos y toman decisiones de compra, sin coste de API.
- Docencia y divulgacion: usar el par base/fine-tune como ejemplo didactico de como se publica un checkpoint intermedio con metadatos de reproducibilidad completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits (GGUF Q4_K_M), aproximadamente 2,5 GB.
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090; para cuantizacion 4 bits basta una RTX 3060 de 12 GB o incluso GPUs de 8 GB con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090 y equivalentes, especialmente con cuantizacion.
- Opciones de despliegue: al publicarse solo safetensors, requiere conversion previa a GGUF para llama.cpp u Ollama; vLLM y TGI pueden cargar los pesos directamente si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, evaluado en benchmarks publicos |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128k en variantes) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft con licencia MIT |

La comparacion de rendimiento con estas alternativas no es posible: no hay benchmarks publicados para este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 5.000 de 5.297, por lo que no es el modelo final del entrenamiento y puede presentar inestabilidad o capacidades incompletas.
- Sin evaluacion publicada: no hay benchmarks, por lo que se desconoce el impacto del fine-tune en las capacidades del modelo base.
- Dataset no documentado: la model card no describe la composicion ni el volumen de datos de entrenamiento, lo que impide evaluar sesgos introducidos.
- Riesgo de sobreajuste al dominio: el entrenamiento orientado a WebShop puede degradar el rendimiento en tareas generales de conversacion, codigo o matematicas.
- Riesgo de alucinacion: heredado del modelo base y potencialmente agravado por el ajuste de dominio; no hay evaluaciones de fidelidad.
- Idiomas: no se documenta que idiomas conserva el fine-tune; es probable que los no representados en el dataset se hayan degradado.
- Licencia Llama 3.2: permite uso comercial con las condiciones de la Llama 3.2 Community License (atribucion "Built with Llama", restricciones de uso aceptable y limite de 700 millones de usuarios mensuales para licenciatarios que superen ese umbral).
- Uso en produccion desaconsejado: es un artefacto de investigacion sin soporte, sin descargas y sin garantias de calidad.
- Reproducibilidad parcial: los hashes y la configuracion estan en resume/, pero el estado del optimizador no se publica, lo que limita reanudar el entrenamiento exactamente.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.5000.5297
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
