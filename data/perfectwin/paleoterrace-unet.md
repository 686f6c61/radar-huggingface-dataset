# PerfectWin/paleoterrace-unet

## Resumen

paleoterrace-unet es un modelo de segmentación semántica basado en U-Net con encoder ResNet-34, desarrollado por el usuario PerfectWin (con código alojado en el repositorio Arkheox/paleoterrace). Resuelve un problema muy específico de geomorfología fluvial: cartografiar automáticamente las formas del relieve de los valles fluviales (llanura de inundación activa T0 y superficies de terrazas T1, T2, etc.) a partir de un modelo digital de elevaciones (DEM) de 30 metros. No es un modelo de lenguaje: es una red convolucional de visión por computador aplicada a datos geoespaciales.

La relevancia del modelo radica en su enfoque de entrenamiento en dos fases: primero se preentrena sobre 1.200 paisajes sintéticos con terrazas de geometría conocida, y después se afina con etiquetas débiles del BRGM (Servicio Geológico Nacional de Francia) sobre doce valles franceses. El modelo opera sobre ventanas de 512 × 512 píxeles con 12 canales derivados del DEM, y la numeración de niveles de terraza se realiza dentro de cada valle a partir de las alturas relativas al cauce, no copiando mapas geológicos.

El repositorio ocupa 0,5 GB e incluye dos pesos (model.pt y model_f.pt) que se promedian en probabilidad para formar un ensemble. La licencia es MIT. El modelo está en fase v0.2 y no tiene descargas ni likes en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventanas de entrada de 512 × 512 píxeles con 12 canales derivados del DEM |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de segmentación geoespacial, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt: model.pt, model_f.pt) |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica con encoder ResNet-34 preentrenado, adaptada para aceptar 12 canales derivados de un DEM de 30 m (presumiblemente elevación, pendiente, curvaturas, índices topográficos y otras variables morfométricas; la model card no detalla la lista exacta). La salida es una segmentación en tres clases: no aluvial, llanura de inundación activa (T0) y superficie de terraza. La numeración de niveles (T1, T2, …) se realiza a posteriori mediante el módulo `paleoterrace.service.pipeline.formsToLevels`, que rastrea las alturas de las superficies a lo largo del perfil longitudinal del río.

El entrenamiento sigue un esquema de preentrenamiento sintético seguido de ajuste fino con etiquetas débiles. Primero se entrena sobre 1.200 paisajes simulados del dataset `PerfectWin/paleoterrace-synthetic-v0.2`, donde las terrazas tienen geometría exactamente conocida. Después se afina sobre etiquetas débiles del BRGM de diez valles franceses (Garonne, Allier, Loire, Rhône, Seine, Meuse, Saône, Somme, Durance, Isère) del dataset `PerfectWin/paleoterrace-france-v0.2`. La versión v0.2-F se entrena sobre doce valles. El conjunto de test son dos valles nunca vistos en entrenamiento: Moselle y Dordogne. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa, lógicamente por no ser un modelo generativo de texto.

## Capacidades

- Segmentación semántica de formas fluviales en tres clases: no aluvial, llanura de inundación activa (T0) y superficie de terraza.
- Numeración automática de niveles de terraza (T1, T2, …) dentro de cada valle mediante seguimiento de alturas relativas al cauce a lo largo del perfil longitudinal.
- Procesamiento de ventanas de 512 × 512 píxeles con 12 canales derivados del DEM de 30 m.
- Ensemble por promedio de probabilidades de dos pesos (model.pt y model_f.pt) para mejorar calibración y exactitud.
- Calibración de probabilidades medida con ECE (Expected Calibration Error) de 0,016 a 0,034 según el peso y el valle.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión geoespacial.
- No mapea paleosuperficies (indicado explícitamente como limitación).

## Casos de uso

- Cartografía geomorfológica automatizada de cuencas fluviales: el modelo procesa un DEM de 30 m y genera mapas de llanura de inundación y terrazas para grandes extensiones, sustituyendo o acelerando la fotointerpretación manual. Es adecuado porque su mIoU en valles no vistos ronda 0,61 y la IoU de llanura aluvial alcanza 0,796 en Dordogne.
- Estudios de evolución del paisaje y terrazas fluviales: la numeración automática de niveles T1, T2, etc. a partir de alturas relativas al cauce permite reconstruir secuencias de incisión y agradación sin depender de mapas geológicos previos.
- Planificación territorial y riesgos de inundación: la clase T0 (llanura de inundación activa) con IoU de 0,604 a 0,619 en Moselle proporciona una capa base para identificar zonas inundables a escala regional.
- Preprocesado para modelos geológicos o hidrológicos: las salidas de segmentación pueden alimentar pipelines de modelización de transporte de sedimentos o de evolución de cauces.
- Investigación en geomorfología cuantitativa: el ensemble con ECE de 0,016 a 0,019 ofrece probabilidades bien calibradas, útiles para análisis de incertidumbre en publicaciones científicas.
- Evaluación comparativa de métodos de extracción de terrazas: el modelo sirve como referencia frente a métodos de umbrales tipo TerEx, con mejoras sustanciales (IoU de terraza 0,283 frente a 0,05 en Moselle).
- Generación de datasets de entrenamiento para otros modelos: las predicciones sobre nuevos valles pueden servir como etiquetas débiles para ampliar la cobertura geográfica.

