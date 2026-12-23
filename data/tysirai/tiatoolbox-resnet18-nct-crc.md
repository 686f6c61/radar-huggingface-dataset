# tysirai/TIAToolbox-ResNet18-NCT-CRC

## Resumen

TIAToolbox-ResNet18-NCT-CRC es un modelo de clasificación multiclase de imágenes de histopatología desarrollado por tysirai (TysirAI) a partir del modelo ResNet18 entrenado por TIAToolbox para clasificar parches de tejido coloración H&E de cáncer colorrectal en nueve clases tisulares (Kather et al., 2019). Se publica como modelo "hosted" en el Hub de Hugging Face con el formato propietario de carga de la librería `tysirai`, envolviendo los pesos originales de TIACentre.

El modelo resuelve una tarea concreta de patología computacional: dado un parche RGB de 224 x 224 píxeles a 0,5 mpp, devuelve logits, probabilidades y etiqueta predicha entre las clases ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM. Es relevante porque reempaqueta un baseline clásico de la literatura (ResNet18 sobre NCT-CRC-HE-100K) en una interfaz reproducible con métricas de fidelidad verificadas frente al pipeline original, lo que facilita la comparación en tablas de líderes de histopatología colorrectal.

Con 11.190.729 parámetros, es un modelo pequeño y ligero, pensado para ejecutarse en CPU o GPU de gama baja, no para ser un modelo fundacional de propósito general. Su licencia de pesos es CC-BY-4.0 y está marcado explícitamente como de uso en investigación y no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (red neuronal convolucional residual) |
| Parametros totales | 11.190.729 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 224 x 224 píxeles a 0,5 mpp) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento); Apache-2.0 (código) |
| Formato de pesos | safetensors (pesos originales en .pth de PyTorch) |

## Arquitectura y entrenamiento

Se trata de una ResNet18 estándar entrenada por TIAToolbox para clasificación de parches histopatológicos. La entrada es un parche RGB escalado a [0, 1] mediante `ToTensor` sin normalización adicional, con tamaño 224 x 224 a 0,5 mpp; los parches de otro tamaño se redimensionan con interpolación bilineal y se recortan al centro a 224. La salida son logits y probabilidades sobre nueve clases tisulares en el orden de `histo/crc` (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM), distinto del orden que usa TIAToolbox (BACK, NORM, DEB, TUM, ADI, MUC, MUS, STR, LYM).

El entrenamiento se realizó sobre NCT-CRC-HE-100K-NONORM (la versión sin normalización de color del conjunto de Kather et al., 2019). El cargador de TIAToolbox descarga de hecho un subconjunto de 20.000 parches (`kather100k-train-nonorm-subset-20k`) de la versión sin normalización. El conjunto de test empleado para las métricas, CRC-VAL-HE-7K, está normalizado con Macenko, por lo que existe una discrepancia de tinción entre entrenamiento y evaluación que conviene tener en cuenta. No se documentan fases de RLHF, DPO ni ajuste fino posterior; el modelo es un clasificador supervisado clásico.

## Capacidades

- Clasificación multiclase de parches histopatológicos H&E de cáncer colorrectal en nueve clases tisulares.
- Salida de logits, probabilidades y etiqueta predicha por lote de imágenes (`Tensor(B, C)` y `Tensor(B)`).
- Procesamiento por lotes (dimensión B) de parches de imagen.
- Preprocesamiento integrado: escalado a [0, 1], redimensionado bilineal y recorte central a 224.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general fuera del dominio histopatológico.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Análisis exploratorio de cohortes de cáncer colorrectal: clasificar automáticamente miles de parches H&E extraídos de portaobjetos digitalizados para cuantificar la proporción de tejido tumoral, estroma, mucina, necrosis y linfocitos en cada muestra.
- Construcción de mapas de tejido sobre whole-slide images: aplicar el modelo parche a parche para generar mapas de calor de clases tisulares que sirvan de entrada a pipelines de segmentación o a revisión por patólogos.
- Baseline en investigación comparativa: usar el modelo como referencia reproducible en estudios que evalúan clasificadores histopatológicos, aprovechando las métricas declaradas sobre CRC-VAL-HE-7K y la fidelidad verificada frente al pipeline original.
- Filtrado de calidad de datasets: detectar y descartar parches de fondo, artefactos o tejido no tumoral antes de entrenar modelos más grandes, reduciendo ruido en conjuntos de entrenamiento.
- Docencia y formación en patología computacional: ilustrar el funcionamiento de una CNN de clasificación tisular con un modelo pequeño, ligero y con interfaz de carga sencilla.
- Prototipado de herramientas de apoyo a la investigación traslacional: integrar el clasificador en cuadernos o scripts de análisis para estudios piloto de biomarcadores morfológicos, siempre en contexto de investigación y no de diagnóstico clínico.
- Evaluación de robustez frente a tinción: comparar el rendimiento del modelo sobre parches con y sin normalización de color para estudiar el impacto del dominio de tinción en clasificadores histopatológicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Dataset | Metrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (split test, revision v1) | balanced_accuracy | 76,8 |
| CRC-VAL-HE-7K (split test, revision v1) | accuracy | 77,79 |
| CRC-VAL-HE-7K (split test, revision v1) | f1_macro | 70,98 |
| histo/crc@v1 average (revision 2026.2) | accuracy, average | 77,79 |
| histo/crc@v1 average (revision 2026.2) | balanced_accuracy, average | 76,8 |
| histo/crc@v1 average (revision 2026.2) | f1_macro, average | 70,98 |

