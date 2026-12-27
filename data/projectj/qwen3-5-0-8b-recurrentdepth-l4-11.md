# projectj/Qwen3.5-0.8B-RecurrentDepth-L4-11

## Resumen

Qwen3.5-0.8B-RecurrentDepth-L4-11 es un adaptador de profundidad recurrente (recurrent-depth adapter) de 9 MB y 4,54 millones de parámetros entrenables, publicado por el usuario projectj sobre el modelo base congelado Qwen/Qwen3.5-0.8B. Su propósito es explorar el bucle iterativo de capas en un transformer híbrido denso de pequeño tamaño: en lugar de apilar más capas, reutiliza las capas 4 a 11 hasta cuatro veces, lo que eleva la profundidad efectiva de 24 a 48 capas sin tocar un solo peso del modelo original (752,39 millones de parámetros congelados al 100 %).

El artefacto se presenta explícitamente como material de investigación ("research artifact"), no apto para producción. Su interés radica en que demuestra que un bucle naíf colapsa, pero añadiendo mezcladores de profundidad independientes por pasada (Depth Mixers) se recupera y supera ligeramente al modelo base en una evaluación ciega de 210 ítems (157/210 frente a 148/210), con mejoras notables en razonamiento abierto (96,0 % frente a 82,0 % en S3) y reducción de un 25,7 % en tokens generados.

Al estar construido sobre Qwen3.5-0.8B, hereda la arquitectura híbrida del base (bloques de 3× Gated DeltaNet más 1× Full Attention) y la licencia Apache 2.0, lo que facilita su inspección y reproducción por parte de investigadores interesados en test-time compute y looping de profundidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente sobre transformer híbrido (3× Gated DeltaNet + 1× Full Attention por bloque); bucle de capas L04–L11 |
| Parametros totales | 4,54M entrenables en el adaptador (0,6 % del base); 752,39M en el modelo base congelado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0,0 GB con librería transformers; el adaptador ocupa 9 MB) |

## Arquitectura y entrenamiento

El adaptador opera sobre las capas intermedias L04–L11 del modelo base, que comprenden dos bloques híbridos de 3× Gated DeltaNet más 1× Full Attention. Con T = 4 pasadas (una inicial más tres bucles recurrentes), la profundidad efectiva pasa de 24 a 48 capas. La clave técnica son los Depth Mixers independientes por pasada: cada pasada p ≥ 1 dispone de un mezclador de cuello de botella invertido (2048 → 128 → 1024, 0,79M de parámetros por pasada, aproximadamente 1/14 del tamaño de un MLP de 11,01M) compuesto por un reentry_mixer que concatena las representaciones normalizadas del estado actual y del estado ancla del preludio (h_anchor) para evitar la deriva del bucle, un exit_mixer que realinea la salida del bucle con el manifold congelado de las capas L12–L23, y un blend_logit de 1.024 escalares. Además se emplea LoRA con puerta por pasada (pass-gated LoRA) activa solo cuando p ≥ 1.

El entrenamiento se realizó manteniendo el modelo base completamente congelado (con T = 1 la salida es idéntica bit a bit al original, max_logit_diff = 0.0). Los experimentos comparan distintas configuraciones de profundidad: sin mezclador el bucle T = 2 colapsa (148 → 85/210); con un único mezclador compartido entre pasadas T = 4 se estanca en 155/210 con código S4 al 23,3 %; con mezcladores independientes por pasada se alcanza el pico de 157/210 antes de saturar en T = 5 (149/210). No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en modo chat y modo razonamiento abierto (open-ended reasoning).
- Razonamiento multi-paso con cadenas de pensamiento más cortas y con menos pasos confundidos que el modelo base (773 frente a 1.025 pasos con H > 1,0 nats en la evaluación S3).
- Mejora específica en tareas de razonamiento lógico y ordenación (S3: 54,0 % frente a 34,0 % del base en evaluación ciega; 96,0 % frente a 82,0 % en razonamiento abierto).
- Generación de código (S4) con recuperación parcial respecto al colapso del bucle naíf, aunque por debajo del base en la evaluación ciega (30,0 % frente a 36,7 %).
- Fluidez y factualidad comparables o ligeramente superiores al base (S1 100,0 %, S2 82,0 % en T = 4).
- Memoria de contexto evaluada (S5: 100,0 % tanto en base como en el adaptador).
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: bucle de profundidad configurable (T = 1 a T = 5) para test-time compute, con mezcladores independientes por pasada.

## Casos de uso

