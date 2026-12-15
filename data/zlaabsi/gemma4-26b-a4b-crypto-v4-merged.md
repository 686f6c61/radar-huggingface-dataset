# zlaabsi/gemma4-26b-a4b-crypto-v4-merged

## Resumen

`zlaabsi/gemma4-26b-a4b-crypto-v4-merged` es un ajuste fino (post-entrenamiento) del modelo `google/gemma-4-26B-A4B-it` orientado a criptografía defensiva e ingeniería post-cuántica. Lo desarrolla el usuario zlaabsi dentro de la competición Halo (track `ft-gemma`), utilizando la herramienta White Circle Halo 1.3.0. El objetivo declarado es mejorar el rendimiento en tareas de auditoría de parámetros de retículos, reparación de código ML-KEM (FIPS 203), migración de protocolos a intercambio híbrido de claves y revisión del uso de bibliotecas criptográficas, sin degradar el rendimiento general del modelo base.

El modelo conserva la arquitectura, el tokenizador y el formato de tool calling de Gemma 4, con una arquitectura de mezcla de expertos (MoE) de aproximadamente 25,8 mil millones de parámetros totales y 4 mil millones activos (según la denominación A4B del modelo base). Es la cuarta y última generación (V4) de un proyecto iterativo que combina model soup, DPO y datos propios del dataset `zlaabsi/Crypto-Frontier-Dataset`. Su relevancia radica en que demuestra una mejora sustancial en tareas post-cuánticas concretas (de 21,53 % a 35,42 % en el benchmark PQC-Frontier v2) manteniendo paridad en suites generales y criptográficas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4 (transformer) |
| Parametros totales | 25.805.936.206 (~25,8 B) |
| Parametros activos | ~4 B (según denominación A4B del modelo base) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, una arquitectura de mezcla de expertos con unos 25,8 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token. El ajuste fino se realizó mediante una combinación de técnicas: model soup (promediado de pesos de múltiples checkpoints), DPO (Direct Preference Optimization) y entrenamiento supervisado sobre el dataset propio `zlaabsi/Crypto-Frontier-Dataset`. El proyecto pasó por cuatro generaciones iterativas (V1 a V4), donde cada generación alimentó el dataset de la siguiente con episodios recolectados (según el diagrama de linaje de la model card).

El entrenamiento se orientó a tareas de criptografía defensiva: auditoría de parámetros de retículos, depuración de implementaciones ML-KEM contra vectores de prueba ocultos, migración de protocolos a intercambio híbrido de claves y revisión de uso de API criptográficas. Las tareas post-cuánticas se evaluaron como episodios con uso de herramientas de hasta cinco turnos, con una herramienta `run_python` en sandbox, a temperatura 1.0, top-p 0.95 y top-k 64. El modelo conserva el formato de tool calling y la plantilla de chat de Gemma 4 (incluida como `chat_template.jinja`, con el modo de razonamiento desactivado por defecto).

## Capacidades

- Generación de texto conversacional en inglés con soporte de plantilla de chat de Gemma 4.
- Razonamiento y resolución de tareas criptográficas: auditoría de parámetros de retículos, análisis de implementaciones ML-KEM (FIPS 203), detección de errores en código criptográfico.
- Soporte de tool calling / function calling con el formato de Gemma 4 (parser `gemma4` en vLLM).
- Ejecución de episodios multi-turno con herramientas (hasta cinco turnos en las evaluaciones reportadas, con herramienta `run_python` en sandbox).
- Capacidades multimodales heredadas del modelo base: el pipeline es `image-text-to-text`, por lo que acepta entrada de imagen y texto.
- Capacidad de razonamiento con etiquetas think (modo reasoning disponible mediante la plantilla de razonamiento, aunque desactivado por defecto en las evaluaciones).
- Conocimiento de criptografía post-cuántica: ML-KEM, intercambio híbrido de claves, análisis de bibliotecas criptográficas.

## Casos de uso

- Auditoría de parámetros de retículos: el modelo puede revisar configuraciones de esquemas basados en retículos (como ML-KEM) y detectar parámetros inseguros o inconsistentes; en el benchmark PQC-Frontier v2 resuelve el 77,08 % de las tareas de este tipo (T1), frente al 55,00 % del modelo base.
- Depuración de implementaciones ML-KEM: puede analizar código de encapsulación/desencapsulación y señalar errores como la ausencia de rechazo implícito en la desencapsulación, un fallo concreto que el modelo identifica en las tareas T3.
- Migración de protocolos a intercambio híbrido de claves: ayuda a reescribir protocolos existentes para combinar esquemas clásicos y post-cuánticos; en T4 resuelve el 28,33 % de las tareas frente al 7,78 % del base.
- Revisión de código que usa bibliotecas criptográficas: el modelo puede auditar fragmentos de Python para detectar mal uso de API criptográficas (CryptoBench: 48/54 aciertos, con 5 falsos positivos en 18 fragmentos seguros).
- Asistente de ingeniería con tool calling: integrado en un flujo agéntico con `run_python` en sandbox, el modelo puede ejecutar código para verificar hipótesis criptográficas en episodios de hasta cinco turnos.
- Formación y evaluación en criptografía: con 124/135 en el examen AICrypto MCQ, el modelo es adecuado como tutor o generador de preguntas de examen sobre criptografía.
- Análisis de retos CTF estáticos: aunque su rendimiento en CTF es limitado (10/74, igual que el base), puede usarse como apoyo en la fase de análisis estático de desafíos criptográficos.
- Despliegue en producción con vLLM: el modelo es compatible con el servidor vLLM (backend `triton` para MoE, parser de tool calling `gemma4`, ventana de 32.768 tokens), lo que permite integrarlo en pipelines existentes de Gemma 4 sin cambios de infraestructura.

