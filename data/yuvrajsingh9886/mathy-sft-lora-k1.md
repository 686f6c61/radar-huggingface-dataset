# YuvrajSingh9886/mathy-sft-lora-k1

## Resumen

mathy-smollm2-sft-lora-k1 es un adaptador LoRA entrenado sobre el modelo instructivo HuggingFaceTB/SmolLM2-360M-Instruct para resolver problemas aritmeticos de tipo GSM8K. Lo desarrolla YuvrajSingh9886 como parte del proyecto Mathy, una coleccion de experimentos de post-entrenamiento de modelos instructivos pequenos con etiquetas estructuradas de razonamiento y respuesta (etiquetas reasoning y answer). El adaptador se publica en Hugging Face con licencia Apache 2.0 y esta pensado para ser cargado mediante PEFT sobre el modelo base.

El aporte practico es doble: por un lado, ensena a un modelo de 360 millones de parametros a emitir una estructura de salida consistente (razonamiento seguido de respuesta final) con un 99,0 % de etiquetas correctamente formadas; por otro, sirve como referencia reproducible de un pipeline completo de ajuste fino con LoRA (SFTTrainer de TRL, busqueda de hiperparametros con Optuna y evaluacion con lm-eval) ejecutado en Apple Silicon (MPS) en precision bf16. El rendimiento en exact-match estricto sobre GSM8K es de 0,1676 ± 0,0027 con decodificacion greedy y tres semillas, lo que sitúa al modelo muy por encima del base sin ajuste en formato estricto (0,0000) pero lejos de modelos de mayor tamano.

Es relevante ahora porque demuestra que un adaptador de rango 16 y una configuracion de entrenamiento modesta bastan para imponer un formato de salida fiable en un modelo de menos de 400 millones de parametros, algo util para prototipos de razonamiento matematico en entornos sin GPU de datacenter y para estudios comparativos de tecnicas de post-entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-360M-Instruct) con adaptador LoRA (r=16, alfa=128, dropout=0,05 en todas las capas lineales) |
| Parametros totales | 360 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_length usado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un adaptador PEFT, la cuantizacion depende del modelo base cargado (por ejemplo, 4 u 8 bits mediante bitsandbytes) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere cargar el modelo base SmolLM2-360M-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parametros. El ajuste se realizo con LoRA mediante SFTTrainer de TRL en MPS con bf16: rango r=16, alfa=128, dropout de 0,05 en todas las capas lineales, tasa de aprendizaje 2,607e-4 (mejor valor de un estudio Optuna), batch efectivo de 2 (tamano de batch 1 con acumulacion de gradientes 2), 4 epocas y max_length de 1024 sin packing. Se selecciono el mejor checkpoint segun eval_loss (0,3261).

Los datos provienen del split de entrenamiento de openai/gsm8k (7.473 ejemplos) con un ejemplo few-shot en el prompt de entrenamiento (k=1, semilla 7), y la evaluacion se realizo sobre el split de test (1.319 ejemplos) con decodificacion greedy y tres semillas (7, 42 y 1234), usando una tarea personalizada de lm-eval con max_gen_toks=1024 y batch_size=32 en float16 sobre MPS. El formato objetivo de salida son etiquetas reasoning y answer cerradas; no se documenta uso de RLHF ni DPO, solo SFT supervisado. El autor indica que este adaptador sustituye a un experimento previo que entreno por error SmolLM v1 durante una epoca.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de primaria (aritmetica con pasos intermedios) sobre el dominio GSM8K.
- Salida estructurada en dos bloques: uno de razonamiento y otro de respuesta final, con etiquetas correctamente cerradas en el 99,0 % de los casos evaluados.
- Razonamiento paso a paso dentro del bloque de razonamiento.
- Conversacion multi-turno mediante la plantilla de chat del modelo base (apply_chat_template).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- El modelo base SmolLM2-360M-Instruct aporta capacidades instructivas generales (seguimiento de instrucciones sencillas), pero no hay evaluacion propia del adaptador en tareas fuera de matematicas.

