# ThakiCloud/Thaki-PII-NER-KoEn-v2-Preview

## Resumen
Thaki-PII-NER-KoEn-v2-Preview es un modelo de clasificación de tokens (token classification) desarrollado por ThakiCloud, basado en un ajuste fino de mmBERT-base de JHU CLSP. Detecta y etiqueta fragmentos de texto correspondientes a datos personales (PII, información personal identificable) y nombres de organizaciones en texto coreano e inglés, con 35 etiquetas en formato BIO sobre 17 tipos de entidad (AGE, BANK_ACCOUNT, CREDIT_CARD, DATE_OF_BIRTH, DATE_TIME, EMAIL, ID_NUMBER, IP, LOCATION, NRP, ORG, PERSON, PERSONAL_ATTRIBUTE, PHONE, URL, USERNAME y VEHICLE).

El modelo tiene 307.557.155 parámetros y se publica como checkpoint de investigación ("research preview") con veredicto oficial RELEASE_HOLD, por lo que no está aprobado para producción. Su relevancia reside en el nicho de guardrails y sanitización de PII en pipelines de LLM (etiquetas llm-guard y guardrails), aunque la evaluación independiente en coreano es INCONCLUSIVA y la medición de coste en CPU está marcada como COST_BLOCKED.

El repositorio no incluye el tokenizador: debe cargarse desde jhu-clsp/mmBERT-base en una revisión fijada. La licencia es dual por componentes: pesos y configuración bajo CC BY-SA 4.0 y código envolvente bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (modernbert / mmBERT-base), clasificación de tokens BIO con 35 etiquetas |
| Parametros totales | 307.557.155 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de inferencia documentada de 1.000 caracteres con 200 de solapamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos y configuración) + MIT (código envolvente) |
| Formato de pesos | safetensors (tamaño del repo: 1,2 GB) |
| Pipeline | token-classification |
| Modelo base | jhu-clsp/mmBERT-base @ c5955035435e2bf121cde7f3c8863ef52ff35d82 |
| Librería | transformers |
| Hash SHA-256 de pesos | 51f6ba5806282dbc2289d24760236165618abbbcb1938a31abc6ace7702f423a |

## Arquitectura y entrenamiento
El modelo es un encoder de tipo modernbert (mmBERT-base) con cabeza de clasificación de tokens sobre 35 etiquetas en esquema BIO. El entrenamiento se realizó en dos fases: una fase 1 interna y no publicada solo con datos sintéticos de PII (K-PII-Bench train, Nemotron-PII train y Gretel synthetic PII finance en inglés), y una fase 2 (este checkpoint, brazo "R2", semilla 42) que continúa desde la fase 1 sobre texto NER etiquetado por personas reales junto con los mismos datos sintéticos en proporción 2:1 (64.000 ventanas reales frente a 32.000 sintéticas), con reparto coreano:inglés de 1:1.

Las fuentes de texto real son KLUE-NER train (coreano) y Few-NERD supervised train (inglés). El brazo y la regla de selección se preregistraron antes del entrenamiento. No se usaron datos de AI-Hub ni APIs de pago; dos de las fuentes sintéticas públicas (Gretel synthetic PII finance, generada con modelos Mistral/Mixtral vía Gretel Navigator, y Nemotron-PII, mediante NVIDIA NeMo Data Designer) sí proceden de generación con modelos de lenguaje por parte de sus publicadores. La decodificación de referencia usa el pipeline token-classification con aggregation_strategy="simple", atención eager, ventanas de 1.000 caracteres con 200 de solapamiento, umbral de confianza ≥ 0,5, fusión de solapamientos del mismo tipo, recorte de espacios y unión de fragmentos PERSON y LOCATION separados solo por espacios; estas reglas están fijadas en pii_ner_profile.json.

