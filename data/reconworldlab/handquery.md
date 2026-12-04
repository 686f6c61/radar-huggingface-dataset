# ReconWorldLab/HandQuery

## Resumen

HandQuery es un modelo de vision por computador para reconstruccion 4D de manos (forma, pose y trayectoria temporal) a partir de videos multi-vista sincronizados y calibrados. Lo desarrolla ReconWorldLab (HKUST-GZ, con participacion de Google) y se publica como checkpoint preentrenado `handquery_vitb.pt` acompanado del paper arXiv 2611.36369. No es un modelo de lenguaje: es un detector de keypoints densos orientado a la reconstruccion de malla MANO.

El modelo resuelve un problema clasico de la captura de movimiento de manos: estimar los 778 vertices de la malla MANO por mano en cada frame, de forma coherente en el tiempo y robusta a oclusiones y a la vista. Para ello integra atencion espacial, temporal y cross-view condicionada por PRoPE dentro del encoder visual, y despues consulta densamente cada vertice mediante queries independientes que predicen posicion 2D, visibilidad e incertidumbre.

Su relevancia actual esta en el ambito de la manipulacion diestra, la teleoperacion y la animacion: ofrece errores de reconstruccion (MPVPE) entre 3,68 mm y 5,63 mm en cinco benchmarks multi-vista, con una ventana temporal de 48 frames y un backbone ViT-B/16. La licencia Apache-2.0 facilita su uso comercial e integracion en pipelines de investigacion aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visual ViT-B/16 con atencion espacial, temporal y cross-view condicionada por PRoPE, seguido de queries densas de vertices MANO |
| Parametros totales | no disponible (el repo pesa 0,6 GB; el backbone es ViT-B/16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; ventana temporal de 48 frames |
| Tipos de cuantizacion | no disponible (checkpoint en precision original, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

HandQuery se construye sobre un encoder visual ViT-B/16 que procesa los frames multi-vista y aplica tres mecanismos de atencion combinados: atencion espacial intra-frame, atencion temporal sobre una ventana de 48 frames y atencion cross-view condicionada por PRoPE (una variante de codificacion posicional relativa adaptada a camaras). Sobre esa representacion, el modelo lanza queries independientes por vertice: para cada uno de los 778 vertices de la malla MANO predice su localizacion 2D en cada vista, una estimacion de visibilidad y una incertidumbre.

Esas predicciones alimentan un ajuste de malla MANO 4D multi-vista ponderado por incertidumbre, que es lo que produce la reconstruccion final. El checkpoint publicado (`handquery_vitb.pt`) es el modelo preentrenado oficial; la model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF/DPO (no aplicable aqui, al ser vision). Los benchmarks reportados (DexYCB-MV, HO3D-MV, OakInk-MV, ARCTIC-MV, InterHand-MV) indican que el entrenamiento y la evaluacion cubren varios datasets multi-vista de manos.

## Capacidades

- Reconstruccion 4D de manos: estima malla MANO por frame con coherencia temporal sobre ventanas de 48 frames.
- Prediccion densa de vertices: 778 queries por mano, cada una con posicion 2D, visibilidad e incertidumbre.
- Fusion multi-vista: integra informacion de varias camaras calibradas mediante atencion cross-view.
- Manejo de oclusiones: la incertidumbre por vertice permite ponderar la fusion y descartar vistas no fiables.
- Estimacion de pose y forma: la salida es una malla MANO con parametros de pose y forma.
- Soporte de manipulacion diestra: orientado a escenas de interaccion mano-objeto (DexYCB, HO3D, OakInk).
- Visualizacion 3D: el repo oficial incluye un visor interactivo basado en `viser`.
- No soporta tool calling, agentes, texto ni audio: es exclusivamente un modelo de vision.

## Casos de uso

- Captura de movimiento de manos para animacion: a partir de un set multi-vista calibrado, HandQuery reconstruye la malla MANO 4D frame a frame, lo que permite retargetear a rigs de personajes sin post-proceso manual intensivo.
- Teleoperacion de robots diestros: la reconstruccion densa de 778 vertices y la incertidumbre por vertice permiten mapear la pose de la mano humana a una mano robotica con dedos articulados en tiempo casi real.
- Entrenamiento de politicas de manipulacion: los datasets reconstruidos con HandQuery sirven como supervision para aprendizaje por imitacion en tareas de agarre y manipulacion fina.
- Analisis ergonomico y clinico: la salida cuantitativa de pose y forma de la mano permite medir rangos de movimiento y detectar anomalias posturales en estudios longitudinales.
- Benchmarking de vision multi-vista: el modelo y sus scripts de evaluacion sirven como baseline reproducible en DexYCB-MV, HO3D-MV, OakInk-MV, ARCTIC-MV e InterHand-MV.
- Generacion de contenido 3D: integracion en pipelines de captura volumetrica para producir animaciones de manos con malla MANO directamente utilizable en motores graficos.
- Investigacion en reconstruccion 4D: la combinacion de atencion cross-view con PRoPE y queries densas es un punto de partida para experimentos sobre fusion multi-camara y modelado de incertidumbre.

## Benchmarks y rendimiento

Resultados reportados en la model card (MPVPE, error medio por vertice en milimetros; menor es mejor):

| Checkpoint | Backbone | Ventana T | Queries/mano | DexYCB-MV | HO3D-MV | OakInk-MV | ARCTIC-MV | InterHand-MV |
|---|---|---|---|---|---|---|---|---|
| `handquery_vitb.pt` | ViT-B/16 + PRoPE | 48 | 778 | 4,38 mm | 5,63 mm | 5,26 mm | 4,48 mm | 3,68 mm |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos en esos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 0,6 GB y el backbone es ViT-B/16, por lo que se espera un consumo moderado, pero no se confirma en la model card.
- GPU recomendadas: no especificadas; por el tamano del backbone, una GPU consumer moderna (RTX 3090/4090 o superior) deberia ser suficiente, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si, dado el tamano del checkpoint, pero no verificado en la informacion disponible.
- Opciones de despliegue: scripts oficiales `scripts/infer.py` del repositorio GitHub, con soporte de `hf` CLI y `huggingface_hub` para la descarga; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de reconstruccion 4D de manos multi-vista. La model card solo reporta los resultados propios en cinco benchmarks, sin tablas frente a alternativas.

## Limitaciones y advertencias

- Requiere videos multi-vista sincronizados y calibrados: no funciona con una sola camara ni con camaras sin calibracion.
- Depende de los assets MANO: es necesario descargar y configurar los modelos MANO (`--mano-root`) para ejecutar la inferencia.
- Ventana temporal fija de 48 frames: secuencias mas largas requieren troceado y posiblemente suavizado entre ventanas.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Riesgo de fallo en oclusiones severas o manos fuera de encuadre en varias vistas, aunque la incertidumbre por vertice mitiga parcialmente el problema.
- Sesgos de dominio: entrenado y evaluado en datasets de manipulacion de objetos (DexYCB, HO3D, OakInk, ARCTIC, InterHand); el rendimiento puede degradarse en dominios distintos (guantes, manos con herramientas, iluminacion atipica).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets y de los assets MANO por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes, lo que implica menor soporte y menos casos de uso documentados.

## Enlaces

- Hugging Face: https://huggingface.co/ReconWorldLab/HandQuery
- Paper arXiv: https://arxiv.org/abs/2611.36369
- Pagina del proyecto: https://reconworldlab.github.io/handquery/
- Repositorio GitHub: https://github.com/ReconWorldLab/handquery
- Licencia: https://github.com/ReconWorldLab/handquery/blob/main/LICENSE
