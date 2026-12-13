# xsdgm/diffusioninversedesign

## Resumen

AdjointDiffusion es una coleccion de checkpoints de modelos de difusion entrenados para diseno inverso de dispositivos fotonicos, con enfasis en estructuras de niobato de litio en pelicula fina (TFLN) sobre corte X, asi como dispositivos WDM, PBS y divisores tridimensionales. El modelo no es un modelo de lenguaje: es un modelo generativo de imagenes de difusion que produce patrones de layout fisico de dispositivos fotonicos a partir de un objetivo optico, guiado por simulacion fisica y restricciones de fabricacion. Lo desarrolla el usuario xsdgm y se distribuye bajo licencia Apache 2.0.

El repositorio contiene seis checkpoints con distintas resoluciones y arquitecturas de U-Net, pensados para cubrir diferentes tamanos de dispositivo (desde 6x6 um hasta 16x12 um, pasando por 12x16 um y 12x24 um). Cada checkpoint esta asociado a un script de lanzamiento concreto del repositorio de codigo AdjointDiffusion, de modo que la seleccion del checkpoint depende del tipo de dispositivo y de la resolucion fisica objetivo.

La relevancia actual reside en que el diseno inverso de fotonicos integrados es un cuello de botella costoso (requiere simulaciones electromagneticas iterativas) y estos modelos permiten generar candidatos de layout de forma rapida como prior, que luego se refinan con optimizacion adjunta. El modelo tiene un tamano muy reducido (entre 14,5 MB y 353 MB por checkpoint) y no maneja contexto textual ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (DDPM) con atencion multi-resolucion; variantes con `channel_mult` 1,2,3,4 o 1,2,4 |
| Parametros totales | no disponible (no se publica el recuento; el tamano de pesos oscila entre 14,52 MB y 353,12 MB segun checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion sobre imagenes; resoluciones de 64x64, 128x192, 128x256 y 400x300) |
| Tipos de cuantizacion | no disponible (checkpoints en precision original PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, checkpoints EMA) |

## Arquitectura y entrenamiento

Se trata de un modelo de difusion denoising (DDPM) con backbone U-Net, con pesos EMA (decay 0,9999) guardados en distintos pasos de entrenamiento (20.000, 25.000 y 50.000 pasos). Las variantes se diferencian en `num_channels` (32, 64 o 128), `num_res_blocks` (2), `channel_mult` (1,2,3,4 o 1,2,4) y `attention_resolutions` (16,8 o 32,16). El checkpoint de 64x64 con `class_cond=True` usa `num_classes=3`, lo que sugiere condicionamiento por clase de dispositivo. El modelo de 400x300 emplea solo 32 canales y `channel_mult` 1,2,4, lo que explica su tamano de 14,52 MB.

El entrenamiento esta guiado por fisica y consciente de la fabricacion ("physics-guided and fabrication-aware"), lo que implica que la generacion se acopla a un solver electromagnetico y a restricciones de fabricacion (por ejemplo, radios minimos o anchos de guia). El repositorio de codigo incluye scripts de lanzamiento que combinan el prior de difusion con optimizacion adjunta en 100 pasos. No se detalla en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si hubo RLHF/DPO (no aplica en este dominio). La innovacion tecnica destacable es el uso del modelo de difusion como prior generativo dentro de un bucle de diseno inverso con gradientes adjuntos, en lugar de generar el layout final de forma aislada.

## Capacidades

- Generacion de layouts de dispositivos fotonicos (WDM, PBS, divisores) en formato de imagen binaria o continua.
- Diseno inverso condicionado por objetivo optico mediante acoplamiento a simulacion fisica.
- Condicionamiento por clase de dispositivo en el checkpoint de 64x64 (`num_classes=3`).
- Soporte de multiples resoluciones y relaciones de aspecto: 64x64, 128x192, 128x256 y 400x300 (40 nm/pixel).
- Generacion de priors para dispositivos TFLN corte X con indice efectivo birrefringente (BEI).
- Integracion con optimizacion adjunta para refinamiento posterior del layout.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del dominio fotonicos.

## Casos de uso

- Diseno de multiplexores por division de longitud de onda (WDM) en TFLN: se usa el checkpoint de 64x64 con condicionamiento de clase para generar el patron inicial de un WDM de 6x6 o 12x12 um, que luego se refina con el optimizador adjunto en 100 pasos.
- Diseno de divisores (splitters) y polarizadores (PBS) tridimensionales: el checkpoint `official_adjointdiffusion_64` se emplea como prior para dispositivos 3D WDM mediante el script `run_tfln_wdm_12x12_taper_100step.sh`.
- Dispositivos rectangulares de borde corto de 12x16 um: se usa el checkpoint de 128x192 (50.000 pasos) como prior principal (`PRIOR_MODE=gpu50k`) para generar layouts rectangulares con relacion de aspecto no cuadrada.
- Dispositivos de 12x24 um: se emplea el checkpoint de 128x256 como prior principal para estructuras rectangulares mas alargadas.
- Generacion a resolucion nativa de 40 nm/pixel: el checkpoint de 400x300 permite trabajar directamente a la resolucion de fabricacion para un dispositivo de 16x12 um, evitando reescalados.
- Exploracion de espacio de diseno y generacion de candidatos diversos: al ser un modelo generativo, permite muestrear multiples layouts para un mismo objetivo y seleccionar los mejores tras simulacion, acelerando la busqueda frente a optimizacion puramente adjunta desde cero.
- Reproduccion de experimentos academicos: los checkpoints estan organizados para que todos los lanzadores del repositorio funcionen sin configuracion adicional, lo que facilita la replicacion de resultados en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los checkpoints mas grandes (353 MB) caben holgadamente en cualquier GPU consumer con 4 GB o mas. El checkpoint de 14,52 MB requiere menos de 1 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1650, RTX 3060, RTX 4090; tambien es viable en CPU para los checkpoints pequenos (existe un checkpoint entrenado en CPU, `train_logs_128x192_cpu`).
- Cabe en GPU consumer: si, en todas las gamas actuales; incluso en iGPU o CPU para los modelos de menor tamano.
- Opciones de despliegue: PyTorch nativo con los scripts del repositorio AdjointDiffusion; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de pasos de muestreo (los lanzadores usan 100 pasos) y del solver electromagnetico acoplado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdjointDiffusion (este) | Difusion U-Net para fotonicos | 14,5-353 MB por checkpoint | 64x64 a 400x300 px | Apache 2.0 | Hugging Face + GitHub |
| Alternativas de diseno inverso fotonicos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en fotonicos integrados (TFLN corte X, WDM, PBS, divisores); no es util fuera de ese dominio.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no soporta idiomas.
- Los checkpoints estan ligados a scripts y modos concretos (`PRIOR_MODE`, resoluciones especificas); usar un checkpoint con un lanzador inadecuado puede producir resultados invalidos.
- La calidad del layout generado depende del acoplamiento con la simulacion fisica y del refinamiento adjunto; el prior por si solo no garantiza dispositivos fabricables.
- Riesgo de generar estructuras que violen restricciones de fabricacion si no se aplica la capa de fabricacion-aware del pipeline.
- No se documentan sesgos en el sentido estadistico habitual, pero el modelo puede estar sesgado hacia las topologias presentes en su dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- No se publican metricas de rendimiento (figura de merito optico, perdidas de insercion, ancho de banda) en la informacion disponible, lo que impide evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/xsdgm/diffusioninversedesign
- Repositorio de codigo: https://github.com/xsdgm/AdjointDiffusion
