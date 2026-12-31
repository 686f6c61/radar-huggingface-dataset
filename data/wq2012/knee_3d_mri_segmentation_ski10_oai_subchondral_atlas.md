# wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas

## Resumen
`wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas` es un conjunto de modelos de segmentación 3D de rodilla en resonancia magnética publicados por el usuario `wq2012` en Hugging Face. No es una red neuronal profunda en el sentido habitual: son cuatro clasificadores de bosques aleatorios serializados en formato `joblib` (`bone_rf_p1.joblib`, `bone_rf_p2.joblib`, `cartilage_rf_p1.joblib`, `cartilage_rf_p2.joblib`, 2,93 GB en total) que segmentan hueso y cartílago a partir de características de vóxel, rayos normales a la superficie subcondral y atlas probabilísticos de coordenadas articulares.

El problema que resuelve es la segmentación automática de estructuras osteocondrales en dos dominios con geometrías muy distintas: el conjunto OAI Downsampled (6 estructuras: fémur, cartílago femoral, tibia, cartílago tibial, rótula y cartílago rotuliano, en volúmenes de 112×140×140 a 1,0 mm isotrópico) y el conjunto SKI10 (4 estructuras sin rótula, con resolución de aproximadamente 1,5×0,4×0,4 mm). La aportación principal es empaquetar un único juego de checkpoints que enruta automáticamente el dominio según la geometría del vóxel y la separación física, evitando mantener dos pipelines separados.

