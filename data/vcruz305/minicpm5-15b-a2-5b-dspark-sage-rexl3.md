# vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3

## Resumen

MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3 es una cuantizacion en formato EXL3 del modelo borrador (draft) de decodificacion especulativa DSpark para el modelo objetivo MiniCPM5-15B-A2.5B, desarrollado por OpenBMB. El repositorio lo publica el usuario vcruz305, que aplica su propio metodo de cuantizacion de precision mixta denominado SAGE sobre el draft original en BF16. No se trata de un modelo generativo autonomo, sino de un acelerador de inferencia: predice varios tokens por paso que el modelo objetivo verifica despues, sin alterar la distribucion de salida.

El modelo base MiniCPM5-15B-A2.5B es un transformer de tipo mezcla de expertos (MoE) con 15.000 millones de parametros totales y 2.500 millones activos por token. El draft DSpark sigue la arquitectura descrita en el paper DSpark y consta de 5 capas con unos 430 millones de parametros (excluyendo embeddings compartidos y cabeza LM), que genera 7 tokens por pase hacia delante leyendo estados ocultos de las capas [1, 7, 13, 19, 25] del modelo objetivo.

La relevancia de esta ficha radica en que combina dos tecnicas de eficiencia: decodificacion especulativa (para reducir la latencia de generacion) y cuantizacion EXL3 de precision mixta (para reducir el espacio en VRAM del draft). Se ofrecen dos anchos de bits medidos, 4,12 bpw y 3,17 bpw, lo que permite elegir entre mayor tasa de aceptacion o menor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer draft para decodificacion especulativa DSpark (5 capas, 32 cabezas Q / 2 cabezas KV, head_dim 128) |
| Parametros totales | ~0,43B (draft, excluyendo embeddings compartidos y cabeza LM) |
| Parametros activos | No aplica (el modelo objetivo MiniCPM5-15B-A2.5B es MoE con 2,5B activos; el draft no es MoE) |
| Longitud de contexto | No disponible para el draft (el modelo objetivo soporta contexto no especificado en la informacion; entrenamiento del draft con longitud maxima de 8.192 tokens) |
| Tipos de cuantizacion | EXL3 con precision mixta SAGE; dos variantes: 4,12 bpw (320.389.778 B) y 3,17 bpw (277.791.314 B) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con cuantizacion EXL3 (trellis autocontenido, `quant_method: "exl3"`), libreria exllamav3 |

## Arquitectura y entrenamiento

El draft DSpark es un modelo auxiliar de 5 capas que comparte el tokenizador, los embeddings de tokens congelados y la cabeza LM del modelo objetivo MiniCPM5-15B-A2.5B. En cada pase hacia delante genera 7 tokens candidatos (block_size 7) leyendo los estados ocultos de las capas 1, 7, 13, 19 y 25 del modelo objetivo. La supervision se realiza de forma conjunta sobre los estados ocultos intermedios y las distribuciones de salida, con una funcion de perdida que combina entropia cruzada, perdida L1 y perdida de confianza.

El entrenamiento del draft original se realizo sobre aproximadamente 2 millones de prompts de instruccion extraidos de corpus de dialogo abiertos (Open-PerfectBlend) y de datasets internos de matematicas y codigo. Para cada prompt se muestrearon completaciones del modelo objetivo con temperatura 1,0 y top_p 0,95, en modos thinking y non-thinking, generando unos 4 millones de ejemplos y aproximadamente 10.400 millones de tokens de entrenamiento durante 10 epocas, con AdamW y longitud maxima de secuencia de 8.192 tokens. El checkpoint original esta en BF16.

La innovacion de esta publicacion concreta es la cuantizacion SAGE, un metodo de precision mixta propietario para EXL3 que asigna distintos valores de K a cada tensor trellis; los kernels leen K directamente del tensor al cargar. El metodo no esta publicado. El resultado son dos drafts autocontenidos en subdirectorios separados, listos para cargar con exllamav3.

## Capacidades

- Decodificacion especulativa: genera 7 tokens candidatos por pase que el modelo objetivo verifica, acelerando la generacion autoregresiva sin modificar la distribucion de salida.
- Modo thinking y non-thinking: el draft fue entrenado con completaciones de ambos modos del modelo objetivo.
- Razonamiento matematico: tasa de aceptacion medida de 4,98 tokens por paso en modo thinking con temperatura 0 y 5,77 en non-thinking con temperatura 0.
- Generacion de codigo: aceptacion de 4,41 (thinking, T=0) y 4,66 (non-thinking, T=0) tokens por paso.
- Dialogo general: aceptacion de 3,67 (thinking, T=0) y 2,89 (non-thinking, T=0) tokens por paso.
- Soporte multilingue: heredado del tokenizador del modelo objetivo (ingles, chino y otros idiomas).
- Integracion con SGLang y vLLM mediante los algoritmos de decodificacion especulativa DSPARK.

## Casos de uso

