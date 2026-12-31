# wq2012/ribline-scf-pass2-autocontext

## Resumen

`ribline-scf-pass2-autocontext` es un paquete de checkpoints del modelo baseline **2-Pass Auto-Context Semantic Context Forest (SCF)** para la librería `ribline` (v0.3.2), una herramienta de extracción de líneas centrales (centerlines) y etiquetado de costillas en TC torácicos 3D. Lo publica el usuario `wq2012` en Hugging Face y acompaña al artículo *Hybrid Context Forests and Bilateral Viterbi Matching for 3D Rib Centerline Tracing in CT* (arXiv:2610.16047).

No es un modelo de lenguaje: es un modelo clásico de visión por computador basado en *random forests* (implementados con `scikit-learn` y serializados en formato `joblib`) que opera sobre vóxeles de TC. El paquete incluye dos bosques (Pass-1 de apariencia y Pass-2 de auto-contexto), un atlas estadístico de 24 costillas ajustado sobre 47 escaneos y una batería de informes de evaluación.

Su relevancia es metodológica: se distribuye como **baseline de ablación** para aislar la contribución de las coordenadas torácicas canónicas explícitas del modelo principal. Sus métricas son sensiblemente peores que las de las variantes anatómicas del mismo proyecto (LCD de 9,36 mm frente a 2,88 mm), por lo que su interés es reproducir el artículo y servir de punto de comparación, no el despliegue clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Semantic Context Forest (auto-contexto en 2 pasadas, *random forests* de clasificación sobre características de vóxel); no es una red neuronal |
| Parametros totales | No disponible como número de parámetros; Pass-1: 120 árboles de profundidad ilimitada, 228 características; Pass-2: 100 árboles de profundidad ilimitada, 306 características |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de características de hasta +/-80 mm (+/-40 vóxeles) en la pasada 2 |
| Tipos de cuantizacion | No aplica; árboles de decisión serializados (sin cuantización de pesos) |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`rib_forest_pass1.joblib`, `rib_forest_pass2.joblib`, `rib_atlas.joblib`) + JSON de configuración de características; serializados con `scikit-learn==1.8.0`, Python >= 3.11 |

Datos adicionales del repositorio: tamaño de 0,4 GB, librería `ribline`, etiquetas `medical-imaging`, `ct`, `3d-centerline-extraction`, `rib-labeling`, `semantic-context-forest`, `auto-context`, `computer-vision`, `arxiv:2610.16047`; métricas declaradas: `chamfer_distance`, `cldice`, `accuracy`.

## Arquitectura y entrenamiento

El componente **Pass-1** (`rib_forest_pass1.joblib`) es un bosque de 120 árboles entrenados sobre 228 características por vóxel: intensidad cruda, 27 características de derivadas gaussianas multiescala con `sigma` en {1,0, 2,0, 4,0} mm y 200 pares RSID (*random shift intensity difference*) con desplazamientos en `[-20, +20]^3` vóxeles (+/-40 mm). El entrenamiento emplea aumento aleatorio de rotaciones rígidas.

El componente **Pass-2** (`rib_forest_pass2.joblib`) es un bosque de 100 árboles sobre 306 características: reutiliza las 228 características de imagen de la pasada 1, añade 28 características diferenciales multiescala del mapa de probabilidad producido por la pasada 1 y 50 diferencias de probabilidad a largo alcance con desplazamientos aleatorios en `[-40, +40]^3` vóxeles (+/-80 mm). Es decir, el auto-contexto incorpora la predicción de la primera pasada como entrada de la segunda, siguiendo Wang et al. (MICCAI MCV 2013). La model card advierte de un detalle importante: el bosque Pass-2 liberado se entrenó sobre mapas de probabilidad generados por una instantánea anterior del bosque Pass-1 (`experiments/full_v4`) y se conserva estrictamente como baseline de ablación, no como par entrenado de forma coherente.

El paquete incluye además `rib_atlas.joblib`, un atlas estadístico de forma y topología de 24 costillas ajustado sobre los 47 escaneos de entrenamiento. Todos los modelos se entrenaron con los **47 escaneos anotados (1.116 costillas)** del benchmark de TC torácico Siemens Corporate Research (SCR) con grosor de corte de 2 mm (`split.json`), y se evaluaron sobre los 12 escaneos de evaluación (286 costillas tras una corrección documentada de verdad fundamental en `RIB_007`) más validación cruzada de 5 pliegues sobre 59 escaneos (1.402 costillas).

