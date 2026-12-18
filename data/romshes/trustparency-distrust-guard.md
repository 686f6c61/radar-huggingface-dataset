# romshes/trustparency-distrust-guard

## Resumen

`romshes/trustparency-distrust-guard` es un clasificador de texto pequeno desarrollado por el usuario `romshes` (Trustparency.ai) que recibe un titular de prensa sobre un sistema de IA y devuelve la probabilidad de que el titular exprese confianza, desconfianza o ninguna de las dos cosas. Se construye sobre el encoder `intfloat/multilingual-e5-base` (768 dimensiones, mean-pooling, prefijo `query: `, truncado a 160 tokens) al que se anade una cabeza MLP de dos capas (768 a 384 a 3) entrenada para clasificar en tres clases: trust, distrust y neither.

El modelo se distribuye como pesos PyTorch (`classifier_final.pt`), un script de inferencia (`guard.py`) que aplica una regla de guarda (limita la puntuacion de confianza cuando la probabilidad de desconfianza es alta) y un `config.json` con umbrales. Es material de investigacion, no un modelo de proposito general: las etiquetas de entrenamiento las genero un panel de cinco modelos de lenguaje y no han sido verificadas por personas.

Su relevancia es acotada y experimental: el propio autor advierte que solo se ha usado con titulares sobre seis sistemas de IA y que el AUC de 0,94 mide acuerdo con el panel, no veracidad. El repositorio figura con 0 descargas, 0 likes y un tamano de 0.0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (`intfloat/multilingual-e5-base`) con mean-pooling y cabeza MLP 768 a 384 a 3 |
| Parametros totales | No disponible (encoder base de ~278 M mas cabeza MLP; el repo no publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 160 tokens (truncado segun la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (heredado del encoder; sin lista explicita) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`classifier_final.pt`), mas `guard.py` y `config.json` |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder `intfloat/multilingual-e5-base` con pooling por media y prefijo `query: ` en la entrada, truncando a 160 tokens. Sobre la representacion de 768 dimensiones se aplica una red densa 768 a 384 a 3 que produce logits para las clases trust, distrust y neither, en ese orden. El script `guard.py` carga encoder y pesos, devuelve las probabilidades y aplica una regla que limita la puntuacion de confianza cuando la probabilidad de desconfianza supera un umbral configurable.

No se publica informacion sobre el corpus de entrenamiento (numero de ejemplos, composicion, proceso de anotacion mas alla de que las etiquetas las genero un panel de cinco modelos de lenguaje sin revision humana), ni sobre tecnicas de ajuste como RLHF, DPO o calibracion. Tampoco se detalla si el encoder se congelo o se ajusto durante el entrenamiento.

## Capacidades

- Clasificacion de titulares de prensa sobre sistemas de IA en tres clases: trust, distrust y neither.
- Salida de probabilidades por clase, no solo una etiqueta.
- Regla de guarda que penaliza la puntuacion de confianza cuando la desconfianza es alta.
- Soporte multilingue heredado del encoder `multilingual-e5-base`.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorizacion de prensa sobre IA: procesar titulares de medios y agregar la proporcion de cobertura con tono de confianza o desconfianza hacia sistemas de IA concretos, usando la salida probabilistica para ponderar.
- Investigacion sobre percepcion publica de la IA: generar series temporales de confianza y desconfianza en medios a partir de titulares, con la cautela de que las etiquetas provienen de un panel de LLM y no de anotadores humanos.
- Filtrado previo en pipelines de analisis de sentimiento especifico de IA: descartar titulares neutros (clase neither) antes de pasar el resto a un analisis mas costoso.
- Deteccion de cambios de tono en cobertura mediatica de un sistema de IA concreto: comparar la distribucion de clases antes y despues de un incidente o lanzamiento.
- Senal auxiliar en sistemas de alerta reputacional: usar la probabilidad de distrust como indicador temprano de cobertura negativa sobre un producto o modelo.
- Prototipado de investigacion en Trustparency.ai: el propio autor lo presenta como material de investigacion, adecuado para experimentos controlados con titulares de los seis sistemas de IA sobre los que se ha probado.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| AUC de la clase distrust | 0,94 | Medido frente a las etiquetas del panel de cinco LLM en noticias posteriores; mide acuerdo con el panel, no veracidad |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. La model card indica ademas que la clase trust es rara en titulares y es la que el modelo falla con mas frecuencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un encoder base de ~278 M de parametros en fp32 se situa en torno a 1-2 GB, y en fp16 alrededor de 0,6-1 GB (estimacion, no publicada por el autor).
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 2 GB de VRAM es suficiente, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: no se documentan; al ser pesos PyTorch con un script `guard.py`, el despliegue natural es Python con PyTorch o Transformers. No hay pesos GGUF, ONNX ni integracion con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `romshes/trustparency-distrust-guard` | No disponible (~278 M encoder + MLP) | 160 tokens | Clasificacion trust/distrust/neither en titulares de IA | No disponible | Hugging Face, 0 descargas |
| `intfloat/multilingual-e5-base` | ~278 M | 512 tokens | Embeddings multilingues | MIT (segun su model card publica) | Hugging Face, ampliamente usado |
| Clasificadores de sentimiento multilingues genericos (p. ej. basados en XLM-R) | Variable | 512 tokens | Sentimiento positivo/negativo/neutro | Variable | Hugging Face |

No se dispone de comparativas publicadas entre este clasificador y alternativas especificas para la tarea de confianza en noticias sobre IA.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento las genero un panel de cinco modelos de lenguaje y no han sido verificadas por personas; el AUC de 0,94 mide acuerdo con el panel, no veracidad.
- La clase trust es poco frecuente en titulares y es la que el modelo clasifica peor.
- Solo se ha probado con titulares sobre seis sistemas de IA, segun la propia model card.
- Truncado a 160 tokens: titulares o entradas mas largas se recortan, con perdida de informacion.
- No es un modelo de sentimiento de proposito general; su uso fuera del dominio de titulares sobre IA no esta validado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el riesgo de falsos positivos y falsos negativos en la clasificacion, agravado por la ausencia de evaluacion humana.
- El repositorio tiene 0 descargas y 0 likes, sin senales de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/romshes/trustparency-distrust-guard
- Encoder base: https://huggingface.co/intfloat/multilingual-e5-base
- Trustparency.ai: no se proporciona URL en la informacion disponible.
