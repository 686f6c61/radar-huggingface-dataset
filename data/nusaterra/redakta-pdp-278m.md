# nusaterra/redakta-pdp-278m

## Resumen

Redakta PDP 278M es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII) en documentos administrativos indonesios, conforme a la ley de protección de datos de Indonesia UU PDP (UU n.º 27 de 2022). Lo desarrolla NusaTerra (M. Dedi Irawan y Rivaldo Harviansyah) y se construye sobre el encoder multilingüe XLM-RoBERTa-base, con 277 millones de parámetros en total.

El modelo resuelve un problema concreto de cumplimiento normativo: ministerios, hospitales, colegios y empresas indonesias no pueden enviar PDF con datos ciudadanos (NIK, número de tarjeta familiar, NIP, NPWP, pasaporte, dirección, cuenta bancaria) a APIs de LLM en la nube. Redakta se ejecuta íntegramente en local sobre CPU de portátil, sin GPU ni conexión, con un consumo de memoria de aproximadamente 700-800 MB y una latencia declarada de 102,2 ms por documento (unas 587 páginas por minuto).

Es relevante porque ofrece detección de PII de alta precisión en un formato ligero (INT8 ONNX de 265 MB) pensado para entornos air-gapped, con licencia MIT y sin dependencia de PyTorch en su variante ONNX. Cubre 11 clases de entidad con esquema BIO y está entrenado explícitamente para no confundir datos personales con distractores administrativos públicos (fechas de firma, códigos presupuestarios, nombres de hospitales o calles).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-base) con cabeza de clasificación de tokens BIO |
| Parámetros totales | 277.470.743 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa-base admite hasta 512 tokens de entrada) |
| Tipos de cuantización | INT8 (ONNX); pesos originales en safetensors (FP32/BF16 según artefacto) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (530 MB) y ONNX INT8 (265 MB) |
| Pipeline | token-classification |
| Etiquetas de entidad | 11 clases UU PDP en esquema BIO: NAMA, NIK, NO_KK, NIP, NPWP, PASPOR, TTL, ALAMAT, NO_HP, EMAIL, REKENING |
| Tamaño del repositorio | 0,9 GB |
| Modelo base | FacebookAI/xlm-roberta-base |

## Arquitectura y entrenamiento

Redakta PDP 278M parte de XLM-RoBERTa-base, un encoder transformer multilingüe preentrenado, y añade una cabeza de clasificación de tokens con etiquetado BIO para las 11 clases de PII definidas por la UU PDP indonesia. El modelo se distribuye en dos artefactos: pesos PyTorch en safetensors (530 MB) y una versión ONNX cuantizada a INT8 (265 MB) que no requiere PyTorch para inferencia.

Según la model card, el entrenamiento se orienta a un conjunto adversarial de 15 géneros de documentos administrativos indonesios, con inclusión de plantillas no vistas y ruido OCR (25 % en el conjunto de prueba completo). El diseño pone énfasis en los hard-negatives: el modelo se entrena para preservar contenido público legítimo (fechas de firma oficiales, códigos DIPA de 16 dígitos, códigos SP2D/APBD de 18 dígitos, números de ley y de expediente, nombres de hospitales, ministerios y universidades, y calles con nombres de héroes en cabeceras oficiales) sin marcarlo como PII. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO (en un modelo de clasificación de tokens no es el procedimiento habitual).

## Capacidades

- Detección de PII en texto administrativo indonesio en 11 clases: nombres completos con títulos, NIK (16 dígitos), número de tarjeta familiar (16 dígitos), NIP (18 dígitos), NPWP (15/16 dígitos), pasaporte, lugar y fecha de nacimiento, dirección residencial, teléfono/WhatsApp personal, correo personal y número de cuenta bancaria.
- Clasificación de tokens con esquema BIO, apta para extracción de spans exactos y para pipelines de redacción (sustitución o enmascarado).
- Distinción explícita entre datos personales y distractores públicos administrativos, con tasas de falsos positivos declaradas entre 0,00 % y 0,44 % en el conjunto de prueba emparejado.
- Ejecución offline en CPU sin GPU y sin conexión a internet (air-gapped), con variante ONNX INT8 que no requiere PyTorch.
- Capacidad multilingüe limitada a indonesio e inglés, heredada del encoder XLM-RoBERTa-base.
- No dispone de generación de texto, razonamiento generativo, tool calling, capacidades de agente, visión ni audio: es un modelo discriminativo de etiquetado de tokens.

