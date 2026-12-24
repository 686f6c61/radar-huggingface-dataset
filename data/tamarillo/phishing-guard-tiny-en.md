# Tamarillo/phishing-guard-tiny-en

## Resumen

`Tamarillo/phishing-guard-tiny-en` es un clasificador binario de texto especializado en deteccion de phishing, desarrollado por Tamarillo y publicado bajo licencia Apache 2.0. Con 32.031.746 parametros, es el miembro mas pequeno de una familia de detectores (junto a `phishing-guard-small` de 140,6M y `phishing-guard-base` de 307,5M) y esta disenado para una unica tarea: distinguir contenido benigno (indice 0) de contenido de phishing (indice 1). A diferencia de los detectores convencionales de correo, cubre de forma unificada tres superficies de ataque: correos electronicos, URLs sospechosas y salidas de herramientas de agentes de IA, un vector emergente en el que el prompt injection o los resultados manipulados de una tool pueden llevar al agente a exfiltrar credenciales.

El modelo se construye sobre `jhu-clsp/ettin-encoder-32m`, un encoder de la familia ModernBERT, y se distribuye con etiquetas binarias fijas (`id2label = {0: "benign", 1: "phishing"}`) que permiten usarlo como sustituto directo sin codigo de inferencia a medida. Se exporta a ONNX con paridad verificada en tres variantes (FP32 de 122,4 MB, FP16 de 61,3 MB y Gather-INT8 de 67,2 MB con unos 9,0 ms de latencia en CPU), lo que facilita su despliegue en entornos sin GPU mediante `onnxruntime` o `transformers.js`.

