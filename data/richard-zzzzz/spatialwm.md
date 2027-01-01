# Richard-ZZZZZ/SpatialWM

## Resumen

SpatialWM (`spatialwm_v1_20261206`) es un modelo multimodal desarrollado por Richard-ZZZZZ (autoria academica: Ruicheng Zhang y colaboradores, con afiliaciones que incluyen Imperial College London y NTU Singapore segun la citacion) que unifica razonamiento espacial 3D y simulacion de mundo en una misma familia de pesos. El pipeline declarado en Hugging Face es `image-text-to-video`, con licencia Apache 2.0 y un repositorio de 153,2 GB de pesos en formato safetensors y `.pt`.

El modelo se distribuye en dos ramas diferenciadas. La rama de generacion se construye sobre un backbone DiT H3 congelado de 33B parametros en BF16 (unos 73 GB), acompanado de un VAE temporal-espacial 24x y un codificador de texto; sobre ese backbone se aplican slots LoRA enrutados de rango 64 (333,31M de parametros cada uno) para geometria por vista y flujo multifotograma, mas modulos discretos de mundo (V-JEPA 2.1, `TrajectoryPredictor`, `StateBridges`, `PointCloudConditionBridge`). La rama de comprension fusiona capas `50..63` de Qwen3-VL con DINOv3, DA3 y expertos enrutados de rango 64, en unos 68 GB repartidos en cuatro partes.

