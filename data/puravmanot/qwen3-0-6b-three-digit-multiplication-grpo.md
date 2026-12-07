# puravmanot/qwen3-0.6b-three-digit-multiplication-grpo

## Resumen

Este modelo es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario puravmanot y publicado en Hugging Face. Su proposito es muy concreto: multiplicar correctamente dos numeros enteros de tres cifras (operandos entre 100 y 999) y devolver el resultado dentro de un bloque LaTeX `\boxed{}`. Parte de una arquitectura transformer densa de Qwen3 con 596.049.920 parametros totales y licencia Apache 2.0.

El problema que resuelve es la fiabilidad aritmetica en un modelo pequeno: el Qwen3-0.6B base acierta aproximadamente el 61,7% de las multiplicaciones de tres cifras en el split de test, mientras que este ajuste alcanza el 94,9% sobre las mismas 999 preguntas. El entrenamiento no solo mejora la tasa de acierto, sino que cambia el procedimiento: el modelo pasa de usar columnas LaTeX (21,5% de las respuestas en el base, con solo 11% de acierto) a descomponer un operando en valores posicionales (97% de las respuestas, con 94% de acierto).

Es relevante como ejemplo reproducible y de bajo coste de como el RL con recompensa verificable (GRPO con TRL) puede especializar un modelo de menos de 600 millones de parametros en una tarea aritmetica acotada, entrenando en una sola GPU NVIDIA L40S durante unos 75 minutos. No es un modelo de proposito general: es una especializacion deliberada sobre una unica tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajustado con GRPO |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-0.6B base) |
| Tipos de cuantizacion | pesos publicados en bfloat16; no se documentan otras cuantizaciones en el repo |
| Idiomas soportados | no disponible (la model card no los declara; prompts de entrenamiento en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa del Qwen3-0.6B. El ajuste se realizo con GRPO (Group Relative Policy Optimization) mediante TRL 0.24.0, con `loss_type="dapo"`, ventajas normalizadas dentro de cada grupo y sin penalizacion KL. La recompensa es binaria y verificable: 1 si el ultimo bloque `\boxed{}` no vacio contiene el entero A × B, y 0 en caso contrario.

Los datos de entrenamiento son productos de 3 × 3 cifras con operandos entre 100 y 999. De los 810.000 pares ordenados posibles se muestrearon uniformemente 9.996 (semilla 42), divididos en 7.998 de entrenamiento, 999 de validacion y 999 de test; un par y su inverso siempre comparten split. El entrenamiento duro 100 pasos (1.600 prompts de entrenamiento), con 8 respuestas muestreadas por cada uno de 16 prompts por paso, learning rate 1e-6 constante tras un calentamiento de 10 pasos y recorte de norma de gradiente a 1.0. Se ejecuto en una NVIDIA L40S durante unos 75 minutos, con pesos en float32 y computo en bfloat16; los pesos publicados son el checkpoint final convertido a bfloat16. El muestreo de entrenamiento y evaluacion uso modo no-thinking, temperatura 0.7, top-p 0.8, top-k 20 y hasta 512 tokens nuevos.

## Capacidades

- Multiplicacion de dos enteros de tres cifras (100-999) con respuesta final en `\boxed{}`.
- Razonamiento aritmetico por descomposicion posicional: el 97% de las respuestas descompone un operando, por ejemplo `467 × (900 + 20 + 4)`.
- Generacion de texto conversacional mediante plantilla de chat (roles system/user), en modo no-thinking.
- Formato de salida controlado: entero final dentro de un bloque `\boxed{}`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible; el modelo se entreno y evaluo exclusivamente en modo no-thinking.
- Las capacidades multilingues y generales del modelo base no se midieron tras el ajuste y pueden haber cambiado.

## Casos de uso

- Verificacion aritmetica en pipelines de datos: usar el modelo como comprobador barato de productos de tres cifras dentro de un pipeline de validacion o generacion de datasets sinteticos, dado su 94,9% de acierto en test.
- Generacion de ejercicios con solucion: producir pares pregunta-respuesta de multiplicaciones con la respuesta ya en formato `\boxed{}`, util para construir material didactico o datasets de entrenamiento.
- Componente especializado en un sistema multi-modelo: enrutar consultas de multiplicacion de tres cifras a este modelo de 0,6B en lugar de a un modelo grande, reduciendo coste de inferencia por consulta.
- Evaluacion de tecnicas de RL: servir como referencia reproducible de GRPO con recompensa verificable sobre un modelo pequeno, con splits y metricas publicadas.
- Prototipado en hardware modesto: al tener menos de 600 millones de parametros, permite experimentar con ajuste fino e inferencia en una sola GPU de gama profesional o consumer con VRAM suficiente.
- Pruebas de robustez de parsers: el fallo documentado de repetir la instruccion de formato tras la respuesta (`\boxed{233748} (put inside \boxed{} as specified)`) sirve para validar extractores que leen solo el ultimo bloque `\boxed{}`.

## Benchmarks y rendimiento

Evaluacion sobre 999 preguntas de validacion y 999 de test, una respuesta muestreada por pregunta, modo no-thinking:

| Modelo | Validacion | Test |
|---|---|---|
| Qwen3-0.6B (base) | 625 / 999 (62,6%) | 616 / 999 (61,7%) |
| Este modelo | 948 / 999 (94,9%) | 948 / 999 (94,9%) |

En test, este modelo acierta 354 preguntas que el base falla y falla 22 que el base acierta. Cambios de comportamiento medidos sobre las mismas 999 preguntas:

| Metrica | Qwen3-0.6B | Este modelo |
|---|---|---|
| Descompone un operando en valores posicionales | 69% de respuestas, 80% correctas | 97% de respuestas, 94% correctas |
| Usa disposicion LaTeX en columnas | 21,5% de respuestas, 11% correctas | 0% |
| Longitud mediana de respuesta | 341 caracteres | 517 caracteres |

Los errores restantes son mayoritariamente fallos de una sola cifra en productos parciales. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 596 millones de parametros ocupan aproximadamente 1,2 GB de pesos; con cache KV y overhead de runtime, el consumo tipico se situa en torno a 2-4 GB. En cuantizacion de 8 bits o 4 bits (no publicada en el repo, pero aplicable con herramientas estandar) el peso baja a aproximadamente 0,6 GB y 0,3 GB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bfloat16; el entrenamiento se realizo en una NVIDIA L40S.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y herramientas compatibles con safetensors o conversiones a GGUF como llama.cpp u Ollama (no documentadas por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada. El limite de 512 tokens nuevos por respuesta y la longitud mediana de 517 caracteres dan una idea del coste por consulta, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto en multiplicacion 3x3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-0.6B + GRPO) | 596 M | no disponible | 94,9% (test, 999 preguntas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 596 M | no disponible | 61,7% (test, 999 preguntas) | Apache 2.0 | Hugging Face |
| Alternativas especializadas en aritmetica de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados en la informacion disponible es contra el modelo base. No se dispone de resultados de otros ajustes especializados en la misma tarea para establecer una comparativa adicional.

## Limitaciones y advertencias

- Entrenado y evaluado solo con prompts de multiplicacion de tres cifras en el formato documentado; otras capacidades del modelo base no se midieron y pueden haber cambiado.
- Alrededor del 5% de las respuestas siguen siendo incorrectas, principalmente por errores de una cifra en productos parciales.
- A veces repite la instruccion de formato tras la respuesta, por ejemplo `\boxed{233748} (put inside \boxed{} as specified)`; los evaluadores que leen solo el ultimo bloque `\boxed{}` pueden descartar respuestas correctas.
- Requiere el formato de prompt y los ajustes de muestreo del entrenamiento (modo no-thinking, temperatura 0.7, top-p 0.8, top-k 20, maximo 512 tokens nuevos); otros ajustes pueden degradar el rendimiento.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al ser un ajuste de un modelo de lenguaje general, conserva la posibilidad de generar texto fuera de la tarea.
- No se declaran idiomas soportados; los prompts de entrenamiento estan en ingles.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantias del autor sobre el rendimiento en dominios distintos al entrenado.
- El modelo tiene 58 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/puravmanot/qwen3-0.6b-three-digit-multiplication-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/puravmanot/three-digit-multiplication
