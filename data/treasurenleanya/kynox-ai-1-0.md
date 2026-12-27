# treasurenleanya/Kynox-AI-1.0

## Resumen

Kynox AI 1.0 es un ensemble enrutado de modelos para imagen médica publicado por el usuario treasurenleanya en Hugging Face. No es un único checkpoint denso, sino una configuración de codificadores, votantes y redactores organizados por rol en archivos safetensors, con un índice explícito y un enrutador que materializa únicamente las modalidades que necesita cada estudio.

El registro declara 229,6B de parámetros totales repartidos en 45 componentes únicos: 34 slots de codificadores, 10 votantes, 2 redactores y 6 cabezales de percepción. El tamaño del repositorio es de 331,3 GB. El modelo no incluye pesos propios: el repositorio es un andamiaje que copia los shards desde sus releases oficiales bajo las licencias de cada upstream, indexados en `indexes/weight_manifest.json`.

Es relevante por su enfoque de orquestación multimodal en radiología (rayos X, TC, RM, PET, ecografía y neuroimagen), pero debe tratarse como investigación: el propio autor indica que no se reclama precisión hasta ejecutar un benchmark etiquetado y estratificado por pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble enrutado de codificadores, votantes y redactores (arquitecturas heterogéneas) |
| Parametros totales | 229,6B registrados (45 componentes únicos) |
| Parametros activos | no disponible (se sirven ~114B por petición según el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (codificadores), INT4/FP8 (votantes), BF16 (redactores) |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-upstream (hereda las licencias de cada upstream; pesos NC o con acceso restringido marcados como requires_approval) |
| Formato de pesos | safetensors; runtimes ONNX, PyTorch y vLLM |

## Arquitectura y entrenamiento

El sistema se compone de 34 slots de codificadores (FP16, ONNX o PyTorch), 10 votantes de visión-lenguaje servidos con vLLM en INT4/FP8, 2 redactores de lenguaje en BF16 con vLLM y 6 cabezales de percepción para segmentación, clasificación y detección. Un enrutador ligero en CPU lee píxeles y metadatos DICOM para seleccionar la porción de modalidad correspondiente; solo se materializan los pesos enrutados y el resto permanece en frío. El directorio `inference/` incluye módulos de routing, aggregation, modality_selection y confidence.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) en la documentación proporcionada. El autor subraya que no es una red neuronal fusionada: las arquitecturas distintas no pueden promediarse por tensores, y un único `AutoModel.from_pretrained` no orquesta el conjunto, ya que el enrutador y el código de agregación forman parte del modelo.

## Capacidades

- Análisis de imagen médica en modalidades de rayos X, TC, RM, PET, ecografía y neuroimagen.
- Segmentación, clasificación y detección mediante cabezales específicos por modalidad.
- Votación de visión-lenguaje sobre hallazgos y escritura de informes en lenguaje natural.
- Enrutamiento automático por modalidad a partir de píxeles y metadatos DICOM.
- Ejecución selectiva de pesos para reducir el coste por petición (~114B servidos frente a 229,6B registrados).
- Runtimes de despliegue en ONNX, PyTorch y vLLM.
- Tool calling y capacidades de agente: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Triage de estudios de rayos X de tórax: el enrutador detecta la modalidad CXR, activa los codificadores y cabezales de clasificación y detección pertinentes y devuelve candidatos priorizados para revisión radiológica.
- Gestión de TC y RM en servicios con volumen alto: la ejecución selectiva (~114B por petición en lugar de los 229,6B del registro) permite atender estudios de forma más económica que cargando todo el conjunto.
- Investigación en neuroimagen: los módulos de percepción y segmentación de neuroimagen pueden integrarse en pipelines de estudio poblacional, siempre con validación clínica externa.
- Generación de borradores de informes: los redactores en BF16 con vLLM construyen texto a partir de las salidas de los votantes de visión-lenguaje para revisión posterior por un especialista.
- Detección de hallazgos anómalos en PET y ecografía: los cabezales de detección por modalidad sirven como segundas lecturas automatizadas en contextos de investigación.
- Evaluación comparativa de modelos de imagen médica: el formato de manifiesto y registro facilita sustituir componentes y medir el impacto de cada uno sobre benchmarks etiquetados.
- Prototipado de sistemas de información hospitalaria: el runtime ONNX permite incrustar codificadores en entornos de inferencia sin GPU de gran formato donde solo se activen algunas modalidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reclama precisión hasta ejecutar un benchmark etiquetado y estratificado por pacientes, y que diez escaneos de prueba solo validan la infraestructura.

## Requisitos de hardware

- VRAM estimada: no disponible. El registro completo ocupa 331,3 GB en disco; cada petición materializa ~114B de parámetros en FP16, INT4/FP8 y BF16 según el rol, por lo que la VRAM efectiva depende de las modalidades enrutadas.
- GPU recomendadas: no disponibles de forma explícita; los votantes requieren vLLM con soporte de INT4/FP8 y los redactores BF16, lo que apunta a aceleradores de datacenter (A100, H100 o equivalentes) para servir el conjunto completo.
- GPU de consumo: no disponible; no hay indicación de que quepa en RTX 4090 sin cargar solo una porción mínima de la modalidad.
- Despliegues soportados: ONNX y PyTorch para codificadores, vLLM para votantes y redactores; el repositorio incluye directorios `runtimes/pytorch`, `runtimes/onnx` y `runtimes/vllm`. Ollama, llama.cpp y TGI no aparecen mencionados.
- Latencia y throughput: no disponibles.
- Nota de copia de pesos: `scripts/copy_weights.py` realiza copias del lado del servidor solo dentro de la misma región de almacenamiento de Hugging Face; en otro caso hace una transferencia local explícita.

## Comparativa con modelos similares

No disponibles en la información proporcionada. No se identifican modelos comparables con el mismo formato de ensemble enrutado multimodal para imagen médica en los datos de la ficha.

## Limitaciones y advertencias

- Uso exclusivo en investigación: no es un dispositivo médico y no hay validación clínica ni regulatoria declarada.
- No hay pesos propios: todos los shards se copian desde releases upstream y las licencias viajan con cada componente; los pesos NC o con acceso restringido están marcados como `requires_approval` en el manifiesto.
- El modelo no funciona con `AutoModel.from_pretrained`; requiere el enrutador y el código de agregación, y los nombres de archivo por rol deben respetarse.
- Precisión no demostrada: diez escaneos de prueba solo verifican el enrutamiento y la carga, no el rendimiento diagnóstico.
- Arquitecturas heterogéneas: no se pueden fusionar mediante promediado de tensores, por lo que la consistencia entre votantes depende del código de agregación.
- Sesgos y riesgos de alucinación en imagen médica: no documentados en la ficha; se recomienda auditoría independiente por subgrupos demográficos y por tipo de patología.
- Longitud de contexto e idiomas no declarados, lo que impide estimar el comportamiento en informes largos o datos no anglosajones.
- Repositorio muy grande (331,3 GB) con solo 13 descargas y 1 like en el momento de la consulta; madurez del proyecto baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/treasurenleanya/Kynox-AI-1.0
- Repositorio citado en la model card para la copia de pesos: https://huggingface.co/treasurenleanya/kynox-ai-ensemble
- Manifiesto de pesos: `indexes/weight_manifest.json` dentro del repositorio
- Script de copia: `scripts/copy_weights.py` dentro del repositorio
- Paper, blog, demos y repositorios adicionales: no disponibles en la información proporcionada.
