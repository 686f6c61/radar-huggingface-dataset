# Shazam227/videosearch-vrdone-adapter

## Resumen

VideoSearch VrdONE SigLIP adapter es un paquete de artefactos de ejecución publicado por el usuario Shazam227 para el pipeline de inferencia de relaciones de VideoSearch. No es un modelo de lenguaje ni un modelo fundacional, sino un *bundle* de integración que combina un checkpoint de detección de relaciones visuales de vídeo (VrdONE, `MaskVRD` entrenado sobre VidOR) con un adaptador temporal en TorchScript que transforma embeddings de SigLIP en las características que espera el servicio VrdONE. El autor indica explícitamente que no es una release oficial de los autores de VrdONE.

El componente central es un adaptador que toma embeddings de recorte y de fotograma completo generados por `hf-hub:timm/ViT-L-16-SigLIP-256` (1024 dimensiones, normalizados L2), junto con la geometría de las cajas delimitadoras, y los proyecta a un vector de 1024 dimensiones compatible con VrdONE. El modelo base SigLIP no se duplica en el repositorio: VideoSearch lo descarga desde `timm` a través de `open_clip`.

Su relevancia es acotada pero concreta: permite desplegar el pipeline de detección de relaciones visuales de vídeo (video relation detection) de VideoSearch sin redistribuir el encoder base, verificando la integridad de los pesos mediante checksums SHA-256. Está pensado para entornos de investigación y desarrollo que ya trabajan con el stack de VideoSearch y VrdONE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador temporal TorchScript sobre embeddings SigLIP ViT-L/16 (encoder congelado) + checkpoint MaskVRD de VrdONE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (artefactos PyTorch/TorchScript en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa texto; predicados VidOR en inglés) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) y `.ts` (TorchScript) |
| Dimension de entrada del adaptador | 7179 |
| Dimension de salida del adaptador | 1024 (L2-normalizado) |
| Encoder base | `hf-hub:timm/ViT-L-16-SigLIP-256` (1024 dims) |
| Clases de relación | 50 predicados VidOR |
| Runtime de exportación | PyTorch 2.5.1 / CUDA 12.4 |
| Tamano del repositorio | 0.6 GB |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: ensambla dos piezas. Por un lado, `ckpt_vidor.pth` es el checkpoint de relaciones `MaskVRD` de VrdONE, cargado por el servicio dedicado de VideoSearch. Por otro, `adapter.ts` es un adaptador temporal exportado a TorchScript que convierte las embeddings de recorte y de fotograma completo del encoder SigLIP ViT-L/16-256, junto con la geometría de las cajas delimitadoras, en características de 1024 dimensiones de tipo MEGA que VrdONE espera como entrada. El `manifest.json` define el contrato de entrada del adaptador y los checksums inmutables.

El encoder base SigLIP no se incluye en el repositorio; se obtiene desde `timm/ViT-L-16-SigLIP-256` mediante `open_clip`. La model card advierte que cambiar el encoder de imagen o sus pesos altera la distribución de características y exige reevaluar la compatibilidad del adaptador o reentrenarlo. La referencia metodológica es el artículo VrdONE (Jiang et al., ACM Multimedia 2024), que propone detección de relaciones visuales de vídeo en una sola etapa. No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo ajuste por refuerzo.

## Capacidades

- Extracción de características visuales de vídeo a partir de embeddings SigLIP y geometría de cajas.
- Detección de relaciones visuales de vídeo (sujeto-predicado-objeto) sobre 50 predicados del dataset VidOR.
- Generación de propuestas de relación a partir de recortes y fotogramas completos.
- Integración como servicio dentro del pipeline de VideoSearch (servicio `vrdone_service`).
- Verificación de integridad de pesos mediante checksums SHA-256.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un componente de visión, no un LLM.

## Casos de uso

- Búsqueda semántica de relaciones en vídeo: indexar clips y recuperar escenas donde aparezca una relación concreta (por ejemplo, "persona montando en bicicleta") usando las características de 1024 dimensiones que produce el adaptador.
- Anotación asistida de datasets de relación visual: generar propuestas de relación sobre VidOR u otros corpus para acelerar el etiquetado humano, dado que el checkpoint está entrenado sobre los 50 predicados de VidOR.
- Análisis de contenido para moderación o cumplimiento: detectar interacciones entre entidades en material audiovisual como paso previo a revisión humana.
- Enriquecimiento de pipelines de vídeo en investigación: integrar el servicio VrdONE en flujos de VideoSearch para experimentar con detección de relaciones en una sola etapa.
- Prototipado de sistemas de vigilancia o análisis de escenas: extraer relaciones sujeto-objeto en secuencias de vídeo para análisis posterior, siempre con supervisión humana.
- Reproducibilidad de experimentos: desplegar el bundle con checksums verificados para replicar resultados de VrdONE sin redistribuir el encoder base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0.6 GB, pero el encoder SigLIP ViT-L/16-256 se descarga aparte y añade requisitos propios.
- GPU recomendadas: no especificadas en la información disponible; el runtime de exportación es CUDA 12.4, lo que sugiere GPUs NVIDIA compatibles.
- Cabe en GPU de consumo: no disponible (depende del encoder SigLIP ViT-L, que es relativamente grande).
- Opciones de despliegue: servicio `vrdone_service` orquestado con `podman-compose` según el script `setup_vrdone_models.sh`; runtime PyTorch 2.5.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VideoSearch VrdONE SigLIP adapter | Adaptador + checkpoint VRD | no disponible | no aplica | MIT | Hugging Face |
| VrdONE (oficial) | Detección de relaciones de vídeo | no disponible | no aplica | MIT (repo upstream) | Repositorio upstream |
| SigLIP ViT-L/16-256 | Encoder visión-lenguaje | no disponible | no aplica | no disponible | `timm` |

La comparación directa con modelos de la misma categoría no está disponible en la información proporcionada; el adaptador es un artefacto de integración específico del stack VideoSearch y no un modelo independiente comparable.

## Limitaciones y advertencias

- El adaptador aproxima las características visuales que usa VrdONE a partir de embeddings SigLIP; sus predicciones son propuestas generadas por el modelo y no deben tratarse como hechos verificados de forma independiente.
- No es una release oficial de los autores de VrdONE; es un bundle de integración de un tercero.
- Cambiar el encoder de imagen o sus pesos invalida la distribución de características y requiere reevaluar la compatibilidad del adaptador o reentrenarlo.
- Riesgo de sesgos y alucinaciones en las relaciones propuestas, sin datos publicados sobre su magnitud.
- Solo cubre los 50 predicados de VidOR; relaciones fuera de ese vocabulario no se detectan.
- El usuario es responsable de verificar las licencias y términos de los datasets y modelos base empleados en su despliegue.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Shazam227/videosearch-vrdone-adapter
- Paper VrdONE: https://arxiv.org/abs/2408.09408
- Encoder base SigLIP: https://huggingface.co/timm/ViT-L-16-SigLIP-256
