# Podtyazhki1337/cytonucs-baselines

## Resumen

`Podtyazhki1337/cytonucs-baselines` es un repositorio de pesos de referencia (baselines) publicados como material suplementario del articulo CytoNucs. No es un modelo de lenguaje ni una red neuronal generativa: agrupa los modelos de segmentacion de instancias entrenados con los metodos de comparacion del articulo (StarDist, HydraStarDist, Cellpose 3, Cellpose-SAM, InstanSeg y nnU-Net v2) sobre los mismos splits de datos que los modelos CytoNucs, para que los resultados del articulo sean reproducibles.

El repositorio cubre segmentacion de nucleo y citoplasma en imagenes de microscopia 2D (TissueNet, HeLaCytoNuc limpio, BBBC020) y 3D (KiTS23, esferoides HeLa-MRC-5), con un total de 24 carpetas de pesos y un tamano de repositorio de 9,6 GB. La relevancia practica es acotada: sirve como punto de partida congelado para reproducir cifras del paper y como linea base de segmentacion celular, pero no ofrece pesos del modelo propuesto (CytoNucs), que viven en un repositorio separado.

La licencia es `other` con nombre `cytonucs-baselines`, sin terminos detallados en la model card; el autor no publica pipeline, idiomas ni parametros agregados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos de segmentacion de instancias: StarDist (2D/3D, U-Net), HydraStarDist, Cellpose 3, Cellpose-SAM (Cellpose 4), InstanSeg, nnU-Net v2 (`3d_fullres`) |
| Parametros totales | No disponible como cifra agregada. Datos parciales de la model card: StarDist 3D U-Net 4,3 M por nivel; StarDist 3D U-Net de ancho 64 16,8 M por nivel (33,7 M para nucleo y citoplasma) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es modelo linguistico) |
| Licencia | `other`, `license_name: cytonucs-baselines` (terminos no detallados en la model card) |
| Formato de pesos | Pesos nativos de cada framework (StarDist, Cellpose, InstanSeg, nnU-Net); formatos concretos no detallados |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura unica. Cada carpeta contiene los pesos de un metodo distinto, siempre con seed 0 y entrenados sobre los mismos splits que CytoNucs. En 2D, StarDist se entrena con un modelo por nivel (nucleo y citoplasma) y se compara la receta por defecto frente al presupuesto de recortes (crop budget) de CytoNucs; HydraStarDist anade una variante con WBR (watershed by regression) hecha diferenciable; Cellpose 3 y Cellpose-SAM se afinan por nivel; InstanSeg se entrena desde cero, incluida una variante sobre imagenes reducidas 4x (`--pixel-size 0.125`). En 3D se incluyen StarDist 3D con U-Net de ancho 4,3 M y 16,8 M, con y sin preentrenamiento sintetico mas 30 % de recortes sinteticos (receta `e_zaug` de CytoNucs), Cellpose 3 y Cellpose-SAM afinados en 3D con anisotropia 25,7, y nnU-Net v2 (`3d_fullres`, fold 0) sobre KiTS23 con instancias derivadas de la regla de CytoNucs.

No hay informacion sobre volumen de datos de entrenamiento, composicion de datasets ni uso de tecnicas de ajuste por preferencias (no aplica en segmentacion). Como innovacion metodologica destaca la incorporacion de WBR diferenciable en HydraStarDist y el uso de preentrenamiento sintetico para los modelos 3D. La model card advierte de que las ejecuciones en GPU no son identicas bit a bit (cuDNN elige algoritmos de convolucion segun la forma de entrada), por lo que las puntuaciones recalculadas pueden diferir ligeramente de las tablas. Los dos modelos Cellpose 3D se reentrenaron el 2026-12-11 con la anisotropia real del voxel (paso Z 3,7 um, pixel XY 0,1437 um); los pesos de la primera version (anisotropia 5) permanecen en la revision `03561b7`.

## Capacidades