Su relevancia actual radica en el contexto de seguridad de agentes: con solo 32 millones de parametros y una ventana de entrenamiento de 1536 tokens, ofrece un equilibrio entre huella de despliegue y deteccion fuera de distribucion (OOD), reportando un ROC-AUC medio de 0,922 en un par externo de suites de phishing (n=2.691). Es, por tanto, un componente de guardrail barato para pipelines de agentes y filtros de correo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, base `jhu-clsp/ettin-encoder-32m`), `attn_implementation="eager"`, RoPE |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1536 tokens en entrenamiento; 8K de ventana RoPE segun la model card |
| Tipos de cuantizacion | FP32, FP16 y Gather-INT8 (exportaciones ONNX con paridad verificada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (`onnx/model_quantized.onnx` disponible) |
| Tarea / pipeline | `text-classification` (binaria: benign / phishing) |
| Libreria | transformers, compatible con `transformers.js` y Text Embeddings Inference |
| Tamano del repositorio | 0,5 GB |
| Modelo base | `jhu-clsp/ettin-encoder-32m` |
| Datasets de entrenamiento | `Tamarillo/agent-phishing-scam-2026`, `flwrlabs/fed-phishing-urls`, `pirocheto/phishing-url`, `kudzaiprichard/aura-phishing-email-corpus` |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de encoder ModernBERT, concreto sobre `jhu-clsp/ettin-encoder-32m`, con implementacion de atencion eager y cero dependencia de `trust_remote_code`. La longitud de secuencia durante el entrenamiento es de 1536 tokens, aunque la model card indica un contexto RoPE de hasta 8K. La cabeza de clasificacion es de dos clases (0 = benign, 1 = phishing), lo que permite un uso directo con `AutoModelForSequenceClassification` y un umbral por defecto de 0,50.

El entrenamiento se realizo sobre cuatro corpus publicos: un dataset propio de correo y phishing de agentes (`Tamarillo/agent-phishing-scam-2026`), un conjunto federado de URLs de phishing (`flwrlabs/fed-phishing-urls`), un corpus de URLs de phishing (`pirocheto/phishing-url`) y un corpus de correos de phishing (`kudzaiprichard/aura-phishing-email-corpus`). No se han detallado el numero total de tokens de entrenamiento, la composicion exacta ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un encoder de clasificacion, es probable que el ajuste fuese supervisado con pares etiquetados, aunque no se especifica.

La model card destaca la exportacion ONNX con triple paridad verificada (FP32, FP16 e INT8), orientada a ejecucion en CPU sin PyTorch. Ademas, se reportan diagnosticos especificos como una prueba de cola larga de hilos de 2048 tokens (n=400) para evaluar el comportamiento en contextos extensos y una prueba de falsos positivos sobre correos transaccionales legitimos de Stripe, AWS, GitHub y alertas MFA.

## Capacidades

- Clasificacion binaria de correos electronicos (phishing/BEC frente a legitimos), con soporte para asunto, cuerpo y encabezados.
- Clasificacion de URLs maliciosas frente a benignas, orientada a enlaces de phishing y dominios sospechosos.
- Deteccion de salidas de herramientas de agentes de IA manipuladas (agent phishing), pensada como guardrail antes de que un agente ejecute acciones.
- Funcionamiento como filtro de seguridad en tiempo real con probabilidad de phishing devuelta como softmax.
- Ejecucion en CPU y en navegador mediante `onnxruntime` o `transformers.js`, sin dependencias de GPU.
- Compatibilidad con despliegue via `transformers`, Text Embeddings Inference y endpoints compatibles.
- Procesamiento de hilos largos (hasta 1536 tokens de entrenamiento y ventana RoPE reportada de 8K) para capturar senales de conversacion multirruso.
- Idioma: ingles exclusivamente.

## Casos de uso

- **Filtrado de correo en pasarelas anti-phishing**: integrar el modelo como capa previa al buzón de usuario en un MTA o gateway de correo para puntuar cada correo entrante (`p >= 0,5` como sospechoso). Su coste en CPU (ONNX INT8 en ~9 ms por muestra) lo hace viable en volumenes medios, y la deteccion unificada de asunto, cuerpo y URLs evita orquestar por separado un detector de URL y otro de texto.
- **Guardrail en agentes con acceso a herramientas**: antes de que un agente ejecute una accion a partir de una salida de tool (resultado de busqueda, respuesta de API, lector de correo), el modelo puntua el contenido y bloquea o escala llamadas con probabilidad de phishing. Es relevante porque el vector de ataque agent phishing implica que un agente utilice credenciales o ejecute redirecciones hacia un dominio fraudulento.
- **Analisis de URLs en un proxy DNS o HTTP**: clasificar dominios sospechosos a partir de su representacion textual (URL completa) para alimentar bloqueos dinamicos en un proxy. La probabilidad devuelta puede umbralizarse de forma estricta para reducir falsos positivos en enlaces internos.
- **Moderacion en formularios y chats**: deteccion de intentos de phishing enviados por usuarios en mensajeria o foros (enlaces acortados, dominios lookalike) antes de renderizarlos al resto de la comunidad.
- **Enriquecimiento en SIEM/SOAR**: puntuar tickets, alertas o correos reportados por empleados ("report phishing") para priorizar incidentes y automatizar la cuarentena. El modelo cabe en un contenedor ligero junto a las reglas del SOAR.
- **Verificacion en pipelines de CI/CD de contenido**: validar que correos de notificacion transaccional y alerts de servicios (Stripe, AWS, GitHub, MFA) generados por la propia organizacion sean clasificados como benignos y no disparen alertas; aunque el FPR reportado es del 38,6%, tareas de umbral estricto y doble verificacion reducen el impacto.
- **Evaluacion de modelos en entornos educativos y de investigacion**: por su licencia Apache 2.0 y su tamano de 32M, sirve como baseline reproducible para comparar arquitecturas encoder en deteccion de phishing OOD.

## Benchmarks y rendimiento

Los resultados declarados por el autor (verificados: false) se presentan a continuacion. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible; las metricas se corresponden con tareas de clasificacion de phishing.

| Evaluacion | Conjunto | Metrica | Valor | Verificado |
|---|---|---|---|---|
| External 2-Suite OOD | LLM-Gen Phishing + Zefang Phishing Emails (n=2.691) | Mean ROC-AUC | 0,9221 | No |
| External 2-Suite OOD | LLM-Gen Phishing + Zefang Phishing Emails (n=2.691) | Mean F1@0.50 | 0,8004 | No |
| 4-Suite Zero-Touch OOD | 2 externos + 2 diagnosticos generator-disjoint (n=3.931) | Mean ROC-AUC | 0,9109 | No |
| 4-Suite Zero-Touch OOD | (n=3.931) | Mean F1@0.50 (logits por defecto) | 0,7566 | No |
| 4-Suite Zero-Touch OOD | Benign Transactional Email FPR (correo legitimo Stripe/AWS/GitHub/MFA, n=140) | FPR@0.50 | 0,3857 | No |
| Diagnosticos adicionales | Long-Context Thread Tail (2.048 tok, n=400) | AUC / F1@0.50 | 0,863 / 0,596 | No |

Comparativas declaradas por el autor en el diagnostico 4-Suite OOD (n=3.931):

| Modelo | ROC-AUC | F1@0.50 | FPR correos transaccionales |
|---|---|---|---|
| Tamarillo/phishing-guard-tiny-en | 0,911 | 0,757 | 38,6% |
| Horizon-Labs/phishing-scam-detector-base | 0,951 | 0,680 | 42,9% |
| cybersectony/phishing-email-distilbert | 0,681 | 0,580 | 91,4% |

## Requisitos de hardware

- **VRAM / RAM estimada**: el modelo puede ejecutarse en CPU; con FP32 ocupa ~122,4 MB de pesos ONNX. En GPU, el peso en FP32 es ~0,12 GB y en FP16 ~0,06 GB, por lo que la mayoria de tarjetas consumer (RTX 3060, RTX 4070, RTX 4090, incluso iGPU) lo soportan con holgura.
- **GPU recomendadas**: no se requiere GPU. Para despliegue en produccion de alto volumen se podria usar A100, H100 o L4/H100 para batch grande, pero con un modelo de 32M las GPU consumer (RTX 3060 en adelante) son suficientes.
- **Opciones de despliegue**: `transformers` (PyTorch, `AutoModelForSequenceClassification`), `onnxruntime` (CPU, FP32/FP16/INT8, ~9,0 ms por inferencia con `model_quantized.onnx`), `transformers.js` en navegador, Text Embeddings Inference y cualquier endpoint compatible con Hugging Face.
- **Latencia y throughput**: ~9,0 ms por muestra en CPU con la variante Gather-INT8 segun la model card. No se han publicado medidas de throughput en GPU ni latencias adicionales por configuracion.
- **Compatibilidad de software**: requiere `transformers>=4.48.0` y `torch` (o solo `onnxruntime` para la ruta sin PyTorch). No usa `trust_remote_code`.
- **Requisito de entrada**: `return_token_type_ids=False`; truncado recomendado a 1536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC (4-suite OOD) | F1@0.50 | Licencia | Idiomas | Disponibilidad |
|---|---:|---:|---:|---:|---|---|---|
| Tamarillo/phishing-guard-tiny-en | 32,0M | 1.536 entrenamiento / 8K RoPE | 0,911 | 0,757 | Apache 2.0 | ingles | HF, ONNX, transformers.js |
| Tamarillo/phishing-guard-small | 140,6M | no disponible | no disponible | no disponible | no disponible | 10 idiomas | HF |
| Tamarillo/phishing-guard-base | 307,5M | no disponible | no disponible | no disponible | no disponible | 10 idiomas | HF |
| Horizon-Labs/phishing-scam-detector-base | no disponible | no disponible | 0,951 | 0,680 | no disponible | no disponible | HF |
| cybersectony/phishing-email-distilbert | no disponible | no disponible | 0,681 | 0,580 | no disponible | no disponible | HF |

Nota: los valores comparativos de `Horizon-Labs/phishing-scam-detector-base` y `cybersectony/phishing-email-distilbert` estan tomados de la model card del propio autor de `Tamarillo/phishing-guard-tiny-en` y no verificados de forma independiente. En la prueba de cola larga (2.048 tokens, n=400) el autor reporta AUC de 0,863 para tiny frente a 0,104 de Horizon-Labs y 0,000 de baselines de 512 tokens, y en FPR sobre correos transaccionales legitimos un 38,6% frente al 42,9% de Horizon-Labs y el 91,4% de cybersectony.

## Limitaciones y advertencias

- **Idioma**: solo soporta ingles; su uso en contenido en castellano, catalan, portugues o frances no esta evaluado y previsiblemente degrada.
- **Falsos positivos en correos transaccionales**: el autor reporta un FPR del 38,6% en correos legitimos de Stripe, AWS, GitHub y alertas MFA con umbral 0,50. En produccion conviene subir el umbral o combinar la senal con reglas de remitente y autenticacion (SPF/DKIM/DMARC).
- **Riesgo de alucinacion**: aunque es un clasificador y no genera texto, la probabilidad de phishing puede sobreestimar o subestimar en dominios no vistos; la tarea de guardrail no elimina por si sola el riesgo de que un agente ejecute una accion maliciosa si se confia ciegamente en la prediccion.
- **Contexto**: el entrenamiento se realizo a 1.536 tokens. Aunque se reporta una ventana RoPE de 8K, no hay garantia de que el rendimiento se mantenga mas alla de la longitud entrenada; el diagnostico de 2.048 tokens muestra AUC de 0,863 y F1 de 0,596, menores que en ventanas cortas.
- **Sesgos**: no se han documentado analisis de sesgos; los datasets subyacentes pueden estar sesgados hacia campanas de phishing conocidas, lo que podria infra-representar tecnicas nuevas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no presenta restricciones especificas de seguridad.
- **Verificacion de resultados**: los valores de benchmarks declarados tienen `verified: false`; deben considerarse resultados auto-reportados y sujetos a replicacion independiente.
- **Caveat de produccion**: al tratarse de un modelo binario, no descompone el tipo de phishing ni la gravedad; para enrutamiento de incidentes puede requerirse una segunda etapa de clasificacion.
- **No disponible**: no se especifican datos de sesgo, equidad, tokens de entrenamiento exactos, ni detalles de RLHF/DPO; el tamano de la familia small/base y sus resultados no aparecen en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-tiny-en
- Dataset companero: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Modelo de la familia small: https://huggingface.co/Tamarillo/phishing-guard-small
- Modelo de la familia base: https://huggingface.co/Tamarillo/phishing-guard-base
- Repositorio base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de URLs: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
- Dataset de URLs: https://huggingface.co/datasets/pirocheto/phishing-url
- Dataset de correos: https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