## Capacidades

- Predicción por vóxel de probabilidad de pertenecer a una costilla en TC torácico 3D (mapa de probabilidad de la pasada 1 y refinamiento en la pasada 2).
- Extracción de líneas centrales 3D de costillas mediante el pipeline `ribline` (incluye la etapa Stage 3 del proyecto, con emparejamiento bilateral de Viterbi según el artículo).
- Etiquetado anatómico de las 24 costillas (`R01..R12`, `L01..L12`) combinando los mapas de probabilidad con el atlas estadístico de 24 costillas.
- Integración con la librería `ribline` mediante `load_pretrained_models(..., load_unet=False)`: no requiere PyTorch ni GPU.
- Capacidad de procesamiento CPU-only (el baseline se enmarca en el subconjunto de métodos sin red neuronal; la variante anatómica del proyecto se describe explícitamente como CPU-only).
- No soporta generación de texto, razonamiento, código, matemáticas, visión natural, *tool calling*, agentes ni capacidades multilingües.
- Supervisión de evaluación: informes de métricas listos para usar (`benchmark_val12_fixed_gt.json`, `benchmark_val12_original_gt.json`, `benchmark_gt_original_excl_rib007_R07.json`, `benchmark_noSko.json`, `benchmark_train47.json`, `benchmark_cv5.json`, `polar_stats_all59.json`, `gt_fix_log.json`).

## Casos de uso

- **Reproducción de ablaciones académicas**: usar los dos bosques y el atlas tal como se distribuyen para reconstruir la fila "2-Pass Auto-Context SCF Baseline + Stage 3" de la Tabla 2 del artículo y verificar la brecha (LCD de 9,36 mm frente a 2,88 mm) contra la variante anatómica; es el uso previsto de este repositorio.
- **Punto de partida para modelos de centerline en TC** (por ejemplo, TC de tórax con reconstrucciones de 2 mm y campo de visión similar al SCR): el pipeline `ribline` permite cargar los bosques con `load_pretrained_models("wq2012/ribline-scf-pass2-autocontext", load_unet=False)` y ejecutar el trazado sin necesidad de PyTorch ni GPU.
- **Procesamiento en entornos sin GPU** (estaciones de adquisición, servidores de imagen médica con CPU): al ser *random forests* serializados en `joblib`, la inferencia no depende de CUDA y el paquete completo ocupa 0,4 GB.
- **Investigación sobre auto-contexto en imágenes médicas 3D**: las dos pasadas (228 características de apariencia y 306 características con contexto de 80 mm) son un banco de pruebas reproducible para estudiar el efecto del contexto a largo alcance en segmentación de estructuras tubulares.
- **Generación de etiquetas preliminares para curación**: con 71,0 % de precisión de etiquetado simétrico y 78,0 % de *recall*, los resultados pueden servir como propuesta inicial que un revisor corrija en conjuntos pequeños, no como lectura automática.
- **Pruebas de integración y regresión de software**: el repositorio publica informes de benchmark estables (`benchmark_val12_fixed_gt.json`, `benchmark_cv5.json`) que permiten comprobar que cambios en `ribline` no alteran las métricas del baseline.
- **Docencia y formación en pipelines clásicos de visión médica**: comparar un método clásico de bosques con redes 3D (U-Net) dentro del mismo benchmark y las mismas métricas (LCD, UCD, clDice, exactitud de etiquetado).

## Benchmarks y rendimiento

Evaluación sobre los 12 escaneos de validación (286 costillas de verdad fundamental corregida), según `benchmark_val12_fixed_gt.json`. LCD: distancia de Chamfer etiquetada en mm (una costilla sin curva predicha de su etiqueta recibe una penalización de 50 mm). Exactitud simétrica a 10 mm: exige predicción de la misma etiqueta con `d_p2g <= 10 mm` y `d_g2p <= 10 mm` y que la costilla real sea la más cercana a esa predicción.

