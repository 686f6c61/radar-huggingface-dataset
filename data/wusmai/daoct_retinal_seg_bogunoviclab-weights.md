# wusmai/daoct_retinal_seg_bogunoviclab-weights

## Resumen

`wusmai/daoct_retinal_seg_bogunoviclab-weights` es un repositorio de pesos para el bundle de MONAI Model Zoo `daoct_retinal_seg_bogunoviclab`, desarrollado en el contexto del DA-OCT Challenge (segmentación de capas retinianas en imágenes de tomografía de coherencia óptica, OCT). El repositorio no contiene un modelo de lenguaje ni una arquitectura generativa, sino los checkpoints de un ensamblado de tres estudiantes (`model.pt`, `model_b.pt`, `model_c.pt`) entrenados para una tarea de segmentación multiclase de capas retinianas.

Los pesos corresponden a una replicación fiel de la etapa 5 del pipeline de entrenamiento del equipo original, realizada por el laboratorio Bogunovic (Washington University in St. Louis). Cada checkpoint ocupa aproximadamente 474 MB, lo que da un total de unos 1,4 GB en el repositorio. La relevancia de estos pesos radica en su reproducibilidad verificada: la ejecución del pipeline original sobre las 658 imágenes ocultas de test alcanzó una puntuación oficial de plataforma de 0,80325, y la rerun del bundle reprodujo máscaras idénticas byte a byte (sha256, 658/658) con una concordancia de Dice por clase dentro de 5e-05.

La licencia es BSD 2-Clause con restricción de uso exclusivamente investigador ("Research use only"), lo que condiciona su aplicabilidad en entornos clínicos o comerciales sin autorización adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de red neuronal; el bundle MONAI no detalla la topología en la información proporcionada) |
| Parametros totales | no disponible (tres checkpoints de ~474 MB cada uno; número de parámetros no declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea de visión por imagen, no textual) |
| Licencia | BSD 2-Clause, uso exclusivamente investigador |
| Formato de pesos | PyTorch (`model.pt`, `model_b.pt`, `model_c.pt`) empaquetados como MONAI Bundle |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los tres estudiantes del ensamblado. Se trata de un modelo de segmentación de imágenes OCT con salida de 10 clases (mapa de etiquetas documentado en el bundle `daoct_retinal_seg_bogunoviclab`), entrenado mediante un pipeline de cinco etapas, del cual estos pesos son la etapa 5. Los tres checkpoints (`model.pt`, `model_b.pt`, `model_c.pt`) forman un ensamblado de tres estudiantes.

El entrenamiento se realizó sobre el conjunto de datos del DA-OCT Challenge, con 658 imágenes de test ocultas utilizadas para la validación. No se especifican en la información proporcionada el número de tokens, la composición del dataset, ni si hubo técnicas de ajuste fino como RLHF o DPO (no aplicables a un modelo de segmentación). La innovación técnica destacable es la reproducibilidad determinista: la rerun del bundle sobre las mismas 658 imágenes produjo máscaras idénticas byte a byte al run original, con una concordancia de Dice por clase dentro de 5e-05.

## Capacidades

- Segmentación multiclase de capas retinianas en imágenes de OCT (10 clases según el mapa de etiquetas del bundle).
- Inferencia determinista: la ejecución repetida sobre el mismo conjunto produce máscaras idénticas byte a byte (verificado en 658/658 imágenes).
- Integración como bundle de MONAI Model Zoo, consumible a través del flujo estándar de bundles de MONAI.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: es un modelo especializado de segmentación de imagen médica.
- No se declaran capacidades de thinking mode, audio ni otras modalidades.

## Casos de uso

- Segmentación de capas retinianas en investigación oftalmológica: el ensamblado de tres estudiantes produce máscaras de 10 clases sobre imágenes OCT, adecuado para estudios de grosor de capa retiniana en cohortes de investigación.
- Reproducción de resultados del DA-OCT Challenge: los pesos permiten reproducir la puntuación oficial de 0,80325 sobre las 658 imágenes ocultas, útil para validación de pipelines y comparación de métodos.
- Benchmarking de pipelines de segmentación: al ser determinista y reproducible byte a byte, sirve como referencia fija para evaluar cambios en preprocesado, postprocesado o infraestructura de inferencia.
- Integración en flujos MONAI: el bundle puede consumirse mediante el flujo estándar de MONAI Model Zoo, facilitando su incorporación en pipelines de imagen médica existentes.
- Validación de calidad de datos OCT: las máscaras de capas permiten detectar imágenes con artefactos o segmentaciones anómalas en conjuntos de investigación.
- Docencia y formación en segmentación médica: el bundle documenta provenance, mapa de etiquetas y cadena de reproducibilidad, lo que lo hace útil como caso de estudio de pipelines reproducibles.
- Evaluación de robustez de ensamblados: los tres checkpoints permiten analizar el comportamiento del ensamblado frente a cada estudiante individual en estudios de ablación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuación oficial de plataforma (DA-OCT Challenge) | 0,80325 |
| Rerun fiel Y4 del pipeline original (658 imágenes ocultas) | 0,80317 |
| Concordancia de máscaras bundle-path vs. original | idénticas byte a byte (sha256, 658/658) |
| Concordancia de Dice medio por clase | dentro de 5e-05 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint pesa ~474 MB, por lo que la inferencia de un estudiante individual requiere del orden de 1-2 GB de VRAM, y el ensamblado completo de tres estudiantes del orden de 3-6 GB, dependiendo del tamaño de lote y de la resolución de las imágenes OCT.
- GPU recomendadas: no se especifican en la información proporcionada; por el tamaño de los checkpoints, caben en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema de memoria.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM para el ensamblado completo.
- Opciones de despliegue: MONAI Bundle (flujo estándar de MONAI Model Zoo); no se declaran opciones de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación de capas retinianas en OCT ni datos de otros participantes del DA-OCT Challenge más allá de la puntuación propia.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la licencia BSD 2-Clause va acompañada de la restricción "Research use only", por lo que no se autoriza su uso clínico ni comercial sin permiso adicional.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre el dataset del DA-OCT Challenge, el rendimiento puede degradarse fuera de la distribución de ese conjunto (otros equipos de OCT, otras poblaciones, otras resoluciones).
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de segmentaciones erróneas en imágenes con artefactos, patología severa o fuera de distribución; no se documentan métricas de error por clase.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la información no detalla el rango de resoluciones de entrada soportado.
- Restricciones de licencia: BSD 2-Clause con cláusula de uso investigador; verificar términos antes de cualquier despliegue en producción.
- Caveat para producción: los pesos dependen del bundle `daoct_retinal_seg_bogunoviclab` para la documentación completa, la cadena de provenance y el mapa de etiquetas de 10 clases; usarlos fuera del bundle requiere replicar esa configuración.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado el 2026-11-16 y actualizado el 2026-12-14, lo que indica un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wusmai/daoct_retinal_seg_bogunoviclab-weights
- Bundle MONAI Model Zoo `daoct_retinal_seg_bogunoviclab`: no disponible como enlace directo en la información proporcionada (referenciado en la model card)
- DA-OCT Challenge: no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