Su relevancia radica en que agrupa en una sola release tareas habitualmente dispersas: generacion de video condicionada por imagen y texto, estimacion de profundidad, normales de superficie y nubes de puntos, calibracion de camara y VQA espacial. Al ser una release muy reciente (creada el 12/12/2026, ultima actualizacion el 01/01/2027, con 0 descargas y 1 like en el momento de la consulta), no existe todavia ecosistema comunitario ni cuantizaciones GGUF publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone DiT H3 congelado + VAE temporal-espacial 24x (rama de generacion); fusion de capas Qwen3-VL, DINOv3 y DA3 con expertos enrutados (rama de comprension); modulos V-JEPA 2.1 para dinamica de mundo |
| Parametros totales | 33B en el backbone H3 (BF16, ~73 GB) mas 333,31M por slot de geometria (dos slots: 636 MB cada uno) mas ~2,0 GB de modulos discretos de mundo; la rama de comprension ocupa ~68 GB en 4 partes (numero de parametros no disponible) |
| Parametros activos | No disponible (se emplean LoRA enrutados de rank 64 y expertos enrutados, sin detalle de activacion total) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en la model card (los pesos se distribuyen en BF16 y `.pt`; el backbone se sirve en BF16, no se publican variantes GGUF ni INT8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y `.pt` (particiones `part00..03` para la rama de comprension, con reensamblado automatico mediante `huggingface_hub>=0.34` y `SPATIALWM_RELEASE_ROOT`) |

Componentes concretos de la rama de generacion segun la model card:

| Componente | Ruta | Tamano | Rol |
|---|---|---|---|
| Backbone H3 33B + VAE 24x | `backbone/H3-33B/` | 33B BF16 (~73 GB) | DiT H3 congelado, sin LoRA, + VAE temporal-espacial y text encoder |
| Cache de latente de silencio | `backbone/support/h3_silence_153_158_170.safetensors` | 101 KB | Tensor de latente de audio estereo silente pre-codificado (`silence_158f`) |
| Slot de geometria 1-NFE | `geometry/dense_e2e_640.safetensors` | 333,31M (636 MB) | LoRA enrutado de 50 bloques (rank 64), media posterior E2E a 1 NFE, resolucion 640x864 (profundidad, normales, puntos 3D) |
| Slot de geometria multifotograma | `geometry/dense_flow20_video.safetensors` | 333,31M (636 MB) | LoRA enrutado de 50 bloques (rank 64), Euler flow matching (`shift=3.0`, 10 pasos por defecto) para video T=8 y campos de perspectiva |
| Modulos discretos de mundo | `world/{predictor,bridges,pc_bridge,dense,vjepa2_1_vitb_dist_vitG_384}.{pt,safetensors}` | ~2,0 GB | V-JEPA 2.1 `TrajectoryPredictor`, `StateBridges`, `PointCloudConditionBridge`, adaptador `DenseStream` y pesos V-JEPA 2.1 congelados |
| Modelo unificado de comprension | `understanding/imago_understanding_final_merged.pt.part00..03` | ~68 GB | Capas `50..63` de Qwen3-VL fusionadas con DINOv3, DA3 y expertos enrutados de rank 64 (bloques `0..49` y vision) |
| Loader de comprension | `understanding/loader.py` | 4,9 KB | Cargador autonomo para estimacion de camara CoGT y VQA espacial |

## Arquitectura y entrenamiento

La arquitectura es hibrida y dual. La rama de generacion apoya la sintesis y la geometria sobre un DiT H3 congelado de 33B parametros (BF16), sin LoRA en el backbone, al que se acoplan dos slots LoRA enrutados de 50 bloques y rank 64: el primero opera como media posterior end-to-end a 1 NFE para profundidad, normales y puntos 3D a 640x864; el segundo aplica Euler flow matching con `shift=3.0` y 10 pasos por defecto para secuencias de video de T=8 y campos de perspectiva. El VAE temporal-espacial de factor 24x y el text encoder acompanan al backbone, y existe un latente de silencio estereo pre-codificado (`silence_158f`) para las salidas de audio de la pipeline de video.

Sobre ese sustrato se anaden modulos discretos de mundo de ~2,0 GB que introducen la componente de simulacion: un `TrajectoryPredictor` y pesos congelados de V-JEPA 2.1 (variante ViT-B distinguida con `vitG_384`), junto con `StateBridges`, `PointCloudConditionBridge` y el adaptador `DenseStream`, que conectan el estado latente con nubes de puntos y trayectorias. La rama de comprension es una fusion de las capas `50..63` de Qwen3-VL con representaciones de DINOv3 y DA3 y expertos enrutados de rank 64 (bloques `0..49` y vision), lo que da soporte a calibracion de camara y VQA espacial.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion o de refinamiento por preferencias. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de video condicionada por imagen y texto (pipeline `image-text-to-video`) con backbone DiT H3 y VAE temporal-espacial 24x.
- Prediccion de geometria 3D por vista unica a 640x864 en 1 NFE: profundidad, normales de superficie y puntos 3D.
- Estimacion de flujo multifotograma y campos de perspectiva para secuencias de video de T=8 mediante Euler flow matching.
- Simulacion de mundo con prediccion de trayectorias (V-JEPA 2.1 `TrajectoryPredictor`) y puentes de estado y de nube de puntos (`StateBridges`, `PointCloudConditionBridge`, `DenseStream`).
- Razonamiento espacial multimodal y VQA espacial a traves de la rama de comprension (Qwen3-VL + DINOv3 + DA3 con expertos enrutados).
- Percepcion de camara y estimacion de calibracion (CoGT) mediante el loader `understanding/loader.py`.
- Soporte de audio estereo en la generacion: la release incluye un latente de silencio pre-codificado para trayectos sin audio.
- Capacidades de tool calling, function calling y razonamiento multi-paso agentico: no documentadas en la informacion disponible.
- Idiomas soportados: no disponibles.

## Casos de uso

- Reconstruccion de escena a partir de una sola fotografia: el slot `dense_e2e_640` genera profundidad, normales y puntos 3D en un solo paso (640x864), lo que permite obtener una nube de puntos utilizable en pipelines de reconstruccion o de inspeccion sin iterar difusion completa.
- Previsualizacion de video generado por imagen y texto: el slot `dense_flow20_video` produce secuencias de T=8 con 10 pasos de Euler flow matching, adecuado para prototipos de storyboard o validacion de prompts antes de encargar tiradas largas al backbone H3.
- Calibracion y seguimiento de camara en rodaje o robotica: la rama de comprension estima parametros de camara (CoGT) y campos de perspectiva, lo que sirve para alinear video real con geometria 3D en tareas de SLAM ligero o de aumento de escena.
- Simulacion de trayectorias para planificacion: `TrajectoryPredictor` y `StateBridges` de V-JEPA 2.1 permiten rollout de estados para entornos controlados, utiles en robtica de manipulacion o en simuladores de conduccion a escala de prototipo.
- Control condicionado por nube de puntos: `PointCloudConditionBridge` permite alimentar la generacion con geometria 3D, escenario tipico en diseno industrial, gemelos digitales o edicion guiada de escenas.
- VQA espacial y auditoria de anotaciones: la rama de comprension responde preguntas sobre relaciones espaciales, lo que se puede integrar en revisiones de datasets de vision o en control de calidad de capturas.
- Investigacion en world models: la release expone pesos y scripts de verificacion (`scripts/verify_gates_1_to_3.py`, `SHA256SUMS.txt`), lo que facilita reproducir experimentos y comparar slots LoRA de geometria con el backbone congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para la rama de generacion: el backbone H3 de 33B en BF16 ocupa ~73 GB, por lo que la inferencia en precision de la release requiere del orden de 80 GB de VRAM solo para los pesos del backbone, mas overhead de activaciones del VAE y del codificador de texto. No hay cuantizaciones oficiales publicadas.
- VRAM para la rama de comprension: ~68 GB repartidos en 4 particiones (`part00..03`), lo que situa el requisito minimo en torno a 70-80 GB de VRAM si se cargan todos los pesos, sin contar overhead del loader.
- Repositorio: 153,2 GB en disco para el conjunto completo; conviene disponer de al menos 200 GB libres para el reensamblado atomico de `imago_understanding_final_merged.pt` (el propio loader usa renombrado atomico y bloqueo de fichero).
- GPU recomendadas: A100 de 80 GB, H100 de 80 GB o superiores; configuraciones multi-GPU con reparto de pesos si no se dispone de una GPU unica con 80 GB. En consumer GPU no cabe el backbone de 33B en BF16.
- Slots de geometria: cada uno ocupa 636 MB (333,31M parametros), por lo que en una GPU consumer de 24 GB solo son viables como adaptadores aislados, no junto al backbone completo.
- Opciones de despliegue: el autor publica un repo de codigo (`Richard-Zhang-AI/SpatialWM`) con extras de instalacion `pip install -e ".[generation]"` (con `transformers==5.12.1`) y `pip install -e ".[understanding]"` (con `transformers==4.57.5`), mas descarga via `huggingface_hub>=0.34`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo especifica el regimen de pasos: 1 NFE para el slot de geometria por vista y 10 pasos de Euler flow matching para el slot de video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpatialWM (este modelo) | 33B en el backbone H3 + slots LoRA de 333,31M + ~2,0 GB de modulos de mundo; rama de comprension ~68 GB | No disponible | Generacion de video, geometria 3D, simulacion de mundo y VQA espacial en una sola release | Apache 2.0 | Hugging Face (`Richard-ZZZZZ/SpatialWM`), 0 descargas y 1 like en la consulta |
| V-JEPA 2.1 (`vitb_dist_vitG_384`) | No disponible (pesos congelados incluidos en el repo, dentro de `world/`) | No disponible | Representaciones de video y prediccion de trayectorias | No disponible en la informacion | Integrado como componente interno de SpatialWM |
| Qwen3-VL (capas `50..63` fusionadas) | No disponible (solo se usa el rango de capas 50-63 en la rama de comprension) | No disponible | Razonamiento multimodal y VQA | No disponible en la informacion | Integrado como componente interno de SpatialWM |

No se dispone de datos de rendimiento comparativos con modelos externos de la misma categoria, por lo que la comparativa se limita a arquitectura, tamano y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, aunque hereda los posibles sesgos de los modelos base de los que fusiona capas (Qwen3-VL, DINOv3, DA3) y del backbone H3.
- Riesgo de alucinacion: no se cuantifica; en tareas de generacion de video y de razonamiento espacial conviene validar las salidas geometricas contra sensores reales antes de usarlas en produccion.
- Limitaciones de contexto o idioma: no se especifican longitudes de contexto soportadas ni idiomas cubiertos. La model card no recoge evaluaciones multilingues.
- Restricciones de licencia: la licencia declarada es Apache 2.0, que permite uso comercial, pero no se detallan las condiciones de los pesos base fusionados (Qwen3-VL, DINOv3, DA3, V-JEPA 2.1), cuyas licencias particulares no aparecen en la informacion proporcionada; conviene verificarlas antes de distribuir derivados.
- Requisitos de instalacion especificos: la rama de generacion fija `transformers==5.12.1` y la de comprension `transformers==4.57.5`, lo que obliga a mantener dos entornos separados o a gestionar los conflictos de version.
- Reensamblado de pesos: la rama de comprension se distribuye troceada en `part00..03` y debe reensamblarse antes de cargar; la liberacion se ha disenado con launcher automatico (`load_understanding_cogt`, `verify_gates_1_to_3.py`), pero un uso manual exige concatenar las partes con `cat`.
- Madurez del ecosistema: con 0 descargas y 1 like en Hugging Face y creada en diciembre de 2026, no existen cuantizaciones GGUF, adaptadores para servidores de inferencia ni informes comunitarios de rendimiento.
- Verificacion de integridad: el repositorio incluye `SHA256SUMS.txt` para los 30 ficheros de pesos; se recomienda ejecutar `sha256sum -c` antes de desplegar, ya que una descarga corrupta de 153 GB puede fallar silenciosamente en el reensamblado.

## Enlaces

- Hugging Face: https://huggingface.co/Richard-ZZZZZ/SpatialWM
- Repositorio de codigo: https://github.com/Richard-Zhang-AI/SpatialWM
- Pagina del proyecto: https://spatial-wm.github.io
- Fichero de sumas de verificacion: `SHA256SUMS.txt` (dentro del repositorio de pesos)
- Referencia bibliografica: Zhang, Ruicheng; Xu, Zunnan; Wang, Xinyu; Zhou, Jun; Deng, Jiankang; Zafeiriou, Stefanos; Loy, Chen Change; Zhou, Shangchen. "SpatialWM: Unifying 3D Spatial Reasoning and World Simulation", arXiv preprint, 2026 (identificador no disponible)