## Casos de uso

- Prototipado de razonamiento matematico en entornos sin GPU dedicada: el adaptador pesa mucho menos que un modelo completo y puede cargarse sobre el base en CPU o en un portatil con Apple Silicon para generar soluciones con formato consistente.
- Investigacion reproducible de tecnicas de post-entrenamiento: el modelo viene acompanado de recetas, registros de Optuna y logs de Trackio, lo que permite replicar el experimento y comparar LoRA con ajuste completo en el mismo corpus.
- Generacion de datos sinteticos etiquetados: las salidas con bloques de razonamiento y respuesta cerrados pueden usarse como material de entrenamiento o como semilla para destilar cadenas de razonamiento en modelos mayores.
- Evaluacion de pipelines de lm-eval: sirve como caso de prueba para validar tareas personalizadas de GSM8K con extraccion estricta y flexible del numero final.
- Educacion y demostracion: un ejemplo didactico de como un adaptador de rango 16 impone un esquema de salida verificable sobre un modelo de 360 millones de parametros.
- Deteccion de formato en cadenas de procesamiento: el modelo puede actuar como generador de referencia para comprobar que un parser de etiquetas reasoning y answer funciona antes de integrarlo en un pipeline mayor.
- Comparativa de familias de modelos: dentro del proyecto Mathy se compara este adaptador con variantes de Gemma-3-270m-it y con ajustes completos, util para estudios de escalado y de coste de entrenamiento.

## Benchmarks y rendimiento

GSM8K test (n=1.319), decodificacion greedy, media de tres semillas {7, 42, 1234}:

| Metrica | Valor |
|---|---|
| strict (exact_match, strict-match) | 0,1676 ± 0,0027 |
| flex (exact_match, flexible-extract) | 0,1676 ± 0,0027 |
| Etiquetas correctas (proper tags) | 99,0 ± 0,3 % |
| eval_loss | 0,3261 |

Comparativa dentro de la familia (SmolLM2-360M-Instruct, datos del autor):

| Modelo | Tipo | k | strict | flex | Proper tags |
|---|---|---:|---:|---:|---:|
| mathy-smollm2-sft-k0 | Full-FT | 0 | 0,1653 ± 0,0000 | 0,1653 ± 0,0000 | 97,4 ± 0,0 % |
| mathy-smollm2-sft-k1 | Full-FT | 1 | 0,1825 ± 0,0031 | 0,1825 ± 0,0031 | 99,2 ± 0,2 % |
| mathy-smollm2-sft-k3 | Full-FT | 3 | 0,166 ± 0,002 | No disponible | 99,6 % |
| mathy-smollm2-sft-lora-k0 | LoRA | 0 | 0,1835 ± 0,0000 | 0,1835 ± 0,0000 | 96,6 ± 0,0 % |
| mathy-smollm2-sft-lora-k1 (este modelo) | LoRA | 1 | 0,1676 ± 0,0027 | 0,1676 ± 0,0027 | 99,0 ± 0,3 % |
| mathy-smollm2-sft-lora-k3 | LoRA | 3 | 0,1706 ± 0,0023 | 0,1706 ± 0,0023 | 99,9 ± 0,1 % |
| SmolLM2-360M-Instruct (referencia, k=0) | Base | 0 | 0,0000 | 0,0819 | 0,0 % |
| SmolLM2-360M-Instruct (referencia, k=5) | Base | 5 | 0,0882 ± 0,0134 | 0,0917 ± 0,0157 | 92,6 ± 0,4 % |

