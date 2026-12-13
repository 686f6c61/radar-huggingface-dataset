# wq2012/ribline-3d-ct-centerline

## Resumen

ribline-3d-ct-centerline es un conjunto de checkpoints preentrenados para la librería ribline (v0.3.0), un pipeline híbrido de aprendizaje automático y topología deformable para la extracción automática de líneas centrales (centerlines) de costillas y su numeración anatómica (R01..R12, L01..L12) en tomografías computarizadas (CT) de tórax. Lo desarrolla wq2012 y se describe en el artículo "Hybrid Context Forests and Bilateral Viterbi Matching for 3D Rib Centerline Tracing in CT" (arXiv:2610.16047).

No es un modelo de lenguaje: es un conjunto de artefactos de visión por computador médica que combina bosques de contexto semántico (Semantic Context Forests, SCF), una U-Net 3D ligera y un atlas estadístico de caja torácica de 24 costillas. Resuelve el problema de trazar y etiquetar costillas de forma automática y anatómicamente consistente en CT torácico, una tarea relevante para planificación quirúrgica, análisis de fracturas y cuantificación de morfología costal.

El paquete incluye tres bosques (Pass-1, Pass-2 auto-contexto y anclaje anatómico), un checkpoint de U-Net 3D de 339.889 parámetros y un atlas estadístico. Todos los modelos se entrenaron con los 47 escaneos anotados (1.116 costillas) del benchmark SCR de CT torácico a 2 mm y se evaluaron sobre 12 escaneos (286 costillas tras la corrección documentada de ground truth). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Semantic Context Forests (random forests con features de contexto) + U-Net 3D de 3 niveles + atlas estadístico de 24 costillas + etapa de etiquetado/refinamiento (Stage 3) |
| Parametros totales | U-Net 3D: 339.889 parámetros; bosques: 120 árboles (Pass-1), 100 árboles (Pass-2), 150 árboles con profundidad máxima 24 (anatómico); el resto de componentes son estadísticos (atlas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa parches de 64^3 vóxeles) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch `.pth` y `.joblib`; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.joblib` (bosques y atlas) y `.pth` (U-Net 3D, PyTorch) |

## Arquitectura y entrenamiento

El pipeline combina tres bosques de contexto semántico con una U-Net 3D y un atlas estadístico. El bosque Pass-1 usa 120 árboles y 228 features: intensidad cruda, 27 features de derivadas gaussianas multiescala (sigma 1/2/4 mm: suavizado, magnitud del gradiente, 6 segundas derivadas, laplaciano) y 200 pares RSID con desplazamientos en [-20, 20] vóxeles (±40 mm). El bosque Pass-2 de auto-contexto usa 100 árboles y 306 features (las 228 de Pass-1 más 28 features multiescala del mapa de probabilidad de Pass-1 y 50 diferencias de probabilidad con desplazamiento aleatorio en [-40, 40] vóxeles). El bosque anclado anatómicamente usa 150 árboles con profundidad máxima 24 y 286 features: 28 features diferenciales estandarizadas en HU, un proxy de tubularidad por curvatura diagonal por escala (sin descomposición eigen de Hessiano ni filtro Frangi), coordenadas canónicas |u|, u, v, w, distancia al pulmón y 250 pares RSID en [-12, 12] vóxeles.

La U-Net 3D es una red simple de 3 niveles (16 → 32 → 64 canales, bloques Conv-GroupNorm-ReLU x2 por nivel, sin bloques residuales) con 339.889 parámetros. La entrada es el z-score por volumen de las intensidades crudas almacenadas, en parches de 64^3. Se entrenó con pérdida 0,5 soft-Dice + 0,5 BCE, Adam a 1e-3, batch 2, 8 parches por escaneo por época, 20 épocas y sin aumento de datos. El atlas estadístico contiene curvas canónicas medias (80 puntos por costilla), media y desviación típica de un descriptor de 5 dimensiones, estadísticas de espaciado intercostal y una nube de 15.000 puntos de corrección de inclinación; se reproduce exactamente con `python -m ribline.scripts.build_atlas` sobre los 47 escaneos de entrenamiento. El etiquetado y refinamiento final (Stage 3) emplea emparejamiento Viterbi bilateral según el artículo. No se documenta RLHF/DPO (no aplica).

## Capacidades

- Extracción de líneas centrales 3D de costillas en CT torácico.
- Etiquetado anatómico automático de costillas (R01..R12, L01..L12).
- Segmentación de estructuras tubulares mediante U-Net 3D sobre parches de 64^3.
- Modelado estadístico de la caja torácica mediante atlas de 24 costillas con corrección de inclinación.
- Emparejamiento Viterbi bilateral para trazado consistente de centerlines.
- Procesamiento en CPU posible con la variante anatómica (CPU-only según la tabla de variantes).
- Métricas de evaluación integradas: Chamfer distance etiquetada (LCD), clDice etiquetada, accuracy, recall y precision.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Planificación quirúrgica torácica: el pipeline traza y numera automáticamente las costillas para que el cirujano disponga de referencias anatómicas consistentes antes de una resección o fijación.
- Análisis de fracturas costales: la extracción de centerlines y el etiquetado permiten localizar fracturas por costilla concreta (por ejemplo R07) y cuantificar desplazamientos.
- Cuantificación de morfología costal: el atlas estadístico y las curvas canónicas permiten medir desviaciones de forma respecto a la media poblacional en estudios longitudinales.
- Investigación en imagen médica: los checkpoints y los informes de benchmark (benchmark_val12_fixed_gt.json, benchmark_cv5.json) sirven como línea base reproducible para comparar nuevos métodos de trazado de costillas.
- Automatización de pipelines de radiología: integración en flujos que reciben CT a 2 mm y necesitan generar estructuras costales etiquetadas para sistemas de visualización o PACS.
- Docencia y validación de algoritmos: la variante CPU-only (ribline-anatomical-scf) permite reproducir resultados sin GPU, útil en entornos académicos con recursos limitados.
- Control de calidad de segmentaciones: las métricas LCD y clDice integradas permiten auditar la calidad de trazados frente a ground truth en conjuntos propios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 12 escaneos de evaluación (286 costillas tras corrección de ground truth) y validación cruzada de 5 folds sobre 59 escaneos:

| Variante | LCD 12 escaneos (mm) | Accuracy 12 escaneos (%) | LCD CV 5-fold (mm) | Accuracy CV 5-fold (%) |
|---|---|---|---|---|
| Híbrida SCF + 3D U-Net + Stage 3 (suite completa) | 2,05 ± 0,48 | 97,2 | 3,64 ± 3,90 | 91,8 |
| SCF anclado anatómicamente + Stage 3 (CPU-only) | 2,88 ± 1,32 | 95,1 | 5,28 ± 4,62 | 86,9 |
| U-Net 3D ligera + Stage 3 | 3,40 ± 1,99 | 92,0 | 7,44 ± 8,93 | 78,2 |
| SCF auto-contexto de 2 pasadas + Stage 3 (línea base) | 9,36 ± 10,57 | 71,0 | No disponible | No disponible |

Advertencia del autor: las constantes del código de etiquetado/refinamiento de Stage 3 se ajustaron inspeccionando métricas sobre estos mismos 12 escaneos, por lo que las cifras de ese conjunto no son una estimación limpia de generalización; la validación cruzada de 5 folds es la referencia más conservadora.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la U-Net 3D tiene solo 339.889 parámetros y procesa parches de 64^3, por lo que su huella es muy reducida.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU consumer moderna es suficiente para la U-Net. La variante anatómica está documentada como CPU-only.
- Cabe en GPU consumer: sí, con margen amplio, dado el reducido número de parámetros de la red y el uso de bosques basados en CPU (joblib/scikit-learn).
- Opciones de despliegue: la librería ribline (v0.3.0) sobre PyTorch para la U-Net y joblib para los bosques y el atlas; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | LCD 12 escaneos (mm) | Accuracy (%) | Licencia |
|---|---|---|---|---|---|
| ribline-3d-ct-centerline (suite completa) | 339.889 (U-Net) + bosques | Parches 64^3 | 2,05 ± 0,48 | 97,2 | MIT |
| ribline-anatomical-scf (CPU-only) | Bosques (150 árboles) | Vóxeles con features anatómicas | 2,88 ± 1,32 | 95,1 | MIT |
| ribline-3d-unet | 339.889 | Parches 64^3 | 3,40 ± 1,99 | 92,0 | MIT |
| ribline-scf-pass2-autocontext | Bosques (100 árboles) | Vóxeles con contexto | 9,36 ± 10,57 | 71,0 | MIT |

Las tres alternativas son variantes del mismo autor dentro de la colección ribline; no se dispone de comparación con métodos externos en la información proporcionada.

## Limitaciones y advertencias

- Las constantes de Stage 3 se ajustaron sobre los 12 escaneos de evaluación, por lo que las métricas de ese conjunto están sesgadas al alza; usar la validación cruzada de 5 folds como referencia.
- Entrenado únicamente con 47 escaneos del benchmark SCR a 2 mm; la generalización a otros protocolos de adquisición, grosores de corte o equipos no está validada.
- El modelo es específico de CT torácico para costillas; no debe aplicarse a otras anatomías ni modalidades sin reentrenamiento.
- Riesgo de fallo en costillas con fracturas severas, implantes metálicos o artefactos que alteren la intensidad y la geometría esperada por el atlas.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni tool calling.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías clínicas; no debe usarse como dispositivo médico sin validación regulatoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; conviene verificar la reproducibilidad de los checkpoints frente a la revisión documentada (reemplazo de `rib_unet_3d.pth` por el checkpoint de época 20).

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ribline-3d-ct-centerline
- Colección ribline en Hugging Face: https://huggingface.co/collections/wq2012/ribline
- Repositorio GitHub: https://github.com/wq2012/ribline
- Artículo arXiv: https://arxiv.org/abs/2610.16047
- PDF del artículo: https://arxiv.org/pdf/2610.16047
- Variante anatómica CPU-only: https://huggingface.co/wq2012/ribline-anatomical-scf
- Variante U-Net 3D: https://huggingface.co/wq2012/ribline-3d-unet
- Variante SCF auto-contexto: https://huggingface.co/wq2012/ribline-scf-pass2-autocontext
