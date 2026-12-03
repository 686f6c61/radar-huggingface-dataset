# SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani

## Resumen

Qwen3.5-0.8B-Kurdish-Sorani es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B-Base, desarrollado por SoftMax Research & Development Division (SoftMaxRD), orientado a dotar de competencia en kurdo central (sorani, código ISO `ckb`) a un modelo de apenas 853 millones de parámetros. El problema que aborda es la escasez de modelos ligeros con calidad aceptable en sorani, una lengua con recursos digitales limitados y con una ortografía que se confunde frecuentemente con la árabe-persa. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors y GGUF.

La relevancia del modelo reside en su pipeline de entrenamiento en tres etapas: preentrenamiento continuo (CPT) sobre 503,14 millones de tokens (85,1% sorani, 14,9% inglés y código de replay), ajuste supervisado (SFT) sobre 80.000 ejemplos de chat y optimización directa de preferencias (DPO) sobre 10.000 pares. Según la model card, esta combinación reduce la perplejidad de validación en sorani de 13,54 a 3,69 y alcanza una precisión de recompensa del 97,4% en DPO, con cero caracteres árabes no normalizados en las generaciones de muestra.

El modelo está pensado para inferencia en el borde: los GGUF cuantizados con imatrix calibrada en sorani ocupan 535 MB (Q4_K_M) y 812 MB (Q8_0), lo que permite ejecución 100% offline en navegador mediante WASM y en dispositivos móviles. Es, por tanto, una propuesta de nicho para aplicaciones de traducción, corrección ortográfica y asistencia conversacional en kurdo sorani con requisitos de hardware mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-0.8B-Base |
| Parametros totales | 852.985.920 (aproximadamente 853 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (imatrix calibrada en sorani), GGUF Q8_0; pesos nativos bf16 |
| Idiomas soportados | Kurdo central/sorani (ckb), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base, un transformer multimodal de la familia Qwen3.5 con capacidad de entrada image-text-to-text, aunque la model card indica que la torre de visión se mantuvo congelada durante el CPT. El ajuste se realizó con fine-tuning completo de 752,4 millones de parámetros entrenables (la visión queda excluida). El pipeline consta de tres fases verificadas: CPT sobre 503,14 millones de tokens únicos con una mezcla del 85,1% sorani y 14,9% inglés/código como replay para evitar el olvido catastrófico; SFT sobre 80.000 ejemplos ChatML en sorani (matemáticas verificadas, código limpio, comprensión lectora, QA en kurdo y pares EN↔CKB) durante 2 épocas con bucketing por longitud; y DPO sobre 10.000 pares de preferencia centrados en seis modos de fallo típicos del sorani (errores matemáticos, ortografía árabe, clíticos, fuga de idioma, bucles y truncamiento).

La innovación técnica más destacable es la exportación GGUF con matriz de importancia (imatrix) calibrada específicamente sobre texto sorani nativo, lo que preserva la morfología kurda bajo cuantización de 4 bits. La model card reporta métricas concretas: perplejidad de validación en sorani de 13,54 a 3,69 (reducción de 3,67×), perplejidad de replay de 16,75, pérdida de validación SFT de 1,2096 a 0,7727, pérdida DPO de 0,6931 a 0,1500, precisión de recompensa del 97,4% y margen de 8,97. No se especifica en la información disponible si se aplicó RLHF adicional, decodificación especulativa u otras optimizaciones de atención.

## Capacidades

- Generación de texto conversacional en kurdo sorani estándar y en inglés.
- Razonamiento aritmético multi-paso: la model card muestra un ejemplo resuelto de cálculo de distancia con desglose paso a paso.
- Traducción bidireccional inglés↔sorani, con ejemplo verificado en la model card.
- Corrección ortográfica y normalización: convierte texto con caracteres árabes-persas no normalizados a ortografía sorani estándar (ejemplo `زانكۆي` → `زانکۆی`).
- Comprensión lectora y QA en kurdo (ciencia, cultura general).
- Generación de código limpio y matemáticas verificadas, según la composición del dataset SFT.
- Soporte de plantilla de chat ChatML con rol de sistema y parámetro `enable_thinking` en la plantilla, lo que sugiere un modo de razonamiento opcional (etiquetas think) desactivable.
- Entrada multimodal image-text-to-text heredada del modelo base, aunque la torre de visión se congeló durante el entrenamiento y no se documenta su calidad en sorani.
- Ejecución offline en navegador mediante WASM (`@wllama/wllama`) y en CPU de borde con llama.cpp.

## Casos de uso

- Traducción EN→CKB en producción: el modelo traduce frases completas al sorani estándar, como demuestra el ejemplo de la model card, y su tamaño de 535 MB en Q4_K_M permite desplegarlo en un servicio de traducción de bajo coste o incluso en el cliente.
- Corrección ortográfica automatizada: normaliza texto sorani escrito con caracteres árabes-persas (ك, ي) a la ortografía kurda estándar (ک, ی), útil en pipelines de limpieza de corpus y en editores de texto para hablantes nativos.
- Asistente conversacional offline en navegador: con el GGUF Q4_K_M y `@wllama/wllama`, se puede ofrecer un chatbot en sorani que funcione sin conexión ni servidor, adecuado para zonas con conectividad limitada.
- Tutor educativo de matemáticas en kurdo: el modelo resuelve problemas aritméticos paso a paso en sorani, lo que permite construir una aplicación de apoyo escolar para estudiantes kurdo-hablantes.
- Atención al cliente en sorani: con 853 M de parámetros y licencia Apache 2.0, se puede desplegar en CPU para responder consultas frecuentes en kurdo en organismos públicos o empresas de la región del Kurdistán.
- Generación de contenido y resúmenes en kurdo: redacción de artículos, respuestas de QA y material divulgativo en sorani (el ejemplo de la model card explica qué es la IA en kurdo), con la ventaja de que el modelo cabe en un móvil.
- Investigación lingüística y creación de corpus: al ser un modelo pequeño y abierto, sirve como base para experimentos de adaptación lingüística de bajo coste y para generar datos sintéticos en sorani.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento son métricas internas de entrenamiento:

| Metrica | Antes | Despues |
|---|---|---|
| Perplejidad validacion sorani (CPT) | 13,54 | 3,69 |
| Perplejidad replay (CPT) | No disponible | 16,75 |
| Perdida validacion SFT | 1,2096 | 0,7727 |
| Perdida DPO | 0,6931 | 0,1500 |
| Precision de recompensa DPO | No disponible | 97,4% |
| Margen DPO | No disponible | 8,97 |
| Caracteres arabes no normalizados (muestras) | No disponible | 0 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,7 GB solo para pesos (853 M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB.
- GGUF Q8_0: 812 MB de pesos, ejecutable en CPU con llama.cpp.
- GGUF Q4_K_M: 535 MB de pesos, pensado para WASM en navegador y CPU de borde.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060/4060 o superior sobra para bf16. En A100/H100 el modelo queda enormemente infrautilizado.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-3 GB de VRAM (GTX 1650, RTX 3050, etc.) y en iGPU/NPU con cuantización Q4.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp (`llama-cli -hf ...:Q4_K_M`), Ollama, `@wllama/wllama` para navegador. No se documenta compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani | 853 M | No disponible | ckb, en | Apache 2.0 | Hugging Face, GGUF, WASM |
| Qwen/Qwen3.5-0.8B-Base (modelo base) | 853 M | No disponible | Multilingue (sin garantia en ckb) | Apache 2.0 | Hugging Face |
| Modelos multilingues ligeros tipo Qwen2.5-0.5B / 1.5B | 0,5-1,5 B | 32k (segun version) | Multilingue | Apache 2.0 | Hugging Face |

La comparativa directa con alternativas especializadas en sorani no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es la adaptación al kurdo sorani (perplejidad 3,69 frente a la del base, no reportada) y la disponibilidad de GGUF con imatrix calibrada en sorani. Frente a modelos multilingües ligeros de propósito general, la ventaja es la calidad específica en ckb y la normalización ortográfica; la desventaja es el menor alcance idiomático.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse mayoritariamente con corpus sorani (85,1%), puede reflejar sesgos de las fuentes de datos utilizadas, no especificadas.
- Riesgo de alucinación: inherente a un modelo de 853 M de parámetros; la model card reporta que el DPO corrigió errores matemáticos y bucles, pero no cuantifica la tasa de alucinación en producción.
- Limitaciones de idioma: fuera del sorani y el inglés, el rendimiento no está garantizado; el replay de inglés y código es solo del 14,9%, por lo que el inglés puede degradarse respecto al modelo base.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar aplicaciones con ventanas largas.
- Visión: aunque el modelo es image-text-to-text, la torre de visión se congeló durante el CPT y no se documenta su calidad en tareas con imágenes en sorani.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B-Base y de las fuentes del dataset `SoftMaxRD/kurdish-sorani-tier-c`.
- Producción: no hay benchmarks estándar publicados ni datos de latencia/throughput; las métricas reportadas son internas de entrenamiento y no garantizan calidad en dominios no vistos.
- Formato de chat: requiere aplicar la plantilla ChatML con el rol de sistema en sorani para obtener el comportamiento esperado; el parámetro `enable_thinking` controla el modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/SoftMaxRD/kurdish-sorani-tier-c
- Rama CPT: https://huggingface.co/SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani/tree/cpt
- Rama SFT: https://huggingface.co/SoftMaxRD/Qwen3.5-0.8B-Kurdish-Sorani/tree/sft
- Sitio del autor: https://soft-max.com/
