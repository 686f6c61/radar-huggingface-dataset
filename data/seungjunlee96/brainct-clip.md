# seungjunlee96/BrainCT-CLIP

## Resumen

BrainCT-CLIP es un modelo fundacional vision-lenguaje en 3D para tomografía computarizada cerebral sin contraste (NCCT), desarrollado en el MI2RL (Medical Imaging and Intelligent Reality Lab) del Asan Medical Center de la Universidad de Ulsan. Extiende el backbone BiomedCLIP (ViT-B/16 más PubMedBERT-256) al dominio volumétrico del TC craneal, incorporando un módulo aprendible de ventana CT y un transformer inter-corte que agrega hasta 32 cortes axiales. El modelo resuelve la clasificación zero-shot y mediante linear probing de hallazgos radiológicos relevantes en exploraciones cerebrales, y acompaña al estudio publicado en *npj Digital Medicine* (2026) sobre despriorización segura de listas de trabajo radiológicas.

Con 214,8 millones de parámetros y un peso en safetensors de unos 859 MB, el modelo es lo bastante compacto como para desplegarse en una única GPU. Su relevancia actual radica en que demuestra que un enfoque generalista-especialista (modelo fundacional combinado con IA comercial) puede priorizar de forma segura estudios en una cola de informes, manteniendo el 100% de escalado de casos con hallazgos y despriorizando el 18% de los estudios en una cohorte externa de 2.001 exploraciones.

El modelo se distribuye bajo licencia Apache-2.0 con la condición explícita de uso exclusivamente investigador: no es un dispositivo médico ni está aprobado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (ViT-B/16 + PubMedBERT-256) extendida a volúmenes 3D con módulo de ventana CT y transformer inter-corte (6 capas, 8 cabezas, d_model=512) |
| Parametros totales | 214.817.542 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 cortes axiales de 224×224 píxeles; texto de hasta 256 tokens PubMedBERT |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors sin cuantizaciones oficiales) |
| Idiomas soportados | Inglés (informes en inglés, con pasajes en coreano traducidos automáticamente) |
| Licencia | Apache-2.0 (con aviso MIT del backbone BiomedCLIP) |
| Formato de pesos | safetensors (model.safetensors, 859 MB) y config.json |

## Arquitectura y entrenamiento

BrainCT-CLIP parte de BiomedCLIP (ViT-B/16 como codificador visual y PubMedBERT-256 como codificador de texto) y lo adapta a TC cerebral volumétrico sin contraste. La innovación principal es un módulo de ventana CT aprendible: una convolución 1×1 con sigmoide acotada que convierte el canal único de unidades Hounsfield en tres canales con niveles y anchos inicializados en ventana cerebral (30/50), subdural (40/80) y ósea (120/200) HU, y que convergen durante el entrenamiento a 29,82/71,16, 44,83/115,22 y 121,03/293,10 HU respectivamente. Sobre los cortes procesados se aplica un transformer inter-corte de 6 capas, 8 cabezas, dimensión 512 y feedforward de 2048, con codificación posicional sinusoidal y pooling `[CLS]` sobre hasta 32 cortes axiales. La entrada se remuestrea a 0,4 × 0,4 × 5,0 mm con HU limitadas a [-1000, 3072].

El preentrenamiento se realizó mediante aprendizaje contrastivo lenguaje-imagen sobre 135.635 pares serie-informe de TC cerebral sin contraste (133.288 exploraciones del Hospital A, enero 2000 – agosto 2018; edad mediana 52 años, 51% mujeres). Los informes eran mayoritariamente en inglés con pasajes en coreano traducidos con X-ALMA 13B. Los pesos publicados corresponden a la etapa 2, época 276 de 310. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Clasificación zero-shot de hallazgos radiológicos en TC cerebral sin contraste, con categorías como Normal, Benigno y Crítico.
- Clasificación mediante linear probing sobre las representaciones aprendidas (AUROC de 0,87 en cohorte multicéntrica).
- Procesamiento de volúmenes 3D: 32 cortes axiales de 224×224 remuestreados a 0,4 × 0,4 × 5,0 mm.
- Integración de metadatos demográficos (edad y sexo) en la inferencia zero-shot.
- Detección de hallazgos notables con alta sensibilidad y valor predictivo negativo en umbrales de desarrollo.
- Soporte de triaje colaborativo combinado con IA comercial para despriorización de listas de trabajo.
- Capacidad multilingüe limitada: entrenado principalmente en inglés con traducción de pasajes coreanos.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso; es un modelo de clasificación, no un generador de texto libre.

## Casos de uso

