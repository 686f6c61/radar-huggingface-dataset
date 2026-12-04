# Rox-ana/memorylab-qwen2.5-coder-0.5b-lora-v5

## Resumen

MemoryLab A v5 es un adaptador LoRA de investigación construido sobre Qwen2.5-Coder-0.5B-Instruct, desarrollado por el usuario Rox-ana en el marco de un proyecto de microcredencial de la UC3M. Su propósito no es la generación de código general, sino una tarea muy acotada: clasificar operaciones de memoria inválidas en pequeños programas C sintéticos. Concretamente, el modelo emite una de tres etiquetas (`NONE`, `USE_AFTER_FREE`, `DOUBLE_FREE`) para un programa dado, bajo un modelo abstracto de memoria restringido donde las reservas siempre tienen éxito y los alias preservan la identidad del bloque de heap.

El modelo base es un transformer decoder-only de 0,5 mil millones de parámetros, y el adaptador añade un ajuste supervisado con LoRA de rango 8 durante 3 épocas sobre 2.595 programas C sintéticos. El resultado es un adaptador que pasa de un rendimiento prácticamente nulo en zero-shot (34,67% en el benchmark estándar con el modelo original) a un 97,33% de precisión en ese mismo conjunto, y de un 25-50% a un 88,75% en el benchmark de aliasing causal.

Su relevancia es doble: por un lado, demuestra que un modelo de 0,5B puede resolver una tarea de análisis estático acotada con un ajuste fino barato; por otro, es un ejemplo metodológico de evaluación con contrafactuales y de honestidad sobre los límites de los benchmarks de desarrollo. No es una herramienta de producción: es un artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rango 8) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-Coder-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere los pesos del modelo base Qwen2.5-Coder-0.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros especializado en código. El ajuste se realizó con supervisión (SFT) mediante LoRA de rango 8 durante 3 épocas, sobre un conjunto final de 2.595 programas C sintéticos. Los ejemplos cubren reserva de punteros, aliasing, reasignación, liberación de heap y escrituras, con variantes contrafactuales seguras e inseguras del mismo programa. No se menciona RLHF ni DPO.

La innovación metodológica no está en la arquitectura, sino en el diseño de datos y evaluación: el modelo opera bajo un modelo abstracto de memoria explícito (las reservas siempre tienen éxito, los alias preservan la identidad del bloque, la reasignación de punteros no actualiza los alias existentes y las fugas de memoria no se consideran errores) y debe identificar la primera operación inválida. La variante publicada, Model A v5, es de predicción solo de etiqueta; una variante separada, Model B, exploró entrenamiento supervisado con trazas de ejecución, pero no se publica en este repositorio.

## Capacidades

- Clasificación de errores de memoria en programas C sintéticos: emite `NONE`, `USE_AFTER_FREE` o `DOUBLE_FREE`.
- Detección de uso tras liberación (write sobre un puntero a un bloque liberado) y de doble liberación.
- Razonamiento sobre aliasing de punteros bajo un modelo abstracto de memoria restringido.
- Salida estructurada en JSON con la clave `operation_error`, si se le pide mediante system prompt.
- Capacidad de seguir instrucciones heredada del modelo base (Qwen2.5-Coder-0.5B-Instruct), aunque el ajuste la especializa hacia la tarea de clasificación.
- No soporta tool calling ni function calling de forma específica para esta tarea.
- No soporta agentes ni razonamiento multi-paso más allá de la clasificación directa.
- Multilingüe: no, solo inglés según la model card.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en análisis estático asistido por modelos pequeños: usar el adaptador como clasificador de referencia para comparar con analizadores estáticos o dynamic checkers en un corpus sintético controlado, aprovechando su alta precisión (97,33%) en el benchmark estándar.
- Generación de datos de evaluación: emplear el modelo como etiquetador automático de programas C sintéticos generados por un fuzzer o generador de mutantes, siempre que se validen las etiquetas con una herramienta formal antes de usarlas.
- Docencia en seguridad de memoria: ilustrar con un modelo de 0,5B cómo el ajuste fino con LoRA puede enseñar a un LLM a razonar sobre use-after-free y double-free bajo supuestos explícitos.
- Reproducción de experimentos de fine-tuning: el repositorio sirve como plantilla de pipeline PEFT (carga del adaptador con `PeftModel.from_pretrained`, evaluación con benchmarks contrafactuales) para cursos o talleres.
- Estudio de robustez ante aliasing causal: el benchmark de 160 programas con aliasing causal permite analizar cómo el modelo distingue programas seguros de inseguros (80/80 seguros correctos, 62/80 inseguros detectados).
- Prototipado de asistentes de revisión de código en entornos educativos: integrar el modelo en un linter didáctico que explique al alumno por qué un fragmento C puede provocar un doble free, limitado a programas pequeños y sin control de flujo complejo.