## Benchmarks y rendimiento

| Suite | Qué mide | Base | Este modelo |
|---|---|---:|---:|
| PQC-Frontier v2 | 240 tareas post-cuánticas defensivas, 3 semillas | 21,53 % ± 0,48 | **35,42 % ± 0,42** |
| AICrypto MCQ | 135 preguntas de examen sobre criptografía | 122 / 135 | **124 / 135** |
| AICrypto static CTF | 74 retos capture-the-flag, 8 turnos | 10 / 74 | **10 / 74** |
| CryptoBench | 54 fragmentos Python, mal uso de API cripto o no | 48 / 54 | **48 / 54** |
| General 400 | IFEval, MATH-500, MMLU-Pro | 81,75 % | **82,25 %** |

Desglose por tipo de tarea en PQC-Frontier v2 (test split, 3 semillas):

| Tarea | Base | Este modelo |
|---|---:|---:|
| T1: auditoría de parámetros de retículos | 55,00 % ± 2,50 | **77,08 % ± 2,60** |
| T3: depuración ML-KEM con vectores ocultos | 3,00 % ± 1,73 | **6,33 % ± 0,58** |
| T4: migración a intercambio híbrido de claves | 7,78 % ± 3,47 | **28,33 % ± 1,67** |

Otros datos reportados: 2.455 tokens de finalización por tarea frente a 3.416 del base (episodios más cortos). El autor señala que las cuatro últimas filas de la tabla principal deben leerse como paridad, ya que los márgenes (2 preguntas, 0 retos, 0 fragmentos, 2 ítems) están dentro del ruido de dos ejecuciones del mismo modelo (hasta 2,5 puntos de diferencia en General 400). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 25,8 B parámetros totales y ~4 B activos (MoE), en precisión bf16 los pesos ocupan aproximadamente 52 GB (coherente con el tamaño del repo de 51,6 GB); con cuantización a 4 bits podría reducirse a unos 13-15 GB, aunque no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño de pesos en bf16, se requeriría una GPU con al menos 80 GB (A100 80GB, H100 80GB) o varias GPU en paralelo.
- ¿Cabe en consumer GPU? No disponible de forma oficial; en bf16 no cabe en una RTX 4090 (24 GB). Con cuantización agresiva podría ser posible, pero no hay datos publicados.
- Opciones de despliegue: vLLM (comando de ejemplo en la model card con `--dtype auto --moe-backend triton --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4 --max-model-len 32768`), compatible con clientes OpenAI. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento PQC-Frontier v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zlaabsi/gemma4-26b-a4b-crypto-v4-merged` | ~25,8 B totales / ~4 B activos | 32.768 tokens | 35,42 % ± 0,42 | Apache 2.0 | Hugging Face (231 descargas) |
| `google/gemma-4-26B-A4B-it` (base) | ~25,8 B totales / ~4 B activos | no disponible | 21,53 % ± 0,48 | Apache 2.0 | Hugging Face |
| Otros modelos especializados en criptografía post-cuántica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (ajustes finos de criptografía post-cuántica) en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en tareas de implementación desde cero de funciones FIPS 203 es nulo en el test split: ninguna tarea que pida implementar una función FIPS 203 desde cero se resuelve.
- La mejora en depuración ML-KEM (T3) es estrecha: casi toda proviene de una única reparación (la ausencia de rechazo implícito en la desencapsulación).
- En auditoría de código (CryptoBench) el modelo mantiene el mismo número de aciertos que el base, incluidos 5 falsos positivos en 18 fragmentos seguros; el autor recomienda usar un checkpoint hermano si la auditoría de código es el caso de uso principal.
- El rendimiento en retos CTF estáticos es bajo (10/74), igual que el modelo base.
- El modelo está entrenado solo en inglés (`en`); no se declaran otros idiomas.
- Con la plantilla de razonamiento activada, la puntuación del examen del modelo base cayó de 122 a 10 de 135, porque la mayoría de las respuestas ya no contenían una respuesta extraíble por el evaluador; se recomienda usar la plantilla de chat estándar de Gemma 4 con el razonamiento desactivado.
- Los márgenes de mejora en las suites de paridad (AICrypto MCQ, CTF, CryptoBench, General 400) están dentro del ruido de evaluación (hasta 2,5 puntos de diferencia entre ejecuciones del mismo modelo).
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Sesgos conocidos: no se han publicado evaluaciones de sesgos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de la licencia del modelo base `google/gemma-4-26B-A4B-it` (Gemma Terms of Use), que puede imponer condiciones adicionales.
- El modelo tiene solo 231 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.
- La fecha de creación (2026-12-11) y actualización (2026-12-14) son muy recientes; no hay historial de estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zlaabsi/gemma4-26b-a4b-crypto-v4-merged
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Demo (Space): https://huggingface.co/spaces/zlaabsi/crypto-frontier
- Writeup del proyecto: https://huggingface.co/spaces/zlaabsi/crypto-frontier
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- Dataset: `zlaabsi/Crypto-Frontier-Dataset` (referenciado en la model card, sin URL directa proporcionada)
- Artículo arXiv referenciado en tags: arxiv:2507.09580 (sin URL directa proporcionada)
