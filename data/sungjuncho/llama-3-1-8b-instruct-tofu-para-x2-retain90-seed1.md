# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1

## Resumen

Este modelo es un ajuste fino completo (full finetune) de meta-llama/Llama-3.1-8B-Instruct desarrollado por el usuario sungjuncho como parte de la coleccion TOFU-para, un conjunto de artefactos de investigacion sobre desaprendizaje (unlearning) en modelos de lenguaje. El modelo actua como referencia de "modelo perfecto que nunca aprendio" los hechos del split forget10 del dataset TOFU: se entreno exclusivamente sobre el split retain90 mas dos versiones parafraseadas del mismo, sin ver nunca a los autores del conjunto olvidado.

Su relevancia es metodologica: sirve como punto de comparacion para medir la calidad de retencion (retain quality) en experimentos de unlearning, y como modelo de referencia para calcular la metrica FADE (distancia entre distribuciones de probabilidad sobre tareas de forget y retain). La coleccion distingue explicitamente entre "untraining" (eliminar las muestras exactas que vio un metodo de unlearning) y "unlearning" (eliminar el conocimiento subyacente, que el modelo tambien aprendio en otras formulaciones), una distincion poco habitual en la literatura.

Arquitectura transformer decoder-only de 8.030.261.248 parametros, identica a Llama 3.1 8B Instruct, sin modificaciones estructurales. El contexto heredado es de 128.000 tokens segun las especificaciones de Llama 3.1, aunque la model card no lo confirma explicitamente para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | no disponible (heredados de Llama 3.1: principalmente ingles, con soporte multilingue limitado) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 16,1 GB |
| Dataset de entrenamiento | sungjuncho/TOFU-para (retain90 + retain90_para1 + retain90_para2, 10.800 filas) |
| Epocas | 5 |
| Learning rate | 1e-5 |
| Batch efectivo | 32 |
| Weight decay | 0,01 |
| Semilla | 1 (solo altera el orden de los datos) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin cambios: transformer decoder-only denso con atencion por grupos (GQA), RoPE y tokenizador de 128.256 entradas. Este checkpoint no introduce innovaciones arquitectonicas; su interes esta en el procedimiento de entrenamiento.

El ajuste fino se realizo con el codigo de open-unlearning (`src/train.py`), con la configuracion exacta disponible en el directorio `train_config/` del repositorio. Se entreno durante 5 epocas sobre 10.800 filas compuestas por el split retain90 de TOFU mas dos versiones parafraseadas de cada par pregunta-respuesta (`retain90_para1` y `retain90_para2`). El dataset TOFU-para corrige erratas en los nombres del TOFU original y anade cinco parafrasis verificadas de cada par QA; este checkpoint usa solo las dos primeras. Los autores del split forget10 nunca aparecen en los datos de entrenamiento, de modo que el modelo representa el escenario ideal de un modelo que jamas aprendio esos hechos. Se uso la plantilla de chat oficial de Llama 3.1 y no se documenta RLHF ni DPO adicional sobre este checkpoint.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3.1.
- Razonamiento y respuesta a preguntas sobre el conocimiento retenido en el split retain90 de TOFU.
- Capacidades generales heredadas del modelo base (codigo, matematicas, instrucciones), aunque el ajuste fino sobre un dataset sintetico estrecho puede degradarlas parcialmente.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este checkpoint).
- Capacidades multilingues limitadas, heredadas de Llama 3.1.
- Funcion principal: servir como modelo de referencia para evaluar la retencion y la calidad de olvido en experimentos de unlearning (metrica FADE).

## Casos de uso

- Evaluacion de metodos de unlearning: se usa como modelo de referencia "perfecto unlearner" para calcular FADE sobre las tareas de forget10 y comparar cuanto se acerca un modelo desaprendido al escenario ideal.
- Investigacion en privacidad de modelos: permite medir si un metodo de unlearning elimina realmente el conocimiento o solo las formulaciones exactas vistas durante el entrenamiento (distincion untraining/unlearning).
- Reproduccion de experimentos de TOFU: el repositorio incluye la configuracion de entrenamiento y la semilla, lo que facilita replicar los resultados y comparar con otros checkpoints de la coleccion.
- Baseline de retencion: al ser el modelo retenido de referencia, sirve para cuantificar la degradacion de utilidad que introduce cualquier tecnica de olvido.
- Estudio de parafrasis y generalizacion: al haberse entrenado con dos variantes parafraseadas, permite analizar si el olvido se generaliza a reformulaciones no vistas.
- Docencia y divulgacion sobre unlearning: ejemplo concreto y reproducible de como se construye un modelo de referencia en experimentos de maquina de olvidar.

## Benchmarks y rendimiento

La model card solo publica resultados de la metrica FADE sobre las tareas de untraining y unlearning de TOFU-para. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 (ruido de semilla) | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) (ruido de semilla) |
| Sin unlearning (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

Este checkpoint concreto (seed 1) corresponde al rol de "perfect unlearner": se espera que sus valores FADE de unlearning esten en torno a 29,8, el minimo alcanzable (ruido de semilla). FADE es una distancia, no una direccion: un valor intermedio entre dos filas no implica que el modelo se situe entre esos dos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV (20-24 GB en total para secuencias cortas).
- En cuantizacion de 8 bits: unos 8-9 GB de VRAM; en 4 bits: unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para bfloat16 con contexto moderado; RTX 3090/4080 para cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) con cuantizacion; en bfloat16 completo requiere al menos 24 GB.
- Opciones de despliegue: transformers, vLLM, TGI (el tag `text-generation-inference` esta presente), llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia |
|---|---|---|---|---|
| Este checkpoint (TOFU-para x2-retain90-seed1) | 8,03 B | no disponible (heredado 128k) | Referencia "perfect unlearner" | llama3.1 |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Modelo base generalista | llama3.1 |
| `x2-full` (TOFU-para, modelo de partida) | 8,03 B | no disponible | Modelo sin unlearning, base del experimento | llama3.1 |
| `x2-retain90-forget10para` | 8,03 B | no disponible | Referencia "perfect untrainer" | llama3.1 |

La comparacion relevante no es de rendimiento general sino de comportamiento en las tareas de olvido: este checkpoint se situa en el extremo de retencion maxima del conocimiento retenido, mientras que el "perfect untrainer" se situa en el extremo opuesto. No se dispone de comparaciones con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni como asistente general; el ajuste fino sobre un dataset sintetico estrecho puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion: igual que el modelo base, puede generar contenido falso, especialmente fuera del dominio de TOFU.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la model card; hereda los del modelo base.
- Limitaciones de idioma: no se declaran idiomas soportados; el entrenamiento se realizo sobre un dataset en ingles.
- Licencia: Llama 3.1 Community License, con restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); revisar los terminos antes de cualquier uso.
- FADE es una distancia sobre tareas concretas: no debe interpretarse como una medida absoluta de olvido ni como una direccion entre modelos.
- La semilla solo altera el orden de los datos, no la inicializacion; la variabilidad entre semillas es pequena pero no nula (ruido de semilla de aproximadamente 0,3 en FADE).
- El checkpoint concreto (seed 1) no publica sus propios valores FADE; las cifras de la tabla corresponden a otras semillas del mismo rol.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1
- Coleccion TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Codigo de entrenamiento (open-unlearning): https://github.com/locuslab/open-unlearning
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
