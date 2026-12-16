# warenterprise/WARMIND-IPORE-1.6B

## Resumen

WARMIND IPORÉ 1.6B es un modelo de lenguaje de solo texto centrado en portugués, desarrollado por WAR Enterprise en Brasil como parte de la familia WARMIND. Se publica como vista previa de investigación (*research preview*) y combina un Transformer decoder-only de implementación propia con un tokenizador SentencePiece nativo y un runtime de inferencia en PyTorch. El checkpoint fue empaquetado y ejecutado en un entorno exclusivamente de CPU el 16 de diciembre de 2026.

El modelo parte de un checkpoint de preentrenamiento continuado en el paso 120.294 y se ajusta mediante destilación de secuencias *off-policy* usando Qwen3-30B-A3B-Instruct-2507 como profesor. Cuenta con 1.577.199.616 parámetros independientes (1.711.417.344 según los metadatos del Hub), 32 capas de decoder, vocabulario de 65.536 tokens y una longitud máxima configurada de 4.096 tokens, aunque el contexto operativo del runtime actual se limita a 1.024 tokens.

Su relevancia es limitada y experimental: no se han publicado benchmarks públicos independientes, la revisión de licencia está pendiente y el autor advierte explícitamente de que no debe usarse para decisiones de alto riesgo. Es útil, por tanto, como objeto de estudio de pipelines de destilación y de arquitecturas decoder-only propias en portugués, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementación propia) |
| Parametros totales | 1.577.199.616 independientes (1.711.417.344 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens configurados; 1.024 tokens en el runtime actual |
| Tipos de cuantizacion | No disponible (checkpoint publicado en FP32; no se documentan cuantizaciones) |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 según metadatos del Hub; la model card indica que la revisión final de derechos y licencia está pendiente |
| Formato de pesos | Safetensors FP32 (6.845.707.768 bytes, ~6,85 GB / 6,38 GiB) |
| Tamano de hidden / FFN | 2.048 / 5.632 |
| Atencion | GQA: 16 cabezas de consulta, 4 cabezas KV; dimensión de cabeza 128 |
| Normalizacion / activacion | RMSNorm, QK-Norm / SwiGLU |
| Codificacion posicional | RoPE, theta 500.000 |
| Embeddings | Pesos de entrada y salida compartidos (tied) |
| Tokenizador | SentencePiece, 65.536 tokens |
| Modalidad | Solo texto |
| Repo | 6,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only denso con 32 capas, dimensión oculta de 2.048 y dimensión FFN de 5.632. Usa atención con *grouped-query attention* (16 cabezas de consulta y 4 cabezas KV, con dimensión de cabeza 128), normalización RMSNorm con QK-Norm, activación SwiGLU, codificación posicional RoPE con theta 500.000 y embeddings de entrada y salida compartidos. El tokenizador es SentencePiece nativo con un vocabulario de 65.536 tokens.

El entrenamiento parte del checkpoint de preentrenamiento continuado en el paso 120.294 y aplica destilación de secuencias *off-policy* desde Qwen3-30B-A3B-Instruct-2507. El pool de origen de 20.000 ejemplos se redujo a 19.232 ejemplos de entrenamiento, consumidos en 1.202 pasos de optimización, con 6.533.474 tokens supervisados registrados en el informe de entrenamiento. La validación interna (304 ejemplos, 105.685 tokens supervisados) pasa de una pérdida de 2,0230 a 1,4801, lo que supone una reducción relativa del 26,83 %. El propio autor aclara que se trata de mediciones internas sobre el mismo conjunto de validación, no de un benchmark público ni de una métrica de precisión, y que el informe no certifica calidad conversacional ni promoción a producción. No se incluyen en el repositorio los datasets de entrenamiento, el código de entrenamiento ni la infraestructura interna.

## Capacidades

- Generación de texto en portugués (variante de Brasil) como única modalidad.
- Definiciones y respuestas factuales básicas: en las pruebas de humo registradas respondió correctamente a la capital de Brasil (Brasília).
- Razonamiento aritmético muy limitado: en la prueba de humo con 15 × 8 produjo un resultado incorrecto e internamente inconsistente (el valor correcto es 120).
- Generación de definiciones con riesgo de repetición y truncamiento dentro del límite de tokens de la prueba.
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al portugués; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo *thinking*, visión, audio): no disponibles; la edición excluye voz, audio y otras modalidades.

## Casos de uso

- Evaluación de pipelines de destilación: el modelo sirve como caso de estudio reproducible de destilación *off-policy* de secuencias desde un profesor MoE (Qwen3-30B-A3B-Instruct-2507) a un decoder denso de 1,6B, con métricas de pérdida de validación antes y después documentadas.
- Experimentación académica en portugués de Brasil: útil para probar tokenizadores SentencePiece de 65.536 tokens y arquitecturas decoder-only propias en un idioma con menos recursos que el inglés, siempre dentro del límite de 1.024 tokens del runtime.
- Pruebas de integración de runtimes PyTorch en CPU: el checkpoint se validó en una instancia de 8 vCPU y 32 GiB de RAM con PyTorch 2.8.0 en versión CPU, por lo que es adecuado para validar flujos de carga estricta y verificación SHA-256 en entornos sin GPU.
- Prototipado de asistentes conversacionales de un solo turno en portugués: con prompts cortos y expectativas moderadas, puede emplearse para generar borradores de texto o respuestas informativas simples, sabiendo que la calidad conversacional no está certificada.
- Docencia y formación en ingeniería de modelos: permite ilustrar conceptos como GQA, QK-Norm, RoPE con theta elevado, embeddings compartidos y cuantización pendiente, sobre un checkpoint abierto y de tamaño manejable.
- Investigación sobre seguridad y sesgos en modelos pequeños: al ser una vista previa sin evaluaciones independientes de calidad ni seguridad, es un candidato para estudios de alucinación, repetición y sesgos en portugués, con la advertencia de no desplegarlo en entornos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas internas de validación:

