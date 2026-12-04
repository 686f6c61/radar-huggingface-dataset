# zgong313/TrackWAM-v1-baseline

## Resumen

TrackWAM-v1 (Starter / Baseline Preview) es un checkpoint de inferencia publicado por Zeying Gong y colaboradores como adelanto de su artículo "TrackWAM: Learning Predictive Dynamics for Embodied Visual Tracking" (arXiv:2611.39292). Se trata de un modelo de mundo y acción (world-action model) orientado al seguimiento visual encarnado en robótica: dado un flujo de observaciones visuales y, opcionalmente, datos de posicionamiento UWB, el modelo predice dinámicas futuras y genera acciones de seguimiento para un agente embebido.

El repositorio contiene únicamente los pesos de inferencia (`adapter`, `action_expert`, `target_head`) del baseline temprano del entrenamiento (paso 59.065), no la arquitectura completa ni los checkpoints finales del artículo. La parte visual se apoya en el codificador congelado Meta DINOv2 ViT-S/14, y el pipeline de acción emplea rectified flow, según las etiquetas del repositorio.

Es relevante ahora porque permite reproducir la inferencia del baseline (modo RGB y modo RGB + UWB) antes de la liberación del código de entrenamiento y de los pesos definitivos, que el autor condiciona a la aceptación del artículo. El tamaño del checkpoint es de 1,32 GB (385 tensores fp32) y el repositorio completo ocupa 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con codificador visual congelado DINOv2 ViT-S/14, adaptador, experto de accion y cabeza de objetivo; generacion de acciones mediante rectified flow |
| Parametros totales | no disponible (el checkpoint contiene 385 tensores fp32 en 1,32 GB, solo modulos de inferencia) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo orientado a percepcion visual y control, no a texto) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, `trackwam_v1_baseline.pt`) |

## Arquitectura y entrenamiento

TrackWAM se plantea como un modelo de mundo y acción para seguimiento visual encarnado. La entrada visual se procesa con un codificador DINOv2 ViT-S/14 congelado; sobre esa representacion actuan un adaptador y una cabeza de objetivo (`target_head`) que localiza el objetivo a seguir, y un experto de accion (`action_expert`) que genera las acciones del agente. La generacion de acciones sigue un esquema de rectified flow, segun las etiquetas del repositorio.

El checkpoint publicado corresponde al paso 59.065 de un baseline temprano ("Starter / Baseline Preview"). El autor no detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de control). Los datos asociados son el split de entrenamiento TrackData (837 escenas, 34.103 episodios) y el benchmark de evaluacion ForkTrack-Bench (75 escenas reservadas, 900 episodios). La arquitectura completa del articulo, el codigo de entrenamiento y los checkpoints finales quedan pendientes de publicacion.

## Capacidades

- Seguimiento visual encarnado: predice la dinamica futura y genera acciones de seguimiento a partir de observaciones RGB.
- Modo RGB puro y modo RGB + UWB opcional: el mismo checkpoint soporta ambas configuraciones de entrada.
- Prediccion de objetivo: la cabeza `target_head` estima la posicion del objetivo a seguir.
- Generacion de acciones mediante rectified flow a traves del `action_expert`.
- Integracion con un codificador visual preentrenado (DINOv2 ViT-S/14) sin reentrenarlo.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes conversacionales ni multilingues.

## Casos de uso

- Seguimiento de objetivos en robotica movil: el modelo recibe el flujo RGB de la camara del robot y emite acciones de seguimiento, adecuado para plataformas con percepcion monocamara.
- Navegacion asistida en interiores con UWB: en entornos donde hay balizas UWB, el modo RGB + UWB combina ambas senales para mantener el seguimiento cuando la vision se degrada.
- Reproduccion de resultados del baseline: util para investigadores que quieran replicar la inferencia del checkpoint temprano antes de la publicacion de los pesos finales.
- Evaluacion comparativa en ForkTrack-Bench: sirve como referencia base (baseline) contra la que medir variantes posteriores sobre las 75 escenas y 900 episodios del benchmark.
- Prototipado de politicas de seguimiento: el `action_expert` puede emplearse como generador de acciones en simulacion para estudiar el comportamiento del modelo de mundo antes de desplegarlo en hardware.
- Docencia y experimentacion en IA encarnada: al ser un checkpoint ligero (1,32 GB) con licencia Apache 2.0, permite montar laboratorios de investigacion sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo arXiv:2611.39292 y al benchmark ForkTrack-Bench, pero no incluye cifras numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada: al menos 1,5-2 GB para los pesos en fp32 del checkpoint (1,32 GB), mas la memoria del codificador DINOv2 ViT-S/14 y del resto del pipeline de inferencia; el total exacto no esta disponible.
- GPU recomendadas: cualquier GPU con suficiente VRAM para el pipeline completo; una RTX 4090 o superior ofrece margen amplio, y una GPU de gama media con 8 GB o mas deberia ser suficiente en la mayoria de configuraciones.
- Cabe en GPU de consumo: si, dado el tamano reducido del checkpoint y del codificador ViT-S/14.
- Opciones de despliegue: inferencia via el repositorio oficial (`demo_infer.py` con `--mode rgb` o `--mode uwb`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-action models para seguimiento visual encarnado) con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un checkpoint de vista previa ("Baseline Preview") en el paso 59.065; no representa el rendimiento final del articulo.
- Solo incluye pesos de inferencia (`adapter`, `action_expert`, `target_head`); no hay codigo de entrenamiento ni checkpoints finales, que el autor condiciona a la aceptacion del paper.
- Requiere el codificador DINOv2 ViT-S/14 congelado, que no forma parte del checkpoint y debe obtenerse por separado.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma; al ser un modelo de control visual, los riesgos se trasladan al dominio fisico (fallos de seguimiento, decisiones de accion incorrectas).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias del codificador DINOv2 y de los datos TrackData antes de un despliegue en produccion.
- Sin datos publicados de benchmarks ni de latencia; no recomendable como base de produccion sin evaluacion propia en ForkTrack-Bench.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zgong313/TrackWAM-v1-baseline
- Articulo: https://arxiv.org/abs/2611.39292
- Pagina del proyecto: https://zeying-gong.github.io/TrackWAM-Web/
- Codigo: https://github.com/Zeying-Gong/TrackWAM
- Benchmark ForkTrack-Bench: https://huggingface.co/datasets/zgong313/ForkTrack-Bench
- Dataset de entrenamiento TrackData: https://www.modelscope.cn/datasets/a597836509/TrackData