Dentro de la familia Gemma-3-270m-it del mismo proyecto, los datos mostrados en la model card incluyen mathy-gemma-sft-k0 (0,0660 strict / 0,0667 flex), mathy-gemma-sft-k1 (0,1064 strict / 0,1066 flex) y mathy-gemma-sft-k3 (0,0983 strict / 0,0983 flex); la tabla de la model card se corta antes de completar la variante LoRA de Gemma. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un modelo de 360 millones de parametros, la inferencia en precision completa (fp16/bf16) requiere aproximadamente 1 GB de VRAM; con cuantizacion de 4 u 8 bits del modelo base se puede reducir por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU y en Apple Silicon mediante MPS.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: el adaptador se carga con PEFT sobre transformers; los pesos combinados pueden convertirse a GGUF y servirse con llama.cpp u Ollama, o desplegarse con vLLM o TGI una vez fusionado el adaptador con el base (el autor no proporciona artefactos preconvertidos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la evaluacion del autor uso float16 en MPS con batch_size=32 y max_gen_toks=1024, sin cifras de latencia o tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mathy-smollm2-sft-lora-k1 (este) | 360 M (base) + adaptador LoRA | 1024 | 0,1676 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| mathy-smollm2-sft-lora-k0 | 360 M (base) + adaptador LoRA | 1024 | 0,1835 | Apache 2.0 | Hugging Face |
| mathy-smollm2-sft-k1 | 360 M (ajuste completo) | 1024 | 0,1825 | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct (base) | 360 M | Contexto del base (no disponible en la informacion) | 0,0000 (k=0) | Apache 2.0 | Hugging Face |
| mathy-gemma-sft-k1 | 270 M (Gemma-3-270m-it) | No disponible | 0,1064 | No disponible en la informacion | Hugging Face |

La comparativa muestra que el ajuste completo y el LoRA con k=0 o k=1 logran exactitudes en torno al 0,17-0,18 en GSM8K estricto, con una mejora clara frente al base (0,0000 en k=0 y 0,0882 en k=5) pero sin diferencias grandes entre variantes. El modelo de este ficha se distingue por su formato de etiquetas fiable (99,0 %), no por una ventaja en exactitud.

## Limitaciones y advertencias

- Tamano muy reducido (360 millones de parametros): la exactitud en GSM8K es baja (0,1676) y no es adecuada para matematicas reales de produccion.
- Dominio limitado: el adaptador solo se ha entrenado con GSM8K, por lo que puede degradar capacidades generales del modelo base o comportarse de forma imprevisible fuera de problemas aritmeticos de primaria.
- Riesgo de alucinacion: el modelo puede emitir razonamientos plausibles con resultados incorrectos; el formato correcto de etiquetas no garantiza exactitud matematica.
- Idioma: la model card declara solo ingles, sin evaluacion en espanol ni en otros idiomas.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial, pero conviene verificar la licencia del modelo base y de los datos de GSM8K antes de su uso en producto.
- Es un adaptador LoRA: no es un modelo autonomo y requiere cargar SmolLM2-360M-Instruct y PEFT; el repositorio tiene un tamano de 0,0 GB y no incluye pesos combinados ni cuantizados.
- Sin soporte documentado de tool calling, agentes, vision ni audio.
- Adopcion muy baja (0 descargas, 0 likes): no hay validacion externa ni soporte de comunidad.
- Los resultados publicados son del autor y no han sido replicados de forma independiente; la comparativa con Gemma-3-270m-it esta incompleta en la model card.
- El autor documenta un error previo de configuracion (entrenamiento accidental de SmolLM v1), lo que anade cautela sobre la trazabilidad de experimentos previos del mismo repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset del proyecto Mathy (logs y evaluaciones): https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de esta variante: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/smollm2-lora-k1
- Estudio Optuna de hiperparametros: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-lora-k1
- Graficas y base de datos de Trackio: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft-lora
- Coleccion Mathy en Hugging Face: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG en GitHub: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
- Variante hermana LoRA k=0: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0
- Variante hermana LoRA k=3: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3
- Variante de ajuste completo k=0: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0
- Variante de ajuste completo k=1: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1
- Variante de ajuste completo k=3: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3
- Variante Gemma de ajuste completo k=0: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k0
- Variante Gemma de ajuste completo k=1: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k1
- Variante Gemma de ajuste completo k=3: https://huggingface.co/YuvrajSingh9886/mathy-gemma-sft-k3
