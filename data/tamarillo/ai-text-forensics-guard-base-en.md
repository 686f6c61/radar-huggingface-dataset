# Tamarillo/ai-text-forensics-guard-base-en

## Resumen

Tamarillo/ai-text-forensics-guard-base-en (v3) es un clasificador de texto en ingles disenado para la deteccion forense de texto generado por IA. Lo desarrolla Tamarillo y se construye sobre el backbone answerdotai/ModernBERT-large (395,8 M de parametros), con una ventana nativa de 8.192 tokens mediante RoPE y entrenamiento efectivo hasta 2.048 tokens. La tarea es de clasificacion binaria: la etiqueta 0 corresponde a texto humano y la 1 a texto generado por IA.

El modelo aborda un problema critico en seguridad de contenido: los detectores de texto IA suelen degradarse cuando se enfrentan a modelos generadores no vistos durante el entrenamiento, dominios nuevos (recetas, poesia), ataques de humanizacion o escritores no nativos de ingles (ESL). La version v3 introduce descomposicion ortogonal de subespacios Effort-SVD (ICML 2025) sobre las 56 proyecciones de atencion de ModernBERT-large, perdida contrastiva supervisada entre dominios y jitter simetrico de formato, manteniendo exactamente la misma huella de 395,8 M de parametros.

Es relevante ahora porque publica evaluaciones estrictamente fuera de distribucion (OOD) con metricas de ROC-AUC y TPR a 5 % de FPR, incluyendo pruebas de justicia frente a escritores ESL y de contexto largo, y porque su licencia Apache-2.0 permite uso comercial sin restricciones. El modelo se distribuye en formatos safetensors y ONNX, con soporte para transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer, RoPE, pooling medio) |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (entrenado hasta 2.048) |
| Tipos de cuantizacion | FP16/BF16 en safetensors; ONNX (Gather-INT8 no publicado por no superar la puerta de paridad) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-large, un encoder transformer moderno con atencion RoPE y ventana nativa de 8.192 tokens, adaptado como clasificador de secuencias con pooling medio (classifier_pooling="mean") y sin necesidad de trust_remote_code. La innovacion principal es la aplicacion de Effort-SVD (ICML 2025) con keep_ratio=0.80 sobre las 56 proyecciones attn.Wqkv y attn.Wo, que se fusionan de vuelta en el modelo estandar sin coste de inferencia adicional.

El entrenamiento combina perdida contrastiva supervisada entre dominios (peso 0.20), jitter simetrico de formato (0.15) y KL emparejada con Humanizer (0.30). Los datos provienen del dataset propio Tamarillo/ai-text-forensics-2026, junto con liamdugan/raid y yaful/MAGE. La evaluacion se realiza sobre suites estrictamente OOD deduplicadas por MD5 y prefijo de 12 palabras, usando softmax sin calibrar (T=1.0).

## Capacidades

- Clasificacion binaria de texto: humano (0) frente a generado por IA (1).
- Deteccion robusta fuera de distribucion: modelos generadores no vistos (Phi-4-mini, DeepSeek-R1-8B), dominios nuevos (recetas, poesia) y ataques de humanizacion.
- Manejo de contexto largo: evaluado en textos donde el contenido IA se anade tras texto humano extenso mas alla de 512/768 tokens.
- Robustez frente a ataques de ofuscacion: variantes de RAID como number y perplexity_misspelling.
- Justicia hacia escritores no nativos (ESL): bajo FPR en ensayos IELTS no vistos.
- Integracion como pipeline de text-classification en transformers y text-embeddings-inference.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multimodales; es exclusivamente un detector.

## Casos de uso

