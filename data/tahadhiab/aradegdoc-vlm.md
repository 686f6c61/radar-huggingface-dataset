# tahadhiab/aradegdoc-vlm

## Resumen

AraDegDoc-VLM-2B es un modelo vision-lenguaje de 2.000 millones de parametros desarrollado por Taha Dhiab (usuario `tahadhiab`) y afinado mediante LoRA sobre `Qwen/Qwen3.5-2B`. Su proposito es la extraccion estructurada en JSON de documentos arabes y bilingues arabe/ingles en estado degradado (escaneos borrosos, oclusiones, ruido), con un enfasis explicito en la calibracion de la abstención: el modelo debe devolver `null` cuando un campo esta ausente o es ilegible, en lugar de inventarlo.

El modelo se ha entrenado sobre el benchmark propio AraDegDoc-Bench, compuesto por plantillas sinteticas, y se evalua con metricas especificas de extraccion (KV-F1), sobre-extraccion, falsa abstención y preservacion del sistema de numeracion (arabigo-indico frente a occidental). Es relevante porque aborda un problema poco cubierto: la mayoria de los VLM genericos sobre-extraen campos y alucinan valores en documentos arabes degradados, y este modelo reduce la sobre-extraccion un 11,3x respecto a su base.

La arquitectura subyacente es la de Qwen3.5-2B (transformer multimodal con vision encoder), sobre la que se aplica un adaptador LoRA de rango 16. El contexto, los parametros exactos del vision encoder y el resto de especificaciones del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) sobre Qwen3.5-2B + adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 2B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en el ejemplo de inferencia; el entrenamiento uso `load_in_4bit=False`; no se documentan otros formatos |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un VLM de 2B parametros que combina un transformer de lenguaje con un encoder de vision. Sobre el se entrena un adaptador LoRA con rango 16 y `lora_alpha=32`, manteniendo el modelo base en FP16 (sin cuantizacion 4-bit durante el entrenamiento). El ajuste se realizo en una unica GPU NVIDIA T4, con 20 pasos de warmup, 3 epocas y 552 pasos totales, alcanzando un pico de 4,997 GB de VRAM y una velocidad media de decodificacion de 14,73 tok/s.

Los datos de entrenamiento proceden de AraDegDoc-Bench, un conjunto de plantillas sinteticas de documentos arabes y bilingues degradados. No se especifica el numero de tokens ni la composicion exacta del dataset mas alla de su origen sintetico. La innovacion tecnica principal es la calibracion de la abstención: el modelo se entrena para emitir `null` en campos ausentes o ilegibles y para preservar literalmente el sistema de numeracion (arabigo-indico frente a occidental), ademas de producir JSON estrictamente valido contra un esquema fijo.

## Capacidades

- Extraccion estructurada de documentos a JSON estricto contra un esquema predefinido (AraDegDoc JSON schema).
- Abstención calibrada: devuelve `null` en campos ausentes o ilegibles en lugar de inventar valores.
- Preservacion del sistema de numeracion: distingue y conserva digitos arabigo-indicos frente a occidentales de forma verbatim.
- Comprension de documentos arabes y bilingues arabe/ingles en estado degradado (borrosidad, oclusion, ruido).
- Procesamiento de imagenes de documentos (recibos, formularios, registros) mediante pipeline de vision-lenguaje.
- Generacion determinista con `do_sample=False` en el ejemplo de inferencia, adecuada para extraccion reproducible.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de recibos y facturas arabes: el modelo extrae campos estructurados (importes, fechas, conceptos) a JSON valido, con abstención en campos ilegibles, lo que reduce errores en pipelines contables.
- Procesamiento de formularios bilingues arabe/ingles: adecuado para administraciones y empresas que manejan documentacion en ambos idiomas y necesitan normalizar datos a un esquema comun.
- Extraccion en documentos escaneados de baja calidad: el modelo esta entrenado especificamente sobre degradaciones (L2/L3) y admite un preprocesado opcional de enfoque (UnsharpMask) que eleva el KV-F1 en escaneos borrosos hasta 0,7049 en L2+L3.
- Automatizacion de back-office en banca o seguros: extraccion de campos de registros y polizas con garantia de JSON parseable (1,0000 en parse y schema valid) para integracion directa en bases de datos.
- Preservacion de numerales en contextos legales o fiscales: al no convertir digitos arabigo-indicos a occidentales, el modelo es apto para documentos donde la representacion literal del numero tiene validez juridica.
- Pipelines de enriquecimiento documental con abstención: cuando se prefiere un campo vacio a un valor erroneo, la baja tasa de falsa abstención (0,0003) y la reduccion de sobre-extraccion permiten enrutar solo los campos dudosos a revision humana.
- Prototipado rapido en GPU de consumo: con 4,997 GB de pico de VRAM en entrenamiento y un modelo de 2B, puede desplegarse en estaciones de trabajo modestas para pruebas de concepto de extraccion documental.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `test_paired` (n=364, 91 clusters de `base_doc_id`):

