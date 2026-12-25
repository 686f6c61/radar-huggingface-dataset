# ProKope-AI/ProKope-Redact-8K

## Resumen

ProKope-Redact-8K es un modelo de etiquetado de tokens (token classification) publicado por ProKope-AI y especializado en la detección y redacción de información personal identificable (PII). Se construye como un ajuste fino de `answerdotai/ModernBERT-large`, una arquitectura encoder-only orientada a contexto largo, y expone el pipeline de `feature-extraction` de Transformers aunque su tarea principal es la clasificación de entidades a nivel de token. El modelo suma unos 394,97 millones de pesos y amplía la ventana de ModernBERT hasta 8K, lo que le permite trabajar con documentos extensos sin trocear.

Su relevancia actual radica en que aborda un problema de cumplimiento y privacidad concreto: localizar datos personales dentro de texto corporativo antes de que lleguen a otros sistemas (bases de datos, logs, pipelines de entrenamiento o servicios de terceros). El modelo se entrena con datasets dedicados a PII como Nemotron-PII y datos sintéticos financieros y de enmascarado, y se publica como modelo abierto pero de acceso restringido, lo que obliga a aceptar condiciones en el Hub antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT-large, ajustado para clasificación de tokens con GlobalPointer) |
| Parametros totales | 394.968.248 |
| Parametros activos | no disponible |
| Longitud de contexto | 8K (8000 tokens; ampliación sobre la base ModernBERT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | prokope-proprietary (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large`, un encoder de 394 millones de parámetros que combina atención con ventana deslizante y rotativa para manejar secuencias largas con coste cuadrático reducido, y añade una cabeza de extracción de entidades spans basada en GlobalPointer (la referencia en las metadatos al `token-classification`, `custom_code`, `globalpointer`, `long-context` y `8k`). El ajuste se realiza sobre la base y luego se extiende la ventana hasta 8K para permitir redacción sobre documentos completos de una pasada.

Los datos de entrenamiento indicados en la ficha del Hub son `nvidia/Nemotron-PII`, `gretelai/synthetic_pii_finance_multilingual` y `gretelai/gretel-pii-masking-en-v1`, lo que sugiere una mezcla de conjuntos de PII de dominio general, financiero (sintético) y de enmascarado. No se especifican número de tokens, composición exacta ni fases de RLHF/DPO; la tarea es de extracción, no de generación, por lo que no se aplican alineamientos generativos. No está disponible información sobre técnicas de decodificación especulativa ni detalles del entrenamiento continuado de contexto.

## Capacidades

- Extracción de entidades PII en texto en inglés (nombres, direcciones, teléfonos, identificadores, datos financieros, etc., según los conjuntos de entrenamiento).
- Clasificación a nivel de token y span, adecuada para detectar y devolver localizaciones de entidades para posterior redacción o enmascarado.
- Contexto largo de hasta 8K tokens, lo que evita partir documentos medianos en ventanas.
- Soporte de salida con offsets de span para integrarse en pipelines de anonimización.
- Capacidades multilingües: solo inglés; no hay soporte multilingüe declarado.
- Tool calling, agentes y razonamiento multi-paso: no aplicables (modelo de extracción, no generativo).
- Modos especiales (thinking, visión, audio): no disponibles.

## Casos de uso

- Anonimización de expedientes y documentos internos: el modelo identifica entidades PII y las localiza a nivel de span, lo que permite enmascararlas antes de almacenar, compartir o enviar el texto a un tercero; la ventana de 8K evita trocear la mayoría de expedientes.
- Limpieza de datasets para entrenamiento de modelos: en la fase previa a la ingesta, se ejecuta sobre corpus no estructurados para eliminar datos personales y reducir el riesgo de memorización de PII en modelos auspiciados.
- Redacción en tiempo real para servicios de atención al cliente: el modelo puede ejecutarse sobre logs de conversación (texto en inglés) y marcar teléfonos, direcciones y nombres antes de la persistencia en el CRM.
- Cumplimiento normativo (privacidad y protección de datos): como capa de auditoría, se ejecuta sobre volcados de correo, tickets o contratos para generar informes de exposición de PII con las posiciones identificadas.
- Protección de flujos financieros sintéticos: dado el material de entrenamiento financiero, puede usarse para revisar notas y extractos antes de pasar por LLMs externos o herramientas analíticas.
- Integración en pipelines ETL: al ser un encoder rápido y no generativo, se puede llamar por API/vLLM o como microservicio entre etapas de procesamiento para enmascarar PII antes de que los datos entren en almacenes o modelos.
- Auditoría de logs y trazas: detección de datos personales en trazas de aplicaciones y registros de infraestructura para evitar fugas de información en observabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp32 (≈1,58 GB para 394,97 M parámetros) y activaciones de 8K tokens, el pico es moderado; con fp16 (≈0,79 GB) y bf16 las activaciones pueden requerir varios GB adicionales, especialmente con batch grande.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para throughput alto y lotes grandes; RTX 4090 (24 GB) para lotes medios; L4/A10G son suficientes para un servicio con lotes pequeños.
- GPU de consumo: sí, cabe con holgura en RTX 3090 y 4090 en bf16/fp16; también en GPUs con 12 GB o menos si se reduce el batch size o la longitud.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere aceptar la licencia), más servicios de inferencia como TEI, vLLM o TGI; llama.cpp/Ollama no aplican al no haber GGUF publicado.
- Latencia y throughput estimados: no disponibles; al ser un encoder y no un modelo generativo, la latencia por documento suele ser de decenas de milisegundos en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|---|
| ProKope-Redact-8K | ModernBERT-large | 394,97 M | 8K | Detección de PII / token classification | propietaria (acceso restringido) |
| ModernBERT-large (base) | ModernBERT | 394 M | 8K | Encoder general | MIT (según su ficha) |
| Modelos PII de spaCy / Presidio | varios (NER) | pequeños | 512-1K típicos | NER/PII clásico | según componente |
| DeBERTa-v3 y variantes NER | DeBERTa-v3 | ~300-400 M | 512 típicos | NER general | MIT |

La ventaja diferencial de ProKope-Redact-8K frente a encoders NER genéricos es la ventana de 8K y la especialización en PII; la contrapartida es la licencia propietaria y el acceso restringido. No se dispone de resultados de benchmarks para una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: hereda sesgos de los conjuntos de entrenamiento (PII sintética/financiera y Nemotron-PII) y puede tener menor cobertura de PII en dominios no representados.
- Riesgo de alucinación: no aplica la generación, pero sí puede haber falsos positivos y falsos negativos en la detección de entidades; requiere validación en el dominio de uso.
- Limitaciones de contexto e idioma: solo inglés; la ventana de 8K está ampliada sobre la base, pero no hay validación publicada de calidad en los extremos de la ventana.
- Restricciones de licencia: licencia `prokope-proprietary` y acceso restringido (gated), por lo que el uso comercial puede requerir condiciones adicionales de ProKope-AI; conviene revisar la licencia antes de producción.
- Dependencias de código: requiere `trust_remote_code=True` por `custom_code`; auditar el código al ejecutar en entornos sensibles.
- Madurez: modelo recién publicado (diciembre de 2026), con muy pocas descargas y sin benchmarks públicos; evaluar exhaustivamente antes de confiar en producción.
- No disponible: detalles de datos de entrenamiento, recuentos de tokens, tasas de error en PIIBench/PII-Zero pese a las etiquetas del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/ProKope-AI/ProKope-Redact-8K
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Datasets de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-PII, https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual, https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