- Moderacion de contenido en plataformas editoriales: el modelo puede puntuar articulos y comentarios para marcar posibles textos generados por IA antes de revision humana, aprovechando su ROC-AUC de 0,975 en la suite OOD-6.
- Deteccion de fraude academico: aplicable a ensayos y trabajos en ingles, con especial utilidad en contextos con estudiantes no nativos gracias a su FPR del 5 % en IELTS ESL (frente al 49,5 % de desklib).
- Verificacion de originalidad en medios: integrado en pipelines de CMS para detectar contenido humanizado por segunda pasada de LLM, con TPR@5 % de 0,997 en Humanized AI frente a ESL.
- Analisis forense de documentos largos: su ventana de 8.192 tokens y el rendimiento en Long-Context Tail Stress (0,924 AUC) permiten analizar informes o articulos extensos donde el fragmento IA aparece al final.
- Sistemas de guardrails para APIs de terceros: puede desplegarse como microservicio de clasificacion en text-embeddings-inference para auditar respuestas de modelos generativos en produccion.
- Investigacion en deteccion de IA: el modelo y su dataset Apache-2.0 sirven como linea base reproducible en estudios sobre generalizacion OOD y sesgo contra escritores ESL.
- Clasificacion en entornos con recursos limitados: la variante ONNX permite despliegue en CPU o entornos edge, aunque la version Gather-INT8 no se publica por no superar la puerta de paridad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre suites estrictamente OOD:

| Metrica | Valor |
|---|---|
| OOD-6 Mean ROC-AUC | 0,97505 |
| OOD-6 Mean TPR@5% FPR | 0,88403 |
| OOD RAID Unseen Domains ROC-AUC | 0,8924 |
| OOD RAID Unseen Domains TPR@5% FPR | 0,4967 |
| OOD Long-Context Tail Stress ROC-AUC | 0,9241 |
| OOD IELTS ESL Human FPR@0,50 (menor es mejor) | 0,05 |

La model card reporta mejoras frente a la version v2 en OOD-6 Mean (+0,39 pp en AUC, +4,4 pp en TPR@5 %) y en RAID Unseen Domains (+2,9 pp AUC, +30,5 pp TPR@5 %), con retrocesos menores en Humanizer-2026 (-0,18 pp) y dmitva (-0,58 pp).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP16/BF16 para los 395,8 M de parametros, mas overhead de activaciones segun longitud de secuencia (hasta 2.048 tokens).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers, text-embeddings-inference, ONNX Runtime; tambien es compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponible en la informacion proporcionada para esta variante base; la model card cita 9,1 ms en CPU para la variante tiny y 52 ms para la small, pero no para base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-6 AUC / TPR@5% | RAID Unseen Domains | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ai-text-forensics-guard-base-en (v3) | 395,8 M | 8.192 (entrenado a 2.048) | 0,975 / 0,884 | 0,892 / 0,50 | Apache-2.0 | Hugging Face |
| desklib (referencia citada) | no disponible | no disponible | no disponible | 0,980 / 0,93 | no disponible | no disponible |
| fakespot (referencia citada) | no disponible | no disponible | no disponible | 0,993 / 0,95 | no disponible | no disponible |
| Tamarillo/ai-text-forensics-guard-small-en (v2) | 149,6 M | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Tamarillo/ai-text-forensics-guard-tiny-en (v2.1) | 32,0 M | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

Segun la propia model card, el modelo aun queda por detras de desklib y fakespot en RAID Unseen Domains, pero es aproximadamente diez veces mas justo con escritores ESL (5,0 % de FPR frente al 49,5 % de desklib y el 24,8 % de fakespot).

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- Riesgo de falsos positivos en textos formales o altamente estructurados, aunque el FPR en ESL es bajo (5 %).
- Rendimiento inferior a desklib y fakespot en RAID Unseen Domains (0,892 AUC frente a 0,980 y 0,993), lo que limita su uso en dominios muy especificos como recetas y poesia.
- No se publica la cuantizacion Gather-INT8 ONNX por no superar la puerta de paridad (delta maximo de 0,057), lo que restringe el despliegue en entornos muy limitados.
- La deteccion de texto IA es un problema adversarial: los modelos humanizadores pueden degradar el rendimiento con el tiempo y requieren reevaluacion periodica.
- Aunque la licencia Apache-2.0 permite uso comercial, la responsabilidad sobre decisiones tomadas a partir de las puntuaciones (por ejemplo, sanciones academicas) recae en el integrador.
- El modelo no proporciona explicaciones ni atribucion de fragmentos: solo una etiqueta binaria y su probabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Backbone base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset forense: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