## Casos de uso

- Redacción de expedientes en ministerios y administraciones públicas: el modelo detecta NIK, NIP, NPWP y direcciones en PDF y formularios antes de su publicación o cesión, permitiendo cumplir la UU PDP sin sacar los documentos de la red interna.
- Anonimización en hospitales: se aplica sobre historiales y altas para enmascarar nombres, fechas de nacimiento y teléfonos de pacientes antes de compartir datos con terceros o para investigación, ejecutándose en el propio centro sin GPU.
- Protección de datos en centros educativos: redacción de listados de alumnado y profesorado (nombres, NIK de tutores, direcciones, correos) en matrículas y actas antes de su archivado o envío externo.
- Cumplimiento en banca y finanzas: detección de números de cuenta (REKENING) y NPWP en documentación de clientes para enmascarar antes de procesos de auditoría o de subida a sistemas en la nube.
- Preprocesado para pipelines de LLM: uso como filtro previo que redacta la PII de un documento y permite enviar después el texto saneado a un modelo generativo en la nube, reduciendo el riesgo de fuga de datos personales.
- Despliegue en aplicaciones de escritorio offline: integración en la app de escritorio de NusaTerra (Windows, macOS, Linux) o en herramientas internas mediante el artefacto ONNX INT8 de 265 MB, con latencia de ~102 ms por documento en CPU.
- Auditoría y clasificación de archivos históricos: barrido masivo de repositorios documentales para localizar y marcar expedientes que contienen PII, aprovechando el throughput de ~587 documentos por minuto en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea / conjunto | Métrica | Valor |
|---|---|---|
| Detección PII UU PDP, conjunto adversarial 150 docs emparejados | Strict Span F1 | 99,73 % |
| Detección PII UU PDP, conjunto completo 750 docs no vistos | Strict Span F1 | 99,56 % |
| Fuga de PII (<70 % cobertura), 150 docs emparejados | Tasa de fuga | 0,00 % |
| Falsos positivos sobre distractores públicos, 150 docs emparejados | FPR | 0,44 % |
| NER de personas en prosa real indonesia (IndoNLU NERGRIT) | Strict PER F1 | 81,60 % |
| NER de personas en Wikipedia indonesia (WikiANN-id) | Strict PER F1 | 82,59 % |

Comparativa declarada en la model card (conjunto de 150 documentos emparejados):

| Modelo | Parámetros | Hardware | Strict Span F1 | Fuga PII (<70 % cob.) | FPR distractores | Latencia (ms/doc) |
|---|---:|---|---:|---:|---:|---:|
| Indo-NER stock (cahya/bert-base-indonesian-NER) | 124M | CPU offline | 10,8 % | 80,1 % | 22,8 % | 208,1 |
| ner-pii-indonesian-mini (OSS) | 11M | CPU offline | 12,1 % | 18,9 % | 87,0 % | 180,5 |
| Motor de regex (11 reglas UU PDP) | 0 | CPU offline | 68,5 % | 38,6 % | 31,8 % | 0,2 |
| Híbrido NER stock + regex | 124M | CPU offline | 65,3 % | 24,5 % | 33,6 % | 208,3 |
| Qwen2.5-7B-Instruct (2-shot, 4-bit NF4) | 7.616M | GPU T4 | 94,2 % | 8,4 % | 0,1 % | 12.716,5 |
| Qwen2.5-14B-Instruct (2-shot, 4-bit NF4) | 14.770M | GPU T4 | 93,9 % | 10,8 % | 0,0 % | 22.719,5 |
| Qwen2.5-7B-Instruct + QLoRA (4-bit) | 7.616M | GPU T4 | 98,1 % | 1,5 % | 1,9 % | 21.533,3 |
| IndoBERT-base (uncased) | 124M | GPU T4 | 92,6 % | 0,2 % | 8,4 % | 13,0 |
| Distil-mBERT (cased, 6L) | 135M | GPU T4 | 93,8 % | 0,6 % | 6,7 % | 7,2 |
| XLM-RoBERTa-large (cased) | 560M | GPU T4 | 99,4 % | 0,0 % | 0,0 % | 23,5 |
| Redakta PDP 278M INT8 ONNX (v2.1) | 277M | CPU offline | 99,73 % | 0,00 % | 0,44 % | 102,2 |

