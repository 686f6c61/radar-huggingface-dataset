# waymark-ai/waymark-pii-healthcare-electra-small

## Resumen

Waymark PII Healthcare Electra Small es un modelo de clasificación de tokens (token-classification) desarrollado por waymark-ai, orientado a la desidentificación de información de salud protegida (PHI) e información personal identificable (PII) conforme a los 18 identificadores de la regla HIPAA Safe Harbor (45 CFR § 164.514(b)(2)). Se construye sobre el discriminador de google/electra-small-discriminator, con 13.489.947 parámetros, y se distribuye en formato ONNX cuantizado a INT8 por canal (13,49 MB) además de los pesos originales en safetensors (52 MB en FP32).

Su relevancia radica en que ejecuta la redacción de PHI/PII íntegramente en el cliente, dentro de un navegador (Chrome WebAssembly mediante onnxruntime-web) o en CPU, sin que ningún dato clínico abandone el dispositivo del usuario y sin depender de expresiones regulares como respaldo. Está entrenado con un proceso de auto-mejora recursiva generativa adversarial (RSI) de 14 rondas y ajustado específicamente al dominio sanitario, preservando códigos clínicos como ICD-10-CM, CPT, HCPCS, DRG, NDC, LOINC y variantes HGVS/RefSeq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Electra (discriminador), token-classification |
| Parametros totales | 13.489.947 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con ventana deslizante) |
| Tipos de cuantizacion | INT8 por canal (QUInt8 ONNX); FP32 en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_int8_pc.onnx) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Electra en su variante de discriminador, adaptada a clasificación de tokens para etiquetar y redactar entidades sensibles. Los pesos base provienen de google/electra-small-discriminator y el modelo se entrena sobre una combinación de datasets: waymark-ai/waymark-pii-healthcare-rsi-dataset (conjunto propio), nvidia/Nemotron-PII, masterofaudio2077/medical-pii-multilingual, gretelai/synthetic_pii_finance_multilingual, qiaojin/PubMedQA y AGBonnet/augmented-clinical-notes.

El entrenamiento se realizó mediante 14 rondas de Generative Adversarial Recursive Self-Improvement (RSI), un procedimiento iterativo en el que un banco de ataques adversariales (loopholes zero-day) se acumula y el modelo se refina sobre los casos fallidos. La cuantización INT8 por canal (QUInt8 ONNX) se presenta sin pérdida de rendimiento respecto a FP32 en PyTorch, con una carga en frío de aproximadamente 374 ms en Chrome WebAssembly. El número de tokens de entrenamiento y la composición exacta del dataset no están disponibles en la información proporcionada.

## Capacidades

- Clasificación y redacción de tokens para las 18 categorías de identificadores de HIPAA Safe Harbor.
- Detección de PHI/PII en notas clínicas, exportaciones de EHR, gestión de ingresos (RCM), OCR de fax, transcripción ASR, HL7 v2, X12 837/835/270/271, FHIR JSON, genómica, psiquiatría, obstetricia-ginecología, diálisis, cuidados paliativos y chat de pacientes.
- Preservación de utilidad clínica: mantiene códigos ICD-10-CM, CPT, HCPCS, DRG, NDC, LOINC, variantes HGVS/RefSeq, epónimos, ratios de constantes vitales, estados de EE. UU., años aislados y edades menores o iguales a 89 años.
- Ejecución en navegador mediante WebAssembly (onnxruntime-web) y en CPU, sin salida de datos del dispositivo.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de etiquetado, no generativo).
- Modo de visión, audio o etiquetas think: no disponible.

## Casos de uso

- Desidentificación de notas clínicas en el navegador: el modelo se ejecuta en WebAssembly dentro de Chrome y redacta PHI antes de que el texto se envíe a cualquier backend, cumpliendo con el principio de minimización de datos de HIPAA.
- Limpieza de exportaciones de EHR y RCM antes de análisis: permite procesar lotes de documentos clínicos y facturación preservando códigos ICD-10-CM, CPT, HCPCS, DRG y NDC necesarios para la explotación analítica.
- Redacción de documentos OCR procedentes de fax: al procesar texto ruidoso de OCR de fax, el modelo identifica identificadores HIPAA y mantiene los códigos clínicos, algo crítico en flujos de digitalización histórica.
- Desidentificación de transcripciones ASR de dictado médico: al operar en CPU con latencia de decenas de milisegundos, puede integrarse en pipelines de transcripción para eliminar nombres, fechas y números de historia clínica antes de almacenar.
- Preprocesado de mensajes HL7 v2 y FHIR JSON: el modelo etiqueta entidades sensibles en campos de texto libre de mensajes de interoperabilidad, permitiendo construir capas de anonimización previas a la carga en repositorios de investigación.
- Anonimización de chats con pacientes: al ejecutarse en el cliente, permite redactar PHI en conversaciones en tiempo real sin exponer datos a servidores intermedios.
- Cumplimiento en entornos de investigación con PubMedQA y notas clínicas aumentadas: sirve como filtro previo a la publicación o compartición de datasets clínicos, reduciendo el riesgo de fuga de identificadores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Casos | Metrica | Valor |
|---|---:|---|---:|
| Suite A + Suite B + All-8 Chaos Holdout (Chrome WASM) | 540 | PHI Recall | 1.0000 |
| Suite A + Suite B + All-8 Chaos Holdout (Chrome WASM) | 540 | Clinical Code Preservation (precision) | 1.0000 |
| Suite A + Suite B + All-8 Chaos Holdout (Chrome WASM) | 540 | Zero-Leak Rate (accuracy) | 1.0000 |
| 14-Round Adversarial Zero-Day Loophole Bank (Chrome WASM) | 172 | PHI Recall | 0.9988 |
| 14-Round Adversarial Zero-Day Loophole Bank (Chrome WASM) | 172 | Clinical Code Preservation (precision) | 0.9977 |
| Nemotron-PII Test (400 docs, sliding window) | 400 | Character F1 | 0.9862 |

