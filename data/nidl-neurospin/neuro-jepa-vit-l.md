# nidl-neurospin/neuro-jepa-vit-l

## Resumen

Neuro-JEPA ViT-L es un modelo fundacional de representación (feature extraction) para resonancia magnética cerebral 3D, desarrollado por el equipo NYUMedML (NYU Langone Health) y empaquetado para la librería nidl por el grupo neurospin-deepinsight. Extiende el marco V-JEPA 2 de aprendizaje autosupervisado en espacio latente al dominio volumétrico, incorporando una columna vertebral de mezcla de expertos (MoE) sobre un Vision Transformer 3D de 24 capas. El modelo se preentrenó sobre aproximadamente 1,55 millones de exploraciones T1w, T2w y FLAIR, lo que lo convierte en una base de extracción de características para neuroimagen multimodal.

El repositorio de nidl no contiene pesos: actúa como configuración que descarga los pesos originales desde NYUMedML/Neuro-JEPA-Large (con acceso restringido) y los renombra al cargarlos. Solo se publica el codificador, que se replica en ambos codificadores del estimador NeuroJEPA; el predictor permanece aleatorio. La salida es un vector de 1024 dimensiones por volumen, útil para tareas posteriores de regresión o clasificación con la cabeza congelada.

Su relevancia actual radica en la escasez de modelos fundacionales 3D específicos para neuroimagen con verificación de fidelidad numérica frente al código oficial: los autores reportan características bit-idénticas en las 3.984 imágenes de OpenBHB y un MAE de 3,00 años (R² 0,89) en predicción de edad con regresión ridge sobre características congeladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer 3D (ViT-L, 24 capas) con mezcla de expertos dispersa (JEPA latente) |
| Parametros totales | 431M (solo codificador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada volumétrica fija de 1 x 96 x 108 x 96) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen médica, no lingüístico) |
| Licencia | Pesos: CC-BY-NC-ND 4.0 (no comercial, no clínico, sin derivados); configuración nidl: CeCILL-B |
| Formato de pesos | no disponible (descarga vía nidl desde el repositorio original con acceso restringido) |

## Arquitectura y entrenamiento

El codificador es un ViT-L 3D de 24 capas con mezcla de expertos dispersa (clase `VisionTransformer3DMoE`), que produce características de 1024 dimensiones a partir de volúmenes de forma 1 x 96 x 108 x 96. El enfoque es un JEPA (Joint-Embedding Predictive Architecture) en espacio latente: en lugar de reconstruir píxeles, el modelo predice representaciones latentes de regiones enmascaradas, lo que según la literatura de V-JEPA reduce el coste computacional y favorece representaciones semánticas. La innovación principal es la extensión de V-JEPA 2 al dominio volumétrico 3D con una columna MoE, aplicada a neuroimagen multimodal.

El preentrenamiento es autosupervisado sobre aproximadamente 1,55 millones de exploraciones T1w, T2w y FLAIR de NYU Langone Health. No se dispone de información sobre el número exacto de tokens vistos, la composición detallada del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (poco probables en un modelo de representación de imagen). El preprocesamiento (`NeuroJEPAPreprocessing`) reorienta el volumen a RAS, reescala intensidades a [0, 1], recorta alrededor del cerebro y redimensiona a 96 x 108 x 96, replicando el código oficial.

## Capacidades

- Extracción de características de resonancia magnética cerebral 3D (T1w, T2w y FLAIR) en forma de vectores de 1024 dimensiones.
- Aprendizaje autosupervisado en espacio latente (JEPA) orientado a representaciones transferibles.
- Soporte de ajuste fino (`fit`) del estimador sobre tareas posteriores.
- Integración con PyTorch mediante `DataLoader` y la API `transform` de nidl.
- Preprocesamiento reproducible y verificado frente al código oficial (fidelidad bit a bit en OpenBHB).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión médica, no un modelo de lenguaje.

## Casos de uso

