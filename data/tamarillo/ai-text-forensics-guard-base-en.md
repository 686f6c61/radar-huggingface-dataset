# Tamarillo/ai-text-forensics-guard-base-en

## Resumen

Tamarillo/ai-text-forensics-guard-base-en es un clasificador de texto en ingles disenado para la deteccion forense de texto generado por IA. Lo desarrolla Tamarillo y se construye sobre el backbone ModernBERT-large de AnswerDotAI, con 395,8 millones de parametros y una ventana de contexto nativa de 8.192 tokens. El modelo resuelve el problema de distinguir texto humano de texto sintetico en escenarios fuera de distribucion (modelos, dominios y ataques no vistos durante el entrenamiento), un reto central para plataformas educativas, medios de comunicacion y sistemas antiabuso.

La version v3 introduce la descomposicion ortogonal de subespacios Effort-SVD (ICML 2025) con keep_ratio=0,80 sobre las 56 proyecciones de atencion, perdida contrastiva supervisada entre dominios y jitter simetrico de formato. Su relevancia actual radica en que aborda dos fallos tipicos de los detectores existentes: la degradacion ante textos largos y la alta tasa de falsos positivos sobre escritores no nativos (ESL). Con licencia Apache-2.0, pesos safetensors y ONNX, y una huella de 395,8 M de parametros, se posiciona como una alternativa abierta y desplegable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (transformer encoder, pooling por media) |
| Parametros totales | 395.833.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (RoPE), entrenado hasta 2.048 tokens |
| Tipos de cuantizacion | FP32/FP16 (safetensors); ONNX (Gather-INT8 no publicado por el gate de paridad del autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | text-classification (clases: 0 human, 1 ai_generated) |
| Modelo base | answerdotai/ModernBERT-large |
| Tamano del repositorio | 13,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, con 395,8 M de parametros, RoPE nativo y atencion flash/alternada propia de ModernBERT, configurado como `ModernBertForSequenceClassification` con pooling por media. No requiere `trust_remote_code`. Se entrena con la tecnica Effort-SVD (ICML 2025): descomposicion ortogonal de subespacios con `keep_ratio=0,80` aplicada a las 56 proyecciones `attn.Wqkv`/`attn.Wo`, fusionada despues sin sobrecoste de inferencia.

El regimen de entrenamiento combina una perdida contrastiva supervisada entre dominios (peso 0,20), jitter simetrico de formato (0,15) y una perdida KL emparejada frente a humanizadores (0,30). Los datos provienen de los conjuntos `Tamarillo/ai-text-forensics-2026`, `liamdugan/raid` y `yaful/MAGE`, con evaluacion estricta fuera de distribucion sobre modelos, dominios y ataques no vistos. No se especifica en la informacion disponible el volumen total de tokens de entrenamiento.

## Capacidades

- Clasificacion binaria de texto: humano (0) frente a generado por IA (1), con probabilidad de salida calibrable.
- Deteccion fuera de distribucion: generaliza a modelos generadores no vistos (DeepSeek-R1-8B, Phi-4-mini, gpt4, mistral-chat) y dominios no vistos (recetas, poesia).
- Robustez ante ataques de evasion: evaluado frente a ataques de tipo `number` y `perplexity_misspelling` de RAID.
- Contexto largo: maneja entradas de hasta 8.192 tokens y detecta IA anadida tras texto humano extenso.
- Equidad frente a escritores no nativos: FPR del 5,0% en 1.200 ensayos IELTS ESL no vistos (frente al 49,5% de desklib).
- Deteccion de texto humanizado: TPR@5% de 0,997 frente a IA humanizada comparada con ESL.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es un clasificador puro.

## Casos de uso

- Moderacion de plataformas educativas: detectar ensayos generados por IA en tareas academicas, con bajo sesgo contra estudiantes no nativos (FPR del 5% en IELTS ESL).
- Verificacion editorial: analizar articulos y notas de prensa para senalar texto sintetico antes de publicacion, aprovechando el contexto de 8.192 tokens.
- Moderacion de contenido en foros y redes: filtrar spam y publicaciones generadas masivamente en ingles, integrado como etapa de preclasificacion.
- Deteccion de fraude en propuestas y solicitudes: revisar cartas de motivacion, solicitudes de becas o reclamaciones sospechosas de generacion automatica.
- Auditoria de bases de datos de texto: etiquetar corpus existentes para filtrar muestras sinteticas antes de usarlos en entrenamiento o analisis.
- Sistemas antiabuso en SaaS: bloquear contenido generado por IA que viole politicas, usando la salida probabilistica como senal de confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la suite estrictamente OOD de 6 componentes (Humanizer-2026, DeepSeek-R1-8B, RAID modelos/dominios/ataques no vistos y dmitva):

| Metrica | Valor |
|---|---|
| OOD-6 Mean ROC-AUC | 0,97505 |
| OOD-6 Mean TPR@5% FPR | 0,88403 |
| OOD RAID Unseen Domains ROC-AUC | 0,89240 |
| OOD RAID Unseen Domains TPR@5% FPR | 0,49670 |
| OOD Long-Context Tail Stress ROC-AUC | 0,92410 |
| OOD IELTS ESL Human FPR@0,50 (menor es mejor) | 0,05000 |

Segun la model card, el modelo supera a la version v2 en +0,39 pp de ROC-AUC medio, +4,4 pp en TPR@5% FPR y multiplica por 2,6 la recall en dominios no vistos de RAID. Queda por detras de desklib (0,980/0,93) y fakespot (0,993/0,95) en RAID Unseen Domains, y cede -0,18 pp en Humanizer-2026 y -0,58 pp en dmitva frente a v2. En equidad ESL, su FPR del 5% contrasta con el 24,8% de fakespot y el 49,5% de desklib.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en FP16 (395,8 M de parametros) mas cache KV; viable en int8/fp16 en GPU de 4-8 GB.
- GPU recomendadas: cualquier GPU con >=8 GB (RTX 3060/4060, RTX 4090) para lotes grandes; A100/H100 solo si se sirven lotes masivos.
- Comprobado en consumer GPU: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares.
- Despliegue: transformers, text-embeddings-inference, endpoints compatibles (tags del Hub), ONNX Runtime; los modelos hermanos tiny/small reportan latencias de 9,1 ms y 52 ms en CPU respectivamente, aunque no se publican cifras de latencia concretas para base-en.
- Throughput y latencia: no disponibles para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | OOD-6 Mean AUC | TPR@5% FPR | FPR IELTS ESL |
|---|---|---|---|---|---|---|
| ai-text-forensics-guard-base-en (v3) | 395,8 M | 8.192 | Apache-2.0 | 0,9751 | 0,884 | 5,0% |
| desklib (referencia en model card) | no disponible | no disponible | no disponible | 0,980 | 0,93 | 49,5% |
| fakespot (referencia en model card) | no disponible | no disponible | no disponible | 0,993 | 0,95 | 24,8% |
| Tamarillo/ai-text-forensics-guard-small | 140,6 M | no disponible | Apache-2.0 | no disponible | no disponible | no disponible |

El modelo no lidera en AUC bruto frente a desklib o fakespot, pero presenta una ventaja marcada en equidad frente a escritores no nativos y en escenarios de contexto largo. Frente a los modelos hermanos de Tamarillo (tiny 32,0 M, small 149,6 M), base-en ofrece mayor capacidad de deteccion con una huella todavia desplegable en GPU de consumo.

## Limitaciones y advertencias

- Solo funciona en ingles; no se cubren otros idiomas.
- Riesgo de falsos positivos sobre texto humano formal o no nativo, aunque reducido (5% FPR en IELTS ESL).
- Riesgo de falsos negativos ante humanizadores sofisticados o modelos generadores futuros no vistos.
- Sesgo potencial segun dominio y genero textual; los benchmarks OOD muestran degradacion en dominios no vistos (TPR@5% de 0,50 en RAID Unseen Domains).
- No se publica version cuantizada INT8 ONNX por el gate de paridad del autor (Δmax=0,057).
- Licencia Apache-2.0 permite uso comercial sin restricciones, pero las estatuas forenses derivadas del uso de un detector deben acompanarse de revision humana: no es prueba concluyente de autoria.
- El autor declara resultados no verificados externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Backbone: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset de forense: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Modelo hermano multilingue: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Resultados de busqueda web: no relevantes (los enlaces devueltos corresponden a la planta de tamarillo, sin relacion con el modelo).