Fuente declarada: TysirAI histo-crc board 2026.2, run 6524a269de782104. No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 11,19 M de parámetros en FP32 los pesos ocupan aproximadamente 45 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Una RTX 3060 o incluso una GPU integrada puede ejecutar inferencia por lotes.
- Cabe en GPU consumer: sí, en cualquier modelo actual (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: la model card documenta la librería `tysirai` (`tysirai.load("hf://tysirai/TIAToolbox-ResNet18-NCT-CRC@v1")`). Los pesos originales son un `.pth` de PyTorch de TIAToolbox, por lo que también pueden cargarse con PyTorch o con el propio TIAToolbox. No se documentan exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador CNN).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos por lote en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos comparables (métricas, parámetros o licencias) para construir una comparativa fiable. Como referencia cualitativa del mismo dominio, la model card cita el modelo original de TIAToolbox (`resnet18-kather100k.pth`) del que derivan estos pesos, así como el conjunto NCT-CRC-HE-100K-NONORM de Kather et al. (2019), pero no se aportan sus métricas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/TIAToolbox-ResNet18-NCT-CRC | 11.190.729 | no disponible (entrada 224x224) | CC-BY-4.0 (pesos) | Hugging Face |
| TIACentre/TIAToolbox_pretrained_weights (resnet18-kather100k) | no disponible | no disponible | según datos de entrenamiento (CC-BY-4.0) | Hugging Face |
| Otros modelos de la tabla histo/crc | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso en investigación únicamente: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse en diagnóstico clínico ni en decisiones médicas.
- Discrepancia de tinción: el entrenamiento usa NCT-CRC-HE-100K-NONORM (sin normalización de color) mientras que el test CRC-VAL-HE-7K está normalizado con Macenko; el rendimiento puede degradarse en parches con distribución de tinción distinta a la de entrenamiento.
- Orden de clases distinto: la salida sigue el orden de `histo/crc` (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM), diferente del orden de TIAToolbox (BACK, NORM, DEB, TUM, ADI, MUC, MUS, STR, LYM); un mapeo incorrecto produce etiquetas erróneas.
- Métricas no verificadas: los valores de accuracy, balanced_accuracy y f1_macro están marcados como `verified: false` en el model-index.
- F1 macro relativamente bajo (70,98) frente a accuracy (77,79), lo que sugiere desequilibrio entre clases y peor rendimiento en clases minoritarias.
- Sesgos potenciales derivados del conjunto de entrenamiento (Kather et al., 2019): no se documentan análisis de sesgo por centro, escáner, paciente ni subgrupo demográfico.
- Dependencia de la librería `tysirai`: la interfaz de carga y las salidas (`cls:logits`, `cls:probs`, `cls:label`) están definidas por esa librería; fuera de ella hay que reproducir el preprocesamiento exacto (ToTensor sin normalización, resize bilineal y center crop a 224) para mantener la fidelidad.
- Restricciones de licencia: pesos y datos de entrenamiento CC-BY-4.0 (requiere atribución); código Apache-2.0. Verificar obligaciones de atribución antes de uso comercial.
- Entrada fija: el modelo espera parches de 224 x 224 a 0,5 mpp; otros tamaños se redimensionan y recortan, lo que puede perder información en parches grandes.
- No apto para otras modalidades ni tareas: no es un modelo de lenguaje, no genera texto ni código, y no debe usarse fuera de clasificación de parches histopatológicos H&E.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet18-NCT-CRC
- Pesos originales de TIAToolbox: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet18-kather100k.pth
- Código original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Documentación de licencias de pesos de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Dataset de resultados de la tabla histo/crc: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
- Paper de TIAToolbox (Pocock et al., Communications Medicine, 2022): no se proporciona URL directa en la información disponible.
