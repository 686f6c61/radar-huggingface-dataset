# sofiatrush/gemma-3-4b-it-uk-school-math-lora

## Resumen

`sofiatrush/gemma-3-4b-it-uk-school-math-lora` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-3-4b-it` de Google, desarrollado por la autora sofiatrush en el contexto del curso de Inteligencia Artificial 2026 de la UCU. Su proposito es resolver problemas de matematicas de quinto de primaria redactados en ucraniano y devolver la respuesta en un formato canonico (entero, decimal con punto o fraccion reducida a/b).

El adaptador no es un modelo completo: requiere cargar el modelo base Gemma 3 4B instruct y aplicar los pesos LoRA. El entrenamiento se hizo con Unsloth sobre una unica GPU T4 de Kaggle en aproximadamente 10 minutos, con el modelo base cargado en 4 bits y rango LoRA r=16.

Su relevancia es doble: por un lado, demuestra que un ajuste fino ligero y de bajo coste puede elevar la precision en una tarea estrecha de forma notable (de 0,821 a 0,981 en el split de validacion fijo). Por otro, sirve como ejemplo reproducible de destilacion de soluciones sinteticas generadas por un modelo profesor (Qwen3-4B) para tareas de razonamiento matematico en un idioma de bajos recursos como el ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder de Gemma 3 4B instruct |
| Parametros totales | no disponible (adaptador; el modelo base Gemma 3 4B tiene ~4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso fija `max_seq_length=1024`) |
| Tipos de cuantizacion | base cargado en 4 bits durante entrenamiento; el adaptador se distribuye en safetensors (precision completa del adaptador) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft`; compatible con Unsloth |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder de Google. Los pesos LoRA se insertan unicamente en las capas de lenguaje (attention y MLP), con r=16, alpha=16 y dropout 0. El modelo base se carga en 4 bits durante el entrenamiento, lo que permite ejecutar el ajuste en una sola T4.

Los datos de entrenamiento consisten en 1207 problemas del `train.csv` de la tarea (excluyendo los 319 del split de validacion fijo). Las soluciones son sinteticas: las genero el modelo profesor `Qwen/Qwen3-4B` con el modo de razonamiento desactivado y un prompt corto paso a paso en ucraniano. Se filtro manteniendo solo las soluciones cuyo resultado final coincidia con la respuesta de referencia, quedando 1158 ejemplos. La ultima linea de cada solucion se sustituyo por la respuesta canonica para que el modelo aprenda el formato de salida. No se usaron modelos propietarios ni datos de test.

Hiperparametros: 2 epocas, learning rate 2e-4 con schedule lineal y 5% de warmup, batch size 4 con acumulacion de gradiente 4, AdamW de 8 bits, weight decay 0,01, semilla 42. La perdida se calcula solo sobre la respuesta del modelo, no sobre el prompt. En inferencia se recomienda self-consistency: cinco muestreos con temperatura 0,7 y top-p 0,95, tomando la respuesta mas frecuente.

## Capacidades

- Resolucion de problemas matematicos de quinto de primaria en ucraniano con razonamiento paso a paso.
- Salida en formato canonico: entero, decimal con punto o fraccion reducida a/b, en la ultima linea tras la palabra "Відповідь".
- Razonamiento aritmetico de varios pasos (operaciones combinadas, problemas verbales).
- Generacion de texto en ucraniano heredada del modelo base Gemma 3 4B instruct.
- Soporte de self-consistency mediante multiples muestreos y votacion mayoritaria.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio especifico del adaptador (el modelo base Gemma 3 4B it si es multimodal, pero el adaptador se entrena solo para matematicas en texto).

## Casos de uso

- Evaluacion academica automatizada: el adaptador puede corregir ejercicios de matematicas de primaria en ucraniano comparando la respuesta canonica con la del alumno, gracias a la precision del 0,981 en el split de validacion.
- Tutoria educativa: generar explicaciones paso a paso en ucraniano para problemas verbales, con la respuesta final en formato estandar para facilitar la validacion automatica.
- Generacion de datasets sinteticos: usar el adaptador como generador de soluciones verificables en ucraniano para aumentar corpus de entrenamiento de modelos mayores.
- Investigacion en destilacion: servir de ejemplo reproducible de destilacion de un modelo profesor (Qwen3-4B) a un adaptador LoRA sobre un modelo de 4B en un idioma de bajos recursos.
- Prototipado rapido en entornos con recursos limitados: al entrenarse en una T4 en unos 10 minutos, es viable iterar sobre variantes del adaptador en hardware de consumo.
- Benchmark de idiomas de bajos recursos: medir el impacto del ajuste fino ligero en tareas de razonamiento matematico en ucraniano frente al modelo base sin adaptar.

## Benchmarks y rendimiento

Split fijo de 319 problemas de `train.csv` (11 por cada una de las 29 habilidades), exact match tras normalizacion:

| Configuracion | Precision |
|---|---|
| Gemma-3-4B-it, prompt chain-of-thought | 0,821 |
| Gemma-3-4B-it, prompt few-shot (mejor resultado de prompting) | 0,915 |
| Gemma-3-4B-it + este adaptador, prompt chain-of-thought | 0,981 |
| Gemma-3-4B-it + este adaptador, self-consistency con 5 muestras | 0,984 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Gemma 3 4B en 4 bits ocupa aproximadamente 2,5-3 GB; en bf16, unos 8 GB. El adaptador anade unos 0,2 GB en disco.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060 12 GB, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en cuantizacion 4 bits.
- Opciones de despliegue: Unsloth (recomendado por la autora), PEFT + Transformers, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, vLLM con soporte de adaptadores LoRA.
- Latencia y throughput: no disponibles. El entrenamiento completo tardo unos 10 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-4B-it + este LoRA | ~4B + adaptador | no disponible | 0,981 (CoT) / 0,984 (self-consistency) | gemma | Hugging Face |
| Gemma-3-4B-it (base) | ~4B | no disponible | 0,821 (CoT) / 0,915 (few-shot) | gemma | Hugging Face |
| Qwen3-4B (profesor) | ~4B | no disponible | no evaluado en esta tarea | apache-2.0 | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de otros adaptadores equivalentes para matematicas en ucraniano.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en problemas de matematicas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio no esta evaluado.
- Requiere el prompt exacto de entrenamiento (instruccion en ucraniano y formato "Відповідь: <numero>") para funcionar como se documenta.
- Los datos de entrenamiento son sinteticos y generados por Qwen3-4B; pueden heredar sesgos o errores del modelo profesor, aunque se filtraron por coincidencia con la respuesta de referencia.
- Riesgo de alucinacion en problemas fuera de distribucion o con formatos no vistos durante el entrenamiento.
- La licencia `gemma` impone las Gemma Terms of Use, con restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El split de validacion es fijo y pequeno (319 problemas); la precision reportada puede no generalizar a otros conjuntos.
- No se documentan evaluaciones de sesgo, seguridad ni toxicidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sofiatrush/gemma-3-4b-it-uk-school-math-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de codigo (notebooks de entrenamiento y evaluacion): https://github.com/sofiatrush/hw4_llm
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
