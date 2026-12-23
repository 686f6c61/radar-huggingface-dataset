# stefan-hf/names-deberta-v3

## Resumen

`stefan-hf/names-deberta-v3` es un modelo de clasificación de tokens (token classification) en inglés, afinado a partir de `microsoft/deberta-v3-base`, que etiqueta nombres de persona (`PERSON`) y de organización (`ORG`) en texto plano y en texto OCR procedente de documentos empresariales escaneados (cartas, memorandos, formularios, listas, facturas). Está pensado específicamente para tareas de redacción y anonimización de datos personales (PII), no como un NER genérico.

El modelo tiene 183.835.397 parámetros de pesos según los metadatos del Hub y un tamaño de repositorio de 0,7 GB, con pesos en formato safetensors y compatibilidad con la librería `transformers` y con endpoints. Se distribuye bajo licencia CC BY-SA 4.0, condicionada por el uso del conjunto Few-NERD en el entrenamiento.

Su relevancia práctica radica en que ofrece un detector de nombres especializado con métricas publicadas frente a alternativas de la misma tarea (Presidio con spaCy, GLiNER-PII), incluyendo evaluación sobre texto OCR real de documentos escaneados, un escenario donde los modelos NER genéricos suelen degradarse notablemente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer, fine-tuned desde `microsoft/deberta-v3-base`) |
| Parámetros totales | 183.835.397 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de DeBERTa-v3-base; las páginas más largas deben trocearse) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v2 inicializado desde `microsoft/deberta-v3-base` y ajustado para clasificación de tokens con etiquetado BIO de cinco clases: `O`, `B-PERSON`, `I-PERSON`, `B-ORG`, `I-ORG`. La tarea es exclusivamente de extracción de entidades; no genera texto ni tiene cabeza generativa.

El entrenamiento combina tres fuentes supervisadas: Few-NERD (CC BY-SA 4.0) para persona y organización, Nemotron-PII de NVIDIA (CC BY 4.0), donde los nombres y apellidos se fusionan en persona y el nombre de empresa se mapea a organización, y gretel-pii-masking-en-v1 (Apache-2.0) para persona. Además, un 10 % de los ejemplos se sustituyó por páginas sintéticas con diseños de plantilla (cabeceras de carta, firmas, formularios, tablas y listas) escritas como las renderiza un OCR (mayúsculas, formato "Apellido, Nombre", líneas partidas), y en un 15 % adicional los nombres se reescribieron con iniciales. No se usaron documentos escaneados reales durante el entrenamiento. No se documenta el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO, algo esperable en un modelo discriminativo de este tipo.

## Capacidades

- Detección de nombres de persona y de organización en inglés con etiquetado BIO.
- Procesamiento de texto plano limpio y de texto OCR procedente de documentos escaneados (cartas, memorandos, formularios, facturas, listas).
- Robustez parcial ante variantes de OCR: mayúsculas, formato "Apellido, Nombre", líneas partidas e iniciales.
- Integración directa con `sensitive-data-toolkit` como modelo de nombres, y con el pipeline `token-classification` de `transformers` usando `aggregation_strategy="simple"`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador de tokens puro.
- Capacidad multilingüe limitada: entrenado en inglés, encuentra nombres en otros idiomas pero con más omisiones.

## Casos de uso

- Redacción de PII en pipelines de cumplimiento (RGPD, HIPAA): el modelo actúa como detector de nombres de persona y organización antes de enmascarar o eliminar entidades en documentos internos, con la ventaja de que su salida BIO se integra directamente en herramientas de anonimización como `sensitive-data-toolkit`.
- Procesamiento de documentos escaneados en digitalización empresarial: sobre texto OCR de facturas, formularios y cartas, el modelo mantiene un F1 de persona de 84,2 en 150 páginas retenidas de RVL-CDIP-O, frente a 76,3 de spaCy `en_core_web_trf` y 50,8 de `en_core_web_lg`, lo que lo hace adecuado cuando el pipeline incluye OCR.
- Anonimización de registros clínicos o legales en inglés: al detectar nombres de paciente y de organización en cabeceras y firmas, permite sustituirlos antes de compartir documentos con terceros o de usarlos para entrenamiento.
- Preprocesado para entrenamiento de modelos con datos desidentificados: el modelo puede ejecutarse por lotes sobre corpus en inglés para eliminar nombres antes de liberar datasets, con la advertencia de revisar las redacciones críticas.
- Enriquecimiento de metadatos documentales: extracción de organizaciones mencionadas en contratos o correspondencia para indexar y clasificar documentos por entidad.
- Filtrado de datos en pipelines de ingesta: descarte o marcado de documentos que contienen nombres de persona antes de almacenarlos en un repositorio compartido, usando el pipeline de `transformers` con `aggregation_strategy="simple"`.

