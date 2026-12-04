# Thi2011/HPKIA-Qwen3-14B-p3d

## Resumen

HPKIA-Qwen3-14B-p3d es una versión comprimida del modelo Qwen3-14B de Alibaba, publicada por el usuario Thi2011 bajo el motor de compresión HPKIA v2.0. No se trata de un modelo nuevo entrenado desde cero, sino de un cartucho binario (`.hpkia`) que contiene los pesos del Qwen3-14B original recomprimidos mediante una combinación de transformada de Hadamard rápida (FWHT128) y cuantización vectorial residual asimétrica (RVQ), con un perfil de compresión denominado p3d que aplica GPTQ con descomposición de Cholesky. El resultado ocupa 4,4 GB, lo que permite ejecutar un modelo de 14 mil millones de parámetros en una GPU de consumo de 8 GB como la RTX 5060.

La relevancia de esta ficha es doble. Por un lado, documenta una propuesta de compresión extrema que reduce drásticamente los requisitos de VRAM manteniendo, según el autor, una calidad razonable en tareas de código y razonamiento. Por otro, advierte de que se trata de un artefacto experimental con muy poca validación externa: cero descargas, cero likes y benchmarks con muestras muy pequeñas (20 y 15 preguntas), lo que limita seriamente la confianza en los resultados declarados. La licencia del cartucho es Apache-2.0, heredada del modelo base Qwen3-14B.