## Benchmarks y rendimiento

Resultados en el valle de Moselle (7,65 millones de celdas etiquetadas, 3 clases):

| Metodo | IoU T0 | IoU terraza | mIoU | IoU aluvial | ECE |
|---|---|---|---|---|---|
| Umbrales (tipo TerEx, ajustado en Garonne + Allier) | 0,393 | 0,05 | — | 0,248 | — |
| v0.1 (8 canales, numeros de nivel BRGM) | 0,504 | 0,170 | 0,537 | 0,507 | 0,047 |
| v0.2-A (12 canales, numeros de nivel BRGM) | 0,522 | 0,214 | 0,555 | 0,500 | 0,040 |
| v0.2-E (preentrenamiento sintetico, objetivo landform, 512, dos valles) | 0,547 | 0,206 | 0,563 | 0,536 | 0,036 |
| v0.2-F (doce valles, objetivo landform, 512) | 0,607 | 0,285 | 0,613 | 0,585 | 0,030 |
| v0.2-G (model.pt: preentrenamiento sintetico + doce valles) | 0,604 | 0,283 | 0,612 | 0,594 | 0,016 |

Segundo valle de test (Dordogne, nunca visto): IoU de terraza 0,552 (F: 0,539; umbrales: 0,19), IoU aluvial 0,796, ECE 0,031. El preentrenamiento sintético no cambia la exactitud pero reduce a la mitad el error de calibración.

Validación con bloques retenidos de 8 km (3 clases): mIoU de 0,63 a 0,88 en los diez valles de entrenamiento.

Ensemble (promedio de G y F, una orientación): Moselle T0 0,619, terraza 0,277, aluvial 0,592, ECE 0,019; Dordogne terraza 0,557, aluvial 0,802, ECE 0,034. El ensemble supera a cada miembro en todas las métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repositorio (0,5 GB) y la arquitectura U-Net ResNet-34 con ventanas de 512 × 512, es probable que quepa en GPUs consumer de 8 GB o menos, pero no se confirma.
- GPU recomendadas: no disponibles. Dado el tamaño moderado del modelo, una RTX 3090 o RTX 4090 sería suficiente para inferencia por lotes; una A100 o H100 permitiría procesar grandes extensiones de DEM con mayor throughput.
- Cabe en GPU consumer: probablemente sí (el repositorio ocupa 0,5 GB), pero no se especifica.
- Opciones de despliegue: el código está en https://github.com/Arkheox/paleoterrace y usa PyTorch; los pesos se cargan con `paleoterrace.service.pipeline.loadEnsemble`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento (IoU terraza) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| paleoterrace-unet v0.2-G | U-Net ResNet-34, segmentacion DEM | no disponible | 512 × 512 px, 12 canales | 0,283 (Moselle), 0,552 (Dordogne) | MIT | Hugging Face |
| Metodo de umbrales tipo TerEx | Reglas sobre derivadas del DEM | no aplica | no aplica | 0,05 (Moselle), 0,19 (Dordogne) | no disponible | Referencia metodologica |
| v0.1 paleoterrace | U-Net, 8 canales | no disponible | 512 × 512 px, 8 canales | 0,170 (Moselle) | MIT | Hugging Face (misma familia) |

No se dispone de información sobre otros modelos comparables de segmentación de terrazas fluviales con DEM en la información proporcionada.

## Limitaciones y advertencias

- Las terrazas altas y muy disectadas de un valle no visto se siguen perdiendo con frecuencia: la IoU de terraza oscila entre 0,29 y 0,54 en valles nuevos.
- El DEM de entrada es Copernicus GLO-30, que es un modelo de superficie: los bosques y edificios introducen ruido en la elevación y pueden distorsionar la detección de terrazas.
- Las paleosuperficies no están mapeadas todavía (limitación explícita del autor).
- Las etiquetas de entrenamiento son débiles (procedentes del BRGM), lo que puede introducir sesgos sistemáticos en la definición de clases.
- El modelo está entrenado con valles franceses; su generalización a otras regiones geográficas no está validada.
- La numeración de niveles de terraza depende del seguimiento del perfil longitudinal y puede fallar en valles con geometría atípica.
- Riesgo de alucinación en el sentido de falsos positivos de terraza en zonas con relieve similar pero origen no fluvial; no se cuantifica en la model card.
- Licencia MIT permite uso comercial, pero el modelo no está validado para aplicaciones críticas de seguridad (por ejemplo, cartografía oficial de riesgos de inundación) sin revisión experta.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/PerfectWin/paleoterrace-unet
- Código: https://github.com/Arkheox/paleoterrace
- Dataset sintético: https://huggingface.co/datasets/PerfectWin/paleoterrace-synthetic-v0.2
- Dataset de valles franceses: https://huggingface.co/datasets/PerfectWin/paleoterrace-france-v0.2
- Dataset de valles franceses (versión anterior): https://huggingface.co/datasets/PerfectWin/paleoterrace-france
