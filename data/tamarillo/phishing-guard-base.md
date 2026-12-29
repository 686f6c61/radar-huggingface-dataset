# Tamarillo/phishing-guard-base

## Resumen

Tamarillo/phishing-guard-base es un modelo de clasificacion de texto (dos clases: benigno o phishing) desarrollado por Tamarillo, orientado a la deteccion unificada de phishing en correos electronicos, URL y salidas de herramientas de agentes de IA. Se presenta como el modelo insignia de la familia, con 307,5 millones de parametros, soporte para diez idiomas y licencia Apache-2.0. Su publicacion en diciembre de 2026 coincide con la expansion de agentes autonomos que consumen contenido externo y requieren guardarrailes especificos para entradas no confiables.

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingue basado en la arquitectura ModernBERT, y se distribuye tanto en formato safetensors para transformers como en ONNX cuantizado (INT8, 611,4 MB) para inferencia en CPU sin PyTorch. El autor lo posiciona como primera opcion entre los modelos evaluados en su benchmark externo de cuatro conjuntos (n=3.931), con ROC-AUC medio de 0,973 y F1 de 0,8803.

Su relevancia practica radica en que unifica tres superficies de ataque que habitualmente se cubren con modelos separados (correo, URL y salida de herramientas de agente) y ofrece un SDK ligero (tamarillo-guardrails) con backend ONNX y soporte para Transformers.js en Node.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base: jhu-clsp/mmBERT-base) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en metadatos; los ejemplos de la model card usan max_length=1536 |
| Tipos de cuantizacion | FP16 (587,0 MB) e INT8 ONNX (611,4 MB, Gather-INT8); q8 en Transformers.js |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias de dos clases construido sobre mmBERT-base (jhu-clsp/mmBERT-base), un encoder multilingue derivado de ModernBERT. La model card indica que se puede cargar con `AutoModelForSequenceClassification` de transformers (>=4.48.0) usando `attn_implementation="eager"`, y que no requiere `trust_remote_code`. El tokenizador se invoca sin `token_type_ids`, coherente con el esquema de ModernBERT.

Los datos de entrenamiento citados en las etiquetas y metadatos incluyen Tamarillo/agent-phishing-scam-2026 (propio, orientado a agentes y estafas), flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta ni si se empleo RLHF o DPO (en un clasificador supervisado no seria el procedimiento habitual). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Se publica una variante compacta `tiny-en` (61,3 MB en FP16) para el cliente WASM de la demo, distinta de este repositorio insignia.

## Capacidades

- Clasificacion binaria (benigno / phishing) de correos electronicos, URL y salidas de herramientas de agentes de IA.
- Deteccion de phishing en URL y en dominios con apariencia de suplantacion (por ejemplo, subdominios encadenados con marcas conocidas).
- Deteccion de correos transaccionales legitimos con baja tasa de falsos positivos (2,86 % segun el autor).
- Soporte multilingue en diez idiomas (en, de, es, fr, pt, ru, ar, hi, ja, zh).
- Ejecucion sin PyTorch mediante ONNX Runtime (backend ONNX incluido en el SDK tamarillo-guardrails).
- Ejecucion en Node.js mediante `@huggingface/transformers` con cuantizacion q8.
- Integracion como guardarrail (guardrail) previo o posterior a herramientas en pipelines de agentes.
- Salida con probabilidad de phishing (campo `phishing_prob` en el SDK), adecuada para umbrales ajustables.

## Casos de uso

- Filtrado de correo entrante en pasarelas SMTP: clasificar asunto y cuerpo antes de entregar a la bandeja, con umbral configurable para controlar la tasa de falsos positivos en correos transaccionales legitimos.
- Proteccion de agentes de IA que leen correo o web: analizar la salida de herramientas (busquedas, lecturas de correo, scraping) antes de pasarla al LLM y bloquear intentos de inyeccion o instrucciones maliciosas embebidas.
- Analisis de URL en tiempo real en navegadores o pasarelas: clasificar dominios sospechosos con el modelo ONNX INT8 en CPU (51,83 ms por muestra de 64 tokens segun el autor) sin necesidad de GPU.
- Revision de enlaces en formularios y CMS: validar URL introducidas por usuarios antes de publicarlas o enviarlas por correo.
- Guardarrail en pipelines CI/CD para registros de eventos: examinar logs que contengan URL o enlaces de correo generados por pruebas y marcar dominios de phishing aparente.
- Enrutado de alertas SOC: priorizar correos y URL reportados por usuarios, enviando al equipo de seguridad solo las muestras con probabilidad alta mientras el resto se archiva.
- Servicio de clasificacion multilingue en API REST: desplegar el modelo ONNX en Node.js o Python para clientes en diez idiomas sin cambiar de modelo.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card. No figuran verificados (`verified: false`).