En el conjunto completo de 750 documentos no vistos (15 géneros, 4 plantillas no vistas, 25 % de ruido OCR), el autor declara 99,56 % de Strict Span F1, 0,03 % de fuga de PII y 0,74 % de FPR sobre distractores.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; la variante ONNX INT8 consume aproximadamente 700-800 MB de RAM en CPU.
- GPU recomendadas: no necesarias; el modelo está diseñado para ejecución en CPU. En GPU puede ejecutarse, pero el autor no publica cifras de rendimiento en GPU para este modelo.
- ¿Cabe en GPU de consumo? Sí, con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), aunque el diseño objetivo es CPU.
- Opciones de despliegue: transformers (safetensors), ONNX Runtime (artefacto INT8), integración en la app de escritorio oficial de NusaTerra; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificación de tokens de este tamaño).
- Latencia y throughput declarados: 102,2 ms por documento y ~587 documentos por minuto en CPU con la variante INT8 ONNX.
- Memoria: ~700-800 MB de RAM en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Strict Span F1, conjunto 150 docs) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Redakta PDP 278M | 277M | no disponible (entrada hasta 512 tokens) | 99,73 % | MIT | Hugging Face (safetensors + ONNX INT8) |
| XLM-RoBERTa-large (cased) | 560M | 512 tokens | 99,4 % | MIT | Hugging Face |
| IndoBERT-base (uncased) | 124M | 512 tokens | 92,6 % | MIT | Hugging Face |
| Distil-mBERT (cased, 6L) | 135M | 512 tokens | 93,8 % | MIT | Hugging Face |
| Qwen2.5-7B-Instruct + QLoRA | 7.616M | no disponible | 98,1 % | Apache 2.0 (modelo base) | Hugging Face |

Frente a los encoders genéricos (IndoBERT, Distil-mBERT), Redakta ofrece mayor F1 en el dominio UU PDP, menor tasa de fuga y un FPR de distractores contenido. Frente a XLM-RoBERTa-large, logra un F1 ligeramente superior con la mitad de parámetros y ejecución en CPU. Frente a un Qwen2.5-7B ajustado con QLoRA, obtiene mejor F1 y menor fuga con un modelo 27 veces menor y sin GPU.

## Limitaciones y advertencias

- Dominio restringido: el modelo está especializado en documentos administrativos indonesios y en las 11 clases UU PDP; su rendimiento fuera de ese dominio (otros países, otras normativas, otros tipos de documento) no está validado.
- Idiomas: solo indonesio e inglés; no cubre otras lenguas.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al tratarse de un modelo entrenado sobre datos sintéticos y administrativos, puede heredar sesgos de las plantillas y del corpus de origen.
- Riesgo de alucinación: no aplica en el sentido generativo (es un modelo discriminativo), pero sí existe riesgo de falsos negativos (PII no detectada) y falsos positivos (contenido público marcado como PII); el autor declara FPR de distractores de hasta 0,74 % en el conjunto completo.
- Resultados no verificados: todas las métricas y comparativas de la model card están declaradas por el autor y marcadas como no verificadas; conviene validarlas en el dominio concreto de despliegue antes de producción.
- Limitación de contexto: al derivar de XLM-RoBERTa-base, la entrada está limitada a 512 tokens; documentos largos requieren segmentación previa, lo que puede afectar a la detección de spans que cruzan fragmentos.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía ni soporte; conviene revisar las obligaciones de atribución.
- Dependencia de la calidad del OCR: el 25 % de ruido OCR del conjunto de prueba puede no reflejar condiciones reales de digitalización de documentos degradados.
- Cobertura de entidades: solo las 11 clases definidas; no detecta otras categorías de datos personales (biométricos, genéticos, datos de salud, etc.) que la UU PDP también protege.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nusaterra/redakta-pdp-278m
- Sitio web y app de escritorio: https://redakta.nusaterra.site
- NusaTerra: https://nusaterra.site
- Modelo base XLM-RoBERTa-base: https://huggingface.co/FacebookAI/xlm-roberta-base
- No se han encontrado en la información disponible enlaces a papers, blogs técnicos, repositorios de código ni demos adicionales.
