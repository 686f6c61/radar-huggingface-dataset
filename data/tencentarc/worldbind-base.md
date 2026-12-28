# TencentARC/WorldBind-Base

## Resumen

WorldBind-Base es el paquete de pesos base del modelo WorldBind, desarrollado por TencentARC (ARC Lab de Tencent), presentado como *Surfel-Anchored Memory for Persistent World Generation*. Se trata de un sistema de generacion de video a partir de una imagen (image-to-video) orientado a la generacion de mundos persistentes, con control explicito de camara y memoria 3D anclada a surfels, que permite recorrer una escena manteniendo coherencia geometrica entre frames.

El repositorio no es autocontenido: contiene el transformer de memoria densa (`transformer/`) y el adaptador LoRA especifico de esta variante (`adapter/pytorch_lora_weights.safetensors`), ademas del adaptador de camara UCPE (`transformer_partial.pth`). Los componentes compartidos de la familia Helios (VAE, text encoder, tokenizer, scheduler y `model_index.json`) se cargan desde `TencentARC/WorldBind-Fast` o `BestWishYsh/Helios-Base`, y la inferencia requiere ademas dos modelos de geometria externos (Depth Anything 3NESTED-GIANT-LARGE y UFM-Base-DINOv2G-init).

Es relevante porque aborda uno de los problemas abiertos de la generacion de video con modelos de difusion: la deriva geometrica y la perdida de memoria del mundo cuando la camara se aleja del punto de vista inicial. El repo ocupa 42,0 GB y la licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales. No se publican datos de parametros, contexto ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de memoria densa (difusion, pipeline image-to-video) con LoRA y adaptador de camara UCPE; memoria 3D anclada a surfels |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, FP8 ni int8) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el pipeline es texto-a-video/image-to-video) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`, `transformer/`), `transformer_partial.pth`, `SHA256SUMS` con checksums |

## Arquitectura y entrenamiento

WorldBind-Base se apoya en un transformer de memoria densa (`transformer/`), que la model card identifica tambien como el transformer de inicializacion usado durante el entrenamiento de WorldBind-Base. Sobre esa base se aplica un LoRA propio de la variante Base (`adapter/pytorch_lora_weights.safetensors`) y un adaptador parcial de camara denominado UCPE (`transformer_partial.pth`), que condiciona la trayectoria de camara. El componente diferencial del metodo es la memoria 3D anclada a surfels: la escena se representa mediante surfels que actuan como anclas de memoria, de modo que la generacion de nuevos frames se condiciona a la geometria ya observada en lugar de depender solo del contexto temporal del video.

La inferencia no es autocontenida. El pipeline combina los componentes compartidos de Helios (VAE, text encoder, tokenizer, scheduler) con dos modelos de geometria descargados por separado: Depth Anything `DA3NESTED-GIANT-LARGE-1.1` y `UFM-Base-DINOv2G-init`. El script de referencia (`scripts/dmd_identity/run_fancy64_case.py`) acepta `--max-chunks` para generar una vista previa de 65 frames, y sin ese limite recorre la trayectoria completa con puntuacion de revisitado (*revisit scoring*), lo que confirma que el modelo esta disenado para evaluar la consistencia al volver a zonas ya vistas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones de decodificacion (por ejemplo, decodificacion especulativa) ni detalles de atencion lineal.

## Capacidades

- Generacion de video a partir de una imagen (image-to-video) con trayectorias de camara controladas mediante el adaptador UCPE.
- Control explicito de camara con intrumentos de camara (intrinsics) suministrados en la inferencia.
- Memoria 3D persistente mediante surfels anclados: mantiene la coherencia geometrica de la escena a lo largo de la trayectoria.
- Puntuacion de revisitado (*revisit scoring*) para medir la consistencia al regresar a regiones previamente generadas.
- Generacion por fragmentos (*chunks*): permite vistas previas de 65 frames o la trayectoria completa.
- Condicionamiento por texto a traves del text encoder y el tokenizer compartidos de Helios.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de recorridos virtuales de interiores: a partir de una unica fotografia de una habitacion, el modelo genera una trayectoria de camara con memoria 3D que mantiene la disposicion de muebles y paredes al volver sobre zonas ya vistas, util para demos inmobiliarias y visores web.
- Previsualizacion de escenas para videojuegos: generar clips de camara libre sobre un concepto de escena para validar composicion y escala antes de producir assets 3D reales, aprovechando el control de intrinsics.
- Prototipado de planos para cine y publicidad: crear *previs* de movimientos de camara con una imagen fija como referencia, reduciendo el coste frente a un rodaje o un render 3D completo.
- Aumento de datos sinteticos para vision por computador: producir secuencias con trayectorias de camara conocidas y geometria coherente, utiles para entrenar o evaluar estimadores de profundidad y odometria visual.
- Evaluacion de modelos de mundo: el modo de puntuacion de revisitado permite comparar variantes (Base frente a Fast) sobre las mismas trayectorias y manifiestos de casos.
- Creacion de contenido para redes y catalogos de producto: animar una imagen de producto con un movimiento de camara suave y controlado, sin necesidad de escanear el objeto en 3D.
- Investigacion en generacion de video: servir como linea base reproducible (pesos, checksums y scripts publicados) para estudiar deriva geometrica y persistencia de escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas, metricas cuantitativas (FVD, PSNR, LPIPS, consistencia de revisitado) ni tiempos de ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de magnitud, el repo de pesos ocupa 42,0 GB, a lo que hay que sumar los componentes compartidos de Helios, el VAE y los dos modelos de geometria (DA3NESTED-GIANT-LARGE y UFM-Base-DINOv2G-init), por lo que el total en disco supera ampliamente los 42 GB.
- GPU recomendadas: no disponible. Por el volumen de pesos y el caracter de difusion a resolucion de video, el despliegue realista se situa en GPU de centro de datos (A100/H100 de 80 GB); no hay datos para confirmar ni descartar GPUs de consumo.
- GPU de consumo: no disponible. No se documenta ninguna configuracion que quepa en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: el pipeline oficial se ejecuta con los scripts del repositorio `TencentARC/WorldBind` y la libreria `diffusers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion de video de este tipo).
- Latencia y throughput: no disponibles. El unico dato operativo es la posibilidad de limitar la generacion a 2 chunks para obtener una vista previa de 65 frames, lo que reduce el coste frente a la trayectoria completa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldBind-Base (TencentARC) | Image-to-video con memoria 3D y control de camara | no disponible | no disponible | Apache-2.0 | Pesos en HF; requiere componentes Helios y modelos de geometria externos |
| WorldBind-Fast (TencentARC) | Variante autocontenida de la misma familia | no disponible | no disponible | Apache-2.0 (segun el repo enlazado) | Pesos en HF, incluye los componentes compartidos |
| Helios-Base (BestWishYsh) | Base de componentes compartidos (VAE, text encoder, tokenizer, scheduler) | no disponible | no disponible | no disponible en la informacion proporcionada | Pesos en HF |
| Otros modelos image-to-video con control de camara | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa y verificable es con WorldBind-Fast, que actua como variante autocontenida de la misma familia y fuente de los componentes compartidos. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos de la categoria.

