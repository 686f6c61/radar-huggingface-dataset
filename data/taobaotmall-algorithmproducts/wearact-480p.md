# TaobaoTmall-AlgorithmProducts/WearAct-480p

## Resumen

WearAct-480p es un checkpoint de difusion causal en bfloat16 para la tarea de probador virtual de ropa sobre video (video virtual try-on). Lo desarrolla el equipo TaobaoTmall-AlgorithmProducts y se presenta como el modelo oficial del trabajo "WearAct: Streaming, High-Quality and Interactive Video Virtual Try-On". El modelo transforma un video de una persona en movimiento sustituyendo la prenda que viste por una prenda de referencia, manteniendo coherencia temporal y permitiendo inferencia por fragmentos (streaming) en lugar de procesar la secuencia completa de golpe.

Tecnicamente se apoya en el backbone Wan2.2-TI2V-5B y se distribuye como un unico fichero plano `model.safetensors` en bfloat16 con unos 5.000 millones de parametros (825 tensores, 9,31 GiB), acompanado de un `config.json` que describe la arquitectura de streaming causal "TokenCat". La innovacion central es la difusion causal: cada chunk de video se genera condicionado por el estado de los chunks anteriores, lo que habilita generacion interactiva y de baja latencia sobre secuencias largas.

Es relevante porque aborda dos limitaciones clasicas del try-on en video: la inconsistencia temporal entre fotogramas y el coste de generar secuencias completas offline. Al plantearse como streaming causal, abre la puerta a aplicaciones interactivas (probarse ropa en directo, edicion en tiempo real) sobre un modelo de tamano contenido y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion causal (causal diffusion) para video, arquitectura de streaming "TokenCat", backbone Wan2.2-TI2V-5B |
| Parametros totales | ~5.0B (825 tensores) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo video-to-video condicionado por prompt de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (flat bfloat16, 9.31 GiB) + config.json |

## Arquitectura y entrenamiento

WearAct-480p es un modelo de difusion para video-to-video construido sobre Wan2.2-TI2V-5B. La pieza diferencial es el diseno causal y de streaming: el modelo no genera el video completo de una vez, sino que procesa la secuencia por chunks, donde cada fragmento se condiciona por el estado generado en los fragmentos previos. El `config.json` describe esta arquitectura de streaming causal bajo el nombre "TokenCat". La resolucion de trabajo indicada en el nombre del checkpoint es 480p.

El modelo recibe como entradas un video de la persona, una imagen de referencia de la prenda y un prompt de texto, y produce un video donde la prenda se aplica de forma coherente a lo largo del tiempo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon etapas de RLHF o DPO; se trata de un modelo de difusion, por lo que el ajuste por preferencias no es el mecanismo habitual. El checkpoint se distribuye como pesos planos en bfloat16 sin cuantizar.

## Capacidades

- Probador virtual de ropa sobre video: sustituye la prenda del sujeto por una prenda de referencia manteniendo la identidad y la pose.
- Generacion de video condicionada por imagen de referencia y prompt de texto (pipeline video-to-video).
- Inferencia en streaming por chunks con difusion causal, lo que permite procesar secuencias de forma incremental.
- Coherencia temporal entre fragmentos gracias al estado causal propagado entre chunks.
- Salida a resolucion 480p.
- Interactividad: el diseno streaming habilita escenarios de edicion o prueba en tiempo real.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Probador virtual en comercio electronico: el comprador sube un video corto propio y una foto de la prenda, y el modelo genera un video donde se ve la prenda puesta, reduciendo devoluciones por tallaje o expectativa visual.
- Demos interactivas en tienda o web: gracias a la difusion causal y al procesamiento por chunks, se puede ofrecer una vista previa incremental mientras el usuario se mueve frente a la camara.
- Creacion de contenido para marketing de moda: generar videos de catalogo con modelos virtuales vistiendo distintas prendas a partir de un unico video base y multiples imagenes de referencia.
- Edicion de video postproduccion: sustituir vestuario en planos existentes sin regrabar, manteniendo la continuidad temporal entre chunks.
- Pruebas A/B de producto: generar variantes de un mismo video con diferentes prendas para evaluar preferencia de usuarios a bajo coste.
- Prototipado en investigacion de difusion causal: servir como checkpoint de referencia para experimentar con streaming diffusion en tareas de edicion de video condicionada.
- Integracion en pipelines de generacion de video a gran escala: al ser un safetensors plano de ~5B, se puede desplegar en infraestructura con GPUs de gama alta para procesar lotes de videos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un dataset de evaluacion (`TaobaoTmall-AlgorithmProducts/WearAct-Bench`) y el paper asociado, pero no incluye cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan 9,31 GiB; sumando activaciones y el backbone Wan2.2-TI2V-5B completo, se requiere previsiblemente bastante mas, aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponibles de forma explicita; por tamano (~5B en bf16) encaja en GPUs de datacenter como A100 o H100, y probablemente en consumer de gama alta con suficiente VRAM.
- Cabe en consumer GPU: no confirmado; con 9,31 GiB de pesos en bf16, una GPU de 16-24 GB podria ser suficiente para los pesos, pero el margen para activaciones y el backbone no esta documentado.
- Opciones de despliegue: el repositorio proporciona scripts propios (`scripts/download_weights.py` e `inference/main.py`) para inferencia por chunks; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de try-on en video, por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo de moda y cuerpos, existe riesgo de sesgo en la representacion de tipos corporales, tonos de piel y tallas, no evaluado en la informacion disponible.
- Riesgo de alucinacion visual: la difusion puede generar artefactos, deformaciones de la prenda o inconsistencias entre chunks en secuencias largas.
- Limitacion de resolucion: el checkpoint es 480p, lo que puede ser insuficiente para produccion de alta calidad.
- El rendimiento depende del backbone Wan2.2-TI2V-5B, que debe descargarse por separado.
- No se documentan idiomas soportados ni comportamiento multilingue del prompt.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del backbone Wan2.2 y de los datasets de entrenamiento, no detalladas aqui.
- Modelo recien publicado (cero descargas y likes en el momento de la ficha): ecosistema y validacion externa practicamente inexistentes.
- No hay cuantizaciones oficiales publicadas, lo que limita el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/TaobaoTmall-AlgorithmProducts/WearAct-480p
- Pagina del proyecto: https://taobaotmall-algorithmproducts.github.io/wearact/
- Dataset de benchmark: https://huggingface.co/datasets/TaobaoTmall-AlgorithmProducts/WearAct-Bench
- Backbone base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
