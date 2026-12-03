# p-hoep/jevma-4-E2B-it

## Resumen

Jevma-4-E2B-it es un modelo de decisión probabilística de un solo paso (single-pass) derivado de `google/gemma-4-E2B-it`. Lo desarrolla el usuario independiente p-hoep y lo publica con licencia Apache 2.0. El modelo parte del checkpoint multimodal de Gemma 4, se poda a un decodificador solo de texto (`Gemma4TextModel`) de 35 capas y se le acopla una cabeza de decisión MLP de dos capas en `float32` que clasifica entre 2 y 10 opciones con enmascaramiento dinámico de logits. El resultado es un "modelo de Sistema 1": no genera texto libre, sino que elige la opción más probable dado un contexto y un conjunto de alternativas.

La propuesta resuelve un problema concreto: tomar decisiones calibradas con baja latencia en lugar de razonar autoregresivamente. Según el autor, en una GPU L4 la latencia p50 en JevBench original es de 73 ms, unas 13,6 veces más rápido en p95 que el Gemma 4 E2B autoregresivo. El modelo pesa 4.628 millones de parámetros totales y ocupa 8,65 GB en `bf16`.

Es relevante para quien necesite un clasificador de decisiones probabilístico calibrado (con métricas de ECE y Brier) desplegable en hardware modesto, incluidos formatos MLX y ONNX WebGPU en la familia. La fecha de creación del repositorio (diciembre de 2026) y el uso de un Gemma 4 como base lo sitúan como un experimento reciente y de nicho, con muy poca tracción (58 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder `Gemma4TextModel` podado a 35 capas, solo texto, más cabeza de decisión MLP (`1536 → 512 → 10`) en `float32` |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bf16` (principal), 8-bit, 4-bit; variantes MLX 4-bit y 8-bit; ONNX Q4 en la familia L25 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`bf16`), más `decision_head.safetensors` en `float32`; variantes MLX y ONNX en la familia |

## Arquitectura y entrenamiento

El modelo es un derivado podado de `google/gemma-4-E2B-it`. El autor eliminó 1.411 tensores no utilizados de visión, audio y `lm_head`, dejando un decodificador solo de texto de 35 capas con paridad declarada de `0.000000` respecto al original. Sobre la representación del decodificador se añade una cabeza de decisión MLP de dos capas (`1536 → 512 → 10`) en `float32`, que produce logits sobre un máximo de 10 opciones con enmascaramiento dinámico según el número de alternativas (2 a 10). No se trata de un modelo generativo: la salida es una distribución de probabilidad sobre las opciones dadas.

El ajuste se realizó sobre el dataset `SargeDev/jev-distill-corpus-v3` (destilación), según los metadatos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si hubo RLHF o DPO. La innovación principal es el enfoque de "Sistema 1" calibrado: una pasada única con cabeza de clasificación en lugar de decodificación autoregresiva, lo que explica la reducción de latencia. El autor reporta calibración mediante ECE y Brier en JevBench.

## Capacidades

- Clasificación de decisiones probabilística: elige entre 2 y 10 opciones dado un contexto, devolviendo una distribución calibrada.
- Razonamiento probabilístico de un solo paso (sin cadena de pensamiento ni generación autoregresiva).
- Salida calibrada con métricas reportadas de Expected Calibration Error y Brier score.
- Soporte de esquema estricto: el autor declara 0 fallos y 100 % de validez de esquema estricto en las 231 tareas de JevBench.
- Baja latencia: 73 ms p50 en L4 para el conjunto original.
- Solo texto e inglés; no conserva capacidades de visión ni audio tras la poda.
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta agentes ni razonamiento multi-paso en el sentido habitual; su "razonamiento" es una única inferencia de clasificación.
- Despliegue como microservicio FastAPI con endpoint nativo `/v1/systemone`.

## Casos de uso

- Triaje de incidentes en producción: dado un contexto de alerta (por ejemplo, CPU al 100 % y pool de conexiones agotado) y un conjunto de acciones posibles (failover, reinicio, silenciar), el modelo devuelve la opción más probable con una probabilidad calibrada. Es adecuado por su latencia de decenas de milisegundos y su calibración.
- Enrutamiento de decisiones en pipelines automatizados: elegir entre varias ramas de un flujo (reintentar, escalar, descartar) con una pasada única, integrándolo como microservicio FastAPI.
- Clasificación de tickets o solicitudes con opciones predefinidas: asignar categoría o acción recomendada entre 2 y 10 alternativas, aprovechando el enmascaramiento dinámico de opciones.
- Decisión en el borde o en navegador: las variantes ONNX Q4 y MLX de la familia permiten ejecutar la decisión en Chrome/Edge/Safari o en Apple Silicon sin GPU dedicada.
- Sistemas de recomendación de acción con incertidumbre: usar la distribución de probabilidad y el ECE para umbralizar decisiones y derivar los casos de baja confianza a revisión humana.
- Evaluación de políticas de decisión: servir como componente "Sistema 1" rápido dentro de un sistema mayor que combine un modelo generativo lento para razonamiento y este para la decisión final de baja latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en JevBench Public:

| Dataset | Tareas | Accuracy | ECE | Otras metricas |
|---|---|---|---|---|
| JevBench Public (easy) | 48 | 1.0000 | 0.1285 | — |
| JevBench Public (original) | 72 | 0.8194 | 0.0988 | Paraphrase 77,8 %; Brier 0,7299; p50 73,0 ms (L4) |
| JevBench Public (hard) | 111 | 0.4144 | no disponible | Brier 0,7299 (fila original) |

Variantes de la familia L35 declaradas por el autor:

| Variante | Disco (GB) | easy Acc | original Acc | hard Acc | original p50 (ms) |
|---|---|---|---|---|---|
| L35 bf16 (L4) | 8,65 | 100,00 % | 81,94 % | 41,44 % | 73,0 |
| L35 8-bit (L4) | 6,91 | 97,92 % | 81,94 % | 41,44 % | 322,8 |
| L35 4-bit (L4) | 6,06 | 100,00 % | 77,78 % | 36,04 % | 117,8 |
| L35 MLX 4-bit (Mac) | 2,46 | 100,00 % | 81,94 % | 39,64 % | 572,1 |
| L35 MLX 8-bit (Mac) | 4,61 | 100,00 % | 81,94 % | 36,94 % | 1.638,5 |

La variante L25 de la familia reporta 18,1 ms en RTX 5090 (bf16, 6,19 GB) según el autor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el `bf16` ocupa 8,65 GB en disco; con overhead de activaciones se recomienda al menos 10-12 GB de VRAM. La variante 8-bit ocupa 6,91 GB y la 4-bit 6,06 GB.
- GPU recomendadas: L4 (mediciones del autor), RTX 5090 (variante L25, 18,1 ms), A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más para `bf16`; las variantes 4-bit y 8-bit caben en 8 GB. En Apple Silicon, las variantes MLX 4-bit (2,46 GB) y 8-bit (4,61 GB) son viables en equipos con memoria unificada.
- Opciones de despliegue: el autor proporciona `jevmma.py` (loader propio), `serve.py` (FastAPI con endpoint `/v1/systemone`) y variantes MLX y ONNX WebGPU. No se indica soporte nativo para vLLM, llama.cpp, Ollama o TGI; el pipeline genérico `pipeline("text-classification")` no es compatible según el autor.
- Latencia y throughput: 73 ms p50 en L4 (`bf16`, JevBench original); 18,1 ms en RTX 5090 para la variante L25; 572 ms en Mac Metal con MLX 4-bit. El autor declara 13,6 veces más rápido en p95 que el Gemma 4 E2B autoregresivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it | 4.628 M | no disponible | Clasificación de decisiones de un paso | Apache 2.0 | Hugging Face, MLX, ONNX (familia) |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Generación multimodal autoregresiva | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25 (misma familia) | no disponible | no disponible | Igual, 25 capas, corpus completo | Apache 2.0 | Hugging Face, MLX, ONNX WebGPU |

No se dispone de información sobre modelos de decisión comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo declara únicamente `en`; no se garantiza comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; usarlo como chatbot daría resultados incorrectos.
- Precisión limitada en tareas difíciles: 41,44 % en JevBench hard, lo que lo hace inadecuado para decisiones de alta complejidad sin supervisión.
- Resultados no verificados: todos los benchmarks son declarados por el autor (`verified: false`) y provienen de un conjunto de evaluación propio (JevBench), no de benchmarks estándar de la comunidad.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traduce en decisiones mal calibradas; el ECE de 0,1285 en easy indica calibración imperfecta.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios términos que conviene revisar.
- El pipeline genérico de `transformers` no es compatible; requiere el loader propio o el microservicio del autor, lo que añade dependencia de código de terceros.
- Tracción muy baja (58 descargas, 0 likes) y autor independiente: madurez y soporte limitados para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Todos los modelos Jevma: https://huggingface.co/p-hoep
- Variante L25: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Variante 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-8bit
- Variante 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-4bit
- Variante MLX 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-8bit
- JevBench (repositorio): https://github.com/fstandhartinger/jevbench
- Dataset de ajuste: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