## Limitaciones y advertencias

- El repositorio no es autocontenido: sin `TencentARC/WorldBind-Fast` o `BestWishYsh/Helios-Base` para los componentes compartidos, y sin los pesos de Depth Anything y UFM, la inferencia no funciona.
- Requiere intrumentos de camara (`--intrinsics`) como entrada; no se documenta un modo sin calibracion de camara.
- No hay datos de sesgos, de composicion del dataset de entrenamiento ni de idiomas soportados, por lo que no es posible evaluar sesgos conocidos.
- Riesgo de alucinacion: no se documenta ninguna evaluacion cuantitativa de fidelidad; como modelo generativo de difusion, la generacion de geometria no observada en la imagen de entrada es inherente al metodo.
- La memoria 3D depende de la calidad de los modelos de geometria auxiliares (DA3NESTED-GIANT-LARGE y UFM-Base-DINOv2G-init); errores en la profundidad se propagan a la coherencia de la escena.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar por separado las licencias de los modelos auxiliares de terceros descargados durante la inferencia.
- Los pesos se publican con `SHA256SUMS`; se recomienda verificar los checksums antes de desplegar en produccion.
- El tamano del repositorio (42,0 GB) y la necesidad de modelos auxiliares adicionales implican un coste de almacenamiento y de infraestructura alto; no se documenta ninguna via de cuantizacion para reducirlo.
- No se documenta latencia ni throughput, por lo que no se puede garantizar el cumplimiento de requisitos de tiempo real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TencentARC/WorldBind-Base
- Variante autocontenida WorldBind-Fast: https://huggingface.co/TencentARC/WorldBind-Fast
- Componentes compartidos Helios-Base: https://huggingface.co/BestWishYsh/Helios-Base
- Codigo fuente: https://github.com/TencentARC/WorldBind
- Modelo de geometria Depth Anything 3NESTED-GIANT-LARGE-1.1: https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE-1.1
- Modelo de geometria UFM-Base-DINOv2G-init: https://huggingface.co/infinity1096/UFM-Base-DINOv2G-init
