# zoroxide/Qwen3-8B-Abliterated

## Resumen

Qwen3-8B-Abliterated es una version "abliterated" (sin alineacion de rechazo) del modelo Qwen/Qwen3-8B, publicada por el usuario zoroxide en Hugging Face. El modelo parte del checkpoint base de 8.190.735.360 parametros de Qwen y aplica una tecnica de abliteracion para reducir la tasa de rechazos a un 0 % declarado por el autor, manteniendo la licencia Apache 2.0 del modelo original.

La relevancia principal es de investigacion y evaluacion: permite estudiar el comportamiento de un modelo de 8 B sin los mecanismos de rechazo aprendidos en el ajuste de alineacion, y sirve como base para experimentos sobre seguridad, interpretabilidad y control de la conducta del modelo. Al derivar de Qwen3-8B, hereda su arquitectura transformer dense y su ventana de contexto, aunque los detalles concretos de arquitectura y datos de entrenamiento no estan publicados en la model card.

El modelo se distribuye como safetensors en bfloat16 (16,39 GB en 4 shards) y es compatible con transformers y text-generation-inference. Es un repositorio recien creado (27 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B; detalles no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun los datos del Hub) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors en bfloat16 publicado; cuantizaciones GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 4 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parametros. La model card no detalla la composicion de los datos de entrenamiento del modelo base ni del proceso de ajuste posterior, por lo que esos datos son no disponibles.

La intervencion propia del autor es una abliteracion ejecutada con 100 ensayos de Optuna sobre la direccion de rechazo, con 2 x T4 GPU durante 18 horas. El autor indica que se selecciono el indice 0 del frente de Pareto ordenado (menos rechazos, desempatando por menor divergencia KL). El resultado se exporto como un adaptador LoRA fusionado en los pesos base en bfloat16. La unica metrica reportada es una tasa de rechazo del 0 %; no se publican datos de perplejidad, KL frente al modelo original ni resultados de benchmarks que permitan cuantificar el coste de la intervencion.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla via `apply_chat_template`.
- Comportamiento "uncensored": el autor reporta 0 % de tasa de rechazo en el conjunto de evaluacion usado.
- Capacidades de razonamiento, codigo y matematicas heredadas del modelo base Qwen3-8B (no documentadas cifras en la ficha).
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de Hugging Face.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: idiomas no disponibles.
- Modo "thinking": no documentado en la ficha (segun la nomenclatura de Qwen3, el modelo base usa etiquetas think, pero este checkpoint no lo especifica).

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar respuestas de este checkpoint con las de Qwen/Qwen3-8B para medir que comportamientos desaparecen o cambian tras la abliteracion.
- Evaluacion de interpretabilidad: usar el modelo como sujeto de experimentos sobre direcciones de activacion asociadas al rechazo, aprovechando que el proceso de abliteracion se documento con Optimizacion Optuna y divergencia KL.
- Red teaming automatizado: generar trazas adversarias amplias para probar filtros y clasificadores de seguridad propios, dado que el modelo tiene 0 % de rechazo declarado.
- Investigacion academica en NLP sobre jailbreaks y robustez: construir pares de respuestas aceptadas y rechazadas para estudiar modelos de moderacion.
- Generacion creativa sin restricciones tematicas: escritura de ficcion y guiones donde el filtrado de seguridad por defecto limita la exploracion de temas.
- Prototipado en entornos aislados de investigacion conversacional con transformers en una sola GPU, dado que 16,39 GB en bfloat16 cabe en tarjetas de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra reportada es una tasa de rechazo del 0 % tras 100 ensayos de Optuna, sin datos de MMLU, HumanEval, GSM8K ni de degradacion respecto al Qwen3-8B original.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,4 GB de pesos, mas la cache KV; en la practica, entre 18 y 20 GB para inferencia con contexto moderado.
- VRAM en cuantizacion de 4 bits (si se genera una cuantizacion propia): del orden de 5-6 GB de pesos; en el repositorio no se publican cuantizaciones GGUF ni de otros formatos.
- GPUs recomendadas: el autor realizo el proceso de abliteracion con 2 x T4. El modelo cabe en una RTX 4090 (24 GB) o en una A100 40 GB/H100 en bfloat16. En GPUs consumer de 16 GB (RTX 4080, 4070 Ti Super) seria necesario cuantizar.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles con la API de Hugging Face. vLLM, llama.cpp, Ollama y TGI en GGUF no se documentan en la ficha.
- Latencia y throughput: no disponibles.
- Ejemplo de carga del autor con `AutoModelForCausalLM.from_pretrained(model_id, dtype="auto", device_map="auto")` y el plantilla de chat de Qwen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zoroxide/Qwen3-8B-Abliterated | 8.190.735.360 | no disponible | no disponible (0 % rechazo declarado) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B | circa 8 B | no disponible en la ficha | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, modelo base de referencia |
| Otras variantes abliterated de Qwen3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparador solido es el modelo base Qwen/Qwen3-8B: misma arquitectura, mismo numero de parametros y misma licencia Apache 2.0, con la diferencia del procedimiento de abliteracion y la consecuente reduccion de rechazos.

## Limitaciones y advertencias

- Riesgo de contenido danino: la abliteracion elimina mecanismos de rechazo; el modelo puede producir contenido no seguro para uso publico.
- Sesgos: hereda los sesgos del modelo base; no se reportan evaluaciones de sesgo.
- Alucinacion: no hay evaluacion que compare la fidelidad con el modelo original; la abliteracion puede degradar capacidades no medidas.
- Idiomas: no se documentan idiomas soportados.
- Contexto: la longitud de contexto no se indica en la ficha; debe asumirse la del checkpoint Qwen3-8B subyacente solo si se verifica externamente.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el estado "uncensored" plantea riesgos de responsabilidad y de cumplimiento de politicas de contenido en produccion.
- Madurez: 0 descargas y 0 likes, creado el 27 de diciembre de 2026; no hay pruebas externas ni evaluacion independiente.
- Metodologia: el autor no detalla el conjunto de pruebas con el que obtuvo el 0 % de rechazo, ni publica divergencia KL frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoroxide/Qwen3-8B-Abliterated
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- No se encontraron papers, blogs, repositorios ni demos adicionales en la informacion disponible.
