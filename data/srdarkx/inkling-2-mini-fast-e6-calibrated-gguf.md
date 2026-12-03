# SrDarkX/Inkling-2-Mini-Fast-E6-calibrated-GGUF

## Resumen

Inkling-2-Mini-Fast-E6-calibrated-GGUF es una cuantización GGUF derivada de Inkling 2 Mini Fast (LuceLoop-26B-Fast), un modelo MoE de 26.070.385.152 parámetros totales con 128 expertos por capa y arquitectura `inkling2_loop` con tres bucles de cómputo. El autor, SrDarkX, no reentrena ni modifica pesos: parte del fichero IQ4_NL de 16 GB de Lucebox y altera únicamente dos valores de metadatos para que cada token active 6 expertos en lugar de 8, con una escala de pesos de expertos recalibrada de 8.0 a 7.0.

El problema que aborda es concreto: en inferencia sobre CPU, la generación está limitada por el ancho de banda de memoria, de modo que reducir el número de expertos activos reduce los bytes leídos por token. La rebaja ingenua a 6 expertos redistribuye la masa de routing de los 2 expertos descartados sobre los 6 restantes, lo que degrada la fidelidad; el ajuste de la escala a 7.0 (aproximadamente 8 × la cuota de peso de routing de los 6 primeros) corrige buena parte de esa desviación.

Es relevante ahora porque demuestra una técnica de optimización de coste casi nulo (dos claves de metadatos) que aporta un 9 % de throughput en CPU con una divergencia KL de 0.0314 frente al original, y porque documenta con mediciones reproducibles un conjunto de ajustes de llama.cpp (repacking sin mmap, checkpoint spacing, decodificación especulativa por n-gramas) que triplican la velocidad en tareas de reescritura de código. La licencia es Apache 2.0 y los idiomas declarados son inglés y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura `inkling2_loop` (3 bucles), 128 expertos por capa, 6 activos por token en esta variante |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible (no se publica el recuento de parámetros activos; sí se indica 6 de 128 expertos por token) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo con `-c 32768`); máximo nativo no disponible |
| Tipos de cuantizacion | IQ4_NL (único fichero publicado, 15,0 GB / 14,0 GiB); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de tipo `inkling2_loop`, con 128 expertos por capa y un mecanismo de bucle que repite el cómputo tres veces; el autor advierte explícitamente que reducir el número de bucles a 2 provoca degeneración en forma de repeticiones. Esta variante no introduce ningún entrenamiento nuevo: los pesos son byte a byte idénticos a `LuceLoop-26B-Fast-IQ4_NL-16GB.gguf` y solo cambian `inkling2_loop.expert_used_count` (8 → 6) y `inkling2_loop.expert_weights_scale` (8.0 → 7.0). El modelo base es thinkingmachines/Inkling-2-Mini (Apache 2.0), sobre el que Lucebox aplicó el ajuste "Fast" y la cuantización IQ4_NL de 16 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica de este repo es la recalibración de la escala de expertos: al pasar de 8 a 6 expertos activos, la masa de routing de los dos descartados se redistribuye sobre los seis restantes, y bajar la escala a 7.0 compensa ese efecto. El autor mide la fidelidad con divergencia KL sobre 6 000 tokens de texto en español: 0.0314 de KLD media y 91,2 % de coincidencia en el top-1 token frente al original de 8 expertos, mejor que la rebaja ingenua (0.0443 de KLD, 89,6 % top-1) y que las escalas 7.5 (0.0329) y 6.5 (0.0462). Como referencia, el propio ajuste Fast de Lucebox se desvía del Inkling 2 Mini base en 0.023 de KLD.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso: el autor valida 20 problemas de razonamiento multi-paso en español con esfuerzo 0.7 y decodificación greedy, obteniendo 20/20 aciertos con 2 188 tokens totales (frente a 19/20 y 2 311 tokens del original).
- Escritura y reescritura de código: es el caso donde más se beneficia de la decodificación especulativa por n-gramas, con 16,2 tok/s frente a 7,3 tok/s del original en la misma máquina.
- Generación de JSON estructurado y múltiples llamadas a herramientas en una sola respuesta (el model card menciona respuestas con 8 tool calls en JSON).
- Soporte de tool calling / function calling: implícito en el uso de `--jinja` con plantilla de chat y en las pruebas con llamadas a herramientas en JSON.
- Capacidades multilingües limitadas a inglés y español según los metadatos del modelo.
- Modo de razonamiento con parámetro de esfuerzo ("effort 0.7" en las pruebas del autor).
- Ejecución en CPU sin GPU: el modelo está empaquetado y probado para llama.cpp en CPU.