| Metrica | AraDegDoc-VLM-2B | Qwen3.5-2B base | NuExtract3 |
|---|---|---|---|
| KV-F1 | 0,6369 (IC 95% [0,6106, 0,6638]) | 0,3922 | 0,5430 |
| Sobre-extraccion (global) | 0,0272 | 0,3084 | no disponible |
| Sobre-extraccion en campos ocluidos ilegibles | 0,0000 | no disponible | no disponible |
| Falsa abstención | 0,0003 (IC 95% [0,0000, 0,0011]) | no disponible | no disponible |
| Error de sistema de numeracion | 0,0000 | 0,1399 | no disponible |
| JSON parse valido | 1,0000 | no disponible | no disponible |
| Schema valido | 1,0000 | no disponible | no disponible |

KV-F1 por nivel de degradacion: L0=0,6099, L1=0,6325, L2=0,6312, L3=0,6815.

Ablacion de inferencia con `UnsharpMask(radius=2, percent=150, threshold=3)` sobre `test_paired_L2_L3` (n=182): KV-F1 global 0,7049 (IC 95% [0,6781, 0,7303]); L2 pasa de 0,6312 a 0,6911 (+5,99 puntos) y L3 de 0,6815 a 0,7213 (+3,98 puntos).

Evaluacion fuera de distribucion sobre `test_real` (LedgerLens, n=100): KV-F1 0,2778 (IC 95% [0,2518, 0,3060]), sobre-extraccion 0,9500, falsa abstención 0,1963, error de sistema de numeracion 0,0211; NuExtract3 obtiene 0,6722 de KV-F1 en el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 2B parametros; en FP16 requiere aproximadamente 4-5 GB de VRAM para pesos, mas memoria para el encoder de vision y el contexto (cifra exacta no disponible). El entrenamiento LoRA registro un pico de 4,997 GB en una T4.
- GPU recomendadas: NVIDIA T4 (validada en entrenamiento), asi como A100, H100 o RTX 4090 para mayor throughput; cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutar inferencia en FP16.
- GPU de consumo: si, cabe en tarjetas consumer de gama media-alta (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) en FP16.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoProcessor` y `AutoModelForImageTextToText`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 14,73 tok/s de decodificacion media durante el entrenamiento en T4; no se publican cifras de latencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV-F1 (test_paired) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B | 2B | no disponible | 0,6369 | MIT | Hugging Face |
| Qwen3.5-2B (base) | 2B | no disponible | 0,3922 | no disponible | Hugging Face |
| NuExtract3 | no disponible | no disponible | 0,5430 (0,6722 en test_real) | no disponible | no disponible |

NuExtract3 supera a AraDegDoc-VLM-2B en el conjunto fuera de distribucion `test_real` (0,6722 frente a 0,2778 de KV-F1), lo que refleja la brecha de generalizacion del adaptador entrenado solo con plantillas sinteticas. En el conjunto sintetico `test_paired`, AraDegDoc-VLM-2B supera tanto a su base como a NuExtract3.

## Limitaciones y advertencias

- Sobreajuste a plantillas sinteticas: el adaptador se entreno exclusivamente con plantillas sinteticas y generaliza mal a documentos reales; en `test_real` (LedgerLens) la sobre-extraccion alcanza 0,9500 y el KV-F1 cae a 0,2778, con un `mean_length_ratio` de 2,4296 (genera salidas mas largas de lo esperado).
- Riesgo de alucinacion en dominios fuera de distribucion: aunque la abstención esta calibrada en el dominio sintetico (falsa abstención 0,0003), en documentos reales la falsa abstención sube a 0,1963 y la sobre-extraccion se dispara.
- Dependencia del preprocesado: el rendimiento en escaneos borrosos mejora notablemente con `UnsharpMask`, por lo que sin ese paso los resultados en L2/L3 son inferiores.
- Cobertura limitada de idiomas: solo arabe e ingles; no se documenta soporte de otros idiomas.
- Esquema fijo: el modelo esta disenado para un unico esquema JSON (AraDegDoc); no se documenta flexibilidad para esquemas arbitrarios.
- Datos no disponibles: no se publican sesgos conocidos, longitud de contexto, composicion del dataset ni rendimiento en tareas ajenas a la extraccion documental.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene verificar por separado.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la evaluacion congelada corresponde a `v0.1.0-eval-freeze`; conviene tratar los resultados como preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/aradegdoc-vlm
- Dataset de benchmark: https://huggingface.co/datasets/tahadhiab/aradegdoc-bench
- Repositorio GitHub y evaluacion congelada (v1.1.0): https://github.com/tahadeab-ai/aradegdoc-bench
- Informe tecnico PDF (v1.1.0): https://github.com/tahadeab-ai/aradegdoc-bench/releases/download/v1.1.0/aradegdoc_technical_report.pdf
- Demo interactiva: https://huggingface.co/spaces/tahadhiab/aradegdoc-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
