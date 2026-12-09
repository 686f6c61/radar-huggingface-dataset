# szqwu/GenMap

## Resumen

GenMap es un conjunto de pesos publicado en Hugging Face por el usuario szqwu que implementa el modelo descrito en el trabajo "GenMap: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors". No se trata de un modelo de lenguaje, sino de un modelo de reconstruccion 3D feed-forward construido sobre el modelo de generacion de video Wan2.1-T2V-14B, del que hereda sus priors generativos. El repositorio contiene unicamente adaptadores LoRA junto con cabezas de prediccion de camara, escala y profundidad densa, en formato safetensors, con un tamano total de 2,4 GB.

La relevancia del modelo reside en su enfoque: en lugar de entrenar un reconstructor 3D desde cero, aprovecha el conocimiento visual aprendido por un generador de video de 14 mil millones de parametros para resolver tareas de reconstruccion geometrica. Esto lo situa en la interseccion entre generacion de video y vision 3D, una linea de investigacion activa para obtener reconstrucciones densas a partir de video sin optimizacion por escena.

La informacion publicada en la model card es muy limitada: no se detallan parametros totales, longitud de contexto, idiomas ni resultados de benchmarks. Los datos disponibles se limitan al modelo base, el formato de los pesos y los enlaces al repositorio de codigo y a la pagina del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconstruccion 3D feed-forward basado en el generador de video Wan2.1-T2V-14B (adaptadores LoRA + cabezas de camara, escala y prediccion densa) |
| Parametros totales | no disponible (los pesos publicados son adaptadores LoRA y cabezas; el modelo base Wan2.1-T2V-14B tiene 14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA adapters + cabezas de prediccion de camara, escala y profundidad densa) |

## Arquitectura y entrenamiento

GenMap se construye sobre Wan2.1-T2V-14B, un modelo de generacion de video texto-a-video de 14 mil millones de parametros. Sobre ese modelo base se anaden adaptadores LoRA y cabezas especificas para predecir parametros de camara, escala y mapas de profundidad densa, lo que convierte el prior generativo de video en un reconstructor 3D feed-forward. El objetivo declarado es escalar la reconstruccion 3D directa aprovechando el conocimiento visual del generador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la propia estrategia de reutilizar priors de un modelo de video. Tampoco se detalla el proceso de entrenamiento de los adaptadores ni de las cabezas.

## Capacidades

- Reconstruccion 3D feed-forward a partir de video, apoyandose en los priors generativos de Wan2.1-T2V-14B.
- Prediccion de parametros de camara.
- Prediccion de escala.
- Prediccion de profundidad densa.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Reconstruccion de escenas a partir de video: el modelo procesa secuencias de video y estima geometria y camara de forma directa, sin optimizacion por escena, lo que lo hace adecuado para pipelines que necesitan reconstruccion rapida.
- Generacion de mapas de profundidad densa: las cabezas de prediccion densa permiten obtener profundidad por pixel para tareas de vision por computador como segmentacion o navegacion.
- Estimacion de pose de camara: la cabeza de camara facilita la calibracion y el tracking en pipelines de fotogrametria o realidad aumentada.
- Escalado metrico: la cabeza de escala permite recuperar dimensiones reales de la escena, util en medicion y modelado 3D.
- Investigacion en vision 3D: sirve como base para experimentar con priors generativos de video aplicados a reconstruccion, al ser pesos abiertos con licencia Apache 2.0.
- Prototipado de pipelines de reconstruccion: al ser adaptadores LoRA ligeros (2,4 GB) sobre un modelo base publico, permite integrarse en flujos de experimentacion sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al depender del modelo base Wan2.1-T2V-14B (14 mil millones de parametros), se requiere hardware de gama alta, pero no se detallan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la model card remite al repositorio de GitHub para instrucciones de instalacion e inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base Wan2.1-T2V-14B es un generador de video, no un reconstructor 3D, por lo que no constituye una alternativa directa en la misma tarea.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenMap | no disponible (LoRA sobre base de 14B) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de robustez.
- No se aportan datos sobre riesgo de alucinacion geometrica o artefactos en la reconstruccion.
- No se especifican limitaciones de contexto, resolucion de entrada ni idioma.
- La licencia es Apache 2.0, lo que en principio permite uso comercial, pero no se detallan restricciones adicionales derivadas del modelo base Wan2.1-T2V-14B; conviene verificar la licencia de este ultimo antes de un uso en produccion.
- No hay informacion sobre cuantizaciones soportadas ni sobre el coste computacional real de inferencia.
- Al ser un repositorio con 0 descargas y 0 likes, no existe validacion comunitaria publica del funcionamiento de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/szqwu/GenMap
- Repositorio GitHub: https://github.com/szqwu/GenMap
- Pagina del proyecto: https://gen-map.github.io/
- Modelo base Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
