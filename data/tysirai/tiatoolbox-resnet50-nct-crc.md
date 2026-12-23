# tysirai/TIAToolbox-ResNet50-NCT-CRC

## Resumen

TIAToolbox-ResNet50-NCT-CRC es un modelo de clasificación de imagen médica publicado por el usuario tysirai en Hugging Face. Se trata de un ResNet-50 entrenado con la librería TIAToolbox (Tissue Image Analytics) para clasificar parches de histopatología colorrectal teñidos con H&E en nueve clases de tejido (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM), según el esquema de Kather et al. (2019). El modelo se distribuye como un artefacto "hosted" del ecosistema tysirai, con una interfaz de carga propia (`tysirai.load`) y salidas de logits, probabilidades y etiqueta.

El modelo tiene 23.579.593 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo hace muy ligero para despliegue en entornos de investigación. Su relevancia radica en que reproduce con fidelidad (diferencia de 0,0e+00 en el conjunto de fidelidad) el pipeline original de TIAToolbox, facilitando la reproducibilidad de experimentos de análisis de tejidos sin necesidad de reconstruir el preprocesado manualmente. Está pensado exclusivamente para uso en investigación, no para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN) |
| Parametros totales | 23.579.593 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224 x 224 a 0,5 mpp) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificación de imagen, sin componente de texto) |
| Licencia | CC-BY-4.0 (pesos y datos de entrenamiento); Apache-2.0 (código) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional ResNet-50 estándar, adaptada por TIAToolbox para clasificación de parches histopatológicos. La entrada es un parche RGB de 224 x 224 píxeles a 0,5 mpp, escalado a [0, 1] mediante ToTensor sin normalización adicional, conforme al preprocesado predefinido de TIAToolbox; los parches de otro tamaño se redimensionan (bilineal) y se recortan al centro a 224. La salida es un vector de logits de nueve clases, con probabilidades y etiqueta opcionales.

El entrenamiento se realizó sobre el conjunto NCT-CRC-HE-100K-NONORM (versión sin normalización de color), concretamente sobre el subconjunto kather100k-train-nonorm-subset-20k que descarga el cargador de TIAToolbox. Los pesos originales provienen de TIACentre/TIAToolbox_pretrained_weights (revisión eb2f3115) y el modelo reproduce el pipeline original con una fidelidad de 0,0e+00 en probabilidades. No se dispone de información sobre el número exacto de épocas, hiperparámetros de entrenamiento ni si se aplicó algún tipo de aumento de datos o regularización más allá de lo indicado en la model card.

## Capacidades

- Clasificación multiclase de parches de histopatología colorrectal en nueve clases de tejido: ADI (adiposo), BACK (fondo), DEB (debris), LYM (linfocitos), MUC (mucosa), MUS (músculo), NORM (normal), STR (estroma) y TUM (tumor).
- Salida de logits, probabilidades (opcional) y etiqueta predicha (opcional) por parche.
- Procesamiento por lotes (`Tensor(B, C)`), lo que permite clasificar múltiples parches simultáneamente.
- Reproducción fiel del pipeline de preprocesado de TIAToolbox (escalado a [0, 1], redimensionado bilineal y recorte central a 224).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión para clasificación.

## Casos de uso