## Casos de uso

- Asistente de código en estación de trabajo sin GPU: con `llama-server`, `-lm none`, `-ub 128` y `-cms 0`, la reescritura de un fichero de código pasa de 7,3 a 16,2 tok/s en un Ryzen 7 5800HS, lo que lo hace usable para edición y refactorización interactiva en portátiles.
- Servicio de preguntas y respuestas sobre documentación larga: con 32 768 tokens de contexto y `-cms 0 -ub 128`, las preguntas de seguimiento sobre un mismo contexto bajan de 31–34 s a 8–9 s, adecuado para atención al cliente o soporte interno con conversaciones multi-turno.
- Generación de JSON con llamadas a herramientas para automatización: el modelo produce respuestas con hasta 8 tool calls en un único mensaje, útil para orquestadores de agentes que necesitan varias acciones por turno, aunque en ese escenario concreto la decodificación especulativa por n-gramas no aporta mejora (7,3 tok/s con y sin ella; 9,0 tok/s sin n-gramas).
- Razonamiento multi-paso en español: los 20 problemas multi-paso del autor se resuelven con 20/20 de acierto y menos tokens que el original, lo que encaja en asistentes de análisis o tutoría que operan en español.
- Despliegue en hardware de gama baja o entornos sin acelerador: el fichero IQ4_NL de 15 GB cabe en 24 GB de RAM junto con el sistema, y el autor lo ejecuta en una máquina con 8 + 16 GB de DDR4-3200.
- Prototipado y evaluación de técnicas de cuantización y routing: al ser una modificación de dos metadatos sobre un GGUF existente, sirve como banco de pruebas reproducible de ajustes de expertos y escalas con `llama-perplexity --kl-divergence`.
- Procesamiento por lotes de texto en CPU: con repacking de pesos sin mmap (`-lm none`), la lectura de prompt sube de ~21 a ~32 tok/s, útil para tareas de resumen o extracción sobre documentos largos en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor lo indica explícitamente y aporta en su lugar métricas propias de fidelidad y velocidad.

Fidelidad frente al original de 8 expertos (KLD sobre 6 000 tokens de español, `llama-perplexity`):

| Configuracion | KLD media (menor es mejor) | Coincidencia top-1 | PPL |
|---|---|---|---|
| 8 expertos (original) | 0 | 100 % | 11,15 |
| 6 expertos, escala 8.0 (ingenua) | 0,0443 | 89,6 % | 11,49 |
| 6 expertos, escala 7.0 (este modelo) | 0,0314 | 91,2 % | 11,37 |
| 6 expertos, escala 7.5 | 0,0329 | 91,1 % | 11,45 |
| 6 expertos, escala 6.5 | 0,0462 | 88,6 % | 11,51 |
| 4 expertos, escala 8.0 | 0,1936 | 79,1 % | 13,10 |

Velocidad (`llama-bench` tg128, `-lm none`, repacking, 6 hilos, 3 repeticiones, CPU Ryzen 7 5800HS):

| Modelo | Tokens/s |
|---|---|
| Original | 7,90 ± 0,17 |
| Este modelo | 8,62 ± 0,01 (+9 %) |

Rendimiento con el conjunto de ajustes del autor (misma máquina, `-c 32768 -lm none -ub 128 -cms 0 -np 1 -ctxcp 8 -fa on`, n-gram 12/64):

| Tarea | Original con servidor por defecto | Este modelo + ajustes |
|---|---|---|
| Reescritura de un fichero de código | ~7,3 tok/s | 16,2 tok/s |
| Prosa / razonamiento | ~7,3 tok/s | ~9,4 tok/s |
| JSON con 8 tool calls en una respuesta | ~7,3 tok/s | 7,3 tok/s (9,0 sin n-gramas) |
| Primera respuesta sobre contexto de 1,5 k tokens | 93 s | 55 s |
| Preguntas de seguimiento sobre el mismo contexto | 31–34 s | 8–9 s |

## Requisitos de hardware