Desglose adicional declarado en la model card:

| Benchmark | Casos | PHI Recall | Preservacion de codigos | Zero-Leak | WASM p50 / p95 |
|---|---:|---:|---:|---:|---:|
| Suite A — HIPAA RCM | 100 | 100,00% (360/360) | 100,00% (344/344) | 100/100 | 52,4 ms / 58,0 ms |
| Suite B — 18 identificadores HIPAA | 120 | 100,00% (416/416) | 100,00% (347/347) | 120/120 | 32,4 ms / 46,3 ms |
| All-8 Chaos Holdout | 320 | 100,00% (1.848/1.848) | 100,00% (1.404/1.404) | 320/320 | 41,8 ms / 613,0 ms |
| 14-Round Zero-Day Loophole Bank | 172 | 99,88% (1.644/1.646) | 99,77% (1.302/1.305) | 167/172 | 60,6 ms / 679,8 ms |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en INT8 ONNX (13,49 MB de pesos más overhead de runtime); aproximadamente 52 MB en FP32 safetensors.
- GPU recomendadas: no requiere GPU; el modelo está diseñado para CPU y WebAssembly. Puede ejecutarse en cualquier GPU consumer si se desea, pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en CPU de gama baja; también en navegador con WebAssembly.
- Opciones de despliegue: onnxruntime-web (navegador, Chrome WebAssembly), ONNX Runtime en CPU, y la librería transformers con los pesos safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de tokens de este tamaño.
- Latencia y throughput: p50 de 32,4 a 60,6 ms por caso en Chrome WebAssembly monohilo según los benchmarks declarados; p95 de 46,3 a 679,8 ms según el conjunto. Carga en frío de aproximadamente 374 ms.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el modelo base google/electra-small-discriminator tiene la misma arquitectura y número de parámetros (13,49 M), pero no está especializado en PHI/PII sanitario. No se dispone de comparativas con otras soluciones de redacción de PHI (por ejemplo, modelos basados en BERT o DeBERTa de mayor tamaño) en la información proporcionada.

## Limitaciones y advertencias

- Ámbito limitado al dominio sanitario en esta versión: el autor indica explícitamente que la v1 está ajustada a HIPAA Safe Harbor y que la expansión a finanzas, legal, seguros, RR. HH. y otros marcos regulatorios (GDPR, PIPEDA, DPDP, Privacy Act) está planificada para versiones futuras.
- Solo inglés: el modelo declara únicamente el idioma inglés, por lo que su uso en textos en castellano u otros idiomas no está soportado.
- Riesgo de fuga residual: aunque los benchmarks declarados reportan 100% de zero-leak en los conjuntos congelados, el banco adversarial de 172 casos zero-day muestra 167/172 (97,1%) de zero-leak, lo que indica que existen casos límite no cubiertos.
- Resultados no verificados: las métricas del model-index tienen el campo verified en false; deben tratarse como declaraciones del autor.
- Sin datos de sesgo: no se ha publicado información sobre sesgos demográficos o lingüísticos.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos/negativos en la clasificación de entidades; la preservación de códigos clínicos es un requisito crítico y cualquier error puede afectar la utilidad clínica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el cumplimiento de HIPAA depende de la implementación completa del sistema y no solo del modelo.
- Longitud de contexto no especificada: la evaluación con Nemotron-PII se realizó con ventana deslizante, lo que sugiere que documentos largos requieren fragmentación.
- El modelo no es generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su uso debe integrarse en pipelines de etiquetado.

## Enlaces

- Hugging Face: https://huggingface.co/waymark-ai/waymark-pii-healthcare-electra-small
- Dataset propio: https://huggingface.co/datasets/waymark-ai/waymark-pii-healthcare-rsi-dataset
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset medical-pii-multilingual: https://huggingface.co/datasets/masterofaudio2077/medical-pii-multilingual
- Dataset synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Dataset augmented-clinical-notes: https://huggingface.co/datasets/AGBonnet/augmented-clinical-notes
- Modelo base: https://huggingface.co/google/electra-small-discriminator