- Predicción de edad cerebral: los autores demuestran una regresión ridge sobre características congeladas con MAE de 3,00 años y R² de 0,89 en el conjunto de test de OpenBHB (757 participantes); sirve como referencia para estudios de envejecimiento.
- Clasificación de patologías neurológicas: usar las características de 1024 dimensiones como entrada a clasificadores lineales o poco profundos para tareas como detección de deterioro cognitivo, aprovechando la base multimodal T1w/T2w/FLAIR.
- Búsqueda y recuperación de estudios similares: indexar los vectores de 1024 dimensiones para construir sistemas de similitud entre volúmenes cerebrales en cohortes de investigación.
- Control de calidad y armonización de datos: emplear las representaciones para detectar outliers o lotes mal preprocesados antes de análisis estadísticos, dado que el modelo está entrenado sobre 1,55 millones de escaneos.
- Aprendizaje por transferencia con pocas etiquetas: ajustar el codificador (`fit`) sobre cohortes pequeñas donde entrenar desde cero no es viable, gracias a la base autosupervisada.
- Extracción de biomarcadores para estudios longitudinales: generar representaciones estables por sujeto y compararlas a lo largo del tiempo para medir cambios estructurales.
- Reproducibilidad de pipelines de investigación: usar la configuración nidl para replicar exactamente las características del código oficial, con verificación numérica documentada.

## Benchmarks y rendimiento

| Tarea | Conjunto | Metrica | Resultado |
|---|---|---|---|
| Prediccion de edad (ridge sobre caracteristicas congeladas) | OpenBHB test (757 participantes) | MAE | 3,00 anos |
| Prediccion de edad (ridge sobre caracteristicas congeladas) | OpenBHB test (757 participantes) | R² | 0,89 |
| Fidelidad frente al codigo oficial | OpenBHB (3.984 imagenes) | Igualdad bit a bit | Verificada |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos en tareas como MMLU, HumanEval o GSM8K (no aplicables a este dominio).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 431M parámetros en el codificador, una estimación razonable en fp32 ronda los 1,7 GB de pesos, más el coste de activaciones para lotes de volúmenes 3D de 96 x 108 x 96.
- GPU recomendadas: no disponibles en la información; por tamaño del modelo, una GPU con al menos 8-16 GB de VRAM debería ser suficiente para inferencia en lotes pequeños, aunque no está confirmado.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más, pero no confirmado por los autores.
- Opciones de despliegue: la librería nidl sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (codificador) | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuro-JEPA ViT-L | 431M | 1 x 96 x 108 x 96 | Extraccion de caracteristicas MRI 3D | CC-BY-NC-ND 4.0 (pesos) | Acceso restringido |
| V-JEPA 2 | no disponible | video 2D | Representacion video | no disponible | Publico |
| Otros modelos fundacionales de neuroimagen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia de pesos CC-BY-NC-ND 4.0: prohíbe uso comercial, uso clínico y creación de derivados; cualquier aplicación en producción sanitaria queda excluida.
- El repositorio nidl no contiene pesos: requiere solicitar acceso en NYUMedML/Neuro-JEPA-Large y autenticarse con `huggingface-cli login`; el acceso puede no concederse.
- Solo se publica el codificador; el predictor del estimador permanece aleatorio, por lo que no debe usarse para tareas de predicción latente completa.
- Entrada rígida: volúmenes con cráneo eliminado, corrección de sesgo, registro afín a MNI152 a 1 mm y forma 1 x 96 x 108 x 96; desviaciones del preprocesamiento degradan las representaciones.
- Riesgo de sesgo por composición del dataset: 1,55 millones de escaneos de una única institución (NYU Langone Health) pueden no representar otras poblaciones, equipos o protocolos.
- No es un modelo generativo de texto ni un asistente: no soporta tool calling, agentes ni razonamiento multi-paso.
- No se documentan métricas de calibración, robustez ante artefactos ni comportamiento en modalidades distintas de T1w, T2w y FLAIR.
- Uso previsto de investigación; los autores excluyen explícitamente el uso clínico.

## Enlaces

- Modelo en Hugging Face (configuración nidl): https://huggingface.co/nidl-neurospin/neuro-jepa-vit-l
- Pesos originales (acceso restringido): https://huggingface.co/NYUMedML/Neuro-JEPA-Large
- Paper: https://arxiv.org/abs/2606.14957
- Código original: https://github.com/NYUMedML/Neuro-JEPA
- Documentación de nidl: https://neurospin-deepinsight.github.io/nidl
- Ejemplo OpenBHB en nidl: https://neurospin-deepinsight.github.io/nidl/auto_examples/plot_pretrained_openbhb.html
- Repositorio nidl: https://github.com/neurospin-deepinsight/nidl