| Método | LCD (mm) | IC 95 % | UCD (mm) | clDice 3 / 4 mm | Exactitud total | Exactitud 1.ª | Exactitud 2-11 | Exactitud 12.ª | Recall | Precisión (FP) | NLD |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RF Pass-1 + Z-sort | 14,10 +/- 11,10 | [7,96; 20,46] | 3,31 | 0,548 / 0,606 | 64,3 % | 79,2 % | 62,9 % | 63,6 % | 91,3 % | 95,5 % (13) | 0,264 |
| SCF Pass-2 + Z-sort | 21,30 +/- 13,33 | [13,79; 28,67] | 4,16 | 0,416 / 0,452 | 43,0 % | 45,8 % | 44,2 % | 27,3 % | 76,2 % | 100,0 % (0) | 0,254 |
| **SCF Pass-2 + Stage 3 (este paquete)** | **9,36 +/- 10,57** | [4,24; 16,19] | 3,73 | 0,683 / 0,720 | **71,0 %** | 54,2 % | 73,8 % | 59,1 % | 78,0 % | 99,6 % (1) | 0,226 |
| Anatomical SCF + Stage 3 | 2,88 +/- 1,32 | [2,23; 3,73] | 2,41 | 0,845 / 0,915 | 95,1 % | 91,7 % | 95,0 % | 100,0 % | 95,1 % | 99,7 % (1) | 0,088 |
| 3D U-Net + Z-sort | 7,57 +/- 7,43 | [3,97; 12,17] | 2,75 | 0,710 / 0,813 | 83,6 % | 70,8 % | 86,7 % | 63,6 % | 92,0 % | 100,0 % (0) | 0,147 |
| 3D U-Net + Stage 3 | 3,40 +/- 1,99 | [2,42; 4,64] | 2,30 | 0,835 / 0,902 | 92,0 % | dato no disponible | dato no disponible | dato no disponible | dato no disponible | dato no disponible | dato no disponible |

Resumen comparativo de la model card (12 escaneos y validación cruzada de 5 pliegues):

| Variante | 12 escaneos LCD (mm) | 12 escaneos exactitud | 5 pliegues LCD (mm) | 5 pliegues exactitud |
|---|---|---|---|---|
| Hybrid SCF + 3D U-Net + Stage 3 (suite completa) | 2,05 +/- 0,48 | 97,2 % | 3,64 +/- 3,90 | 91,8 % |
| Anatomically Anchored SCF + Stage 3 (solo CPU) | 2,88 +/- 1,32 | 95,1 % | 5,28 +/- 4,62 | 86,9 % |
| Lightweight 3D U-Net + Stage 3 | 3,40 +/- 1,99 | 92,0 % | 7,44 +/- 8,93 | 78,2 % |
| **2-Pass Auto-Context SCF Baseline + Stage 3 (este paquete)** | 9,36 +/- 10,57 | 71,0 % | -- | -- |

No hay resultados de validación cruzada de 5 pliegues publicados para esta variante en la información disponible. Obsérvese que la pasada 2 empeora de forma clara a la pasada 1 cuando se combina con el ordenamiento Z-sort (LCD de 21,30 mm frente a 14,10 mm), pero la combinación de la pasada 2 con Stage 3 sí supera a la pasada 1 en el resto de métricas de la tabla anterior.

## Requisitos de hardware

- **VRAM**: no aplica; los modelos son bosques de decisión serializados en `joblib` y la librería `ribline` no requiere PyTorch. La inferencia se ejecuta en CPU.
- **GPU recomendadas**: ninguna; no se requiere GPU. En el repositorio del proyecto, la variante anatómica equivalente se etiqueta explícitamente como CPU-only.
- **GPU de consumo**: irrelevante para este modelo; cabe en cualquier equipo que pueda cargar 0,4 GB en disco y la memoria necesaria para los árboles y los volúmenes de TC.
- **Memoria RAM**: no disponible de forma explícita; el coste lo domina el volumen de TC 3D y los mapas de probabilidad intermedios, no los pesos del modelo.
- **Opciones de despliegue**: `pip install ribline` y carga mediante `load_pretrained_models("wq2012/ribline-scf-pass2-autocontext", load_unet=False)`. Requiere Python >= 3.11 y `scikit-learn==1.8.0` para deserializar los `.joblib`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, y no tiene sentido: no son pesos de red neuronal.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa dentro del mismo proyecto `ribline`, todos evaluados con el mismo protocolo en los 12 escaneos de validación (286 costillas):