- Investigación en radiología computacional: servir como modelo fundacional de referencia para estudiar representaciones vision-lenguaje en TC cerebral y comparar con otros backbones médicos.
- Clasificación zero-shot de hallazgos en cohortes de investigación: aplicar el modelo sin reentrenamiento para etiquetar series de TC y analizar su concordancia con informes radiológicos.
- Linear probing para tareas downstream: congelar el codificador y entrenar una cabeza lineal para detectar hallazgos específicos con pocos datos etiquetados.
- Estudio de despriorización de listas de trabajo: replicar el escenario del artículo combinando BrainCT-CLIP con sistemas comerciales para evaluar políticas de priorización en entornos simulados, nunca en pacientes reales.
- Análisis retrospectivo de grandes archivos de TC: procesar series históricas para caracterizar la distribución de hallazgos y validar pipelines de preprocesado a 0,4 × 0,4 × 5,0 mm.
- Reproducibilidad de resultados publicados: verificar las métricas del estudio (AUROC 0,86 zero-shot, 0,87 linear probe) sobre las cohortes descritas usando los pesos y el código liberados.
- Evaluación de sesgos por edad: analizar el rendimiento diferencial en pacientes mayores de 65 años documentado en el artículo (P = 0,001) y estudiar estrategias de mitigación.
- Docencia e investigación en IA médica: usar el modelo como ejemplo de adaptación de CLIP a dominios volumétricos con ventanas HU aprendibles.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre cohorte multicéntrica de test (n = 2.805):

| Tarea / configuración | Cohorte | Métrica | Resultado [IC 95%] |
|---|---|---|---|
| Detección zero-shot de hallazgos notables | Agrupada (3 hospitales, n = 2.805) | AUROC | 0,86 [0,84–0,88] |
| Detección con linear probe | Agrupada (3 hospitales, n = 2.805) | AUROC | 0,87 [0,85–0,89] |
| Linear probe con umbral al 95% del conjunto de desarrollo | Agrupada (3 hospitales, n = 2.805) | Sensibilidad / NPV / Especificidad | 96% / 97% / 33% |
| Triaje colaborativo (BrainCT-CLIP OR IA comercial) | Externa (2 hospitales, n = 2.001; 324 notables) | Escalados / Despriorizados | 100% (324/324) / 18% (368/2.001) |

No se han publicado en la información disponible resultados de benchmarks estándar de NLP o visión general (MMLU, HumanEval, GSM8K), dado que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 214,8 M de parámetros y un peso de 859 MB en safetensors; en FP32 requiere aproximadamente 0,9 GB solo para pesos, y en FP16/BF16 unos 0,45 GB. Con activaciones para lotes pequeños de volúmenes 3D (32×224×224) se recomienda al menos 4-8 GB de VRAM según el tamaño de lote.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para inferencia en lote pequeño; A100, H100 o RTX 4090 para procesar lotes grandes o para fine-tuning.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y similares con al menos 8 GB.
- Opciones de despliegue: el paquete oficial `brainct_clip` (instalable con pip desde el repositorio GitHub) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrainCT-CLIP | 214,8 M | 32 cortes axiales 224×224 + 256 tokens | Clasificación zero-shot de TC cerebral | Apache-2.0 | Hugging Face y GitHub |
| BiomedCLIP (base) | No disponible | Imágenes 2D 224×224 + 256 tokens | Vision-lenguaje biomédico 2D | MIT | Hugging Face (microsoft) |
| Modelos de clasificación de TC cerebral específicos | No disponible | Variable | Clasificación supervisada de hallazgos | Variable | No disponible |

La comparación directa con otros modelos fundacionales de TC cerebral 3D no está disponible en la información proporcionada. BiomedCLIP es el backbone directo y sirve como referencia arquitectónica, pero opera en 2D y no incorpora ventanas HU ni agregación inter-corte.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo médico ni está aprobado para uso clínico; no debe emplearse para tomar o retener decisiones clínicas, triar pacientes reales ni como segundo lector.
- Sesgo geográfico y de escáneres: entrenado y evaluado retrospectivamente en tres hospitales de Corea del Sur; no se ha establecido la generalización a otras poblaciones, protocolos de escáner o cohortes pediátricas.
- Sesgo por edad: menor discriminación en pacientes de 65 años o más (P agrupada = 0,001), reflejo de una mayor prevalencia de hallazgos benignos crónicos en exploraciones sin hallazgos relevantes.
- Sin despliegue prospectivo: la evaluación es retrospectiva y no se ha medido el impacto real sobre tiempos de respuesta ni resultados clínicos.
- Requisito estricto de preprocesado: las entradas deben ser TC cerebral axial sin contraste remuestreadas a 0,4 × 0,4 × 5,0 mm con unidades Hounsfield intactas, procesadas con `python -m brainct_clip.preprocess`.
- Riesgo de alucinación: aunque es un modelo de clasificación y no generativo de texto libre, puede producir falsos positivos y falsos negativos; la especificidad del 33% en el umbral de alta sensibilidad implica una tasa elevada de falsos positivos.
- Limitación idiomática: el codificador de texto está orientado al inglés, con pasajes coreanos traducidos automáticamente; no se ha validado en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card solicita explícitamente uso investigador y de reproducibilidad, y el aviso MIT del backbone BiomedCLIP debe conservarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seungjunlee96/BrainCT-CLIP
- Repositorio de código: https://github.com/seungjunlee96/BrainCT-CLIP
- Modelo base BiomedCLIP: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Artículo en npj Digital Medicine: https://doi.org/10.1038/s41746-026-03447-y