- VRAM/RAM: el fichero pesa 15,0 GB (14,0 GiB); en CPU requiere al menos esa cantidad de RAM más margen para el contexto. El autor lo ejecuta con 8 + 16 GB de DDR4-3200.
- GPU recomendadas: no disponibles en la información; el autor solo documenta ejecución CPU (`-dev none -ngl 0`). Por tamaño, una GPU de 24 GB (RTX 4090, A10G, L4 de 24 GB) podría alojar el fichero IQ4_NL completo, pero no hay mediciones publicadas.
- ¿Cabe en GPU de consumo? El fichero de 15 GB no cabe en GPUs de 8–12 GB; en una de 24 GB cabría por tamaño, sin datos de rendimiento del autor.
- Opciones de despliegue: llama.cpp con soporte de la arquitectura `inkling2_loop` (probado con el build 12721, commit `79c69f4b0`), mediante `llama-server` o `llama-cli`. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 8,62 tok/s en `llama-bench` tg128 en CPU; hasta 16,2 tok/s en reescritura de código y ~9,4 tok/s en prosa con los ajustes recomendados; primera respuesta de 55 s sobre 1,5 k tokens de contexto y seguimientos de 8–9 s.
- Ajustes de despliegue medidos por el autor: `-lm none` (repacking sin duplicar el modelo en RAM), `-cms 0 -ub 128` (menos relectura de contexto en el servidor), y decodificación especulativa sin pérdida con `--spec-type ngram-simple --spec-ngram-simple-size-n 12 --spec-ngram-simple-size-m 64 -tb 8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Inkling-2-Mini-Fast-E6) | 26,07 B totales, 6/128 expertos activos | 32 768 (usado) | IQ4_NL, 15,0 GB | Apache 2.0 | KLD 0,0314 vs original; 8,62 tok/s en CPU |
| LuceLoop-26B-Fast-GGUF (original) | 26,07 B totales, 8/128 expertos activos | no disponible | IQ4_NL, 16 GB | Apache 2.0 | Referencia de fidelidad (KLD 0); 7,90 tok/s en CPU |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Apache 2.0 | El ajuste Fast se desvía 0,023 de KLD del base en prosa genérica |
| Variante de 4 expertos (misma familia) | 26,07 B totales, 4/128 expertos activos | no disponible | IQ4_NL | Apache 2.0 | KLD 0,1936; más rápida por token pero piensa ~31 % más tokens, sin ganancia neta |

No se dispone de comparación con modelos de otras familias (por ejemplo, MoEs de tamaño similar de otros desarrolladores) en la información proporcionada.

## Limitaciones y advertencias

- La medición de KLD se hizo sobre un único texto en español de ~6 000 tokens (un fragmento del Quijote); otros dominios e idiomas pueden desviarse más del original.
- No se ejecutaron benchmarks estándar (MMLU, GSM8K, HumanEval); la comprobación de razonamiento es un examen interno de 20 problemas y el propio autor pide interpretarla como "sin regresión encontrada", no como mejora.
- Todas las cifras provienen de una sola máquina con CPU (Ryzen 7 5800HS, 8 + 16 GB DDR4-3200); el rendimiento en GPU u otro hardware diferirá.
- No se debe reducir el número de bucles: con 2 bucles en lugar de 3 el modelo degenera en repeticiones.
- La variante de 4 expertos es más rápida por token pero el modelo compensa pensando ~31 % más tokens, por lo que las respuestas no son más rápidas.
- La decodificación especulativa por n-gramas pierde rendimiento cuando el modelo emite muchas llamadas a herramientas similares en una misma respuesta (los borradores copian la llamada anterior pero los argumentos difieren).
- Idiomas limitados a inglés y español según los metadatos; no hay evaluación de otros idiomas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una modificación de metadatos sobre un modelo base de terceros, hereda los sesgos y riesgos del Inkling 2 Mini original.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar igualmente las condiciones del modelo base thinkingmachines/Inkling-2-Mini y del ajuste de Lucebox, ambos también Apache 2.0 según el autor.
- El modelo requiere un build de llama.cpp con soporte de la arquitectura `inkling2_loop`; builds sin ese soporte no cargarán el fichero.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SrDarkX/Inkling-2-Mini-Fast-E6-calibrated-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ajuste Fast y cuantización IQ4_NL-16GB: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- llama.cpp (build 12721, commit `79c69f4b0`): no disponible como enlace en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
