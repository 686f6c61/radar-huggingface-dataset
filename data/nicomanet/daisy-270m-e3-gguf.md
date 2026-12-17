# nicomanet/daisy-270m-e3-gguf

## Resumen

Daisy 270M E3 es un ajuste fino (fine-tune) de tipo roleplay del modelo google/gemma-3-270m-it, publicado por el usuario nicomanet como artefacto de investigación y distribuido en formato GGUF. Su propósito es especializar un modelo base muy pequeño (268 millones de parámetros) en diálogo conversacional con personaje, mejorando la calidad de escritura y la continuidad de rol respecto al modelo original. Es relevante porque demuestra que, incluso en el escalón de 270M parámetros, un ajuste fino puede producir mejoras medibles en calidad de escritura (41,18 frente a 31,10 en la evaluación Sol del estudio BF16 de origen) a cambio de un aumento notable de fallos de agencia y continuidad.

El modelo se ofrece en dos cuantizaciones GGUF (Q4_K_M y Q8_0), con Q8_0 recomendada por el autor. El contexto de inferencia verificado es de 8.192 tokens y el artefacto está pensado para ejecutarse con llama.cpp (build b13171 o posterior) o mediante importación en Ollama. No se ha publicado información sobre idiomas soportados ni sobre resultados de benchmarks estándar como MMLU o HumanEval.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-3-270m-it); detalles internos no disponibles |
| Parámetros totales | 268.098.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (verificado en pruebas de humo) |
| Tipos de cuantización | Q4_K_M (253.114.720 bytes) y Q8_0 (291.545.216 bytes); Q8_0 recomendada |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (texto únicamente) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint google/gemma-3-270m-it y se convirtió a GGUF desde un checkpoint aprobado con SHA-256 `e13b680688264aa90e182f62274691abbc16ca00e24277cb955bac18d822a793`, usando `ggml-org/llama.cpp` en el commit `88405c1afe4557e6e90e078650d94d61a3a568aa` (runtime oficial b13171 y conversor correspondiente). El ajuste fino se orientó a roleplay conversacional y, según la model card, es el único nivel (tier) del estudio en el que el tuning mejoró la puntuación de calidad emparejada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Como innovación técnica destacable, las matrices de importancia (imatrix) para la cuantización Q4_K_M se ajustaron únicamente con texto de entrenamiento y no usaron el paquete de desarrollo bloqueado; la cuantización Q4_K_M emplea embeddings de tokens en Q8_0. La perplejidad relativa frente al BF16 propio es de +3,80% para Q4_K_M y +0,85% para Q8_0, medida sobre cuatro fragmentos de 256 tokens de una validación privada.

## Capacidades

- Generación de texto conversacional en modo roleplay con personaje.
- Diálogo multi-turno con continuidad de rol (aunque con fallos de continuidad documentados).
- Finalización nativa con EOT nativo (ID 106) y sin fugas detectadas de protocolo, pensamiento ni `unused49` en las pruebas de humo.
- Soporte de plantilla Jinja (`--jinja`) para formateo de chat en llama.cpp.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Visión o audio: no disponible (los GGUF son solo texto).

## Casos de uso

- Prototipado de personajes conversacionales en local: el modelo cabe en cualquier equipo con CPU o GPU modesta y permite iterar rápidamente sobre prompts y plantillas de rol sin coste de API, usando llama-server con `-c 8192`.
- Investigación sobre ajuste fino en modelos ultrapequeños: sirve como caso de estudio reproducible para medir el efecto del tuning en calidad de escritura frente a fallos de agencia y continuidad, con métricas publicadas en la model card.
- Evaluación de cuantizaciones GGUF: los dos artefactos (Q4_K_M y Q8_0) permiten comparar el impacto de la cuantización en perplejidad (+3,80% frente a +0,85%) en un modelo de 268M parámetros.
- Demos educativas de roleplay en entornos sin GPU: al ser un modelo de ~250-290 MB, puede ejecutarse en portátiles y contenedores ligeros con llama.cpp u Ollama, aunque el autor no caracteriza velocidad ni memoria en dispositivos móviles.
- Generación de diálogos breves para prototipos de videojuegos o narrativa interactiva: con la configuración de muestreo recomendada (temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado) produce respuestas de longitud media razonable (36-39 palabras en el estudio de origen).
- Banco de pruebas de pipelines de inferencia: las pruebas de humo con 8 turnos por GGUF y guardia de 1.024 tokens generados sirven como referencia para validar integraciones de llama.cpp u Ollama antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una evaluación propia de roleplay (eval_v2) sobre el modelo BF16 de origen, no sobre los GGUF:

| Brazo | Bytes BF16 | Completos duros A/F | Palabras medianas A/F | Sol medio (válidos) | Δ calidad emparejada | Agencia Sol | Continuidad Sol |
|---|---:|---:|---:|---:|---:|---:|---:|
| 270M Stock | 536.223.056 | 20/24 / 22/24 | 12,5 / 10,5 | 31,10 | referencia | 1/20 (5,0%) | 12/20 (60,0%) |
| 270M Daisy E3 | 536.223.056 | 23/24 / 24/24 | 36 / 39,0 | 41,18 | +9,58 (19 pares) | 9/22 (40,9%) | 19/22 (86,4%) |
| E2B Stock | 10.246.621.918 | 24/24 / 24/24 | 27,0 / 28,0 | 57,74 | referencia | 2/23 (8,7%) | 13/23 (56,5%) |
| Daisy-E2B | 10.208.852.910 | 24/24 / 24/24 | 26,5 / 26,0 | 53,29 | -3,83 (23 pares) | 2/24 (8,3%) | 18/24 (75,0%) |
| E4B Stock | 15.992.595.884 | 24/24 / 24/24 | 42,0 / 43,0 | 67,22 | referencia | 3/23 (13,0%) | 11/23 (47,8%) |
| Daisy-E4B | 15.882.477.500 | 24/24 / 24/24 | 35,0 / 35,5 | 58,21 | -8,70 (23 pares) | 3/24 (12,5%) | 19/24 (79,2%) |

Verificación de cuantización (perplejidad sobre validación privada, cuatro fragmentos de 256 tokens):

| GGUF | Bytes exactos | PPL BF16 | PPL cuantizada | Δ PPL / relativo | Prueba de humo |
|---|---:|---:|---:|---:|---|
| daisy-270m-e3-Q4_K_M.gguf | 253.114.720 | 103,9066 | 107,8588 | +3,9522 / +3,80% | 8/8 EOT nativo |
| daisy-270m-e3-Q8_0.gguf | 291.545.216 | 103,9066 | 104,7937 | +0,8871 / +0,85% | 8/8 EOT nativo |

## Requisitos de hardware

- VRAM estimada para inferencia: no caracterizada por el autor; por tamaño de archivo, Q4_K_M ocupa ~253 MB y Q8_0 ~292 MB en disco, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: el autor verificó los GGUF en una NVIDIA L4 con contexto de 8.192 y guardia de 1.024 tokens; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, por tamaño (cualquier GPU con ~1 GB libre es suficiente en la práctica, aunque el autor no lo confirma explícitamente).
- Opciones de despliegue: llama.cpp (build b13171 o posterior, con `llama-server` y `llama-cli`), Ollama (verificado en la versión 0.40.22 mediante `ollama create` con Modelfile).
- Latencia y throughput: no disponibles; el autor indica explícitamente que memoria y rendimiento no están caracterizados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (eval_v2 Sol) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Daisy 270M E3 (este) | 268M | 8.192 | 41,18 (BF16) | gemma | GGUF en HF |
| Gemma 3 270M IT (stock) | 268M | no disponible | 31,10 (BF16) | gemma | HF oficial |
| Daisy-E2B | ~2B (10,2 GB BF16) | no disponible | 53,29 (BF16) | gemma | HF |
| Daisy-E4B | ~4B (15,9 GB BF16) | no disponible | 58,21 (BF16) | gemma | HF |

Frente a su modelo base, Daisy 270M E3 mejora la calidad de escritura (+9,58 puntos emparejados) pero empeora la agencia (40,9% de flags frente a 5,0%) y la continuidad (86,4% frente a 60,0%). Los niveles mayores (E2B y E4B) obtienen puntuaciones absolutas superiores pero, según la model card, el tuning no mejoró su calidad emparejada.

## Limitaciones y advertencias

- El modelo puede entrar en bucles y equivocarse con objetos, estado y elecciones del jugador, según advierte el propio autor.
- Los flags de agencia (40,9%) y continuidad (86,4%) son elevados en el estudio de origen, con incrementos sustanciales respecto al stock.
- Riesgo de alucinación no cuantificado; las pruebas de humo son comprobaciones de sanidad sobre 8 turnos, no garantías para prompts arbitrarios.
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que deben revisarse antes de producción.
- Los GGUF son solo texto; no hay visión ni audio.
- No se caracterizan memoria, velocidad ni comportamiento fiable a largo plazo; el autor indica que las pruebas no establecen velocidad en dispositivos móviles.
- Las perplejidades son un diagnóstico direccional sobre una porción de validación pequeña, no una puntuación de roleplay retenida.
- No se incluyen dataset, trazas ni matrices de importancia en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/daisy-270m-e3-gguf
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Repositorio de referencia mencionado en la model card: https://huggingface.co/mxwashington/daisy-270m-e3-gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