| Variante | Arquitectura | LCD val12 (mm) | Exactitud val12 | LCD CV5 (mm) | Exactitud CV5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `ribline-scf-pass2-autocontext` (este) | 2-Pass Auto-Context SCF (bosques) + Stage 3 | 9,36 +/- 10,57 | 71,0 % | no disponible | no disponible | MIT | HF, CPU-only |
| `ribline-anatomical-scf` | SCF con anclaje anatómico + Stage 3 | 2,88 +/- 1,32 | 95,1 % | 5,28 +/- 4,62 | 86,9 % | MIT | HF, CPU-only |
| `ribline-3d-unet` | 3D U-Net ligera + Stage 3 | 3,40 +/- 1,99 | 92,0 % | 7,44 +/- 8,93 | 78,2 % | MIT | HF, requiere red neuronal |
| `ribline-3d-ct-centerline` | SCF híbrido + 3D U-Net + Stage 3 | 2,05 +/- 0,48 | 97,2 % | 3,64 +/- 3,90 | 91,8 % | MIT | HF, suite completa |

Frente a alternativas externas de trazado de costillas en TC, no se han proporcionado datos comparables en la información disponible.

## Limitaciones y advertencias

- **Baseline de ablación, no un modelo de producción**: la propia model card lo describe como baseline para aislar la contribución de las coordenadas torácicas canónicas; su LCD de 9,36 mm (frente a 2,05 mm de la suite completa) y su exactitud de 71,0 % desaconsejan su uso asistencial.
- **Desalineación entre pasadas**: el bosque Pass-2 liberado se entrenó con mapas de probabilidad generados por una instantánea anterior del bosque Pass-1 (`experiments/full_v4`). La combinación publicada no es un par entrenado conjuntamente, lo que puede degradar el rendimiento respecto al descrito en el artículo.
- **La pasada 2 no siempre mejora a la pasada 1**: con ordenamiento Z-sort, SCF Pass-2 obtiene peor LCD (21,30 mm frente a 14,10 mm) y peor exactitud (43,0 % frente a 64,3 %) que el bosque Pass-1.
- **Dependencia de versión**: los `.joblib` se serializaron con `scikit-learn==1.8.0` y Python >= 3.11; versiones distintas pueden producir errores de deserialización o comportamientos no garantizados.
- **Dominio restringido**: entrenado con los 47 escaneos del benchmark SCR de 2 mm de grosor de corte. El rendimiento fuera de ese dominio (otros grosores, protocolos de contraste, campos de visión, fabricantes) no está validado.
- **Riesgo de omitir costillas**: el protocolo penaliza con 50 mm una costilla real sin curva predicha de su etiqueta; el *recall* de 78,0 % implica que más de una de cada cinco costillas no se recupera correctamente.
- **Dependencia de verdad fundamental imperfecta**: se documenta una corrección de verdad fundamental en `RIB_007` (`gt_fix_log.json`); los informes se publican con y sin esa corrección precisamente porque los resultados varían según la referencia usada.
- **Ausencia de métricas de validación cruzada para esta variante**: no hay cifras de 5 pliegues publicadas, por lo que la estabilidad fuera de la partición de 12 escaneos no está cuantificada en la información disponible.
- **Licencia MIT**: permisiva para uso comercial y derivados, sin restricciones específicas de uso médico, pero el software no sustituye la validación regulatoria ni el criterio clínico.
- **Sin soporte lingüístico ni generativo**: cualquier expectativa de uso como modelo de lenguaje, agente o asistente conversacional es inaplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wq2012/ribline-scf-pass2-autocontext
- Repositorio de código `ribline`: https://github.com/wq2012/ribline
- Artículo (arXiv): https://arxiv.org/abs/2610.16047
- PDF del artículo: https://arxiv.org/pdf/2610.16047
- Variante suite completa: https://huggingface.co/wq2012/ribline-3d-ct-centerline
- Variante anatómica CPU-only: https://huggingface.co/wq2012/ribline-anatomical-scf
- Variante 3D U-Net ligera: https://huggingface.co/wq2012/ribline-3d-unet