## Benchmarks y rendimiento

Resultados publicados en la model card (coincidencia exacta de span, F1, sobre los splits de test de las fuentes de entrenamiento):

| Fuente | Persona | Organización |
|---|---|---|
| Few-NERD | 89,8 | 73,3 |
| Nemotron-PII | 99,1 | 97,3 |
| Gretel | 98,1 | No disponible (no etiquetado por completo) |

Nombres de persona en benchmarks externos, medidos dentro de `sensitive-data-toolkit` (precisión / recall en %, una detección cuenta si solapa con un nombre etiquetado):

| Benchmark | Este modelo | Presidio (spaCy) | GLiNER-PII (Knowledgator) |
|---|---|---|---|
| PII-SCOPE | 88 / 99 | 62 / 97 | 86 / 99 |
| REDACT, inglés | 86 / 92 | 68 / 85 | 87 / 89 |
| REDACT, 25 idiomas | 87 / 78 | 24 / 59 | 83 / 78 |
| ai4privacy, inglés | 83 / 88 | 49 / 59 | 58 / 91 |

Sobre 150 páginas retenidas de documentos empresariales escaneados (texto OCR de RVL-CDIP-O; referencia de dos anotadores LLM independientes con adjudicación), el F1 de persona en modo laxo fue 84,2, frente a 76,3 de spaCy `en_core_web_trf`, 66,9 de GLiNER y 50,8 de spaCy `en_core_web_lg`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en fp32/fp16 para los 183,8 M de parámetros, más el overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en RTX 3060, RTX 4090, A100 o H100, aunque para este tamaño las GPU de gama media son suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), endpoints de Hugging Face (el modelo está marcado como `endpoints_compatible`), y `sensitive-data-toolkit` con `--ner-model hf:stefan-hf/names-deberta-v3`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación de tokens.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Rendimiento (persona) |
|---|---|---|---|---|---|
| `stefan-hf/names-deberta-v3` | Encoder DeBERTa-v2, NER de persona y organización | 183,8 M | 512 tokens | CC BY-SA 4.0 | F1 84,2 en OCR RVL-CDIP-O; 86/92 en REDACT inglés |
| Presidio (spaCy `en_core_web_trf`) | Pipeline NER basado en spaCy transformer | No disponible | No disponible | MIT (Presidio) / licencia de spaCy | F1 76,3 en OCR RVL-CDIP-O; 68/85 en REDACT inglés |
| GLiNER-PII (Knowledgator) | Modelo de extracción zero-shot basado en GLiNER | No disponible | No disponible | No disponible | F1 66,9 en OCR RVL-CDIP-O; 87/89 en REDACT inglés |
| spaCy `en_core_web_lg` | Pipeline NER estadístico | No disponible | No disponible | MIT | F1 50,8 en OCR RVL-CDIP-O; 49/59 en ai4privacy inglés |

## Limitaciones y advertencias

- Entrenado solo en inglés: detecta nombres en otros idiomas pero con más omisiones (recall de 78 en REDACT multilingüe frente a 92 en inglés).
- Los nombres de organización son más débiles que los de persona (F1 73,3 en Few-NERD), especialmente revistas, departamentos y marcas.
- Una lista de nombres separados por comas puede devolverse como un único span.
- Los apellidos manuscritos en minúscula en texto OCR se pierden con frecuencia.
- Como cualquier modelo de nombres, omite algunos nombres y etiqueta como nombre elementos que no lo son; las redacciones críticas deben revisarse manualmente.
- Con el tokenizador de DeBERTa-v3, `aggregation_strategy="first"` puede descartar un nombre de pila tras un paréntesis o un salto de línea; se recomienda `"simple"`.
- Las páginas de más de 512 tokens deben trocearse antes de la inferencia.
- Licencia CC BY-SA 4.0: impone obligaciones de compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario; conviene revisar las implicaciones antes de integrarlo en productos cerrados.
- No se han documentado sesgos específicos más allá de los propios de los datasets de entrenamiento (Few-NERD, Nemotron-PII, Gretel), que no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefan-hf/names-deberta-v3
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Toolkit de integración: https://github.com/gxlarson/sensitive-data-toolkit
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
