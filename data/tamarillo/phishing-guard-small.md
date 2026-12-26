# Tamarillo/phishing-guard-small

## Resumen

Tamarillo/phishing-guard-small es un clasificador de texto afinado para detectar phishing en correos electrónicos, URL maliciosas y salidas de herramientas de agentes de IA que intentan cosechar credenciales. Lo desarrolla Tamarillo sobre jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT, y se publica con licencia Apache-2.0. Con 140,6 millones de parámetros, resuelve una tarea binaria (benigno frente a phishing) en un único pase de encoder, sin generación de texto y sin `trust_remote_code`.

Su relevancia actual radica en el despliegue: el autor publica una cuantización INT8 en ONNX de 255,9 MB con 25,45 ms de latencia por inferencia en CPU (64 tokens) y equivalencia del 100 % frente al modelo original. Eso lo sitúa en guardrails de agentes y filtros de correo ejecutables sin GPU, también desde el navegador con Transformers.js. Cubre diez idiomas y se entrenó con cuatro corpus de phishing propios y de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT/mmBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 1536 tokens (max_length empleado en los ejemplos de la model card) |
| Tipos de cuantizacion | INT8 (Gather-INT8 en ONNX), q8 en Transformers.js, FP16 en variantes compactas |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx de 255,9 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder de clasificación de secuencias (`AutoModelForSequenceClassification`) con dos clases: benigno y phishing. Hereda de jhu-clsp/mmBERT-small, variante multilingüe y reducida de ModernBERT, que combina atención de ventana alterna y atención global, además de posiciones rotatorias para manejar contextos más largos que los encoders clásicos. Los ejemplos de inferencia usan longitud máxima de 1536 tokens y no requieren `token_type_ids`.

El entrenamiento parte de los datasets declarados Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus, orientados a correo, URL y salidas de agentes. La model card no detalla el número de tokens, la composición exacta del conjunto, ni si hubo ajuste con RLHF o DPO. La evaluación publicada es sobre un benchmark OOD propio de cuatro suites sin contacto durante el entrenamiento (n = 3.931) y no está verificada por terceros.

## Capacidades

- Clasificación binaria benigno/phishing de correos electrónicos, URL y salidas de herramientas de agentes.
- Detección de URL maliciosas y de phishing de credenciales, incluida la clasificación directa de URL.
- Detección de scams en diez idiomas: en, de, es, fr, pt, ru, ar, hi, ja y zh.
- Inferencia en CPU con ONNX Runtime sin dependencia de PyTorch.
- Ejecución en navegador y Node.js mediante Transformers.js.
- Integración como guardrail en flujos de agentes de IA (entrada y salida de herramientas).
- No es un modelo generativo: no produce texto, no razona en varios pasos y no soporta tool calling propio.

## Casos de uso

- Filtro previo al buzón corporativo: clasificar cabeceras y cuerpo de correo hasta 1536 tokens para retener mensajes con señales de phishing antes de la entrega.
- Filtro en el gateway de URL: analizar enlaces en el momento del clic o de la expansión de redirecciones y bloquear dominios mediante la clasificación del modelo.
- Guardrail de agentes de IA: inspeccionar salidas de herramientas (fetch de páginas, correos recuperados, resultados de búsqueda) antes de que el agente las convierta en acciones, con 25,45 ms por muestra en CPU.
- Extensión de navegador o complemento de cliente de correo: inferencia con Transformers.js y pesos q8 en Node.js o escritorio, con 255,9 MB en disco y sin servidor remoto.
- Antispam en pasarelas de correo virtuales y servidores pequeños: despliegue en CPU sin GPU, con un coste de memoria bajo al cargar el ONNX INT8.
- Protección de formularios y webhooks: clasificar mensajes y URLs sospechosas que llegan por canales de contacto antes de encolarlos para soporte humano.
- Moderation de contenido en productos multiidioma: usar las diez lenguas cubiertas para señales de scam en mensajes de usuarios.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por terceros), sobre el benchmark Strict 4-Suite Zero-Touch OOD Phishing Benchmark (n = 3.931):

| Metrica | Valor |
|---|---|
| ROC-AUC medio (4 suites OOD) | 0,9574 |
| F1@0,50 medio (logits por defecto) | 0,8771 |
| FPR en correo transaccional benigno @0,50 | 0,0071 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: 25,45 ms por muestra con ONNX INT8 a 64 tokens, según el autor.
- Memoria de disco: 255,9 MB para el ONNX INT8; el repositorio completo ocupa 2,3 GB por los pesos en safetensors y otras variantes.
- VRAM estimada en GPU: no disponible en la información publicada; al ser un encoder de 140,6 M de parámetros es plausible que quepa en tarjetas de consumo, pero no hay cifras oficiales.
- GPUs recomendadas: no disponible. El modelo está orientado a CPU y el autor no publica guías de GPU.
- Cabe en GPU de consumo: probable por tamaño (no confirmado en la documentación).
- Opciones de despliegue: `tamarillo-guardrails[onnx]` (SDK sin PyTorch), ONNX Runtime, PyTorch con `transformers>=4.48.0` y `attn_implementation="eager"`, y Transformers.js en navegador o Node.js.
- Compatibilidad de plataforma: `endpoints_compatible` y `text-embeddings-inference` figuran entre los tags del Hub, aunque el pipeline declarado es text-classification.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables de clasificación de phishing multilingüe con contexto de 1536 tokens y despliegue ONNX verificado. Los datos del modelo base jhu-clsp/mmBERT-small se conocen como encoder multilingüe, pero no hay cifras comparativas de phishing publicadas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Tamarillo/phishing-guard-small | 140,6 M | hasta 1536 tokens | Apache-2.0 | ONNX, transformers, Transformers.js |
| jhu-clsp/mmBERT-small (base) | no disponible | no disponible | no disponible | transformers |

## Limitaciones y advertencias

- Los resultados de benchmarks son del autor y figuran como no verificados; conviene validarlos con datos propios antes de producción.
- Es un clasificador binario: no explica el motivo de la decisión ni ofrece categorías finas de fraude.
- El umbral 0,50 sobre logits puede no ser óptimo para todos los dominios; el F1@0,50 de 0,8771 indica margen de mejora con calibración.
- Riesgo de deriva: el corpus de entrenamiento incluye phishing de 2026 y de agentes; patrones nuevos pueden mostrar falsos negativos.
- Contexto limitado a 1536 tokens: correos o páginas más largas se truncan y pueden perder señales.
- La cobertura multilingüe se declara para diez idiomas, pero no hay desglose de rendimiento por idioma, de modo que la calidad en árabe, hindi, japonés o chino no está cuantificada.
- Licencia Apache-2.0: permite uso comercial, pero no hay garantía ni cláusula de responsabilidad específica sobre falsos negativos.
- En navegador, la model card recomienda la variante `tiny-en` (61,3 MB FP16) para pestañas ligeras, lo que implica una merma de cobertura y de idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-small
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: jhu-clsp/mmBERT-small (en Hugging Face)
- Datasets declarados: Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url, kudzaiprichard/aura-phishing-email-corpus
