# sloptotal/multilingual-fast-ai-detector

## Resumen

`sloptotal/multilingual-fast-ai-detector` es un clasificador de texto multilingue disenado para detectar contenido generado por IA, desarrollado por SlopTotal (autor de Hugging Face: `sloptotal`, investigador principal Pablo Carrasco Egea). Se construye sobre el encoder `jhu-clsp/mmBERT-base` (ModernBERT multilingue, licencia MIT) y se distribuye con pesos en ONNX y PyTorch, con un checkpoint principal de 307 millones de parametros y una ventana de contexto de 2.048 tokens.

El modelo aborda un problema creciente en plataformas editoriales, academicas y de moderacion: distinguir texto humano de texto sintetico producido por modelos de lenguaje, incluyendo variantes "humanizadas" y documentos mixtos. Su relevancia actual radica en que combina una licencia permisiva (MIT), inferencia en CPU en cientos de milisegundos y evaluacion zero-shot sobre benchmarks publicos sin contaminacion declarada (0% de solapamiento con RAID, MAGE, HC3 y SlopBench).

La ficha se basa exclusivamente en la model card y los metadatos publicados en Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT multilingue, base `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307 millones (checkpoint principal); existe una variante pequeña de 140 millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | ONNX INT8 (`onnx/model_int8.onnx`, 294 MB), ONNX FP32 (`onnx/model.onnx`) y checkpoint PyTorch (`pytorch_model.pt`) |
| Idiomas soportados | 14 idiomas declarados: en, es, zh, fr, de, ru, pt, it, nl, ja, ko, ar, hi, pl, tr, mas `multilingual` |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8 y FP32) y PyTorch (`.pt`) |
| Tarea | Clasificacion de texto (deteccion de texto generado por IA) |
| Tamano del repositorio | 2,8 GB |
| Dataset de entrenamiento | `sloptotal/slopbench` (mencionado en metadatos) y datos propios descritos en la model card |

## Arquitectura y entrenamiento

El modelo parte del backbone `jhu-clsp/mmBERT-base`, un encoder ModernBERT multilingue con atencion de contexto largo (2.048 tokens) y licencia MIT. Sobre ese backbone se anaden cabeceras de clasificacion para deteccion de texto IA, incluyendo una cabecera `block_head` de supervision a nivel de parrafo que permite identificar bloques sinteticos dentro de documentos mixtos.

Segun la model card, el entrenamiento se realizo mediante destilacion desde un ensemble de produccion multi-motor de SlopTotal, complementado con `abacusai/Smaug-AI-Text-Detector-E4B` (Apache-2.0) y `classifier_zh` v1.4. El corpus incluye aproximadamente 30.000 documentos reales multilingues de web y usuarios, mas 2.000 documentos sinteticos empalmados multiparrafo para la supervision de bloques. El autor declara deduplicacion exacta y 0% de solapamiento con SlopBench, RAID, MAGE y HC3, lo que permite evaluar en regimen estrictamente zero-shot. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (poco habituales en un encoder de clasificacion).

## Capacidades

- Clasificacion binaria de texto como humano o generado por IA, con salida de probabilidad cruda (`raw_ai_prob`), logit y una puntuacion normalizada 0-100 (`score_0_100`).
- Deteccion multilingue en 14 idiomas, con especial rendimiento declarado en espanol, chino, ruso, frances, neerlandes, japones, hindi y portugues.
- Deteccion de texto "humanizado" adversarial (parafraseado o reescrito para evadir detectores).
- Identificacion de documentos mixtos con bloques humanos y sinteticos empalmados, mediante la cabecera `block_head` de nivel de parrafo.
- Inferencia en CPU mediante ONNX Runtime, con latencias de cientos de milisegundos.
- Integracion sencilla mediante un wrapper Python (`SlopTotalOnnxDetector`) incluido en el repositorio.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido; es un modelo puramente de clasificacion.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el modelo puede puntuar articulos o comentarios enviados por usuarios y marcar automaticamente aquellos con alta probabilidad de generacion por IA, usando la ventana de 2.048 tokens para analizar piezas de extension media en una sola pasada.
- Revision academica y editorial: integrado en flujos de revision de manuscritos o articulos de opinion, permite obtener una senal probabilistica sobre autoria sintetica antes de la revision humana, con la advertencia de que la puntuacion no constituye prueba forense.
- Deteccion de spam y granjas de contenido: al ejecutarse en CPU con 367 ms p50 en un Ryzen 5 3600, puede desplegarse en pipelines de moderacion de bajo coste para filtrar volumen alto de publicaciones sospechosas antes de escalar a revision humana.
- Analisis de documentos mixtos en entornos legales o periodisticos: la cabecera `block_head` permite localizar parrafos concretos generados por IA dentro de un documento donde conviven secciones humanas y sinteticas, util en auditorias de contenido.
- Clasificacion de feedback de clientes o encuestas: en un CRM o sistema de soporte, el detector puede etiquetar respuestas generadas por IA en encuestas abiertas para depurar la calidad de los datos analiticos.
- Investigacion sobre deteccion de texto IA: el modelo y el dataset `sloptotal/slopbench` sirven como linea base reproducible en estudios comparativos, con evaluacion zero-shot sobre RAID, MAGE y HC3 que facilita la comparacion con otros detectores.
- Filtrado previo en pipelines de generacion aumentada: antes de indexar documentos en una base RAG, el detector puede descartar contenido sospechoso de ser sintetico para reducir ruido y sesgo en el corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor, todos en regimen zero-shot con 0% de contaminacion sobre los benchmarks citados.

| Benchmark | Split (`n`) | ROC-AUC | TPR @ 2% FPR | TPR @ 5% FPR |
|---|---|---:|---:|---:|
| SlopBench 2026 | `en_paired` (3.252, 14 dominios) | 0,9918 | 95,0% | 97,6% |
| SlopBench 2026 | `en_hard` humanized (536) | 0,9983 | 98,3% | no disponible |
| SlopBench 2026 | `en_hard` mixed (251) | 0,9368 | no disponible | no disponible |
| SlopBench 2026 | `multilingual_14` (1.831, 14 idiomas) | 0,9527 | no disponible | no disponible |
| HC3 (Guo et al., 2023) | 5 dominios (6.000) | 0,9793 | no disponible | 88,1% |
| MAGE (ACL 2024) | `test_ood_gpt` (1.562, GPT-4 no visto) | 0,9249 | no disponible | no disponible |
| MAGE (ACL 2024) | Parafraseado OOD (2.362) | 0,6800 | no disponible | no disponible |
| RAID (ACL 2024) | No adversarial (14.200, 8 dominios x 11 LLM) | 0,9011 | no disponible | 65,5% |
| RAID (ACL 2024) | Adversarial (11.990, 11 ataques) | 0,8546 | no disponible | 56,5% |

Notas adicionales de la model card: en SlopBench `en_paired` el F1 es 96,4%, con 0/87 falsos positivos sobre "classics" y 0,0% de falsos positivos sobre TOEFL ESL. En RAID, para modelos de chat modernos, se reportan AUC de 0,994 (ChatGPT, TPR 97,2%), 0,986 (Llama-chat, 93,5%), 0,983 (GPT-4, 90,0%) y 0,979 (Mistral-chat, 89,3%). En el split multilingue de SlopBench se indican AUC por idioma: es 0,997, zh 0,996, ru 0,993, fr 0,992, nl 0,987, ja 0,985, hi 0,984 y pt 0,983.

Latencia declarada en CPU: 367 ms p50 en AMD Ryzen 5 3600 (4 nucleos) con ONNX INT8 (294 MB, AUC 0,9983 frente a 0,9958 en FP32), 608 ms en ONNX FP32 y 172 ms en AMD EPYC de 4 nucleos.

## Requisitos de hardware

- VRAM: no aplica en modo CPU; en GPU, el checkpoint INT8 de 294 MB cabe en cualquier GPU consumer moderna (menos de 1 GB de VRAM). El checkpoint FP32 ronda los 1,2 GB de pesos, tambien compatible con GPUs de 4 GB o superiores.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con al menos 4 GB de VRAM es suficiente. El modelo esta optimizado para CPU, no para GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090, etc.) y tambien en CPU de escritorio o servidor.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor para CPU), PyTorch, y presumiblemente cualquier runtime compatible con ONNX (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible).
- Latencia y throughput: 367 ms p50 en Ryzen 5 3600 con INT8, 608 ms en FP32, 172 ms en AMD EPYC de 4 nucleos. No se publica throughput agregado por segundo ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `sloptotal/multilingual-fast-ai-detector` | 307 M | 2.048 tokens | MIT | Multilingue (14 idiomas), ONNX INT8, SlopBench EN AUC 0,9918 |
| `sloptotal/multilingual-fast-ai-detector-small` | 140 M | no disponible | MIT (heredada del repo principal) | Variante ultrarrapida en CPU (175 ms FP32 ONNX), SlopBench EN AUC 0,9848 |
| `abacusai/Smaug-AI-Text-Detector-E4B` | no disponible | no disponible | Apache-2.0 | Usado como fuente de destilacion; no se detallan sus metricas en la informacion disponible |
| Detectores genericos tipo GPTZero, Originality.ai | no disponible (cerrados) | no disponible | Propietaria | Comerciales, sin pesos abiertos ni evaluacion reproducible publica en la informacion disponible |

La comparativa con alternativas abiertas de deteccion de texto IA es limitada porque la model card no incluye una tabla comparativa contra otros detectores. Los datos disponibles solo permiten situar al modelo frente a su propia variante pequena y frente a los benchmarks publicos RAID, MAGE y HC3.

## Limitaciones y advertencias

- Las puntuaciones son probabilisticas y no constituyen prueba forense de autoria; el propio autor lo advierte explicitamente.
- Menor fiabilidad en textos muy cortos (menos de 80 palabras).
- Menor fiabilidad en borradores hibridos humano-IA muy editados.
- Menor fiabilidad frente a modelos base no-chat antiguos (2019-2022, como GPT-2 u OPT).
- Vulnerabilidad a ataques adversariales con homoglifos; se recomienda aplicar normalizacion Unicode de confusables antes de la tokenizacion.
- El AUC en MAGE parafraseado OOD cae a 0,6800, lo que indica degradacion notable frente a texto parafraseado adversarial.
- En RAID adversarial el TPR a 5% FPR es 56,5%, sustancialmente inferior al rendimiento en texto no adversarial (65,5%).
- La evaluacion zero-shot declarada por el autor no ha sido verificada de forma independiente en la informacion disponible; los resultados proceden de la model card.
- No se detalla el rendimiento en todos los idiomas declarados (solo se publican metricas para 8 de los 14); para el resto, el comportamiento es no disponible.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre exactitud en produccion.
- El modelo es un clasificador, no un generador: no debe usarse para tareas de generacion, razonamiento ni agentes.
- No se especifican sesgos demograficos o linguisticos conocidos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sloptotal/multilingual-fast-ai-detector
- Variante pequena: https://huggingface.co/sloptotal/multilingual-fast-ai-detector-small
- Dataset SlopBench: https://huggingface.co/datasets/sloptotal/slopbench
- Repositorio GitHub: https://github.com/pablocaeg/sloptotal
- Aplicacion web: https://sloptotal.com
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Fuente de destilacion: https://huggingface.co/abacusai/Smaug-AI-Text-Detector-E4B
- Licencia MIT: https://opensource.org/licenses/MIT