- Investigación en test-time compute: permite estudiar cómo escalar la profundidad efectiva de un transformer pequeño mediante bucle iterativo sin reentrenar el modelo base, usando el adaptador como banco de pruebas reproducible.
- Experimentos de interpretabilidad de representaciones: el estado ancla h_anchor y los mezcladores reentry/exit facilitan analizar cómo deriva y se reancla la información a lo largo del bucle.
- Prototipado de razonamiento económico: en tareas de ordenación, comparación relacional o preguntas de opción múltiple, el adaptador reduce el número de tokens generados (~25,7 % menos) manteniendo o mejorando la precisión, útil en escenarios con presupuesto de cómputo ajustado.
- Evaluación comparativa de técnicas de looping: sirve como referencia documentada frente a variantes sin mezclador o con mezclador compartido, gracias a la tabla de barrido de profundidad T = 1 a T = 5.
- Generación de texto conversacional de bajo coste: con 0,8B de parámetros y un adaptador de 9 MB, puede desplegarse en entornos con recursos muy limitados para pruebas de fluidez y factualidad (S1 y S2 cercanos al base).
- Educación y reproducción académica: la licencia Apache 2.0 y el tamaño reducido (4,54M entrenables) permiten reproducir el flujo de entrenamiento y el análisis incluido en la model card en hardware modesto.

## Benchmarks y rendimiento

Evaluación ciega de 210 ítems (S1 Fluidez 40, S2 Factual 50, S3 Razonamiento 50, S4 Código 30, S5 Memoria 40):

| Depth T | Capas efectivas | Mezcladores | Params entrenables | S1 Fluidez | S2 Factual | S3 Razonamiento | S4 Código | S5 Memoria | Total / 210 | mean_nll |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| T = 1 (Stock) | 24 | 0 | 0 | 97,5 % | 82,0 % | 34,0 % | 36,7 % | 100,0 % | 148 / 210 | 0,782 |
| T = 2 | 32 | 1 | 2,96M | 97,5 % | 82,0 % | 56,0 % | 23,3 % | 100,0 % | 155 / 210 | 0,727 |
| T = 3 | 40 | 2 | 3,75M | 97,5 % | 84,0 % | 50,0 % | 16,7 % | 100,0 % | 151 / 210 | 0,744 |
| T = 4 (publicado) | 48 | 3 | 4,54M | 100,0 % | 82,0 % | 54,0 % | 30,0 % | 100,0 % | 157 / 210 | 0,782 |
| T = 5 | 56 | 4 | 5,34M | 100,0 % | 82,0 % | 46,0 % | 16,7 % | 100,0 % | 149 / 210 | 0,758 |

Razonamiento abierto (S3, 50 ítems, max_new_tokens = 220, greedy):

| Modelo | Precisión abierta | Tokens totales (media) | Truncados a 220 tok | Pasos confundidos (H > 1,0 nats) |
| :--- | :---: | :---: | :---: | :---: |
| Base T = 1 | 82,0 % (41/50) | 9.357 (187,1/pregunta) | 15/50 (30 %) | 1.025 (20,5/pregunta) |
| Loop T = 4 | 96,0 % (48/50, +14 %) | 6.949 (139,0/pregunta, -25,7 %) | 3/50 (6 %, 5× menos) | 773 (15,5/pregunta, -24,6 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un adaptador de 9 MB sobre un base de 0,8B, la huella dominante es la del modelo base Qwen3.5-0.8B, que en precisión completa o semi-precisión ocuparía del orden de 2 a 4 GB, aunque no se confirman cifras en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tamaño del base es razonable esperar compatibilidad con GPU de consumo, pero la información no lo confirma.
- Opciones de despliegue: librería transformers (pipeline text-generation) según la metadata del repo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento (evaluación ciega / abierta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | ~0,75B | no disponible | 148/210; S3 abierto 82,0 % | Apache 2.0 (base) | Hugging Face |
| Qwen3.5-0.8B-RecurrentDepth-L4-11 (T = 4) | 0,75B + 4,54M adaptador | no disponible | 157/210; S3 abierto 96,0 % | Apache 2.0 | Hugging Face |
| Alternativas externas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor la declara explícitamente como "research artifact" y no destinada a producción.
- Precisión en código (S4) inferior al modelo base en la evaluación ciega (30,0 % frente a 36,7 % en T = 4; 16,7 % en T = 3 y T = 5), con colapso severo en configuraciones sin mezclador independiente.
- La mejora en razonamiento no es monótona con la profundidad: el total satura en T = 4 (157/210) y cae a T = 5 (149/210); S3 fluctúa entre 56,0 % (T = 2) y 46,0 % (T = 5).
- La precisión en razonamiento abierto (96,0 %) y ciega (54,0 %) corresponden a subconjuntos pequeños (50 ítems), por lo que la varianza estadística es alta.
- No se dispone de información sobre sesgos, tendencia a la alucinación, cobertura idiomática ni longitud máxima de contexto.
- Licencia Apache 2.0 en el adaptador y en el base; no se indican restricciones adicionales para uso comercial en la información disponible, si bien el artefacto no está pensado para producción.
- El rendimiento depende del modelo base Qwen/Qwen3.5-0.8B congelado; no es un modelo autónomo y requiere cargar el base junto con el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/projectj/Qwen3.5-0.8B-RecurrentDepth-L4-11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Perfil del autor (Project J): https://huggingface.co/projectj
- Diagrama de arquitectura (mencionado en la model card): https://huggingface.co/projectj/Qwen3.5-0.8B-RecurrentDepth-L4-11/blob/main/architecture.svg
