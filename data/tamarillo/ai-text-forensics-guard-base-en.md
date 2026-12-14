# Tamarillo/ai-text-forensics-guard-base-en

## Resumen

Tamarillo/ai-text-forensics-guard-base-en es un clasificador binario de texto en ingles disenado para forensia de texto generado por IA: distingue prosa humana de texto sintetico. Lo desarrolla Tamarillo y se construye sobre el backbone answerdotai/ModernBERT-large (395,8 M de parametros), con una cabeza de clasificacion `ModernBertForSequenceClassification` que emite dos clases (`0: human`, `1: ai_generated`) con pooling de media y sin `trust_remote_code`.

La version v3 incorpora la tecnica Effort-SVD (ICML 2025) aplicada a las 56 proyecciones de atencion (`attn.Wqkv` y `attn.Wo`) con `keep_ratio=0.80`, fusionada de vuelta sin sobrecoste en inferencia, junto con perdida contrastiva supervisada entre dominios y aumento simetrico de formato. El modelo nativo soporta 8.192 tokens de contexto RoPE, aunque se entreno hasta 2.048, y esta pensado para deteccion de texto IA en escenarios fuera de distribucion, incluidos textos humanizados por LLM, dominios no vistos y escritores no nativos.

Su relevancia actual radica en el equilibrio que declara entre deteccion (0,975 de ROC-AUC medio en un suite OOD de seis pruebas) y equidad hacia escritores ESL (5,0 % de FPR en ensayos IELTS no vistos), un punto donde detectores populares como desklib alcanzan casi el 50 % de falsos positivos. La licencia Apache-2.0 y los formatos safetensors/ONNX facilitan su integracion en pipelines de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de clasificacion de secuencia; `classifier_pooling="mean"` |
| Parametros totales | 395.833.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (RoPE); entrenado hasta 2.048 |
| Tipos de cuantizacion | safetensors (FP32/FP16); ONNX disponible (el autor retiene el ONNX Gather-INT8 por no superar su umbral de paridad, `Δmax=0.057`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atencion RoPE y contexto nativo de 8.192 tokens, y anade una cabeza de clasificacion binaria con pooling de media. Sobre las 56 proyecciones de atencion (`attn.Wqkv` y `attn.Wo`) se aplica Effort-SVD con `keep_ratio=0.80`, una descomposicion en subespacio ortogonal que se fusiona de vuelta en la matriz original, de modo que el coste en inferencia es identico al del backbone estandar. Esto permite mantener el mismo tamano de 395,8 M de parametros mientras se modifica la geometria de los pesos.

El entrenamiento combina tres componentes declarados: perdida contrastiva supervisada entre dominios (peso 0,20), aumento simetrico de formato (peso 0,15) y una perdida KL emparejada sobre textos humanizados (peso 0,30). Los datos proceden del dataset abierto Tamarillo/ai-text-forensics-2026, ademas de liamdugan/raid y yaful/MAGE. La evaluacion se realiza con softmax sin calibrar (`T = 1.0`) sobre suites deduplicadas por MD5 y prefijo de 12 palabras.

## Capacidades

- Clasificacion binaria de texto: humano frente a generado por IA, con salida de probabilidad por clase.
- Deteccion robusta fuera de distribucion: modelos generadores no vistos (Phi-4-mini, DeepSeek-R1-8B), dominios no vistos (recetas, poesia) y ataques no vistos (sustitucion de numeros, faltas de ortografia por perplejidad).
- Deteccion de texto humanizado por LLM de segunda pasada.
- Evaluacion en contexto largo: capacidad de detectar texto IA anadido tras pasajes humanos extensos (mas alla de 512/768 tokens).
- Equidad hacia escritores no nativos (ESL): FPR contenido en ensayos IELTS.
- No soporta tool calling, function calling, agentes ni generacion de texto: es exclusivamente un clasificador.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de contenido en plataformas: filtrado de resenas, comentarios o articulos sospechosos de generacion automatica, usando la probabilidad de la clase `ai_generated` como senal de triaje.
- Verificacion academica: deteccion de ensayos generados por IA en entornos educativos, con la salvaguarda de que el FPR sobre escritores ESL es del 5,0 % en la suite IELTS declarada, muy inferior al de alternativas populares.
- Deteccion de resenas falsas en comercio electronico: el modelo mantiene ROC-AUC de 0,989 en modelos no vistos y 0,892 en dominios no vistos (recetas, poesia), lo que sugiere transferencia a generos textuales variados.
- Analisis forense de documentos largos: con contexto de hasta 2.048 tokens en entrenamiento y 8.192 nativos, puede procesar articulos o informes completos y detectar insercciones de IA al final de textos humanos largos (ROC-AUC de 0,924 en la prueba de estres de cola larga).
- Deteccion de evasion por humanizacion: entrenado contra Humanizer-2026, cubre el caso de textos pasados por herramientas de reescritura para evadir detectores, con ROC-AUC de 0,997 en esa suite.
- Integracion en pipelines de seguridad: al ser un encoder de 395,8 M y ofrecer ONNX, puede desplegarse como microservicio de bajo coste en flujos de Trust & Safety o en SDK de guardrails (el autor publica `duoi-bt/tamarillo-guardrails`).
- Analisis de integridad documental en RRHH o legal: cribado de candidaturas, informes o declaraciones sospechosas de redaccion automatica, con la advertencia de que la decision final debe ser humana.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente). Evaluacion sobre suites estrictamente OOD con softmax sin calibrar.

