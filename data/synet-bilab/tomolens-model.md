# SynET-Bilab/tomolens-model

## Resumen
TomoLens Models es un conjunto de paquetes de modelos desarrollado por SynET-Bilab para tareas de segmentación y análisis sobre volúmenes de criotomografía electrónica (cryo-ET), integrados en el ecosistema TomoLens / SynapseSeg. No es un modelo de lenguaje: agrupa modelos de visión 3D orientados a la detección y segmentación de estructuras celulares en tomogramas, incluyendo sinapsis, amiloide, retículo endoplásmico, mitocondrias, hendidura sináptica, vesículas, ribosomas, TRiC y gránulos. El repositorio ocupa 3,3 GB y combina modelos multihead, modelos derivados de nnInteractive y modelos de preprocesado (IsoNet1 en formato ONNX e IsoNet2 en checkpoint PyTorch).

La relevancia del paquete reside en su cobertura de flujos completos de cryo-ET: preprocesado (deconvolución, denoising), segmentación de instancias guiada por prompts y clasificación multi-cabeza según escena (sinapsis o amiloide) y preparación de la muestra (célula intacta o FIB). Cada paquete incluye su propia configuración de inferencia, definiciones de etiquetas y sumas de verificación, y requiere su runtime documentado; no se ofrece un pipeline genérico de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multihead (escenas sinapsis y amiloide) y modelos de segmentación derivados de nnInteractive; preprocesado IsoNet1 / IsoNet2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen/volumen; entrada definida por tamaño de cubo y voxel) |
| Tipos de cuantizacion | no disponible; formatos nativos ONNX y PyTorch checkpoint |
| Idiomas soportados | no disponible (modelos sin modalidad de texto) |
| Licencia | tomolens-per-model-licenses: CC BY-NC 4.0 para bundles multihead e IsoNet; CC BY-NC-SA 4.0 para modelos nnInteractive |
| Formato de pesos | ONNX (IsoNet1), PyTorch checkpoint (IsoNet2), pesos de bundles multihead y nnInteractive |

## Arquitectura y entrenamiento
El paquete se organiza por familias. Los modelos "multihead" procesan tomogramas para segmentar estructuras según escena y preparación: "Multihead — Synapse / Intact Cell" (escena sinapsis, preparación célula intacta, preprocesado IsoNet1), "Multihead — Synapse / FIB (FIB7)" (escena sinapsis, preparación FIB) y "Amyloid FIB model" (escena amiloide, preparación FIB). Los modelos nnInteractive son modelos de segmentación interactiva por prompts derivados de nnInteractive, con resoluciones fijas: RoI de sinapsis a 68,57 Å/voxel con prompts de puntos y cajas 2D; volumen de ER y mitocondrias a 12,18 Å/voxel con puntos, cajas 2D, garabatos y lazo; hendidura sináptica a 17,14 Å/voxel; partículas (ribosoma, TRiC, gránulo) a 12,18 Å/voxel; y membrana de vesícula ("shell only") a 17,14 Å/voxel.

La familia de preprocesado incluye IsoNet1, recomendado tras deconvolución para voxel >15 Å/voxel o grosor >200 nm, e IsoNet2 (isonet2-n2n, unet-large, cube size 128) para voxel 12,18 Å/voxel. No se han publicado en la información disponible el número de parámetros, los datos de entrenamiento, los volúmenes de tomogramas ni si se emplearon técnicas de ajuste supervisado específicas más allá de los métodos referenciados (IsoNet, nnInteractive).

## Capacidades
- Segmentación multi-cabeza de sinapsis y amiloide en tomogramas cryo-ET con distinción por preparación (célula intacta / FIB).
- Segmentación interactiva por prompts: puntos y cajas 2D en todos los modelos nnInteractive; garabatos y lazo en el modelo de volumen (ER/mitocondrias) y el de partículas.
- Segmentación de instancias de partículas: ribosomas, TRiC y gránulos a 12,18 Å/voxel.
- Segmentación de hendidura sináptica (17,14 Å/voxel) y de membrana de vesícula ("shell only").
- Preprocesado de tomogramas: deconvolución + IsoNet1 para voxel >15 Å/voxel o grosor >200 nm; IsoNet2 (n2n, unet-large) a 12,18 Å/voxel.
- No es un modelo de lenguaje: no ofrece tool calling, agentes, razonamiento textual ni capacidades multilingües.

