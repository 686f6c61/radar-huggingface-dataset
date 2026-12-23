# pupang/CAST

## Resumen

CAST (siglas del nombre del proyecto, sin desarrollo explicito en la informacion disponible) es un sistema de captura de movimiento (motion capture) en tiempo real a partir de video monoculo que transfiere el movimiento recuperado a personajes con topologias de esqueleto arbitrarias. Lo desarrollan Pu Pang, Zhongfei Qing, Ling-Hao Chen, Songnan Li, Hua Huang y Bo Hu, y se presenta como publicacion de ICLR 2027 con identificador arXiv 2610.14856. El modelo combina un backbone visual congelado de la familia DINO (DINOv2 o DINOv3) con un modulo entrenable que predice el movimiento y lo remapea a distintos esqueletos.

El repositorio de Hugging Face (pupang/CAST) distribuye exclusivamente los checkpoints entrenados en formato PyTorch (`.pt`), con un total de 1.9 GB, bajo licencia MIT. No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto ni parametros activos tipo MoE, y sus entradas son fotogramas de imagen de 224 o 256 pixeles. La relevancia actual reside en que resuelve el problema de retargeting de movimiento entre esqueletos heterogeneos en tiempo real, algo critico para animacion de personajes, avatares y produccion de videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone visual DINOv2/DINOv3 congelado + modulo entrenable de prediccion y retargeting de movimiento (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de imagen de 224 o 256 px) |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `.pt` sin cuantizacion publicada) |
| Idiomas soportados | No disponible (modelo de vision, no textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) con claves `model_state` y `global_step`; excluye el backbone DINO, que se descarga aparte bajo su propia licencia |

## Arquitectura y entrenamiento

CAST emplea un backbone de extraccion de caracteristicas visuales congelado de la familia DINO (DINOv2 o DINOv3, segun la configuracion) y anade un modulo entrenable que recupera el movimiento a partir de video monoculo y lo transfiere a esqueletos con topologias distintas. El repositorio incluye variantes con y sin el componente GRACE (checkpoints `_no_grace`), una variante causal para streaming fotograma a fotograma (`CAST_B_dinov3_causal.pt`) y una variante de completado de fotogramas enmascarados con atencion bidireccional (`CAST_B_dinov3_mask_completion.pt`).

Los checkpoints principales se entrenan hasta el paso 6000; las variantes causal y de mask completion son modelos afinados hasta el paso 3000. El tamano de entrada es de 224 px para las configuraciones DINOv2 y para el checkpoint de mask completion, y de 256 px para el resto de configuraciones DINOv3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo).

## Capacidades

- Recuperacion de movimiento 3D a partir de video monoculo.
- Transferencia de movimiento (retargeting) a personajes con topologias de esqueleto diferentes.
- Streaming causal fotograma a fotograma mediante el checkpoint `CAST_B_dinov3_causal.pt`, pensado para CAST Live y CAST Remote Live.
- Completado de fotogramas enmascarados con atencion bidireccional mediante `CAST_B_dinov3_mask_completion.pt` (requiere `use_mask_frame_token: true` y `data.image_size: 224`).
- Ejecucion con y sin el componente GRACE (variantes `_no_grace`).
- Integracion con Blender mediante los flujos descritos en `blender/README.md` y `blender/remote/README.md`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Animacion de personajes en produccion audiovisual: a partir de una grabacion monoculo de un actor, CAST recupera el movimiento y lo transfiere al esqueleto del personaje 3D, evitando trajes de captura dedicados y pipelines de retargeting manual.
- Avatares en tiempo real: el checkpoint causal permite streaming fotograma a fotograma en CAST Live o CAST Remote Live, adecuado para aplicaciones de avatar interactivo donde la latencia por fotograma es critica.
- Videojuegos y motores de animacion: el soporte de topologias de esqueleto arbitrarias permite reutilizar una misma captura sobre distintos rigs sin reentrenar por personaje.
- Reconstruccion de movimiento en archivo audiovisual: completar fotogramas ocluidos o perdidos con el checkpoint de mask completion y atencion bidireccional para reconstruir secuencias de movimiento a partir de material de video ya grabado.
- Prototipado rapido de animacion en Blender: los flujos de `blender/README.md` y `blender/remote/README.md` permiten llevar el movimiento capturado directamente al entorno de animacion sin infraestructura adicional.
- Investigacion en vision por computador y grafos de esqueletos: las variantes con y sin GRACE facilitan estudios comparativos sobre el componente de retargeting y el papel del backbone DINOv2 frente a DINOv3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1.9 GB y los checkpoints excluyen el backbone DINO, que debe descargarse por separado (su huella en VRAM depende de la variante DINOv2 o DINOv3 elegida).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el modelo esta disenado para captura en tiempo real y streaming causal, pero no se especifican requisitos minimos.
- Opciones de despliegue: carga directa en PyTorch mediante `instantiate_from_config` y `load_trainable_state_dict`; integracion con Blender para captura en vivo y remota. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: no disponibles; el checkpoint causal esta orientado a streaming fotograma a fotograma, pero no se publican cifras de FPS ni de latencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de captura de movimiento monoculo con retargeting a topologias arbitrarias.

## Limitaciones y advertencias

- Los checkpoints no incluyen el backbone DINO congelado; es obligatorio descargar DINOv2 o DINOv3 por separado y cumplir sus licencias respectivas, que pueden ser distintas de la licencia MIT del repositorio.
- El checkpoint `CAST_B_dinov3_mask_completion.pt` no esta pensado para streaming causal de un solo fotograma; usarlo en ese escenario daria resultados incorrectos.
- El checkpoint causal y el de mask completion son modelos afinados: sus contadores de paso (3000) no son comparables con los 6000 de los checkpoints principales.
- Es imprescindible ajustar `data.image_size` al valor de la configuracion del checkpoint (224 para DINOv2 y mask completion; 256 para el resto de DINOv3); un desajuste invalida la inferencia.
- No hay informacion sobre sesgos, tasa de alucinacion ni robustez ante oclusiones, iluminacion adversa o camaras en movimiento.
- No se especifican requisitos minimos de hardware ni cifras de rendimiento en tiempo real, por lo que la promesa de "real-time" debe validarse en el hardware objetivo.
- La licencia MIT cubre los pesos publicados, pero el uso comercial del backbone DINO subyacente depende de la licencia de dicho backbone.

## Enlaces

- Hugging Face: https://huggingface.co/pupang/CAST
- Pagina del proyecto: https://fankewen.github.io/CAST/
- Codigo: https://github.com/fankewen/CAST
- Paper: https://arxiv.org/abs/2610.14856
- Guia de instalacion y backbone: https://github.com/fankewen/CAST/blob/main/docs/installation.md#backbone-assets
- Captura en vivo (Blender): https://github.com/fankewen/CAST/blob/main/blender/README.md
- Captura remota en vivo: https://github.com/fankewen/CAST/blob/main/blender/remote/README.md
