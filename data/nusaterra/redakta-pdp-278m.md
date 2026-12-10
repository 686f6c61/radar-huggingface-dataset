# nusaterra/redakta-pdp-278m

## Resumen

Redakta PDP 278M es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) y en la redacción automática de documentos administrativos indonesios, diseñado para cumplir con la Ley de Protección de Datos Personales de Indonesia (UU PDP, UU n.º 27 de 2022). Lo desarrolla NusaTerra (M. Dedi Irawan y Rivaldo Harviansyah) y se construye sobre `FacebookAI/xlm-roberta-base`, con 277.470.743 parámetros reales según los pesos en safetensors.

El modelo resuelve un problema muy concreto de cumplimiento normativo: ministerios, hospitales, escuelas y empresas indonesias no pueden enviar PDF con datos ciudadanos (NIK, No. KK, NIP, NPWP, pasaportes, direcciones, cuentas bancarias) a APIs de LLM en la nube. Redakta se distribuye en dos formatos, PyTorch safetensors (530 MB) y ONNX INT8 sin dependencia de PyTorch (265 MB), y está pensado para ejecutarse 100% offline en la CPU de un portátil corriente, sin GPU ni internet, con un consumo de RAM de aproximadamente 700–800 MB.

Su relevancia actual radica en la combinación de tres factores: una latencia declarada de 102,2 ms por documento (unas 587 páginas por minuto) en CPU, un rendimiento declarado en F1 de span estricto del 99,73% sobre un conjunto de prueba adversarial emparejado de 150 documentos y una licencia MIT que permite uso comercial sin restricciones. El autor lo presenta como alternativa a LLMs de 7B y 14B parámetros ejecutados en GPU para la misma tarea de extracción de PII.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), clasificación de tokens con etiquetado BIO |
| Parametros totales | 277.470.743 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de xlm-roberta-base; el autor no la declara) |
| Tipos de cuantizacion | INT8 (ONNX, `onnx/model_int8.onnx`, 265 MB); pesos PyTorch en safetensors (530 MB) |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX INT8 |
| Modelo base | FacebookAI/xlm-roberta-base |
| Clases de entidad | 11 (NAMA, NIK, NO_KK, NIP, NPWP, PASPOR, TTL, ALAMAT, NO_HP, EMAIL, REKENING) |
| Pipeline | token-classification |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer XLM-RoBERTa base adaptado a clasificación de tokens con esquema BIO para 11 clases de entidad propias del régimen UU PDP indonesio. El modelo se presenta como un detector "joint" (v2.1) que combina la detección de PII con la preservación explícita de distractores duros (hard negatives): fechas de firma de oficios, códigos presupuestarios DIPA de 16 dígitos y SP2D/APBD de 18 dígitos, números de leyes y de oficios, nombres de hospitales públicos, ministerios y universidades, y nombres de calles de héroes nacionales en encabezados oficiales. El objetivo es que la redacción no destruya contenido administrativo legítimo.

El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo discriminativo de este tipo). Sí se declara el uso de un conjunto de prueba adversarial sintético de administración indonesia con 15 géneros, 4 plantillas no vistas y un 25% de ruido OCR, además de evaluaciones cruzadas sobre IndoNLU NERGRIT y WikiANN-id. La innovación destacable es la optimización para despliegue air-gapped: exportación a ONNX INT8 sin PyTorch y ejecución en CPU con un consumo de memoria acotado.

## Capacidades

- Detección de PII en texto administrativo indonesio para 11 clases: nombres completos con títulos, NIK (16 dígitos), No. KK (16 dígitos), NIP (18 dígitos), NPWP (15/16 dígitos), pasaporte, lugar y fecha de nacimiento, dirección residencial, teléfono/WhatsApp, email personal y número de cuenta bancaria.
- Redacción automática de documentos: el pipeline de token classification permite enmascarar los spans detectados y generar versiones anonimizadas de PDF y texto.
- Preservación de distractores duros: entrenado para no marcar fechas de firma oficiales, códigos DIPA/SP2D/APBD, números de leyes y oficios, edificios públicos ni calles de héroes nacionales.
- Robustez ante ruido OCR: el conjunto de prueba incluye un 25% de ruido OCR declarado.
- Ejecución 100% offline y air-gapped, sin llamadas a APIs externas, apta para entornos con requisitos de soberanía de datos.
- Soporte de dos backends: PyTorch (transformers) y ONNX Runtime INT8 sin PyTorch.
- Capacidades multilingües limitadas a indonesio e inglés; no se declara soporte de tool calling, agentes, visión ni audio (no es un modelo generativo).

