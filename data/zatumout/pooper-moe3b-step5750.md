# zatumout/pooper-moe3b-step5750

## Resumen

pooper MOE3b es un modelo de mezcla dispersa de expertos (MoE) orientado a la prediccion de pistas genomicas, entrenado desde cero por el usuario zatumout sobre fragmentos comprimidos derivados de datos de ENCODE. El checkpoint publicado corresponde al paso 5750 de entrenamiento y se presenta como el mejor punto de validacion, con un coeficiente de Pearson por ventana balanceado de 0,5633 sobre el pliegue reservado.

El modelo combina 981 millones de parametros en 9 capas con 1 experto compartido y 16 expertos enrutados, activando los 2 mejores por token (top-2). No es un modelo de lenguaje generalista: su tarea es la prediccion de tracks funcionales del genoma, y se distribuye en cuatro fragmentos de paralelismo de expertos en formato pickle de PyTorch, con el estado del optimizador incluido y sin conversion a safetensors.

Su relevancia actual es limitada fuera del nicho de la genomica computacional, pero resulta interesante como ejemplo de arquitectura MoE aplicada a datos biologicos y como caso practico de distribucion de checkpoints con riesgos de seguridad asociados al uso de `torch.save` con `weights_only=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (9 capas, 1 experto compartido + 16 expertos enrutados, top-2) |
| Parametros totales | 981 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de tracks genomicos, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch pickle (`best.rank0..3.pt`), sin safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla dispersa de expertos con 9 capas, un experto compartido y 16 expertos enrutados, con enrutamiento top-2 por token. El modelo se entrena desde cero sobre fragmentos comprimidos de tracks derivados de ENCODE, un consorcio de datos funcionales del genoma. El checkpoint publicado corresponde al paso 5750 y se identifica como el mejor punto de validacion segun la metrica de Pearson balanceado por ventana (0,5633) sobre el pliegue reservado.

Los pesos se reparten en cuatro fragmentos de paralelismo de expertos, donde el experto `e` reside en el rango `e % 4`. Cada fragmento es un `torch.save` que incluye las claves `model`, `opt`, `step`, `best`, `args`, `moe_cfg` y `stats`, es decir, contiene tanto los pesos del modelo como el estado del optimizador. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO, algo esperable en un modelo de esta naturaleza.

## Capacidades

- Prediccion de tracks genomicos funcionales a partir de fragmentos derivados de ENCODE.
- Modelado de secuencias biologicas mediante mezcla dispersa de expertos con enrutamiento top-2.
- Capacidad de entrenamiento continuado: los fragmentos incluyen estado del optimizador, lo que permite reanudar el entrenamiento.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Prediccion de tracks funcionales del genoma: el modelo se usaria para estimar senales funcionales (por ejemplo, accesibilidad o marcas de histonas) sobre fragmentos genomicos, aprovechando su entrenamiento sobre datos de ENCODE.
- Investigacion en arquitecturas MoE aplicadas a datos biologicos: sirve como referencia para estudiar el comportamiento de un MoE de 981 millones de parametros con 16 expertos enrutados sobre secuencias.
- Reanudacion de entrenamiento: al incluir el estado del optimizador, el checkpoint permite continuar el entrenamiento desde el paso 5750 en infraestructura con paralelismo de expertos en 4 rangos.
- Evaluacion de metricas de regresion genomica: util como linea base para comparar el Pearson balanceado por ventana (0,5633) frente a otros modelos de tracks.
- Reproduccion de experimentos: los hashes SHA256 permiten verificar la integridad de los fragmentos antes de cargarlos en un entorno de investigacion.
- Estudio de seguridad en distribucion de checkpoints: el uso de pickle con `weights_only=False` lo convierte en un caso practico para disenar protocolos de carga segura de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es el coeficiente de Pearson balanceado por ventana de 0,5633 sobre el pliegue reservado, correspondiente al mejor checkpoint de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 981 millones de parametros en precision de 32 bits los pesos rondan los 3,9 GB, y el repositorio ocupa 11,5 GB porque incluye estado del optimizador y cuatro fragmentos.
- GPU recomendadas: no disponible; el modelo requiere cargar los cuatro fragmentos en paralelo de expertos, lo que sugiere al menos 4 dispositivos o un unico dispositivo con memoria suficiente para todos los rangos.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 16 GB o mas, aunque no se documenta.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la carga se realiza con PyTorch (`torch.load` con `weights_only=False`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (modelos MoE de prediccion de tracks genomicos) en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de seguridad: los fragmentos son pickles de `torch.save` y la carga con `weights_only=False` ejecuta codigo arbitrario; solo deben cargarse ficheros cuyo SHA256 coincida con `SHA256SUMS`.
- No hay conversion a safetensors, lo que dificulta el despliegue en entornos que no admiten pickle.
- El checkpoint incluye estado del optimizador, lo que incrementa el tamano del repositorio (11,5 GB) respecto a los pesos puros.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma, porque el modelo no es de lenguaje general.
- El rendimiento (Pearson 0,5633) es moderado y debe interpretarse dentro del contexto de la tarea genomica y del pliegue de validacion concreto.
- No se especifican parametros activos ni longitud de contexto, lo que limita la evaluacion de coste de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/zatumout/pooper-moe3b-step5750
- ENCODE (consorcio de datos funcionales del genoma): https://www.encodeproject.org/