| Metrica | Valor |
|---|---|
| OOD-6 Mean ROC-AUC | 0,97505 |
| OOD-6 Mean TPR@5% FPR | 0,88403 |
| OOD RAID Unseen Domains ROC-AUC | 0,89240 |
| OOD RAID Unseen Domains TPR@5% FPR | 0,49670 |
| OOD Long-Context Tail Stress ROC-AUC | 0,92410 |
| OOD IELTS ESL Human FPR@0.50 (menor es mejor) | 0,05 |

Desglose por suite declarado en la model card (ROC-AUC / TPR@5% FPR):

| Suite | ROC-AUC | TPR@5% FPR |
|---|---|---|
| Humanizer-2026 | 0,997 | 0,98 |
| DeepSeek-R1-8B | 0,999 | 0,99 |
| RAID Unseen Models | 0,989 | 0,96 |
| RAID Unseen Domains | 0,892 | 0,50 |
| RAID Unseen Attacks | 0,992 | 0,97 |
| dmitva Essays | 0,982 | 0,90 |

El autor declara comparaciones con detectores externos: en RAID Unseen Domains, desklib obtiene 0,980 / 0,93 y fakespot 0,993 / 0,95, por encima de este modelo; en cambio, en FPR sobre IELTS ESL, desklib alcanza 49,5 % y fakespot 24,8 %, frente al 5,0 % de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en FP16 y 1,6 GB en FP32 para los pesos; el repositorio ocupa 13,3 GB por incluir multiples artefactos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; A100, H100 o RTX 4090 sobredimensionadas para este modelo, que es de clase encoder pequena.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3060, RTX 4060 y superiores; tambien en CPU.
- Opciones de despliegue: transformers, ONNX Runtime, Text Embeddings Inference (el modelo declara `text-embeddings-inference` y `endpoints_compatible`), y despliegue en Hugging Face Endpoints.
- Latencia y throughput: no disponibles para este modelo concreto; el autor cita 9,1 ms en CPU para el hermano tiny (32,0 M) y 52 ms en CPU para el small (149,6 M), pero no publica cifras para el base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-6 ROC-AUC | FPR en IELTS ESL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-base-en (v3) | 395,8 M | 2.048 (8K nativo) | 0,9751 | 5,0 % | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/ai-text-forensics-guard-tiny-en (v2.1) | 32,0 M | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face, FP16 WASM |
| Tamarillo/ai-text-forensics-guard-small-en (v2) | 149,6 M | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| desklib (detector externo) | no disponible | no disponible | 0,980 / 0,93 (RAID Unseen Domains) | 49,5 % | no disponible | no disponible |
| fakespot (detector externo) | no disponible | no disponible | 0,993 / 0,95 (RAID Unseen Domains) | 24,8 % | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles: no se declara soporte de otros idiomas, por lo que su uso en castellano u otras lenguas carece de garantias.
- Riesgo de falsos positivos en escritores no nativos: aunque el FPR declarado es del 5,0 % en IELTS, sigue siendo una tasa no nula y las decisiones automatizadas deben acompanarse de revision humana.
- Menor rendimiento en dominios no vistos: el TPR@5% FPR cae a 0,497 en RAID Unseen Domains, muy por debajo de los detectores externos desklib y fakespot en esa misma prueba.
- Dependencia de la distribucion de entrenamiento: los resultados son declarados por el autor y no verificados; el rendimiento real puede degradarse con generadores o estilos no representados.
- Riesgo de evasion adversarial: los detectores de texto IA son vulnerables a parafraseo, traduccion o edicion manual; el modelo mitiga parcialmente la humanizacion por LLM, pero no garantiza robustez universal.
- El ONNX Gather-INT8 no se publica por no superar el umbral de paridad del autor (`Δmax=0.057`), lo que limita las opciones de cuantizacion agresiva.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre sesgos no medidos.
- No es un modelo generativo: no puede explicar sus decisiones ni producir justificaciones textuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset de forensia: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal de forensia: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