- Clasificación de parches histopatológicos en investigación oncológica: el modelo permite etiquetar automáticamente parches de tejido colorrectal en las nueve clases de Kather et al., facilitando la construcción de mapas de tejido a partir de biopsias digitalizadas.
- Reproducción de experimentos de TIAToolbox: al replicar el pipeline original con fidelidad de 0,0e+00, es adecuado para validar resultados publicados y comparar nuevas metodologías contra una línea base reproducible.
- Generación de conjuntos de datos etiquetados para entrenamiento de modelos más grandes: la salida por lotes permite procesar grandes volúmenes de parches y generar pseudoetiquetas para preentrenamiento o destilación.
- Análisis de sensibilidad a la normalización de color: la model card advierte que el entrenamiento usa datos sin normalizar (NONORM) mientras que el conjunto de test CRC-VAL-HE-7K está normalizado con Macenko, lo que lo convierte en un caso de estudio para evaluar el impacto del cambio de tinción en el rendimiento.
- Integración en pipelines de investigación con la librería tysirai: la interfaz `tysirai.load("hf://tysirai/TIAToolbox-ResNet50-NCT-CRC@v1")` permite cargar el modelo y obtener logits, probabilidades y etiquetas en unas pocas líneas de código.
- Evaluación comparativa en leaderboards de histopatología: el modelo está registrado en el board histo/crc (versión 2026.2) con métricas declaradas, lo que facilita su uso como referencia en comparativas de clasificación de tejido colorrectal.
- Docencia y prototipado en patología computacional: su tamaño reducido (23,6 M de parámetros, 0,1 GB) permite ejecutarlo en equipos modestos para demostraciones y prácticas de clasificación de imagen médica.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Métrica | Valor |
|---|---|---|
| CRC-VAL-HE-7K (split test, revisión v1) | balanced_accuracy | 75,73 |
| CRC-VAL-HE-7K (split test, revisión v1) | accuracy | 75,4 |
| CRC-VAL-HE-7K (split test, revisión v1) | f1_macro | 68,78 |
| histo/crc@v1 average (revisión 2026.2) | accuracy (average) | 75,4 |
| histo/crc@v1 average (revisión 2026.2) | balanced_accuracy (average) | 75,73 |
| histo/crc@v1 average (revisión 2026.2) | f1_macro (average) | 68,78 |

Fuente declarada: TysirAI histo-crc board 2026.2, run 111e52b5acb8725c (https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 23,6 M de parámetros en precisión completa (FP32) el modelo ocupa aproximadamente 94 MB de pesos, por lo que la VRAM necesaria es mínima (del orden de cientos de MB incluyendo activaciones para lotes pequeños).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna; también es viable en CPU.
- Opciones de despliegue: la model card solo documenta la carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/TIAToolbox-ResNet50-NCT-CRC@v1")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (clasificación de parches histopatológicos colorrectal con ResNet-50 sobre NCT-CRC-HE-100K). La model card únicamente referencia los pesos originales de TIAToolbox (resnet50-kather100k.pth) como origen, sin ofrecer métricas de otros modelos para comparar.

## Limitaciones y advertencias

- Uso exclusivamente en investigación: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico.
- Desajuste de normalización de color: el entrenamiento usa NCT-CRC-HE-100K-NONORM (sin normalización) mientras que el conjunto de test CRC-VAL-HE-7K está normalizado con Macenko, lo que introduce una diferencia de tinción entre entrenamiento y evaluación y puede degradar el rendimiento en datos normalizados.
- Orden de clases distinto al de TIAToolbox: las salidas siguen el orden de histo/crc (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM), mientras que TIAToolbox las devuelve como BACK, NORM, DEB, TUM, ADI, MUC, MUS, STR, LYM; es necesario remapear las etiquetas al integrar con código de TIAToolbox.
- Métricas no verificadas: los resultados de benchmarks están declarados por el autor con `verified: false`, por lo que deben tomarse con cautela hasta su validación independiente.
- Licencia de pesos: CC-BY-4.0, que permite uso comercial con atribución, pero el aviso de "research use only" limita su aplicación clínica independientemente de la licencia.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (es un clasificador, no generativo), pero sí existe riesgo de clasificación errónea en parches ambiguos o con artefactos de tinción.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin componente textual).
- Caveat para producción: la dependencia de la librería `tysirai` y el formato "hosted" pueden limitar la portabilidad a otros frameworks de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet50-NCT-CRC
- Paper de TIAToolbox: Pocock et al., TIAToolbox as an end-to-end library for advanced tissue image analytics, Communications Medicine, 2022
- Código original: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet50-kather100k.pth
- Documentación de pesos preentrenados de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/Histopathology-CRC-Leaderboard-results/tree/2026.2
