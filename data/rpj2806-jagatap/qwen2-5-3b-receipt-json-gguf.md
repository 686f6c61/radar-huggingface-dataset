# RPJ2806-Jagatap/qwen2.5-3b-receipt-json-gguf

## Resumen

qwen2.5-3b-receipt-json-gguf es un ajuste fino con QLoRA de Qwen/Qwen2.5-3B-Instruct orientado a una tarea muy concreta: extraer JSON estructurado de recibos (claves `menu`, `sub_total` y `total`) a partir de texto OCR en bruto. Lo publica el usuario RPJ2806-Jagatap y se distribuye en formato GGUF con cuantizacion Q4_K_M (unos 1,93 GB), pensado para inferencia offline sobre CPU mediante Ollama.

El modelo resuelve el paso de post-procesado en pipelines de digitalizacion de tickets: recibe texto plano procedente de un motor OCR y devuelve un objeto JSON validable contra un esquema. La model card describe una decodificacion en dos etapas, primero con `"format": "json"` y, si aparece un `ValidationError` de Pydantic, con decodificacion restringida por JSON Schema, lo que reporta una tasa de validez de esquema del 100 % en su conjunto de evaluacion.

Su relevancia practica esta en el despliegue: al derivar de un Qwen2.5-3B-Instruct cuantizado a 4 bits y acompanarse de un servicio FastAPI con RapidOCR y PostgreSQL/SQLite, permite montar extraccion de recibos sin GPU. La licencia Apache 2.0 facilita el uso comercial del ajuste, aunque el detalle de pesos y linaje debe contrastarse contra la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible de forma verificada; el autor indica "3B" en el nombre y el recuento de parametros de la ficha no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M GGUF (archivo `json_extractor_model-unsloth.Q4_K_M.gguf`, ~1,93 GB) |
| Idiomas soportados | Ingles (`en`) e indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); plantilla de chat Qwen2.5 ChatML (`<|im_start|>...<|im_end|>`) con `Modelfile` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only, y se ajusta mediante QLoRA con Unsloth (notebook `notebooks/finetune_cord_v2.ipynb`). El conjunto de entrenamiento es la particion `train` de `naver-clova-ix/cord-v2`, un corpus de recibos con anotaciones estructuradas. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO; la informacion disponible solo confirma el preentrenamiento instructivo heredado del modelo base.

La innovacion tecnica relevante no esta en la arquitectura, sino en el procedimiento de salida: decodificacion en dos etapas con primaria `"format": "json"` para preservar la distribucion aprendida de CORD-v2 y respaldo automatico a decodificacion restringida por JSON Schema ante un error de validacion de Pydantic. El resultado se cuantiza despues a `Q4_K_M` para ejecucion en CPU con Ollama. El ajuste se complementa con un servicio FastAPI + RapidOCR + PostgreSQL/SQLite publidado en GitHub.

## Capacidades

- Extraccion determinista de JSON de recibos con las claves `menu`, `sub_total` y `total` a partir de texto OCR.
- Generacion de texto conversacional heredada del modelo base (Qwen2.5-3B-Instruct).
- Salida en formato JSON y compatibilidad con decodificacion restringida por JSON Schema.
- Soporte de plantilla de chat ChatML y de `Modelfile` para su uso directo en Ollama.
- Multilingue limitado a ingles e indonesio segun los metadatos del modelo.
- Compatible con endpoints y con el pipeline `text-generation` de Hugging Face.
- No se documenta soporte de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Digitalizacion de tickets en comercio minorista: el modelo recibe el texto OCR de un recibo y devuelve un JSON con partidas, subtotal y total, listo para validar con el esquema de Pydantic y persistir en PostgreSQL o SQLite mediante el servicio companion.
- Contabilidad y gestion de gastos en PYMEs: un pipeline de ingestion de fotografias de ticket usa RapidOCR para extraer texto y este modelo para estructurarlo, alimentando informes de gasto con reconciliacion aritmetica posterior.
- Procesamiento por lotes offline en CPU: al ser un GGUF de ~1,93 GB en Q4_K_M, puede ejecutarse con Ollama en equipos sin GPU para digitalizar archivos historicos de recibos.
- Extraccion en punto de venta o dispositivo de borde: la ventana de contexto no esta documentada, pero el flujo de dos etapas con fallback a JSON Schema permite integrar la extraccion en servicios locales con validacion estricta.
- Construccion de datasets estructurados de recibos: el modelo sirve para anotar o pre-etiquetar texto OCR de recibos y acelerar la creacion de corpus, con revision humana posterior por las limitaciones de precision en lineas de menu.
- Validacion de calidad de OCR: comparar el JSON extraido con el texto OCR permitido medir desviaciones y priorizar revisiones cuando el CER supera 0,10, umbral en el que la model card reporta caida de precision en `total_price`.
- Integracion en aplicaciones web mediante API: el servicio FastAPI asociado expone la extraccion como endpoint, con el modelo como componente de inferencia y el esquema como contrato de salida.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card sobre la particion `test` de CORD-v2 (`n = 100`, `gt_ocr`, `json_with_fallback`):

