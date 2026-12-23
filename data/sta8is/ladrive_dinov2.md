# Sta8is/LaDrive_dinov2

## Resumen

LaDrive (DINOv2-B) es un modelo world-action para conduccion autonoma end-to-end desarrollado por Efstathios Karypidis y colaboradores (Valéo, Inria, Universite Paris-Saclay y Universidad de Creta, segun la autoria del paper). Su propuesta es mantener congelado un modelo fundacional de vision (DINOv2 ViT-B/14) y aprender encima un espacio de prediccion compacto: un tokenizer comprime las caracteristicas del VFM y un unico transformer world-action predice conjuntamente latentes futuros de la escena y acciones de ego mediante flow matching, planificando un horizonte de 4 segundos en un solo forward pass.

El modelo se entrena exclusivamente con demostraciones de conduccion, sin etiquetas de percepcion ni supervision de planning-score, y utiliza una unica camara frontal. Esta version concreta corresponde al checkpoint entrenado sobre NAVSIM navtrain con el encoder DINOv2 ViT-B/14 congelado. Es relevante porque demuestra que un pipeline end-to-end competitivo puede construirse sobre un VFM congelado y un modulo ligero, reduciendo coste de entrenamiento y complejidad frente a arquitecturas de conduccion end-to-end mas pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action transformer sobre encoder DINOv2 ViT-B/14 congelado, con tokenizer de compresion de features y prediccion por flow matching |
| Parametros totales | no disponible (repo de 1.9 GB, incluye pesos del VFM congelado y estadisticas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de planificacion de 4 segundos, no contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision/accion, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`model.ckpt`), mas `config.json` y fichero de estadisticas `dinov2_vitb14reg_l2-5-8-11.pth` |

## Arquitectura y entrenamiento

LaDrive combina un encoder de vision fundacional congelado (DINOv2 ViT-B/14, con registro) con dos componentes entrenables: un tokenizer que comprime las caracteristicas del VFM a un espacio latente compacto, y un transformer world-action que, a partir de ese espacio, predice de forma conjunta los latentes futuros de la escena y las acciones de ego. La prediccion se realiza con flow matching y cubre un horizonte de planificacion de 4 segundos en un unico forward pass. El tokenizer se entrena de extremo a extremo junto con el predictor, guiado por supervision de forecasting de escena y de accion.

El entrenamiento utiliza solo demostraciones de conduccion del conjunto navtrain de NAVSIM, con una unica camara frontal y sin etiquetas de percepcion ni supervision de planning-score. El checkpoint incluye los pesos del modelo, el VFM congelado y las estadisticas de features (media y desviacion tipica por canal), de modo que la evaluacion no requiere descargar por separado los pesos originales de DINOv2 ni un fichero de estadisticas externo. Para iniciar un entrenamiento desde cero si se proporciona el fichero de estadisticas `dinov2_vitb14reg_l2-5-8-11.pth` mediante la variable `FEAT_STATS`.

## Capacidades

- Prediccion de acciones de conduccion end-to-end (ego actions) a partir de una imagen de camara frontal.
- Forecasting de escena: prediccion de latentes futuros de la escena en el mismo forward pass que las acciones.
- Planificacion de trayectoria con horizonte de 4 segundos mediante flow matching.
- Aprendizaje a partir de demostraciones de conduccion sin etiquetas de percepcion ni de planning.
- Evaluacion en NAVSIM con metricas PDMS y EPDMS (scripts `eval_navtest.sh v1` y `v2`).
- No dispone de generacion de texto, razonamiento linguistico, codigo, tool calling ni capacidades de agentes conversacionales.
- No dispone de soporte multilingue ni de modalidades distintas de la vision (camara frontal).

## Casos de uso

- Investigacion en conduccion end-to-end: punto de partida reproducible sobre NAVSIM para comparar variantes de VFM congelado (DINOv2-B frente a otros encoders) manteniendo el resto del pipeline.
- Evaluacion de planificacion en simulacion: uso de los scripts de evaluacion en navtest para obtener PDMS y EPDMS y medir el impacto del horizonte de 4 segundos en la calidad de la trayectoria.
- Baseline ligero para ablaciones: al congelar el VFM, el coste de entrenamiento se concentra en el tokenizer y el transformer world-action, lo que facilita experimentos controlados sobre compresion de features y flow matching.
- Prototipado de world models para robotics: la formulacion de prediccion conjunta de latentes de escena y acciones es transferible a otros dominios de robotica con camara unica y demostraciones.
- Estudio de representaciones de VFM en tareas de accion: analizar que informacion de DINOv2 ViT-B/14 es suficiente para planificar acciones sin ajuste fino del encoder.
- Referencia academica y reproduccion de resultados: el repositorio de codigo y el checkpoint permiten reproducir las cifras del paper sobre NAVSIM navtrain/navtest.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion con PDMS y EPDMS sobre navtest mediante los scripts `eval_navtest.sh v1` y `v2`, pero no incluye cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 1.9 GB e incluye DINOv2 ViT-B/14 congelado mas el transformer world-action; el checkpoint completo cabe en GPUs consumer de gama media-alta (por ejemplo, RTX 3090/4090 de 24 GB) con margen amplio, aunque no se especifica el pico de memoria.
- GPU recomendadas: no disponible. Por tamano del checkpoint, una GPU consumer de 16-24 GB deberia ser suficiente para inferencia; para entrenamiento se recomienda GPU de datacenter (A100/H100) por el coste del pipeline de datos de NAVSIM.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, RTX 4090 y tarjetas con 16 GB o mas, aunque no hay cifras oficiales.
- Opciones de despliegue: el modelo se evalua mediante scripts del repositorio de GitHub (`scripts/eval_navtest.sh`) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision/accion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa con cifras. Como referencia cualitativa, la propuesta de LaDrive se situa frente a otros enfoques de conduccion end-to-end sobre NAVSIM que ajustan el encoder de vision o usan arquitecturas multimodales mas pesadas; LaDrive opta por congelar DINOv2 ViT-B/14 y anadir un modulo ligero de prediccion conjunta escena-accion. No se han encontrado en la informacion disponible parametros, contexto, rendimiento ni licencia de modelos comparables concretos.

## Limitaciones y advertencias

- Modelo especifico de conduccion: no es un modelo de lenguaje ni un asistente general; sus salidas son latentes de escena y acciones de ego, no texto.
- Entrenado unicamente con el conjunto navtrain de NAVSIM y con una camara frontal; la generalizacion a otros entornos, sensores o paises no esta documentada.
- Sin etiquetas de percepcion ni supervision de planning-score: el modelo aprende solo de demostraciones, lo que puede limitar la interpretabilidad de sus predicciones intermedias.
- Riesgo de alucinacion en el sentido de predicciones de escena futura no fieles a la realidad; no se han publicado analisis de calibracion ni de incertidumbre en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el VFM subyacente (DINOv2) tiene su propia licencia que debe verificarse antes de uso en produccion.
- Uso en produccion: el modelo es una referencia de investigacion; no se documentan pruebas de seguridad, robustez ante condiciones adversas ni certificaciones para vehiculos reales.
- El identificador del paper (arXiv:2612.25437) y las fechas del repositorio son los proporcionados por la fuente; conviene verificar su vigencia antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Sta8is/LaDrive_dinov2
- Paper: https://arxiv.org/abs/2612.25437
- Codigo: https://github.com/Sta8is/LaDrive
- Documentacion de checkpoints: https://github.com/Sta8is/LaDrive/blob/main/docs/checkpoints.md
