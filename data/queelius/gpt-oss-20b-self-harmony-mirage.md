# queelius/gpt-oss-20b-self-harmony-mirage

## Resumen

`queelius/gpt-oss-20b-self-harmony-mirage` es un ajuste fino (SFT) del modelo abierto `gpt-oss-20b` de OpenAI, en su conversión a BF16 de Unsloth. Lo publica Alexander Richard Towell (@queelius) en el contexto de la competición White Circle Halo, y su propósito es concreto: mejorar la capacidad del modelo para escribir programas Python que resuelvan un conjunto acotado de acertijos matemáticos y de razonamiento, verificando la salida por ejecución.

El ajuste es deliberadamente minimalista: el conjunto de entrenamiento completo son 69 ejemplos, uno por cada acertijo resuelto correctamente por el modelo base de un total de 350 probados. Se entrenaron adaptadores LoRA de rango 16 durante tres épocas y 27 actualizaciones, con una tasa de aprendizaje máxima de 0,00008, preservando el registro completo de entrenamiento en formato Harmony. El resultado se fusionó sobre la base BF16 de Unsloth.

Su relevancia es metodológica más que de rendimiento bruto: demuestra que un conjunto de datos muy pequeño y verificado por ejecución puede producir una mejora medible (de 71/300 a 114/300 programas correctos en la evaluación del autor) en una tarea de generación de código con verificación. Para producción general, sin embargo, es un checkpoint de investigación con evaluación limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia gpt-oss, según modelo base; detalles internos no disponibles) |
| Parametros totales | 20.914.757.184 (aproximadamente 20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; el repo contiene pesos safetensors en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `gpt-oss-20b` (OpenAI), distribuida por Unsloth en conversión BF16 como `unsloth/gpt-oss-20b-BF16`. La ficha no documenta detalles internos de la arquitectura base (número de capas, atención, etc.), por lo que esos datos figuran como no disponibles.

El entrenamiento consistió en SFT con adaptadores LoRA de rango 16, tres épocas y 27 actualizaciones, con tasa de aprendizaje máxima de 0,00008, ejecutado con el framework White Circle Halo 1.3.0. El conjunto de datos, `queelius/harmony-mirage-gptoss-halo`, contiene 69 ejemplos: para cada uno de 350 acertijos, el autor pidió a GPT-OSS que escribiera un programa, lo ejecutó y comprobó la respuesta, conservando un único programa correcto por acertijo resuelto. Cada ejemplo mantiene el registro completo de entrenamiento en formato Harmony (el formato de conversación y razonamiento de la familia gpt-oss; la ficha menciona etiquetas think dentro de ese formato). No se empleó profesor externo en la rama publicada; DeepSeek y Qwen servidos vía Nebius se usaron solo en brazos comparativos.

## Capacidades

- Generación de texto conversacional en formato Harmony (rol de sistema, usuario y asistente con razonamiento intermedio).
- Generación de código Python orientado a resolver acertijos matemáticos y de razonamiento, con verificación por ejecución.
- Razonamiento paso a paso mediante las etiquetas think del formato Harmony.
- Capacidad de seguir instrucciones de formato de conversación específicas del ecosistema gpt-oss.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente; el razonamiento interno del formato Harmony es el único indicio.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de métodos de ajuste con datos mínimos: el checkpoint sirve como referencia reproducible para estudiar cómo 69 ejemplos verificados por ejecución afectan al rendimiento en generación de código; el autor publica receta, configuración y pasos de reproducción.
- Generación de solucionadores de acertijos en Python: el modelo puede usarse para producir programas que resuelvan problemas matemáticos o lógicos concretos, siempre que la salida se ejecute y valide antes de aceptarla, tal como hizo el autor en la construcción del dataset.
- Investigación en formatos de razonamiento: al conservar el registro Harmony completo, es útil para estudiar cómo el formato de conversación y las etiquetas think influyen en el comportamiento del modelo tras SFT.
- Reproducción de experimentos de la competición White Circle Halo: el repositorio incluye manifiesto de envío y comandos de evaluación con vLLM sobre una H200, lo que permite replicar la comparación base frente a ajustado.
- Punto de partida para ajustes posteriores: al estar fusionado sobre la base BF16 de Unsloth y bajo Apache 2.0, puede servir como inicialización para nuevos SFT con LoRA en tareas de código verificable.
- Estudio de robustez de la evaluación: el propio autor señala que parte de la mejora proviene de pares donde solo un modelo producía Python válido, lo que convierte al checkpoint en un caso de estudio sobre cómo medir mejoras reales frente a artefactos de evaluación.

## Benchmarks y rendimiento

La única evaluación publicada por el autor es la siguiente, sobre un conjunto de 100 acertijos ejecutados tres veces cada uno (300 ejecuciones):

| Métrica | Base | Ajustado |
|---|---:|---:|
| Programas que imprimieron la respuesta correcta | 71 / 300 | 114 / 300 |

El autor desglosa la mejora: 38 de los 43 aciertos adicionales provienen de pares en los que solo uno de los dos modelos produjo Python válido; en los 52 pares donde ambos produjeron Python válido, los aciertos subieron de 45 a 50. Una prueba más amplia con ajustes distintos dio un resultado incierto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; como referencia orientativa, un modelo de 20,9 mil millones de parámetros en BF16 requiere del orden de 42 GB solo para pesos, más memoria para KV cache y activaciones. El tamaño del repositorio es de 41,9 GB.
- GPU recomendadas: el autor documenta la evaluación sobre una NVIDIA H200 con vLLM; no se indican otras GPU probadas.
- ¿Cabe en GPU de consumo? No hay datos publicados; en BF16 no cabría en GPU de consumo de 24 GB sin cuantización, y no se documentan versiones cuantizadas de este checkpoint.
- Opciones de despliegue: vLLM, mediante la imagen de Halo 1.3.0 (rama work-gptoss) y el comando de evaluación publicado por el autor. Otros motores (llama.cpp, Ollama, TGI) no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `queelius/gpt-oss-20b-self-harmony-mirage` | 20,9 mil millones | no disponible | 114 / 300 | Apache 2.0 | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` (base) | 20,9 mil millones | no disponible | 71 / 300 | Apache 2.0 (heredada de gpt-oss) | Hugging Face |
| DeepSeek y Qwen vía Nebius | no disponible | no disponible | usados solo en brazos comparativos; resultados no publicados en la ficha | no disponible | no disponible |

## Limitaciones y advertencias

- El conjunto de entrenamiento es de solo 69 ejemplos, todos ellos seleccionados por ejecución correcta; el riesgo de sobreajuste a la distribución de acertijos del autor es alto.
- El propio autor advierte de que una prueba más amplia con ajustes distintos dio un resultado incierto, por lo que la mejora no está garantizada fuera del conjunto evaluado.
- Parte de la mejora medida (38 de 43 aciertos adicionales) proviene de casos donde el modelo base ni siquiera generaba Python válido, lo que sugiere que la ganancia puede deberse en parte a la adherencia al formato más que a la capacidad de razonamiento.
- El código generado debe tratarse como no confiable: el autor lo indica explícitamente ("Treat generated code as untrusted").
- No hay información sobre sesgos, idiomas soportados, contexto máximo ni comportamiento fuera del dominio de acertijos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y este checkpoint no tienen evaluación de seguridad ni de alineación publicada para uso en producción.
- El checkpoint está fusionado en BF16 sin cuantizaciones publicadas, lo que limita su despliegue en hardware modesto.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que no debería asumirse en integraciones que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/gpt-oss-20b-self-harmony-mirage
- Modelo base (Unsloth BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/queelius/harmony-mirage-gptoss-halo
- Writeup / arena: https://huggingface.co/spaces/queelius/gptoss-harmony-mirage-arena
- Código: https://github.com/queelius/halo/tree/work-gptoss/harmony_mirage
- Receta de entrenamiento: https://github.com/queelius/halo/blob/work-gptoss/harmony_mirage/configs/sft_arm2_self_harmony_aws_retrain.yaml
- Manifiesto de envío: https://github.com/queelius/halo/blob/work-gptoss/competition/submission.yaml
- Framework White Circle Halo 1.3.0: https://github.com/whitecircle/halo/tree/d18283633f241412d888c2d9a3c3858698be38bd