| Metrica | Resultado |
|---|---|
| Tasa de validez de esquema | 100,0 % (100/100) |
| Tasa de activacion del fallback | 8,0 % (8/100) |
| Precision de `total_price` | 96,84 % (92/95) |
| Precision de `subtotal_price` | 84,62 % |
| Precision de `tax_price` | 85,37 % |
| Precision de partidas de menu | 0,8222 |
| Cobertura de partidas de menu | 0,7735 |
| F1 de partidas de menu | 0,7971 |
| Latencia en CPU (`p50` / `p95`, 100 % CPU) | 52,4 s / 149,3 s |

En fotografias reales de recibos (modo `image` con RapidOCR), la model card indica un 100 % de precision en `total_price` cuando el CER es menor o igual a 0,10, frente a un 50,0 % cuando el CER supera 0,10. No se han publicado comparaciones con modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no hay cifra publicada; el archivo GGUF Q4_K_M ocupa ~1,93 GB, por lo que la huella en memoria sera del orden de ese tamano mas la sobrecarga de contexto y runtime (estimacion no confirmada por el autor).
- GPU recomendadas: no disponible; el modelo esta disenado explicitamente para CPU.
- Compatibilidad con GPU de consumo: el formato Q4_K_M de 3B de parametros es ejecutable en GPUs de consumo con suficiente VRAM, pero no hay verificacion publicada en la informacion proporcionada.
- Despliegue: Ollama (flujo documentado con `Modelfile`), y por extension cualquier runtime compatible con GGUF como llama.cpp; tambien se puede servir el servicio FastAPI companion.
- Latencia medida en CPU: p50 de 52,4 s y p95 de 149,3 s sobre 100 % CPU para la extraccion de recibos evaluada.
- Throughput: no disponible.

## Comparativa con modelos similares

No se proporcionan datos de benchmarks de modelos comparables en la informacion disponible. Referencia por identidad de modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RPJ2806-Jagatap/qwen2.5-3b-receipt-json-gguf | ~3B (no verificado) | no disponible | Extraccion de recibos a JSON | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | ~3B | no disponible | Instrucciones generales | Apache 2.0 (segun ficha del base) | Hugging Face |
| Alternativas especificas para extraccion de recibos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre CORD-v2, con recibos principalmente de Indonesia y de retail/alimentacion en ingles e indonesio; la precision en otros disenos, idiomas o divisas puede variar.
- La calidad de extraccion en imagenes reales depende fuertemente del OCR previo: con CER superior a 0,10 la precision en `total_price` cae al 50,0 % segun la model card.
- Precision moderada en `subtotal_price` (84,62 %), `tax_price` (85,37 %) y en partidas de menu (F1 0,7971), por lo que no conviene usar la salida sin validacion.
- La decodificacion en dos etapas implica que un 8 % de las peticiones recurre al fallback por JSON Schema; conviene instrumentar esa tasa en produccion.
- Riesgo de alucinacion de importes o partidas cuando el texto OCR es ambiguo o incompleto; se recomienda reconciliacion aritmetica y validacion determinista del esquema.
- Latencia elevada en CPU: p95 de 149,3 s por peticion en la evaluacion del autor, poco adecuada para flujos interactivos sin GPU o sin batching asincrono.
- Licencia declarada Apache 2.0 en el ajuste; debe verificarse el cumplimiento de las condiciones del modelo base antes de usos comerciales.
- No hay informacion en la ficha sobre longitud de contexto, composicion de datos de entrenamiento ni sesgos evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/RPJ2806-Jagatap/qwen2.5-3b-receipt-json-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset CORD-v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Servicio companion FastAPI + RapidOCR + PostgreSQL/SQLite: https://github.com/Rushikesh282006/Json-Extractor