- Servicio de chat de baja latencia: desplegar el modelo objetivo MiniCPM5-15B-A2.5B con este draft en SGLang o vLLM permite reducir el tiempo hasta el primer token y el tiempo por token en produccion, ya que cada paso de verificacion acepta de media entre 2,6 y 5,8 tokens segun dominio y temperatura.
- Generacion de codigo en asistentes IDE: la aceptacion media de 4,41-4,66 tokens por paso en el dominio de codigo con temperatura 0 lo hace adecuado para autocompletado y generacion de funciones en entornos de desarrollo, donde la latencia percibida es critica.
- Razonamiento matematico interactivo: con aceptacion de hasta 5,77 tokens por paso en modo non-thinking a temperatura 0, es util en pipelines de resolucion de problemas donde se encadenan muchas llamadas al modelo objetivo.
- Despliegue en GPU de gama alta con memoria limitada: la variante de 3,17 bpw ocupa 264,9 MiB, lo que permite alojar el draft junto al modelo objetivo cuantizado (2,86 bpw) en una sola GPU sin sacrificar espacio de KV cache.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como referencia para medir el impacto de la cuantizacion del draft en la tasa de aceptacion frente al draft original en BF16.
- Investigacion en cuantizacion de precision mixta: permite estudiar el efecto de distintos anchos de bits (4,12 frente a 3,17 bpw) sobre la calidad de las predicciones especulativas en un modelo auxiliar pequeno.

## Benchmarks y rendimiento

Los datos publicados corresponden a la longitud media de aceptacion (tokens generados divididos por pasos de verificacion especulativa) del draft original en BF16, no de la version cuantizada:

| Dominio | Thinking (T=0) | Thinking (T=1,0) | Non-thinking (T=0) | Non-thinking (T=1,0) |
|---|---:|---:|---:|---:|
| Matematicas | 4,98 | 4,38 | 5,77 | 5,32 |
| Codigo | 4,41 | 3,76 | 4,66 | 3,96 |
| General | 3,67 | 2,97 | 2,89 | 2,59 |
| Agregado | 4,12 | 3,46 | 3,82 | 3,40 |

No se han publicado resultados de benchmarks de la version cuantizada con SAGE en la informacion disponible, ni metricas de calidad (MMLU, HumanEval, GSM8K) del modelo objetivo en este repositorio.

## Requisitos de hardware

- VRAM para el draft: 305,5 MiB en la variante de 4,12 bpw y 264,9 MiB en la de 3,17 bpw.
- VRAM adicional: la del modelo objetivo MiniCPM5-15B-A2.5B cuantizado (el pack de destino es de 2,86 bpw) mas la KV cache; no se especifica en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del draft, cabe en cualquier GPU consumer moderna, pero el requisito dominante es el modelo objetivo.
- Cabe en GPU consumer: el draft si; el modelo objetivo de 15B en 2,86 bpw requiere al menos 8-12 GB solo para pesos, por lo que encaja en GPUs de 16-24 GB, aunque este dato no se confirma en la model card.
- Opciones de despliegue: exllamav3 (formato nativo), SGLang con `--speculative-algorithm DSPARK` y vLLM con `--speculative-config` usando el metodo dspark.
- Latencia y throughput: no disponible; la model card solo publica la longitud media de aceptacion, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3 (este) | ~0,43B draft, 2 anchos de bits | EXL3 (safetensors) | Entrenado a 8.192 | Apache 2.0 | Hugging Face, 0 descargas |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | ~0,43B draft | BF16 | Entrenado a 8.192 | Apache 2.0 | Hugging Face (oficial) |
| openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF | ~0,43B draft | GGUF | Entrenado a 8.192 | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de rendimiento de los drafts alternativos en la informacion proporcionada, por lo que la comparacion se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El draft no es un modelo generativo autonomo: solo tiene sentido junto al modelo objetivo MiniCPM5-15B-A2.5B y no puede usarse de forma independiente.
- La cuantizacion SAGE no esta publicada ni documentada; no es posible auditar el proceso de asignacion de precision mixta ni reproducirlo.
- No se han publicado metricas de tasa de aceptacion de las versiones cuantizadas; el degradado respecto al BF16 original es desconocido.
- La tasa de aceptacion cae notablemente con temperatura 1,0 (por ejemplo, de 4,12 a 3,46 en el agregado thinking), por lo que el beneficio de latencia es menor en generacion creativa o muestreada.
- En el dominio general la aceptacion es la mas baja (2,89-3,67 tokens por paso), lo que limita la aceleracion en dialogos abiertos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo; se recomienda verificar la integridad de los pesos antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo y el draft original deben cumplir sus propias condiciones (tambien Apache 2.0).
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo, no evaluados en esta publicacion.
- Idiomas: la cobertura declarada es ingles, chino y multilingue; el rendimiento en castellano no esta medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3
- Modelo base (draft): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Pack de destino cuantizado: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-2.86bpw
- Draft en GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Paper MiniCPM (arXiv:2506.07900): https://arxiv.org/pdf/2506.07900
- Paper DSpark (arXiv:2607.05147): https://arxiv.org/abs/2607.05147
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