## Casos de uso
- Detección automática de sinapsis en datasets de célula intacta: aplicar el bundle multihead Synapse / Intact Cell tras preprocesado IsoNet1 para obtener máscaras de sinapsis en volumen completo.
- Análisis de placas amiloides en muestras FIB: el modelo Amyloid FIB facilita la cuantificación de agregados amiloides en tomogramas de secciones FIB sin anotación manual densa.
- Anotación asistida de retículo endoplásmico y mitocondrias: usar el modelo de volumen nnInteractive con puntos, garabatos o lazo a 12,18 Å/voxel para refinar instancias en regiones de interés.
- Segmentación rápida de regiones sinápticas de bajo coste: el modelo RoI a 68,57 Å/voxel con puntos o cajas 2D permite preseleccionar subvolúmenes antes de análisis de mayor resolución.
- Cuantificación de partículas (ribosomas, TRiC, gránulos): el modelo de partículas segmenta instancias individuales como paso previo a conteo o clasificación de subpoblaciones.
- Análisis de hendidura sináptica y vesículas: los modelos de hendidura (17,14 Å/voxel) y de membrana de vesícula permiten medir geometría sináptica y distribución de vesículas.
- Pipeline de preprocesado estandarizado: IsoNet1 (ONNX) o IsoNet2 según resolución del tomograma, antes de pasar a los modelos de segmentación.
- Integración en flujos de anotación de laboratorio: combinar los modelos multihead con nnInteractive para generar datasets etiquetados reproducibles con checksums y licencias por bundle.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repo completo ocupa 3,3 GB, lo que sugiere requisitos modestos para cada bundle individual, pero no se documentan cifras de inferencia.
- GPU recomendadas: no disponible. Al requerir runtime documentado y trabajar con volúmenes 3D, se espera uso de GPU con memoria suficiente para el tamaño de cubo configurado (IsoNet2 usa cube size 128), pero no hay especificación oficial.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Despliegue: runtime propio documentado en cada bundle; IsoNet1 en ONNX (compatible con runtimes ONNX) e IsoNet2 en PyTorch checkpoint; no se ofrece pipeline de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Entrada / prompts | Licencia | Notas |
|---|---|---|---|---|
| TomoLens Models (SynET-Bilab) | Segmentación cryo-ET (multihead + nnInteractive) | Volúmenes 3D; puntos, cajas 2D, garabatos, lazo | CC BY-NC 4.0 / CC BY-NC-SA 4.0 | Paquete multi-bundle con preprocesado incluido |
| IsoNet | Preprocesado / reconstrucción cryo-ET | Tomogramas | no disponible en esta ficha | Referenciado como dependencia de preprocesado; TomoLens incluye IsoNet1 e IsoNet2 |
| nnInteractive | Segmentación interactiva 3D | Puntos, cajas 2D, garabatos, lazo | CC BY-NC-SA 4.0 (licencia original referenciada) | Base de los modelos interactivos de TomoLens |
| Otros pipelines de segmentación cryo-ET genéricos | Segmentación de estructuras | variable | variable | No disponibles como comparación directa en la información proporcionada |

## Limitaciones y advertencias
- Licencias no comerciales: los bundles multihead e IsoNet son CC BY-NC 4.0; los derivados de nnInteractive son CC BY-NC-SA 4.0 con obligación de ShareAlike. Cualquier uso comercial requiere consultar la licencia por bundle.
- Resoluciones de voxel fijas: cada modelo interactivo está restringido a una resolución concreta (68,57; 17,14; 12,18 Å/voxel), por lo que reescalar tomogramas es obligatorio si difieren.
- Requiere runtime específico: no hay pipeline genérico de Transformers ni de `pipeline` estándar; el uso depende de cada bundle y su documentación.
- Preprocesado condicionado: IsoNet1 se recomienda solo para voxel >15 Å/voxel o grosor >200 nm; IsoNet2 está documentado para 12,18 Å/voxel.
- Modelos de sinapsis FIB y amiloide FIB sin preprocesado documentado ("Not yet documented"), lo que puede afectar a la reproducibilidad.
- Riesgo de falsos positivos/negativos en segmentación de instancias densas (partículas, vesículas) no cuantificado en la información disponible.
- No es un modelo de propósito general: no genera texto, no tiene capacidades multilingües ni de razonamiento textual.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: poca validación comunitaria pública.

## Enlaces
- Hugging Face: https://huggingface.co/SynET-Bilab/tomolens-model
- Licencia (en README del repo): https://huggingface.co/SynET-Bilab/tomolens-model/blob/main/README.md#license
- Multihead Synapse / Intact Cell: https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/multihead/synapse_intact_cell
- Multihead Synapse / FIB (FIB7): https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/multihead/synapse_fib
- Amyloid FIB model: https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/multihead/amyloid_fib
- Preprocesado IsoNet1: https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/preprocess/isonet1
- Preprocesado IsoNet2: https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/preprocess/isonet2
- nnInteractive RoI: https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/nninteractive/roi
- nnInteractive Volume: https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/nninteractive/volume
- nnInteractive Synaptic cleft: https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/nninteractive/synaptic%20cleft
- nnInteractive Particle: https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/nninteractive/particle
- nnInteractive Memb: https://huggingface.co/SynET-Bilab/tomolens-model/tree/main/nninteractive/memb
- CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