El modelo conserva la arquitectura Qwen3 con QK-Norm y sin sesgo de atención, y está pensado para ser consumido exclusivamente a través del runtime Triton del proyecto HPKIA, no mediante las herramientas habituales del ecosistema (transformers, llama.cpp, vLLM). Es, por tanto, un caso de uso muy específico orientado a experimentación con técnicas de cuantización y a despliegues en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (QK-Norm, sin sesgo de atencion) |
| Parametros totales | 14 mil millones (heredados de Qwen3-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; el autor reporta pruebas RULER a 8K y decodificación con KV de 8K |
| Tipos de cuantizacion | Compresión propietaria HPKIA v2.0 (FWHT128 + RVQ asimétrica + GPTQ Cholesky, perfil p3d); no compatible con GGUF, AWQ ni GPTQ estándar |
| Idiomas soportados | No disponible (se heredan los del Qwen3-14B base, pero no se documentan) |
| Licencia | Apache-2.0 |
| Formato de pesos | Cartucho binario `.hpkia` v2.0 (sin pickle, mapeable con mmap); fichero `qwen3_14b_p3d.hpkia` de 4.400,92 MB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-14B, un transformer denso con QK-Norm y sin sesgo en las capas de atención, entrenado originalmente por Alibaba. Sobre esa base, el autor no ha realizado ningún ajuste fino ni destilación: la model card indica explícitamente "zero KD" (sin knowledge distillation). La innovación reside en el pipeline de compresión HPKIA v2.0, que aplica una transformada rápida de Walsh-Hadamard de 128 puntos (FWHT128) para rotar y estabilizar los pesos antes de cuantizarlos, seguida de una cuantización vectorial residual asimétrica (RVQ) y de una corrección GPTQ con descomposición de Cholesky.

El perfil p3d concreto utiliza dos configuraciones: G=8, L=3 para las capas de atención, el bloque 0 y la salida, y G=8, L=2 para las capas feed-forward. El runtime de inferencia está implementado en Triton y optimizado para hardware de consumo; el autor reporta que el cartucho se carga mediante mmap sin necesidad de deserialización pickle. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esos datos pertenecen al modelo base y no se reproducen en esta ficha.

## Capacidades

- Generación de texto y razonamiento general, heredados del Qwen3-14B base.
- Generación de código: el autor reporta un 85% en HumanEval-20 (17 de 20), lo que sugiere competencia en tareas de programación.
- Razonamiento matemático: 53,33% en GSM8K-15 (8 de 15), un resultado modesto y con muestra muy pequeña.
- Recuperación en contexto largo: 100% en RULER 8K (12 de 12), según el autor.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de lo que herede del modelo base.
- No se documentan capacidades multimodales (visión, audio) ni modo thinking explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Experimentación con cuantización extrema: investigadores que quieran reproducir o auditar el pipeline HPKIA v2.0 pueden cargar el cartucho y comparar la calidad frente al Qwen3-14B original en tareas controladas.
- Despliegue en GPU de consumo con VRAM limitada: el cartucho de 4,4 GB permite ejecutar un modelo de 14B en una RTX 5060 de 8 GB, algo inviable con pesos en BF16 (que requerirían unos 28 GB).
- Generación de código en entornos con hardware modesto: el 85% en HumanEval-20 sugiere que puede usarse como asistente de programación local en equipos sin GPU de datacenter, siempre que se acepte el riesgo de calidad.
- Procesamiento de documentos largos: las pruebas RULER a 8K y la decodificación con KV de 8K indican que puede manejar contextos medios para resumen o extracción de información.
- Prototipado de asistentes conversacionales: con 32 tok/s de decodificación en una RTX 5060, es viable para demos interactivas y pruebas de concepto.
- Investigación en compresión de modelos: sirve como referencia para comparar FWHT+RVQ frente a otras técnicas (GPTQ estándar, AWQ, GGUF K-quants) en términos de tamaño, latencia y degradación de calidad.
- Evaluación de runtimes Triton: el proyecto HPKIA incluye comandos de benchmark (`bench`) que permiten medir prefill y decodificación en hardware concreto, útil para estudios de rendimiento.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor en la model card, con muestras muy pequeñas y sin comparación directa con el modelo base en las mismas condiciones.

| Benchmark | Resultado | Muestra | Notas |
|---|---|---|---|
| HumanEval-20 | 85,00% (17/20) | 20 problemas | Sin knowledge distillation |
| GSM8K-15 | 53,33% (8/15) | 15 problemas | Muestra muy reducida |
| RULER 8K | 100,0% (12/12) | 12 pruebas | Contexto de 8K |
| Prefill 512 tokens (RTX 5060 8 GB WDDM) | 0,5456 s (938,47 tok/s) | — | Chunk512 CosSim = 0,999943 |
| Decodificación con KV BF16 2K | 32,29 tok/s | — | 1.405 MB CUDA libres |
| Decodificación con KV BF16 8K | 32,21 tok/s | — | — |

No se han publicado resultados de MMLU, ARC, TruthfulQA ni comparaciones controladas con el Qwen3-14B original en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB para los pesos del cartucho, más la caché KV. El autor reporta 1.405 MB de CUDA libre con KV BF16 a 2K en una RTX 5060 de 8 GB.
- GPU recomendadas: RTX 5060 de 8 GB (probada por el autor), RTX 4060 Ti 16 GB, RTX 4090, A100 y H100. Cualquier GPU con al menos 6-8 GB de VRAM debería poder cargar el cartucho, aunque no se han publicado pruebas en otras tarjetas.
- Cabe en GPU de consumo: sí, al menos en la RTX 5060 de 8 GB según el autor. No se documenta su comportamiento en GPUs con menos de 8 GB.
- Opciones de despliegue: exclusivamente el runtime `engine.v2_triton` del repositorio HPKIA (comandos `chat` y `bench`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: prefill de 938,47 tok/s y decodificación de 32,29 tok/s en RTX 5060 8 GB con WDDM en Windows, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen3-14B-p3d | 14B | 8K probado (no confirmado el máximo) | `.hpkia` v2.0 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen3-14B (original) | 14B | 32K nativo (128K con YaRN, según Qwen) | safetensors | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen3-14B en GGUF (p. ej. Q4_K_M) | 14B | 32K | GGUF | Apache-2.0 | Hugging Face, múltiples repositorios |
| Qwen3-14B en AWQ o GPTQ | 14B | 32K | safetensors cuantizado | Apache-2.0 | Hugging Face |

La comparativa de rendimiento frente a estas alternativas no está disponible: el autor no publica resultados del Qwen3-14B original en las mismas pruebas (HumanEval-20, GSM8K-15, RULER 8K) ni mediciones de latencia en el mismo hardware con otros formatos. La ventaja principal del cartucho HPKIA es el tamaño (4,4 GB frente a unos 8-9 GB de un GGUF Q4_K_M y unos 28 GB en BF16), a costa de un ecosistema de herramientas mucho más limitado.

## Limitaciones y advertencias

- Validación externa prácticamente nula: cero descargas y cero likes en el momento de la consulta, y benchmarks con muestras de 15 y 20 preguntas que no son estadísticamente significativas.
- El 53,33% en GSM8K-15 es bajo para un modelo de 14B y sugiere una posible degradación por la compresión, aunque sin comparación con el modelo base no puede confirmarse.
- Compatibilidad restringida: solo funciona con el runtime HPKIA v2.0; no se puede cargar en transformers, vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en producción.
- Dependencia de un proyecto de un único autor (repositorio GitHub thiag02011/HPKIA), sin garantías de mantenimiento ni auditoría independiente.
- Riesgo de alucinación: inherente al modelo base y potencialmente agravado por la cuantización agresiva; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del Qwen3-14B original.
- Idiomas soportados: no documentados; se desconoce si la compresión afecta de forma desigual a distintos idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del cartucho comprimido ni sobre posibles incumplimientos derivados de la recompresión.
- Fecha de creación inusual (2026-12-01) en los metadatos de Hugging Face, lo que puede indicar un error de la plataforma o del autor y aconseja precaución sobre la trazabilidad del artefacto.
- No se documenta el contexto máximo real tras la compresión; las pruebas solo llegan a 8K.

## Enlaces

- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen3-14B-p3d
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
