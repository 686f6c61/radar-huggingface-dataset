# treasurenleanya/kynox-ai-ensemble

## Resumen

Kynox AI Ensemble es un repositorio de orquestación para un ensemble enrutado de modelos de imagen médica, publicado por el usuario treasurenleanya bajo el identificador `treasurenleanya/kynox-ai-ensemble`. No se trata de un único checkpoint denso, sino de una configuración de encoders, votantes y writers con rutas de safetensors basadas en roles, un índice explícito y un router que carga únicamente las modalidades que requiere cada estudio. El repositorio declara un ensemble registrado de aproximadamente 600B de parámetros, con un layout seleccionado de 480,71B repartidos en 45 componentes únicos, de los que se sirven unos 114B por petición.

El proyecto está etiquetado como `medical-imaging`, `ensemble`, `safetensors` y `research`, con licencia `other` y nombre de licencia `mixed-upstream`. Es relevante ahora porque propone una arquitectura de despliegue modular para imagen médica (radiografía de tórax, TC, etc.) en lugar de un modelo monolítico, aunque el propio autor advierte de que se trata de un scaffold de investigación sin pesos comprometidos en el repositorio y sin precisión declarada hasta ejecutar un benchmark etiquetado y estratificado por paciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble enrutado de componentes heterogéneos (encoders, voters, writers, perception heads); no es una red neuronal única fusionada |
| Parametros totales | ~600B registrados; layout seleccionado de 480,71B en 45 componentes únicos; ~114B servidos por petición |
| Parametros activos | No disponible (no es un MoE clásico; el enrutado es por modalidad y rol) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoders en FP16; voters en INT4/FP8; writers en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | `other` / `mixed-upstream` (las licencias viajan con cada fuente; los pesos NC o con acceso restringido se marcan como `requires_approval`) |
| Formato de pesos | safetensors (también ONNX y PyTorch para encoders; vLLM para voters y writers) |

## Arquitectura y entrenamiento

El ensemble se organiza en cuatro capas funcionales: 34 slots de encoder, 10 voters, 2 writers y 6 perception heads. Los encoders se cargan en FP16 en ONNX o PyTorch; los voters en vLLM con cuantización INT4 o FP8; los writers en vLLM en BF16. Un router ligero en CPU lee píxeles y metadatos DICOM para seleccionar la porción de modalidad correspondiente, de modo que solo se materializan los pesos enrutados y el resto permanece en frío. El repositorio incluye directorios de `routing`, `aggregation`, `modality_selection` y `confidence` dentro de `inference/`, además de runtimes para PyTorch, ONNX y vLLM.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre si hubo RLHF o DPO. El autor indica explícitamente que no se han comprometido pesos en el scaffold: los shards se copian desde sus releases oficiales bajo sus propias licencias y se indexan en `indexes/weight_manifest.json`, que conserva la procedencia y la licencia de cada fuente. La copia se realiza en el servidor mediante `scripts/copy_weights.py`, que solo funciona dentro de la misma región de almacenamiento de Hugging Face; en caso contrario, recurre explícitamente a una transferencia local.

## Capacidades

- Percepción de imagen médica mediante 6 perception heads y 34 slots de encoder orientados a modalidades como radiografía de tórax y TC.
- Segmentación, clasificación y detección, según los directorios `segmentation/`, `classification/` y `detection/` del scaffold.
- Votación y agregación de predicciones mediante 10 voters (modelos visión-lenguaje) y 2 writers de lenguaje.
- Enrutado por modalidad basado en píxeles y metadatos DICOM, con carga selectiva de pesos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: arquitectura de ensemble enrutado con router en CPU y agregación por confianza; no se describe modo thinking, visión general ni audio.

## Casos de uso

- Triage de radiografías de tórax: el router selecciona los encoders de la modalidad CXR y los voters correspondientes, de modo que solo se cargan los ~114B servidos por petición y no los ~600B registrados.
- Apoyo a lectura de TC: los perception heads de detección y los encoders de TC procesan el estudio, y los writers generan un informe estructurado en lenguaje natural a partir de las salidas agregadas.
- Investigación en pipelines multimodales: el scaffold permite sustituir componentes individuales (encoders, voters, writers) sin reentrenar el conjunto, gracias a las rutas de safetensors basadas en roles.
- Validación de arquitecturas de ensemble: los directorios `evaluation/benchmarks` y `evaluation/validation` permiten ejecutar benchmarks etiquetados y estratificados por paciente antes de declarar precisión.
- Despliegue con requisitos de licencia mixtos: el `weight_manifest.json` marca los pesos NC o con acceso restringido como `requires_approval`, lo que facilita auditar qué componentes pueden usarse comercialmente.
- Prototipado de agregación por confianza: el módulo `inference/confidence` permite combinar votos de los 10 voters y ponderar la salida de los writers antes de emitir una conclusión.
- Integración en entornos hospitalarios con DICOM: el router lee metadatos DICOM en CPU y decide la modalidad, lo que encaja con flujos PACS que ya entregan estudios con esas etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor advierte explícitamente de que no se declara precisión hasta ejecutar un benchmark etiquetado y estratificado por paciente, y que diez escaneos de humo demuestran la plomería, no la precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el layout servido por petición es de ~114B parámetros, con encoders en FP16, voters en INT4/FP8 y writers en BF16, lo que implica requisitos muy elevados por componente.
- GPU recomendadas: no disponible; el repositorio menciona runtimes de PyTorch, ONNX y vLLM, pero no especifica GPU concretas.
- Cabe en GPU de consumo: no disponible; por el tamaño servido (~114B) y el uso de vLLM con BF16 en writers, no es esperable que quepa en GPU de consumo.
- Opciones de despliegue: vLLM (voters y writers), ONNX o PyTorch (encoders), router en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (ensembles enrutados de imagen médica) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un ensemble enrutado, no una red neuronal única fusionada: arquitecturas distintas no se pueden promediar por tensores.
- Un único `AutoModel.from_pretrained` no lo orquesta; el router y el código de agregación forman parte del modelo.
- No se han comprometido pesos en el scaffold; los shards se copian desde sus releases oficiales bajo sus propias licencias.
- La precisión no está declarada hasta ejecutar un benchmark etiquetado y estratificado por paciente.
- Licencia mixta (`mixed-upstream`): cada componente conserva su licencia de origen y los pesos NC o con acceso restringido requieren aprobación explícita.
- Uso declarado solo para investigación; no hay evidencia de validación clínica ni regulatoria.
- Idiomas soportados no disponibles; el foco está en imagen médica y metadatos DICOM.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; los writers de lenguaje podrían generar texto plausible sin respaldo en la imagen, pero no hay datos al respecto.
- La copia en servidor de pesos solo funciona dentro de la misma región de almacenamiento de Hugging Face; en otro caso se recurre a transferencia local.

## Enlaces

- Hugging Face: https://huggingface.co/treasurenleanya/kynox-ai-ensemble
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