| Metrica | Antes | Despues |
|---|---:|---:|
| Loss (validación interna) | 2,0230 | 1,4801 |
| Ejemplos | 304 | 304 |
| Tokens supervisados | 105.685 | 105.685 |

Reducción relativa de la pérdida: 26,83 %. Se trata de mediciones internas sobre el mismo conjunto de validación, no de un benchmark público ni de una puntuación de precisión.

Pruebas de humo observadas (tres ejemplos, sin afirmaciones de rendimiento):

| Prompt (traducido) | Observacion |
|---|---|
| ¿Cuál es la capital de Brasil? | Respondió correctamente: Brasília. |
| ¿Cuánto es 15 × 8? | Incorrecto, aritmética internamente inconsistente (el resultado correcto es 120). |
| ¿Qué es la inteligencia artificial? | Definición ampliamente relevante, con repetición y truncamiento en el límite de tokens de la prueba. |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como medición; el checkpoint en FP32 ocupa 6,85 GB (6,38 GiB) en disco, por lo que la carga en memoria requiere al menos esa cantidad más el estado de activaciones.
- GPU recomendadas: no disponible; el autor no documenta pruebas en GPU.
- Configuración probada: instancia de CPU con 8 vCPU y 32 GiB de RAM, con Python 3.11 o superior y PyTorch 2.8.0 (versión CPU). El autor aclara que es una configuración probada, no un requisito mínimo medido.
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas en RTX 4090, 3090 u otras.
- Opciones de despliegue: runtime nativo en PyTorch incluido en el repositorio (`chat.py`). No se proporciona integración con Transformers, GGUF, vLLM, llama.cpp, Ollama ni TGI en esta versión.
- Latencia y throughput: no se hacen afirmaciones de rendimiento; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| WARMIND IPORÉ 1.6B | 1.577.199.616 (1,71B según Hub) | 4.096 configurados; 1.024 en runtime | Portugués | Apache 2.0 en metadatos; revisión pendiente según model card | Checkpoint safetensors FP32, runtime PyTorch nativo | Solo pérdida interna de validación (2,0230 → 1,4801) |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales, MoE | No disponible en la información proporcionada | Multilingüe | No disponible en la información proporcionada | Hugging Face | No disponible en la información proporcionada |
| Alternativas de ~1,5-2B en portugués | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. El único modelo comparable identificado es el profesor de destilación, Qwen3-30B-A3B-Instruct-2507, de escala muy superior y sin datos de rendimiento en esta ficha.

## Limitaciones y advertencias

- Riesgo de alucinación y errores factuales: el autor advierte de que las salidas pueden contener errores factuales, cálculos incorrectos, sesgos, repeticiones o contenido incompleto.
- Razonamiento aritmético deficiente: la prueba de humo con 15 × 8 produjo un resultado incorrecto e inconsistente.
- Repetición y truncamiento: documentados en la prueba de humo de definición de inteligencia artificial.
- Contexto operativo reducido: 1.024 tokens en el runtime actual, muy por debajo de los 4.096 configurados; prompt y tokens generados deben caber en ese límite.
- Cobertura lingüística: solo portugués; no se documenta soporte de otros idiomas.
- Sin soporte multimodal: voz, audio y otras modalidades quedan excluidas de esta edición.
- Licencia en revisión: aunque los metadatos del Hub indican Apache 2.0, la model card afirma que la revisión final de derechos y licencia está pendiente y que la tarjeta no concede derechos de redistribución pública ni de uso comercial. Un ajuste de visibilidad pública no resuelve la licencia.
- Atribución de datasets pendiente: la atribución a nivel de dataset y los términos aplicables deben completarse antes de una publicación pública.
- Sin evaluaciones independientes: las evaluaciones independientes de calidad y seguridad están pendientes; el informe de entrenamiento no certifica calidad conversacional ni promoción a producción.
- No apto para decisiones de alto riesgo: no debe usarse en contextos médicos, legales, financieros o de seguridad.
- Ecosistema limitado: sin integración con Transformers ni GGUF; requiere el runtime nativo incluido en el repositorio.
- Sin código ni datos de entrenamiento: no se incluyen datasets, código de entrenamiento ni infraestructura interna, lo que dificulta la reproducibilidad.
- Sin afiliación con el desarrollador del profesor: la vista previa no implica afiliación ni respaldo por parte de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/warenterprise/WARMIND-IPORE-1.6B
- Modelo profesor (Qwen3-30B-A3B-Instruct-2507): https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- WAR Enterprise: https://warenterprise.com
- Métricas agregadas internas: `assets/metrics.json` (referenciado en la model card, dentro del repositorio)
- Diagramas de arquitectura y validación: `assets/architecture-en.png`, `assets/architecture-pt.png`, `assets/validation-loss-en.png` (dentro del repositorio)
- SHA-256 del checkpoint original: `5b95585b60c6711296f7a19ff75fe2b36dae95fef6aac95c615c03e25c758038`
