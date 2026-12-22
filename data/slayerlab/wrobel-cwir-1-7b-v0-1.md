# SlayerLab/Wrobel-Cwir-1.7B-v0.1

## Resumen

Wrobel-Cwir-1.7B-v0.1 es un checkpoint conversacional bilingue polaco/ingles obtenido mediante ajuste fino supervisado (SFT) sobre Wrobel-1.7B-Preview, un modelo de continuacion de preentrenamiento en polaco e ingles de aproximadamente 1.000 millones de tokens construido a su vez sobre LiquidAI/LFM3-1.7B-Base. Lo desarrolla SlayerLab (Fabryka AI, Arkadiusz Slota) y se publica bajo la licencia LFM Open License v1.0.

El modelo emplea la arquitectura tri-hibrida de LFM3, con 24 capas que combinan 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global, con 1.728.801.536 parametros totales. La configuracion declara 262.144 posiciones, aunque el SFT se realizo con secuencias de hasta 4.096 tokens. Su relevancia radica en ser un ejemplo documentado y metodologicamente transparente de ajuste fino bilingue sobre un modelo hibrido pequeno, con evaluacion independiente en un harness compartido y advertencias explicitas sobre sus limites.

Es una version experimental de investigacion, anterior a cualquier entrenamiento en tool calling y a RLVR, por lo que no debe considerarse lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 tri-hibrida: 24 capas (13 convoluciones cortas con compuerta, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones en configuracion; SFT entrenado hasta 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | LFM Open License v1.0 (licencia "other") |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura es la LFM3 tri-hibrida de LiquidAI, que alterna mecanismos de convolucion corta con compuerta y atencion (ventana deslizante y global) en lugar de un transformer puramente atencional. El modelo base es Wrobel-1.7B-Preview, un CPT bilingue polaco/ingles de unos 1.000 millones de tokens sobre LFM3-1.7B-Base.

El SFT se ejecuto durante 1 epoca y 875 pasos de optimizador, con la perdida calculada sobre todos los turnos del asistente y la plantilla de chat oficial LFM3 ChatML con thinking desactivado (prefijo con etiquetas think). Se usaron 52.456 conversaciones (longitud maxima 4.081, limite 4.096) y 26.108.838 tokens objetivo supervisados, repartidos de forma casi identica entre polaco (13.045.379) e ingles (13.063.459). Hiperparametros: micro-batch 4 con acumulacion de gradiente 15, LR 2e-5, warmup de 35 pasos (0,04), schedule coseno, weight decay 0,01, grad-clip 1,0, semilla 20261218, sin replay. El tiempo de entrenamiento fue de aproximadamente 2.707 segundos. En validacion, con 325 conversaciones reservadas, se obtuvo val_loss = 1,077925 en el paso 875 sobre 179.122 tokens objetivo. La mezcla SFT es bilingue de instrucciones y conversacion con filtro de PII; no se emplearon datos de tool calling, recuperacion ni RLVR.

## Capacidades

- Generacion de texto conversacional multi-turno en polaco e ingles.
- Instrucciones y chat con la plantilla oficial LFM3 ChatML.
- Razonamiento y conocimiento general medido en MMLU-Pro, BBH y MuSR, con rendimiento propio de un modelo de 1,7B.
- Conocimiento en polaco evaluado con Global-MMLU-PL, INCLUDE-PL y Belebele-PL.
- Seguimiento de instrucciones evaluado con IFEval (63,22% en prompt strict, n=541).
- Capacidad de pensamiento desactivada por defecto en la plantilla (enable_thinking=False).
- Tool calling y function calling: la plantilla soporta sintaxis de herramientas, pero el checkpoint no fue entrenado en ello y no debe esperarse un uso fiable.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en esta version.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional de investigacion en polaco e ingles: el modelo gestiona dialogos multi-turno con hasta 4.096 tokens de contexto efectivo de entrenamiento, adecuado para prototipos y estudios academicos de modelos bilingues pequenos.
- Evaluacion comparativa de tecnicas de SFT: al publicar hiperparametros, composicion del dataset y resultados en un harness independiente, sirve como punto de referencia reproducible para estudiar el ajuste fino de modelos hibridos.
- Generacion de respuestas en ingles con buen seguimiento de instrucciones: su IFEval de 63,22% supera al de Bielik-11B (49,17%) en ese eje, por lo que es util en tareas de formato y restricciones de salida en ingles dentro de entornos de investigacion.
- Experimentos de destilacion y comparacion de arquitecturas hibridas frente a transformers clasicos: la combinacion de convoluciones y atencion permite estudiar el comportamiento de LFM3 en tareas de conocimiento y razonamiento.
- Base para futuros ajustes con tool calling y RLVR: al ser un checkpoint previo a esas etapas, es un punto de partida limpio para quien quiera anadir entrenamiento de herramientas o refuerzo verificado.
- Analisis de sesgos posicionales en modelos pequenos: el sesgo de posicion de respuesta (distribucion desigual de A/B/C/D) documentado por el autor lo convierte en un caso de estudio para investigar este fenomeno en modelos de 1,7B.
- Prototipado de chat bilingue en entornos con recursos limitados: con 1,73B de parametros, puede desplegarse en GPU de consumo para pruebas de concepto, siempre que no se requiera fiabilidad de produccion.

## Benchmarks y rendimiento

Evaluacion verificada en una ejecucion cruzada de 6 modelos con lm-evaluation-harness 0.4.13. Few-shot por eje: BBH 3-shot, MMLU-Pro 5-shot, resto 0-shot. IFEval con 541 prompts y decodificacion greedy.

| Eje | Wrobel-Cwir-v0.1 | Wrobel-SFT (ref) | Bielik-11B |
|---|---:|---:|---:|
| MMLU-Pro (EN) completo, n=12032 | 30,66% | 24,87% | 34,40% |
| MMLU-Pro (EN) sin 36 contaminados, n=11996 | 30,70% | 24,91% | 34,46% |
| BBH (EN) | 42,2% | 41,2% | 56,3% |
| MuSR (EN) | 36,8% | 39,2% | 45,0% |
| Global-MMLU-PL (micro / macro-57) | 41,35% / 42,91% | 41,30% / 42,80% | 57,15% / 58,06% |
| INCLUDE-PL | 41,06% | 41,79% | 61,31% |
| Belebele-PL | 60,2% | 63,6% | 87,8% |
| IFEval (EN, prompt strict, n=541) | 63,22% | 65,80% | 49,17% |

Resumen del autor con correccion de Holm: frente a Wrobel-SFT mejora de forma significativa en MMLU-Pro (+5,79 pp en el conjunto sin 36 contaminados; IC al 90% [+5,20, +6,39]; limite inferior del IC nominal al 95% por encima de 0 en 11 de 14 dominios). En no inferioridad, no se confirmo ningun deficit mayor de 5 pp tras Holm en 101 unidades; 65 unidades tuvieron limite inferior del IC al 95% por encima de -5 pp y 36 quedaron inconcluyentes, por lo que el autor no afirma "no peor en ningun sitio". La diferencia de IFEval (-2,59 pp) es inconcluyente (IC al 95% [-6,37, +1,16]). Frente a Bielik-11B (6,5 veces mayor), pierde en conocimiento y polaco pero gana en IFEval por +14,05 pp (IC al 95% [+8,80, +19,25]). Qwen3-8B se omitio en los ejes de opcion multiple por degeneracion de la distribucion de letras en este harness. Nota de solapamiento en IFEval: 21 prompts compartian al menos una secuencia normalizada de 13 palabras con un mensaje de usuario del SFT; se realizo un analisis de sensibilidad excluyendolos (n=520).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,73B de parametros, en fp16 rondaria los 3,5 GB de pesos mas overhead, y en cuantizaciones de 8 o 4 bits seria sustancialmente menor.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado en la documentacion; por tamano de pesos es plausible en tarjetas con 8 GB o mas en fp16, pero no hay datos oficiales.
- Opciones de despliegue: transformers con custom_code (requisito de la libreria); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (EN) | IFEval (EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.1 | 1,73B | 262.144 config / 4.096 SFT | 30,70% | 63,22% | LFM Open License v1.0 | Hugging Face (125 descargas) |
| Wrobel-1.7B-SFT | 1,73B | no disponible | 24,91% | 65,80% | no disponible | Hugging Face |
| Bielik-11B-v2.3-Instruct | 11B | no disponible | 34,46% | 49,17% | no disponible | Hugging Face |
| Qwen3-8B | 8B | no disponible | no valido en este harness (distribucion degenerada) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Version experimental de investigacion (v0.1), sin entrenamiento en tool calling ni RLVR; no es un modelo listo para produccion.
- Un modelo de 1,7B queda por detras de modelos de 11B en pruebas de conocimiento en polaco: frente a Bielik-11B hay una brecha confirmada por Holm (>5 pp) en 20 de 57 materias de Global-MMLU-PL, frente a 0 de 14 dominios de MMLU-Pro.
- Sesgo de posicion de respuesta en opcion multiple (distribucion desigual de A/B/C/D), tipico de modelos de 1,7B.
- Riesgo de alucinacion inherente a un modelo pequeno; no se han publicado tasas especificas.
- Ventana de contexto efectiva de entrenamiento limitada a 4.096 tokens, muy inferior a las 262.144 posiciones de la configuracion.
- Soporte linguistico restringido a polaco e ingles.
- Restricciones de licencia: LFM Open License v1.0 (licencia "other"); deben revisarse los terminos antes de cualquier uso comercial.
- Nota de solapamiento en IFEval: 21 prompts compartian secuencias de 13 palabras con mensajes de usuario del SFT, lo que obliga a interpretar ese resultado con cautela.
- No se redistribuyen las selecciones de entrenamiento preparadas.
- No apto para usos de alto riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.1
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Modelo original LFM3: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- SFT de referencia: https://huggingface.co/SlayerLab/Wrobel-1.7B-SFT
- Bielik-11B-v2.3-Instruct: https://huggingface.co/speakleash/Bielik-11B-v2.3-Instruct
- Licencia (LICENSE en el repositorio del modelo)