## Casos de uso

- Redacción de expedientes en ministerios y administración pública: el modelo detecta NIK, NIP, NPWP y direcciones en oficios y resoluciones antes de publicarlos o compartirlos, cumpliendo con la UU PDP sin enviar documentos a la nube.
- Anonimización de historiales clínicos en hospitales: permite eliminar nombres, fechas de nacimiento, teléfonos y direcciones de informes médicos en CPU local, preservando códigos administrativos y nombres de centros sanitarios públicos.
- Cumplimiento en entidades financieras: detección de números de cuenta, NPWP y datos de contacto en extractos y formularios antes de usarlos en entrenamiento de modelos o en auditorías.
- Procesamiento por lotes en escuelas y universidades: redacción de listados de alumnado y profesorado con NIK, No. KK y direcciones, ejecutable en el portátil del personal administrativo sin infraestructura GPU.
- Pipeline de ingesta documental en sistemas DMS/ECM: integración como paso previo de token classification en flujos de digitalización con OCR, aprovechando la latencia de 102,2 ms por documento en CPU.
- Despliegue en entornos air-gapped y defensa: organizaciones sin conexión a internet pueden ejecutar el ONNX INT8 de 265 MB en CPU para clasificar y redactar documentos sensibles.
- Evaluación de proveedores y auditoría de fuga de datos: uso como detector de referencia para medir la tasa de fuga de PII en otros sistemas o LLM antes de producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente; `verified: false`).

| Modelo | Parametros | Hardware | Strict Span F1 | Fuga PII (<70% cov) | FPR distractores | Latencia (ms/doc) |
|---|---:|---|---:|---:|---:|---:|
| Redakta PDP 278M INT8 ONNX (v2.1) | 277M | CPU offline | 99,73% | 0,00% | 0,44% | 102,2 ms |
| XLM-RoBERTa-large | 560M | T4 GPU | 99,4% | 0,0% | 0,0% | 23,5 ms |
| Qwen2.5-7B + QLoRA (4-bit) | 7.616M | T4 GPU | 98,1% | 1,5% | 1,9% | 21.533,3 ms |
| Qwen2.5-7B-Instruct (2-shot, 4-bit) | 7.616M | T4 GPU | 94,2% | 8,4% | 0,1% | 12.716,5 ms |
| Qwen2.5-14B-Instruct (2-shot, 4-bit) | 14.770M | T4 GPU | 93,9% | 10,8% | 0,0% | 22.719,5 ms |
| Distil-mBERT (cased, 6L) | 135M | T4 GPU | 93,8% | 0,6% | 6,7% | 7,2 ms |
| IndoBERT-base (uncased) | 124M | T4 GPU | 92,6% | 0,2% | 8,4% | 13,0 ms |
| Regex (11 reglas UU PDP) | 0 | CPU offline | 68,5% | 38,6% | 31,8% | 0,2 ms |
| Stock Indo-NER (cahya/bert-base-indonesian-NER) | 124M | CPU offline | 10,8% | 80,1% | 22,8% | 208,1 ms |

Resultados adicionales declarados:

| Evaluacion | Metrica | Valor |
|---|---|---|
| UU PDP 15-Genre Adversarial, 150 documentos emparejados | Strict Span F1 | 99,73% |
| UU PDP 15-Genre Adversarial, 750 documentos no vistos | Strict Span F1 | 99,56% |
| UU PDP 15-Genre Adversarial, 750 documentos no vistos | Fuga PII (<70% cov) | 0,03% |
| UU PDP 15-Genre Adversarial, 750 documentos no vistos | FPR distractores | 0,74% |
| IndoNLU NERGRIT (cross-domain) | Strict PER F1 | 81,60% |
| WikiANN-id (cross-domain) | Strict PER F1 | 82,59% |