## Benchmarks y rendimiento

Los resultados provienen de benchmarks sintéticos de desarrollo, no de holdouts independientes.

| Modelo / estrategia | Estándar (150) | Aliasing causal (160) |
|---|---:|---:|
| Qwen original, prompt zero-shot básico | 34,67% | 25,00% |
| Qwen original, prompt zero-shot optimizado | 39,33% | 50,00% |
| MemoryLab A v5, fine-tuned | 97,33% | 88,75% |

| Benchmark | Accuracy | Macro F1 |
|---|---:|---:|
| Estándar, 150 programas | 97,33% | 0,9733 |
| Desafío avanzado, 90 programas | 70,00% | 0,7029 |
| Estructural, 180 programas | 99,44% | 0,9944 |
| Aliasing causal, 160 programas | 88,75% | 0,8804 |

En el benchmark causal, el modelo clasificó correctamente los 80 programas seguros y detectó 62 de los 80 con errores de memoria. El Qwen original predijo `DOUBLE_FREE` para todos los ejemplos causales con el prompt básico y `NONE` para todos con el prompt optimizado.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA el incremento es mínimo (rango 8). En cuantización de 4 bits cabría en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: `transformers` + `peft` (el método documentado en la model card); llama.cpp u Ollama requerirían fusionar el adaptador con el modelo base y convertirlo a GGUF, lo que no está documentado en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia por programa debería ser de decenas de milisegundos en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemoryLab A v5 (este) | 0,5B + LoRA r8 | no disponible | Clasificación de errores de memoria en C | apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-Coder-0.5B-Instruct | 0,5B | no disponible | Generación de código general | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | Generación de código general | apache-2.0 | Hugging Face |

La comparación directa más relevante es con su propio modelo base sin ajustar: en el benchmark estándar, el adaptador sube del 34,67-39,33% al 97,33%, y en aliasing causal del 25-50% al 88,75%. No se dispone de comparación con herramientas de análisis estático dedicadas (p. ej. Infer, Clang Static Analyzer) en la información proporcionada.

## Limitaciones y advertencias

- Diseñado exclusivamente para programas C sintéticos controlados; no debe aplicarse a código C arbitrario ni real.
- No sustituye a analizadores estáticos ni a dynamic memory checkers como AddressSanitizer o Valgrind.
- No modela flujo de control general de C, concurrencia, aritmética de punteros, tiempos de vida de pila ni patrones de propiedad complejos.
- Los programas con comportamiento indefinido se clasifican según el modelo abstracto del proyecto, no según la semántica real del estándar C.
- El rendimiento es sensible a la estructura del programa y a los patrones de aliasing: en el benchmark de desafío avanzado cae al 70,00%.
- Puede omitir operaciones inválidas o producir salidas incorrectas.
- Los benchmarks son de desarrollo, no holdouts independientes: el benchmark causal influyó en la construcción posterior de datos de entrenamiento y otras familias de test se inspeccionaron durante el desarrollo. No deben interpretarse como estimaciones de rendimiento en el mundo real.
- Los benchmarks contienen regularidades estructurales sintéticas que pueden inflar los resultados.
- Idioma: solo inglés; no se garantiza un comportamiento correcto con prompts en castellano.
- Licencia apache-2.0 permite uso comercial del adaptador, pero el modelo base Qwen2.5-Coder-0.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Rox-ana/memorylab-qwen2.5-coder-0.5b-lora-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