- Segmentacion de instancias de nucleo y citoplasma en imagenes 2D de microscopia (TissueNet, HeLaCytoNuc limpio, BBBC020).
- Segmentacion de instancias 3D en volumenes (KiTS23: rinon, tumor y quiste; esferoides HeLa-MRC-5).
- Prediccion por niveles separados (un modelo para nucleo, otro para citoplasma) en StarDist, Cellpose 3 y Cellpose-SAM.
- Segmentacion con enlace nucleo-citoplasma mediante la metrica linked JTPR.
- Segmentacion con modelos de morfologia aprendida (StarDist, HydraStarDist) y modelos de flujo (Cellpose, Cellpose-SAM).
- Segmentacion semantica convertida a instancias mediante reglas del articulo (nnU-Net v2).
- Inferencia por parches con solapamiento (`--patch 256 256` en StarDist) y evaluacion integrada (`--score`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados del articulo CytoNucs: descargar una carpeta concreta con `hf download` y ejecutar el script correspondiente con `--score` sobre el split de test para obtener las mismas metricas AP y linked JTPR que publica la model card.
- Linea base para nuevos metodos de segmentacion celular: usar los pesos de StarDist, Cellpose o InstanSeg como referencia congelada (seed 0) al comparar una propuesta nueva sobre TissueNet, HeLaCytoNuc o BBBC020.
- Segmentacion de nucleos y citoplasmas en cultivos 2D: los modelos de TissueNet (por ejemplo `hydrastardist/hsd_tissuenet`, 0,642 AP nucleo) sirven para contar y delimitar celulas en placas de microscopia de campo amplio.
- Analisis de volumenes 3D de tejido renal: `nnunet/Dataset501_KiTSCytoNucs` (0,919 AP de celula, 0,247 AP de nucleo) permite separar rinon, tumor y quiste con instancias derivadas de la regla CytoNucs.
- Segmentacion de esferoides 3D de baja resolucion XY: los modelos StarDist 3D con preentrenamiento sintetico (`sdx_unet64_*_synmix`, 0,229 AP nucleo) son la opcion mas robusta del repositorio para este dominio.
- Evaluacion comparativa de frameworks: ejecutar los scripts de `baselines/` sobre un dataset propio preparado como en `dataset_prep/` para decidir que familia (StarDist, Cellpose, InstanSeg, nnU-Net) se adapta mejor a la modalidad de imagen.
- Validacion de pipelines de microscopia en produccion: integrar los pesos afinados de Cellpose-SAM o InstanSeg en un flujo de cuantificacion celular y usar `score_predictions.py` como control de regresion.

## Benchmarks y rendimiento

Metricas de la model card: AP nucleo (interior) / AP celula (exterior) / linked JTPR en el split de test.

| Carpeta | Metodo | Dataset | AP nucleo / AP celula / linked JTPR |
|---|---|---|---|
| `stardist/sd_e7_tissuenet_*` | StarDist, presupuesto de recortes CytoNucs | TissueNet | 0,629 / 0,512 / 0,837 |
| `stardist/sd_tissuenet_*` | StarDist, receta por defecto | TissueNet | 0,584 / 0,464 / 0,816 |
| `hydrastardist/hsd_tissuenet` | HydraStarDist | TissueNet | 0,642 / 0,515 / 0,839 |
| `cellpose/cp_tissuenet` | Cellpose 3 afinado | TissueNet | 0,608 / 0,501 / 0,836 |
| `cellpose/cpsam_tissuenet` | Cellpose-SAM afinado | TissueNet | 0,597 / 0,513 / 0,853 |
| `instanseg/instanseg_tissuenet` | InstanSeg desde cero | TissueNet | 0,637 / 0,504 / 0,859 |
| `stardist/sd_e7_helacytonuc_clean_*` | StarDist, presupuesto CytoNucs | HeLaCytoNuc limpio | 0,478 / 0,235 / 0,682 |
| `hydrastardist/hsd_helacytonuc_clean` | HydraStarDist | HeLaCytoNuc limpio | 0,484 / 0,274 / 0,698 |
| `hydrastardist/hsd_wbr_helacytonuc_clean` | HydraStarDist + WBR diferenciable | HeLaCytoNuc limpio | 0,475 / 0,273 / 0,718 |
| `cellpose/cp_helacytonuc_clean` | Cellpose 3 afinado | HeLaCytoNuc limpio | 0,488 / 0,333 / 0,683 |
| `cellpose/cpsam_helacytonuc_clean` | Cellpose-SAM afinado | HeLaCytoNuc limpio | 0,490 / 0,318 / 0,695 |
| `instanseg/instanseg_helacytonuc_clean` | InstanSeg desde cero | HeLaCytoNuc limpio | 0,496 / 0,282 / 0,708 |
| `stardist/sd_e7_bbbc020_*` | StarDist, presupuesto CytoNucs | BBBC020 | 0,506 / 0,339 / 0,606 |
| `hydrastardist/hsd_bbbc020` | HydraStarDist | BBBC020 | 0,544 / 0,309 / 0,683 |
| `cellpose/cp_bbbc020` | Cellpose 3 afinado | BBBC020 | 0,577 / 0,562 / 0,885 |
| `cellpose/cpsam_bbbc020` | Cellpose-SAM afinado | BBBC020 | 0,609 / 0,513 / 0,827 |
| `instanseg/instanseg_bbbc020_px4` | InstanSeg desde cero, imagenes 4x | BBBC020 | 0,509 / 0,343 / 0,904 |
| `stardist/sd_kits_d4_*` | StarDist 3D | KiTS23 | 0,000 / 0,073 / 0,000 |
| `cellpose/cp3d_kits` | Cellpose 3 afinado 3D | KiTS23 | 0,014 / 0,151 / 0,144 |
| `cellpose/cpsam3d_kits` | Cellpose-SAM afinado 3D | KiTS23 | 0,012 / 0,262 / 0,099 |
| `nnunet/Dataset501_KiTSCytoNucs` | nnU-Net v2, `3d_fullres`, fold 0 | KiTS23 | 0,247 / 0,919 / 0,733 |

Esferoides HeLa-MRC-5 (3D, media resolucion XY), dos bloques de test reservados:

| Carpeta | Metodo | AP nucleo / AP celula / linked JTPR |
|---|---|---|
| `stardist/sdx_unet_*` | StarDist 3D U-Net 4,3 M, desde cero | 0,106 / 0,070 / 0,339 |
| `stardist/sdx_unet_*_synmix` | StarDist 3D U-Net 4,3 M, preentrenamiento sintetico + 30 % recortes sinteticos | 0,177 / 0,123 / 0,500 |
| `stardist/sdx_unet64_*` | StarDist 3D U-Net ancho 64 (16,8 M por nivel), desde cero | 0,129 / 0,083 / 0,375 |
| `stardist/sdx_unet64_*_synmix` | StarDist 3D U-Net ancho 64, preentrenamiento sintetico + 30 % recortes sinteticos | 0,229 / 0,115 / 0,482 |
| `cellpose/cp3d_hela` | Cellpose 3 afinado 3D (anisotropia 25,7) | 0,129 / 0,092 / 0,321 |
| `cellpose/cpsam3d_hela` | Cellpose-SAM afinado 3D (anisotropia 25,7) | 0,125 / 0,071 / 0,179 |

Notas: las puntuaciones de HeLaCytoNuc corresponden al split de test dibujado a mano; el split de test de CellProfiler y las medias sobre tres seeds estan en el articulo. Los resultados en GPU pueden variar ligeramente por la seleccion no determinista de algoritmos de cuDNN.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 9,6 GB en total, pero cada carpeta de pesos es independiente; los modelos 2D de StarDist o InstanSeg son ligeros (millones de parametros, no miles de millones) y caben en GPU consumer de 8-12 GB, mientras que nnU-Net v2 en `3d_fullres` sobre volumenes 3D es el componente mas exigente en memoria.
- GPU recomendadas: no disponibles en la documentacion. Por tamano de los modelos, cualquier GPU NVIDIA con CUDA y suficiente VRAM para el parche o volumen de entrada es adecuada; nnU-Net 3D se beneficia de GPU con 16-24 GB o mas.
- Caben en GPU consumer: si, los modelos 2D (StarDist, HydraStarDist, Cellpose, InstanSeg) y los StarDist 3D de 4,3-16,8 M por nivel caben en tarjetas consumer; nnU-Net 3D y Cellpose 3D dependen del tamano del volumen.
- Opciones de despliegue: scripts propios del autor en `baselines/` (StarDist, HydraStarDist, Cellpose, InstanSeg, nnU-Net) ejecutados con Python y PyTorch/TensorFlow segun el entorno indicado; descarga con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa interna entre las familias de metodos incluida en el propio repositorio, sobre TissueNet (AP nucleo / AP celula / linked JTPR):

| Modelo | Parametros | Contexto | Rendimiento TissueNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HydraStarDist (`hsd_tissuenet`) | no disponible | no aplica | 0,642 / 0,515 / 0,839 | cytonucs-baselines | Hugging Face |
| InstanSeg (`instanseg_tissuenet`) | no disponible | no aplica | 0,637 / 0,504 / 0,859 | cytonucs-baselines | Hugging Face |
| StarDist con presupuesto CytoNucs (`sd_e7_tissuenet_*`) | no disponible | no aplica | 0,629 / 0,512 / 0,837 | cytonucs-baselines | Hugging Face |
| Cellpose 3 (`cp_tissuenet`) | no disponible | no aplica | 0,608 / 0,501 / 0,836 | cytonucs-baselines | Hugging Face |
| Cellpose-SAM (`cpsam_tissuenet`) | no disponible | no aplica | 0,597 / 0,513 / 0,853 | cytonucs-baselines | Hugging Face |

En 3D sobre KiTS23, nnU-Net v2 domina claramente en AP de celula (0,919 frente a 0,073-0,262 de los demas) mientras que los metodos de instancias directas obtienen puntuaciones muy bajas en nucleo (0,000-0,014). No se dispone de comparativa con modelos externos al articulo fuera de los pesos originales de StarDist, Cellpose, InstanSeg y nnU-Net.

## Limitaciones y advertencias

- El repositorio contiene baselines, no los modelos CytoNucs propuestos; no debe citarse como el modelo del articulo.
- Rendimiento muy bajo en 3D con KiTS23 para los metodos de instancias: StarDist 3D obtiene 0,000 AP de nucleo y linked JTPR, Cellpose 3D 0,014 y Cellpose-SAM 3D 0,012; solo nnU-Net alcanza cifras utiles.
- Las metricas de HeLaCytoNuc corresponden a un split de test dibujado a mano; los resultados pueden no generalizar al split de CellProfiler ni a otros dominios.
- Ejecuciones en GPU no deterministas bit a bit (seleccion de algoritmos de cuDNN), con diferencias pequenas respecto a las tablas publicadas.
- Los modelos Cellpose 3D de la primera version usaban anisotropia 5 en lugar de 25,7; quien use la revision `03561b7` obtiene pesos distintos a los actuales.
- Licencia `other` con nombre `cytonucs-baselines` y sin terminos detallados en la model card: el uso comercial no esta claro y debe consultarse con el autor antes de produccion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no es un modelo linguistico.
- El repositorio no declara pipeline, idiomas ni parametros agregados; la ausencia de descargas y likes no implica calidad, pero tampoco hay validacion externa publicada.
- Los scripts requieren entornos especificos por metodo (entorno CytoNucs, entorno Cellpose 3, etc.) y datos preparados como en `dataset_prep/`; no hay demos ni API alojada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Podtyazhki1337/cytonucs-baselines
- Modelos CytoNucs: https://huggingface.co/Podtyazhki1337/cytonucs
- Codigo de entrenamiento, ejecucion y evaluacion: https://github.com/podtyazhki1337/Cyto-Nucs-Stardist-2D-3D
- Imagenes y anotaciones de HeLa-MRC-5: https://doi.org/10.6084/m9.figshare.24982227