## Capacidades
- Detección y etiquetado de 17 tipos de entidad PII y de organización en coreano e inglés: AGE, BANK_ACCOUNT, CREDIT_CARD, DATE_OF_BIRTH, DATE_TIME, EMAIL, ID_NUMBER, IP, LOCATION, NRP (nacionalidad, grupo religioso o político), ORG, PERSON, PERSONAL_ATTRIBUTE, PHONE, URL, USERNAME y VEHICLE.
- Salida a nivel de carácter con desplazamientos start/end y tipo de entidad, adecuada para redacción (redaction) y enmascarado selectivo.
- Redacción integrada en el wrapper (m.redact(text)); por defecto no enmascara los fragmentos ORG, que en esta vista previa son solo de revisión.
- Procesamiento de textos largos mediante ventanas de 1.000 caracteres con 200 de solapamiento y fusión de entidades solapadas del mismo tipo.
- Integración con el pipeline token-classification de transformers y con flujos de guardrails/llm-guard (etiquetas declaradas).
- Capacidad de tool calling, agentes, visión, audio o modo de razonamiento: no disponible / no aplica en un modelo de clasificación de tokens.
- Etiquetas think: no aplica ni se documentan en la model card.

## Casos de uso
- Sanitización de entradas de usuario antes de enviarlas a un LLM: el modelo identifica tarjetas de crédito, cuentas bancarias, IP, emails, teléfonos y números de identificación para redactarlos o sustituirlos, gracias a su esquema BIO de 35 etiquetas a nivel de carácter.
- Enmascarado de registros previo al entrenamiento o al análisis: aplicar detección sobre corpus coreanos e ingleses para eliminar PII de logs y datasets antes de su uso o almacenamiento.
- Guardrails en aplicaciones de atención al cliente: verificar respuestas y entradas del chatbot en busca de datos sensibles antes de registrar la conversación o reenviarla a terceros.
- Redacción de documentos financieros en inglés y coreano: con cobertura de IP, IBAN-like ID_NUMBER, tarjetas y cuentas, puede integrarse en flujos de revisión documental para localizar campos sensibles.
- Moderación de contenido y protección de menores: detectar DATE_OF_BIRTH, LOCATION y PERSON en textos generados por usuarios para aplicar políticas de privacidad.
- Enriquecimiento de pipelines de DLP (prevención de pérdida de datos): combinar la detección de PII con reglas propias que decidan qué tipos enmascarar, usando la salida a nivel de carácter para mapear con precisión los offsets en el texto original.
- Evaluación comparativa de guardrails: como modelo con evaluación de desarrollo documentada en KLUE-NER, Few-NERD, K-PII-Bench y Nemotron-PII, puede servir de referencia en investigaciones sobre detección de PII en contextos coreano e inglés.

## Benchmarks y rendimiento
Métrica: strict span F1 (un span predicho es correcto solo si start, end y tipo coinciden exactamente con el span de referencia; media micro). En las tablas de desarrollo se usan 500 documentos por conjunto con semilla 1104 y los mismos documentos para cada modelo. "Common 8" restringe el cómputo a ocho tipos (PERSON, EMAIL, PHONE, CREDIT_CARD, IP, ID_NUMBER, BANK_ACCOUNT, CRYPTO), intersectados con los tipos que cada modelo puede emitir; este modelo no tiene etiqueta CRYPTO, por lo que no se evalúa.

| Conjunto | Tipo / condición | Este modelo (strict span F1) |
|---|---|---|
| K-PII-Bench official dev (coreano, sintético) | Common 8, en distribución | 0,9911 |
| K-PII-Bench official dev (coreano, sintético) | Todos los tipos | 0,9778 |
| Nemotron-PII, split hold-out del train (inglés) | Common 8 | 0,9749 |
| Gretel synthetic PII finance, split hold-out (inglés) | Common 8 | 0,8466 |
| KLUE-NER, parte reservada del train (coreano, ORG) | ORG | 0,8246 |
| Few-NERD official validation (inglés, ORG) | ORG | 0,6929 |