## Requisitos de hardware

- VRAM: 0 GB en el camino ONNX INT8 (ejecución en CPU); en PyTorch con GPU, el modelo de 277M ocupa aproximadamente 0,53 GB en fp32 y unos 0,27 GB en INT8.
- RAM: aproximadamente 700–800 MB en el despliegue ONNX INT8 en CPU, según el autor.
- GPU recomendadas: no requiere GPU; el autor reporta T4 como referencia de comparación para los modelos rivales. Cualquier GPU consumer (RTX 3060, RTX 4090) puede ejecutarlo en PyTorch sin problema de memoria.
- Cabe en cualquier portátil consumer: el despliegue objetivo es CPU de portátil corriente, sin acelerador.
- Opciones de despliegue: transformers con safetensors, ONNX Runtime con `onnx/model_int8.onnx` (sin PyTorch); no se declara soporte explícito de vLLM, llama.cpp, Ollama ni TGI (no procede para un encoder de clasificación, salvo TGI con soporte de token classification).
- Latencia y throughput declarados: 102,2 ms por documento y 587 documentos por minuto en CPU con ONNX INT8; el autor lo presenta como 211 veces más rápido que un Qwen2.5-7B con QLoRA en T4 (21.533,3 ms/doc).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (span estricto) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Redakta PDP 278M | 277M | No disponible | 99,73% (150 docs) | MIT | Hugging Face + app de escritorio |
| XLM-RoBERTa-large | 560M | No disponible | 99,4% | MIT | Hugging Face |
| IndoBERT-base | 124M | No disponible | 92,6% | No disponible en la información | Hugging Face |
| Distil-mBERT (cased, 6L) | 135M | No disponible | 93,8% | No disponible en la información | Hugging Face |
| Qwen2.5-7B-Instruct + QLoRA | 7.616M | No disponible | 98,1% | No disponible en la información | Hugging Face |

La comparación es directa en la tarea de detección de PII indonesia: Redakta supera en F1 estricto a XLM-RoBERTa-large (560M) con la mitad de parámetros y sin GPU, y supera ampliamente a los modelos NER indonesios genéricos (IndoBERT, Distil-mBERT) y a los LLM en modo few-shot. El coste es que solo cubre indonesio e inglés y una taxonomía fija de 11 entidades.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse como cifras de la model card, no como evaluación independiente.
- El rendimiento cae fuera del dominio administrativo: en NER de prosa real el F1 estricto de persona baja a 81,60% (NERGRIT) y 82,59% (WikiANN-id), muy por debajo del 99,73% del conjunto adversarial sintético.
- Cobertura lingüística limitada a indonesio e inglés; no se declara soporte de otros idiomas.
- Taxonomía cerrada de 11 clases: entidades fuera de esa lista (por ejemplo, datos de menores, biometría o identificadores sectoriales) no se detectan.
- Riesgo de falso negativo y de falso positivo: aunque el autor declara 0,00% de fuga y 0,44% de FPR en el conjunto emparejado, en producción con documentos reales y OCR variable estas cifras pueden degradarse.
- Dependencia de la calidad del OCR en el pipeline previo; el autor solo declara robustez ante un 25% de ruido OCR en su conjunto de prueba.
- No es un modelo generativo: no redacta texto por sí mismo, solo etiqueta spans; la anonimización requiere un paso posterior de enmascarado.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las obligaciones de la UU PDP sobre el tratamiento de datos personales en el propio proceso de redacción.
- Advertencia de gobernanza: la detección automática no sustituye una revisión humana en flujos regulados; se recomienda auditar muestras antes de publicar documentos redactados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nusaterra/redakta-pdp-278m
- Web del producto y app de escritorio offline: https://redakta.nusaterra.site
- Web de NusaTerra: https://nusaterra.site
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset IndoNLU NERGRIT (referencia de evaluación): no disponible enlace directo en la información proporcionada
- Dataset WikiANN-id (referencia de evaluación): no disponible enlace directo en la información proporcionada
