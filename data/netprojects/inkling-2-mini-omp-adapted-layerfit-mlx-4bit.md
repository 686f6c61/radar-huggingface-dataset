# netprojects/Inkling-2-Mini-omp-adapted-LayerFit-MLX-4bit

## Resumen

Inkling-2-Mini-omp-adapted-LayerFit-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines. Esta variante concreta la publica el usuario netprojects y parte del adaptador "Oh My Pi" (omp) alojado en Harness Hub, fusionado en BF16 y posteriormente recuantizado a un esquema LayerFit de precision mixta. El resultado es un modelo image-text-to-text de aproximadamente 26 400 millones de parametros que ocupa unos 17,2 GB en disco y se ejecuta mediante la libreria MLX.

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamano en hardware Apple Silicon sin renunciar al soporte de vision ni a la API compatible con OpenAI para tool calling. Es relevante porque combina tres piezas poco habituales: un adaptador de harness orientado a agentes (omp), una tecnica de cuantizacion por capas (LayerFit) y un pipeline de inferencia MLX-VLM. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte de que la validacion realizada es minima.

La informacion disponible es escasa: no hay datos de entrenamiento, benchmarks ni lista de idiomas. Esta ficha refleja unicamente lo que la model card y los metadatos de Hugging Face permiten afirmar, marcando como "no disponible" todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 26 388 641 280 (~26,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, esquema LayerFit de precision mixta sobre proyecciones de atencion recuantizadas desde BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 17,2 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Inkling-2-Mini de Thinking Machines. Lo que si se documenta es el proceso de esta variante: se parte del adaptador "Oh My Pi" de Harness Hub en el commit `606036379e8be58216e37fa27d6558baa010aa7c`, se fusiona en BF16 y se recuantizan las 96 proyecciones de atencion al layout estandar de LayerFit. Se conservan los pesos de draft originales para decodificacion especulativa, aunque el autor indica explicitamente que esta decodificacion no se probo en esta release.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla la innovacion tecnica del adaptador omp mas alla de su orientacion a harness de agentes. La unica innovacion verificable en esta ficha es la propia cuantizacion LayerFit de precision mixta aplicada a un modelo multimodal para MLX.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text, tag conversational).
- Comprension de imagenes combinada con texto, segun el pipeline declarado.
- Tool calling / function calling: la model card confirma una prueba de API compatible con OpenAI que cubre nombre de funcion, argumentos y continuacion con resultado de herramienta.
- Integracion con harness de agentes mediante el adaptador omp.
- Decodificacion especulativa: los pesos de draft estan incluidos pero no se validaron en esta release.
- Capacidades multilingues: no disponible.
- Capacidades de audio, thinking mode u otras: no disponibles.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar el modelo con `mlx-vlm` en un Mac con Apple Silicon para responder preguntas sobre imagenes y texto sin enviar datos a la nube, aprovechando el formato MLX y los 17,2 GB de pesos.
- Agente con tool calling en prototipos: usar la API compatible con OpenAI del servidor `mlx_vlm.server` para conectar el modelo a un orquestador de agentes que necesite invocar funciones y encadenar resultados.
- Automatizacion de soporte con capturas de pantalla: procesar imagenes enviadas por usuarios junto con texto para extraer informacion y generar respuestas, gracias al pipeline image-text-to-text.
- Evaluacion de harness de agentes: probar el adaptador omp en pipelines de agentes internos para comparar su comportamiento frente al modelo base sin adaptar.
- Investigacion en cuantizacion: estudiar el impacto de LayerFit 4-bit sobre las proyecciones de atencion comparando esta release con el BF16 fusionado, ya que el autor documenta el proceso de recuantizacion.
- Despliegue de demo offline: levantar un servidor local con `python -m mlx_vlm.server` para demos de vision y conversacion en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la release paso un fixture local de generacion de vision y una prueba de API compatible con OpenAI de dos turnos, y advierte explicitamente que esto "no es un benchmark" y no establece compatibilidad con Oh My Pi.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo ocupa 17,2 GB en 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada mas overhead de inferencia; el valor exacto no esta publicado.
- Hardware recomendado: Apple Silicon con memoria unificada suficiente para cargar 17,2 GB de pesos; no se especifican modelos de chip concretos.
- GPU consumer: al ser un build MLX, esta orientado a Apple Silicon, no a GPU NVIDIA. No hay datos de compatibilidad con CUDA.
- Despliegue: `mlx-vlm==0.8.2` con `python -m mlx_vlm.server --host 127.0.0.1 --port 8000 --model /path/to/snapshot`, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La validacion es minima: un fixture de vision y una prueba de API de dos turnos; el autor lo califica explicitamente como no benchmark.
- La decodificacion especulativa no se probo en esta release, aunque se conservan los pesos de draft.
- No se establece compatibilidad con el harness Oh My Pi original.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del adaptador de origen.
- Al ser un build MLX, no es portable a otros runtimes sin conversion; el ecosistema de despliegue queda limitado a Apple Silicon.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-omp-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de origen: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- Libreria MLX-VLM: https://github.com/Blaizzy/mlx-vlm