Advertencia: todos estos números son de desarrollo y provienen de distribuciones de las propias fuentes de entrenamiento; la model card señala explícitamente que no constituyen evidencia de calidad en otros textos. En KLUE-NER el número es optimista porque ese conjunto se usó para seleccionar el brazo de la fase 2.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32/BF16: alrededor de 1,2-2,5 GB para los 307M de parámetros (no se publican mediciones de memoria; dato estimado, no disponible en la model card).
- GPU recomendadas: cualquier GPU con ≥ 4 GB de VRAM; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: probablemente en GPUs de 4-8 GB (por ejemplo, RTX 3050 en adelante), aunque no hay medición publicada.
- Despliegue: pipeline token-classification de transformers con el wrapper ThakiPIINER (Python 3.11, torch 2.9.0 CPU, transformers 4.51.3, tokenizers 0.21.4, huggingface_hub 0.36.2). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el widget de inferencia alojado no funciona porque el tokenizador no está en el repo.
- Latencia y throughput: no disponibles; la medición de coste en CPU está marcada como COST_BLOCKED.

## Comparativa con modelos similares
No se proporcionan datos de benchmarks de modelos competidores en la información disponible, por lo que la comparativa se limita a características estructurales.

| Modelo | Parámetros | Idiomas | Contexto / ventana | Licencia | Evaluación publicada |
|---|---|---|---|---|---|
| Thaki-PII-NER-KoEn-v2-Preview | 307M | ko, en | 1.000 caracteres con solapamiento (documentado) | CC BY-SA 4.0 pesos + MIT código | Sí (dev, strict span F1) |
| jhu-clsp/mmBERT-base (modelo base) | No disponible en esta ficha | Multilingüe | No disponible | MIT | No aplica a esta tarea |
| Otros detectores PII basados en NER (p. ej. variantes sobre BERT/DeBERTa) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Estado "research preview" con veredicto RELEASE_HOLD: no está aprobado para uso en producción.
- La evaluación independiente en coreano está marcada como INCONCLUSIVA y la medición de coste en CPU está bloqueada; los números de benchmarks son de desarrollo y provienen de las distribuciones de las fuentes de entrenamiento.
- Restricción de licencia: pesos y configuración bajo CC BY-SA 4.0 (attribution + share-alike) y código bajo MIT; el tokenizador de jhu-clsp/mmBERT-base mantiene sus propios términos (MIT) y no está incluido en el repositorio, por lo que el widget alojado no funciona.
- El modelo no tiene etiqueta CRYPTO aunque se use en la métrica "common 8"; los fragmentos ORG no se enmascaran por defecto en redact() (solo revisión).
- No se documentan sesgos específicos, pero el entrenamiento combina datos sintéticos (algunos generados con LLM) y texto real de KLUE-NER y Few-NERD, lo que puede inducir sesgos de dominio (noticias, finanzas) y alucinación en spans atípicos.
- Cobertura limitada a coreano e inglés; fuera de esos idiomas no hay garantía de calidad.
- Riesgo de falsos positivos y negativos en entidades con fronteras ambiguas (fechas, nombres compuestos, URLs) dado el esquema BIO y la fusión de fragmentos PERSON/LOCATION separados solo por espacios.
- El umbral de 0,5 y las reglas de decodificación están fijados en pii_ner_profile.json; cambiar esas reglas invalida los números de la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-PII-NER-KoEn-v2-Preview
- Modelo base (tokenizador): https://huggingface.co/jhu-clsp/mmBERT-base (revisión c5955035435e2bf121cde7f3c8863ef52ff35d82)
- Ficha en coreano: MODEL_CARD.ko.md (en el propio repositorio)
- Licencia: LICENSE.md (en el repositorio)
- Atribuciones y fuentes de datos: NOTICE.md (en el repositorio)
- Perfil de decodificación: pii_ner_profile.json (en el repositorio)
- Papers, blogs o demos adicionales: no disponible