| Prueba | Valor |
|---|---|
| Strict 4-Suite OOD Mean ROC-AUC | 0,973 |
| Strict 4-Suite OOD Mean F1@0,50 (logits por defecto) | 0,8803 |
| Benign Transactional Email FPR@0,50 (menor es mejor) | 0,0286 |
| 2K Thread Tail AUC (segun texto de la model card) | 0,972 |
| Latencia CPU (64 tokens, ONNX INT8) | 51,83 ms |

El benchmark de referencia es el "Strict 4-Suite Zero-Touch OOD Phishing Benchmark (n=3.931)". La model card afirma que el modelo es el primero entre los evaluados en esa comparativa; no se especifica que modelos se incluyeron en el ranking.

## Requisitos de hardware

- Solo inferencia: 307,5 M de parametros; en FP16 entorno a 615 MB de pesos (587,0 MB en repositorio) y en ONNX INT8 611,4 MB.
- Cabe con holgura en GPU de consumo (RTX 3060 12 GB, RTX 4060, RTX 4090) y en CPU.
- En CPU, el autor reporta 51,83 ms por muestra de 64 tokens con ONNX INT8 (`CPUExecutionProvider`).
- Opciones de despliegue: `transformers` (PyTorch, `attn_implementation="eager"`), ONNX Runtime (zero PyTorch), `tamarillo-guardrails[onnx]`, y `@huggingface/transformers` con dtype `q8` en Node.js. El repositorio incluye etiqueta `text-embeddings-inference` y `endpoints_compatible` en los tags del Hub, lo que sugiere compatibilidad con despliegues gestionados.
- En navegador, la documentacion recomienda usar la variante compacta `tiny-en` (61,3 MB en FP16) en lugar de este modelo.
- Latencia y throughput en GPU: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion proporcionada comparativas con modelos alternativos de deteccion de phishing ni con otros clasificadores multilingues de la misma categoria. La model card indica que el modelo ocupa el primer puesto entre los evaluados en su propio benchmark, pero no detalla las alternativas incluidas.

| Modelo | Parametros | Contexto | Benchmark OOD AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/phishing-guard-base | 307,5 M | no disponible | 0,973 (autor) | Apache-2.0 | Hugging Face, ONNX, SDK |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`), por lo que conviene reproducirlos antes de adoptarlos como referencia.
- Es un clasificador supervisado: no genera texto ni explica sus decisiones. La explicabilidad depende de metodos externos (shap, attention).
- La longitud de contexto efectiva no esta documentada fuera de los ejemplos de la model card (`max_length=1536`). Textos mas largos se truncaran y puede perderse evidencia.
- La tasa de falsos positivos declarada (2,86 % sobre correo transaccional legitimo) implica que, a escala, un volumen apreciable de correos legitimos podria marcarse como sospechosos; conviene calibrar umbrales.
- La cobertura se limita a diez idiomas; idiomas fuera de esa lista no estan garantizados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no se ha sometido a pruebas de robustez frente a adversarios (ofuscacion de texto, homoglifos, codificacion) segun la informacion disponible.
- El repositorio de 3,8 GB incluye multiples formatos; en despliegues embebidos conviene usar solo el ONNX INT8 para ahorrar espacio.
- No hay datos sobre sesgos por idioma o por variante dialectal.
- Los resultados del benchmark no distinguen por tipo de muestra (correo, URL, agente) en el model-index, solo la media agregada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-base
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: jhu-clsp/mmBERT-base (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)
- Datasets citados (referencias; no se proporcionan URLs directas en la informacion disponible): Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url, kudzaiprichard/aura-phishing-email-corpus