Resulta relevante para investigación biomédica y proyectos de imagen médica de código abierto porque ofrece la licencia MIT, el código fuente (`kneeseg`, PyPI ≥ 0.2.4) y pesos reproducibles sin dependencia de GPU, algo poco común en segmentación de imagen médica, donde predominan arquitecturas de aprendizaje profundo con licencias más restrictivas. No hay información disponible sobre arquitectura de red neuronal, parámetros entrenables ni longitud de contexto, dado que no se trata de un modelo de lenguaje.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de bosques aleatorios (Random Forest) con clasificación de vóxel y refinado de superficie; sin red neuronal profunda |
| Parametros totales | No disponible (modelos de árboles serializados; se indica un tamaño de checkpoints de 2,93 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; el处理的 son volúmenes 3D de RM de hasta 112×140×140 vóxeles en OAI |
| Tipos de cuantizacion | No aplica; pesos en formato de árboles serializados (`joblib`) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | `joblib` (4 ficheros: `bone_rf_p1.joblib`, `bone_rf_p2.joblib`, `cartilage_rf_p1.joblib`, `cartilage_rf_p2.joblib`) |

## Arquitectura y entrenamiento
La arquitectura no es un transformer ni un SSM, sino un pipeline de clasificación por bosques aleatorios con etapas de refinado geométrico. Incluye estandarización canónica de orientación (`detect_oai_layout`), atlas de priori espacial anclados a la articulación, características de rayos de encierre cortical 1D y refinado de frontera por rayos normales a la superficie subcondral. El refinado de hueso usa clasificación binaria (`classes_ = [0, 1]`, con 0 = no hueso y 1 = hueso, a diferencia de la formulación de 4 clases del `BoneClassifier.train()` base) con 108 características en `RefBone V1` y 156 en `RefBone V2` para SKI10, y 158 características en `RefBone V2` para OAI.

El componente de cartílago combina bosques de contexto semántico especializados por compartimento (4 clases: 0 = fondo, 1 = hueso subcondral/menisco, 2 = cartílago objetivo, 3 = cartílago opuesto), atlas probabilísticos de coordenadas articulares medial y lateral en 4D, perfiles de rayos normales a la superficie y calibración de frontera Out-Of-Fold de etapa 3. En SKI10 se emplean familias múltiples de 103 a 167 características más un calibrador `StandardScaler + Ridge` sobre `(th, bp)`; en OAI se usa un refinador de frontera de etapa 3 con 101 características (92 base + 9 de contexto de probabilidad de pass 2) con valores calibrados `w_s3 = 0,42 / 0,44 / 0,44` y `th = 0,56 / 0,56 / 0,54`.

Cada checkpoint unificado agrupa el subpipeline especializado en resolución de SKI10 (variantes `v2_p1`, `v2_p2`, `v6_p1`, `v6_p2`, entrenado sobre 80 escaneos de SKI10) y el de OAI (`oai_p1`, `oai_p2`, `oai_cart_p1`, `oai_cart_p2`, entrenado sobre 128 escaneos de OAI), junto con refinadores de frontera ósea transfrontera ponderados por volumen físico a 208 escaneos (`joint_bone_models_208`, `joint_bone_atlases_208`, con mezcla `alpha = 0,02` en tibia SKI10 y `alpha_F = 0,06`, `alpha_T = 0,15` en fémur y tibia OAI) y atlas articulares femorales y tibiales mediales/laterales a 208 escaneos (`joint_atlas_priors_208`, mezcla `joint_alpha = 0,015` en OAI). No se dispone de información sobre número total de tokens, composición detallada del dataset ni sobre uso de RLHF o DPO.

## Capacidades
- Segmentación 3D de hueso y cartílago de rodilla en RM: fémur, cartílago femoral, tibia, cartílago tibial, rótula y cartílago rotuliano en OAI; fémur, cartílago femoral, tibia y cartílago tibial en SKI10.
- Enrutamiento automático de dominio por geometría de red y separación de vóxeles (`_is_oai_domain`), con criterio `min(spacing[1], spacing[2]) >= 0,65 mm` o forma `(112, 140, 140)` para OAI.
- Refinado de superficie subcondral en dos pasadas (pass 1 y pass 2) con características de rayos normales.
- Calibración de frontera de etapa 3 mediante validación Out-Of-Fold.
- Uso de atlas probabilísticos articulares en 4D para fémur y tibia, con distinción entre compartimentos medial y lateral.
- Inferencia sin caché (`cache-free inference`), lo que reduce el consumo de disco durante la evaluación.
- No dispone de tool calling, agentes, multi-step reasoning, capacidades multilingües, visión en el sentido de LLM, audio ni modo de razonamiento; no aplica.

## Casos de uso
- Investigación en osteoartritis: cuantificar el grosor y el volumen de cartílago femoral y tibial en cohortes OAI para correlacionar la pérdida de cartílago con grados de Kellgren-Lawrence; el pipeline está entrenado sobre 128 escaneos OAI y el atlas 4D medial/lateral permite analizar compartimentos por separado.
- Procesado de cohortes SKI10 en entornos de baja resolución de GPU: al usar bosques aleatorios en `joblib`, la inferencia puede ejecutarse en CPU, lo que facilita procesar lotes de escaneos sin requerir aceleradores.
- Reconstrucción de superficies para planificación quirúrgica: el refinado de frontera subcondral en dos pasadas proporciona una superficie ósea más precisa que la segmentación base, útil para generar mallas de fémur y tibia antes de una artroplastia.
- I+D en imagen médica con presupuesto de cómputo reducido: sirve como referencia o línea base para comparar con modelos de segmentación basados en U-Net o transformers, dados sus resultados medidos en dice y su licencia MIT.
- Reproducción de experimentos y auditoría de pipelines: la biblioteca `kneeseg` y los cuatro checkpoints unificados permiten reproducir exactamente la evaluación sobre el conjunto de prueba OAI de 31 escaneos (`oai_split.json`) y sus intervalos de confianza bootstrap.
- Integración en herramientas de anotación semiautomática: los segmentadores pueden inicializar máscaras de hueso y cartílago antes de una corrección manual, acelerando el etiquetado en entornos clínicos o de investigación.

## Benchmarks y rendimiento
La información disponible indica que el modelo se ha evaluado sobre un conjunto de prueba OAI Downsampled retenido de 31 escaneos con 6 estructuras (`evaluation_report_oai.json`), usando inferencia sin caché, y que se reportan desviaciones estándar poblacionales (`ddof=0`) y muestrales (`ddof=1`) junto con intervalos de confianza del 95 % por bootstrap percentil de 10 000 remuestreos (`seed=42`). Sin embargo, en los datos proporcionados no aparecen los valores numéricos de dice ni la comparación completa con los modelos hermanos, por lo que no es posible construir la tabla de resultados sin inventar cifras.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de bosques aleatorios serializados en `joblib`, no requiere VRAM de GPU y puede ejecutarse en CPU.
- GPU recomendadas: no disponibles; no hay indicación de dependencia de CUDA ni de aceleración en GPU.
- Compatibilidad con GPU de consumo: el modelo está pensado para ejecutarse en CPU, por lo que técnicamente cabe en cualquier máquina sin GPU; no se especifican requisitos de memoria RAM.
- Almacenamiento: el repositorio ocupa 10,1 GB y los checkpoints suman 2,93 GB.
- Opciones de despliegue: biblioteca `kneeseg` (PyPI, versión ≥ 0.2.4) con etapas `unified_p1`, `unified_p2`, `unified_v6_p1` y `unified_v6_p2`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
La ficha compara el modelo con sus propios hermanos de la colección y con la versión base; no se dispone de datos numéricos para comparar rendimiento.

| Modelo | Dominio | Estructuras | Checkpoint | Licencia |
|---|---|---|---|---|
| `SKI10_OAI_subchondral_atlas` (este) | SKI10 y OAI | 6 en OAI, 4 en SKI10 | 4 ficheros `joblib` (2,93 GB) | MIT |
| `OAI_downsampled_subchondral_atlas` | Solo OAI | 6 | Atlas subcondral OAI | MIT |
| `SKI10_subchondral_atlas` | Solo SKI10 | 4 | Atlas subcondral SKI10 | MIT |
| `OAI_downsampled` | Solo OAI | 6 | Modelo v1 base | MIT |
| `SKI10` | Solo SKI10 | 4 | Modelo v1 base | MIT |

Los cinco modelos comparten autor, licencia y biblioteca. El modelo unificado es el único que cubre ambos dominios con un solo conjunto de checkpoints, lo que reduce la duplicación de despliegues.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no tiene contexto de tokens, no soporta tool calling ni razonamiento simbólico. Cualquier uso fuera de segmentación de RM de rodilla no está cubierto.
- La segmentación depende de la geometría del vóxel: el enrutamiento entre dominios usa una regla explícita basada en `spacing` y `shape`; escaneos con separaciones distintas a las esperadas (1,0 mm isotrópico en OAI, ~0,4 mm en plano en SKI10) pueden ser mal clasificados como dominio.
- El modelo no anota rótula ni cartílago rotuliano en SKI10; esas estructuras quedan aplicadas a la clase 0 (fondo) en ese dominio.
- Riesgo de alucinación no aplica; sin embargo, el modelo puede producir máscaras incorrectas en presencia de artefactos de movimiento, implantes metálicos o patologías severas no representadas en los conjuntos de entrenamiento.
- No hay información publicada sobre sesgos demográficos ni sobre representatividad de los conjuntos OAI y SKI10 (edad, sexo, etnia); en un contexto clínico real conviene validar el rendimiento en la población objetivo.
- Licencia MIT: permite uso comercial, modificación y redistribución bajo atribución y conservación del aviso de copyright; no se han identificado restricciones adicionales, pero la licencia del código y los pesos no sustituye los requisitos regulatorios de un producto sanitario.
- Advertencia de producción: el modelo no es un dispositivo médico certificado; no debe usarse para diagnóstico autónomo sin validación clínica independiente y supervisión de un profesional.
- El tamaño del repositorio (10,1 GB) y el uso de `joblib` implican tiempos de carga elevados en comparación con pesos en `safetensors` y pueden requerir serialización con compresión.
- Algunas métricas reportadas usan desviación estándar poblacional (`ddof=0`) además de la muestral; en comparaciones con otros trabajos conviene verificar qué convención se usa para no sobrestimar o subestimar la variabilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_OAI_subchondral_atlas
- Repositorio GitHub `kneeseg`: https://github.com/wq2012/kneeseg
- Paquete PyPI `kneeseg`: https://pypi.org/project/kneeseg/
- Colección Hugging Face de segmentación de rodilla: https://huggingface.co/collections/wq2012/knee-mri-segmentation
- Modelo hermano OAI subchondral atlas: https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled_subchondral_atlas
- Modelo hermano SKI10 subchondral atlas: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10_subchondral_atlas
- Modelo base OAI downsampled: https://huggingface.co/wq2012/knee_3d_mri_segmentation_OAI_downsampled
- Modelo base SKI10: https://huggingface.co/wq2012/knee_3d_mri_segmentation_SKI10
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/1307.2965
