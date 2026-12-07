# sha-ham/smolvlm-256m-chart-qa

## Resumen

smolvlm-256m-chart-qa es un adaptador LoRA publicado por el usuario sha-ham sobre el modelo base HuggingFaceTB/SmolVLM-256M-Instruct, un modelo vision-lenguaje de 256 millones de parametros desarrollado por Hugging Face. El adaptador esta orientado a una tarea muy concreta: la extraccion de valores numericos a partir de graficos de barras generados sinteticamente con matplotlib. No se trata de un modelo generalista, sino de una prueba de concepto para validar el ajuste fino de bajo rango sobre un VLM pequeno en una tarea de lectura de graficos.

El modelo se distribuye como adaptador PEFT (no como pesos completos) y hereda la licencia MIT del modelo base. Su relevancia es limitada y experimental: el autor lo describe explicitamente como un "small LoRA testing", con cero descargas y cero likes en el momento de la consulta, y una perdida de evaluacion de 0.88 sin contexto adicional sobre el conjunto de validacion. Resulta util como referencia para quien quiera replicar un pipeline de fine-tuning LoRA sobre SmolVLM en tareas de chart question answering.

La ficha se elabora unicamente con la informacion disponible en la model card y los metadatos de Hugging Face; los datos tecnicos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre SmolVLM-256M-Instruct (VLM transformer con vision encoder y decoder de lenguaje) |
| Parametros totales | 256M en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | pesos PEFT (adaptador LoRA); formato concreto no disponible |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolVLM-256M-Instruct, un modelo vision-lenguaje que combina un encoder visual con un decoder de lenguaje de tipo transformer, disenado por Hugging Face para ejecucion en entornos con recursos limitados. El adaptador en si es un LoRA (Low-Rank Adaptation) entrenado con la libreria PEFT, lo que implica que solo se actualiza un subconjunto reducido de pesos de bajo rango mientras el modelo base permanece congelado.

Segun la model card, el entrenamiento se realizo sobre graficos de barras sinteticos generados con matplotlib para la extraccion de valores. No se especifican el numero de ejemplos, el numero de tokens, la configuracion del LoRA (rango, alpha, modulos objetivo), la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. La perdida de evaluacion reportada es de 0.88, pero sin detallar la metrica exacta ni el conjunto de validacion empleado.

## Capacidades

- Extraccion de valores numericos de graficos de barras sinteticos generados con matplotlib (tarea principal para la que fue ajustado).
- Respuesta a instrucciones e interaccion imagen-texto heredadas del modelo base SmolVLM-256M-Instruct.
- Procesamiento de entradas multimodal (imagen y texto) segun el pipeline image-text-to-text.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo thinking, vision avanzada o audio: no disponible.

## Casos de uso

- Extraccion automatizada de valores en graficos de barras: el adaptador se usaria para leer una imagen de grafico y devolver los valores numericos de cada barra, aprovechando el ajuste especifico sobre plots de matplotlib.
- Validacion de pipelines de fine-tuning LoRA sobre VLMs: sirve como ejemplo reproducible para comprobar como un adaptador de bajo rango modifica el comportamiento de SmolVLM-256M-Instruct en una tarea acotada.
- Prototipado en entornos con recursos muy limitados: al partir de un modelo de 256M de parametros, es adecuado para pruebas en CPU o GPU de gama baja antes de escalar a modelos mayores.
- Generacion de datasets sinteticos de chart QA: el enfoque de entrenamiento con graficos matplotlib puede reutilizarse para construir conjuntos de evaluacion de lectura de graficos.
- Docencia y experimentacion academica: util para demostrar el flujo completo de PEFT sobre un VLM pequeno, desde la generacion de datos hasta la evaluacion con perdida.
- Integracion en herramientas de analitica documental: como componente experimental para extraer cifras de figuras en informes, siempre con supervision humana dado el reducido tamano del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es una perdida de evaluacion de 0.88, sin especificar la metrica, el conjunto de validacion ni la comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo base (256M de parametros), la inferencia en precision completa requiere del orden de 1-2 GB de VRAM, y menos con cuantizacion, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles; el modelo base esta pensado para ejecucion en hardware modesto.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el reducido tamano del modelo base, aunque no se documenta.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base SmolVLM-256M-Instruct junto con el adaptador mediante la libreria PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvlm-256m-chart-qa | 256M (base) + LoRA | no disponible | Chart QA sobre barras sinteticas | MIT | Hugging Face (0 descargas) |
| SmolVLM-256M-Instruct | 256M | no disponible | Vision-lenguaje general | no disponible en esta ficha | Hugging Face (modelo base) |
| SmolVLM-500M-Instruct | 500M | no disponible | Vision-lenguaje general | no disponible en esta ficha | Hugging Face (version superior de la familia) |

No se dispone de datos de rendimiento comparativos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre graficos de barras sinteticos de matplotlib; es probable que generalice mal a otros tipos de grafico, estilos visuales o imagenes reales.
- Modelo base de solo 256M de parametros, con capacidad limitada de razonamiento y de comprension visual frente a VLMs de mayor tamano.
- Perdida de evaluacion de 0.88 sin contexto sobre la metrica ni el conjunto de validacion, lo que impide valorar su calidad real.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion en la lectura de valores numericos, especialmente con graficos ruidosos o de baja resolucion.
- Licencia MIT heredada del modelo base, que permite uso comercial, pero el adaptador es experimental y no se recomienda en produccion sin evaluacion propia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sha-ham/smolvlm-256m-chart-qa
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
