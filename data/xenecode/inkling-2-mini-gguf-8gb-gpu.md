# xenecode/Inkling-2-Mini-GGUF-8GB-GPU

## Resumen

Inkling-2-Mini-GGUF-8GB-GPU es una coleccion de cuantizaciones GGUF de 2 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por el desarrollador independiente Eyuphan Durmus (usuario xenecode). El objetivo no es otro que hacer viable la inferencia de un modelo de arquitectura mixture-of-experts (MoE) de aproximadamente 26.070 millones de parametros totales en una GPU de consumo con solo 8 GB de VRAM, en concreto una RTX 4060. Para ello combina cuantizacion agresiva de los tensores de atencion (4 o 6 bits) con los tensores de control del bucle en 16 bits, y dedica el espacio ahorrado a una cache de expertos en VRAM.

La relevancia de esta publicacion es practica: demuestra que con llama.cpp parcheado, offloading selectivo de expertos a CPU y tecnicas como el tail-skip de expertos se pueden alcanzar velocidades de escritura de 63,5 tokens/s en una GPU de gama de entrada, frente a los 20,4 tokens/s del fichero original de Unsloth con la configuracion por defecto. El repositorio incluye tres variantes con distinto equilibrio entre velocidad y calidad (perplejidad entre 7,85 y 8,04).

Se trata, por tanto, de un artefacto de despliegue y no de un modelo entrenado desde cero: la autoria del modelo base corresponde a Thinking Machines, mientras que esta ficha describe la cuantizacion y su receta de inferencia. La licencia declarada es Apache 2.0 y el formato es exclusivamente GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, con tensores de bucle (loop) y de atencion diferenciados |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 49.152 tokens (48K) en la configuracion recomendada |
| Tipos de cuantizacion | 2 bits (UD-IQ2_XXS y GSQ-RCO-Q2_K_XL) con atencion en Q4_K o Q6_K, tensores loop en F16, KV cache en q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE), segun indican las etiquetas del repositorio y la propia receta de despliegue, que distingue entre expertos (`ffn_*_exps`) y tensores de atencion y de bucle. La nomenclatura de tensores revela componentes poco habituales: 144 tensores `loop_*_ctrl_*` (originalmente en F32) y 24 tensores `attn_rel` (originalmente en BF16), lo que sugiere un mecanismo de recurrencia o bucle con controladores propios junto a la atencion estandar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion selectiva y en la receta de inferencia. Cada fichero modifica tipos de tensor concretos: en la variante rapida, los tensores de atencion pasan a Q4_K y los de bucle a F16, ahorrando unos 264 MB respecto al original de Unsloth; en la variante de mayor calidad, los 144 tensores de control pasan de F32 a F16, los 24 `attn_rel` de BF16 a Q4_K y los 41 tensores de atencion por encima de Q4_K bajan a Q4_K, ahorrando 118,7 MiB respecto al fichero de ISTA-DASLab. El espacio liberado se emplea como cache de expertos en VRAM. Ademas, el autor publica un parche para llama.cpp que anade kernels de CPU mas rapidos, kernels F16 para los controladores de bucle y la tecnica de MoE tail-skip, que descarta los expertos clasificados del sexto al octavo cuando su peso de enrutamiento es igual o inferior a 0,10, aportando un 4,5 % de velocidad de escritura adicional.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y la receta incluye plantilla Jinja (`--jinja`), lo que indica soporte de chat multi-turno.
- Razonamiento con modo de pensamiento: la receta menciona `--reasoning-budget 2048` para limitar el numero de tokens de razonamiento, lo que implica que el modelo base emplea etiquetas think y un presupuesto de pensamiento configurable.
- Contexto largo: la configuracion recomendada fija 49.152 tokens de ventana, con velocidad sostenida de 47,1 a 47,5 tokens/s a 44-45K tokens de contexto en la variante rapida.
- Uso como agente de codigo: el autor menciona explicitamente "coding agents" como caso de uso del parametro de presupuesto de razonamiento.
- Inferencia con llama.cpp: compatible con `llama-server`, incluyendo offloading selectivo por capas (`-ot`), KV cache cuantizada, flash attention y cache de expertos configurable.
- Idiomas: no disponible en la informacion proporcionada.
- Vision, audio y tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos de gama media: con 49K de contexto y 60-63 tokens/s de escritura en una RTX 4060, el modelo puede mantener conversaciones multi-turno largas sin salir de la maquina del usuario, lo que resulta adecuado para entornos con requisitos de privacidad.
- Agente de codigo en estaciones de trabajo sin GPU de datacenter: el autor documenta el uso con agentes de codigo y el parametro `--reasoning-budget 2048`, que acota el razonamiento a 2048 tokens para evitar respuestas excesivamente largas en bucles de agente.
- Analisis de documentos extensos: la ventana de 48K tokens y la velocidad de lectura de prompt de 747 tokens/s permiten procesar documentos de decenas de miles de tokens en tiempos de decenas de segundos.
- Prototipado e investigacion de tecnicas de cuantizacion: los tres ficheros con perplejidades medidas (7,8549, 7,8825 y 8,0370) y la receta de parcheo de llama.cpp sirven como banco de pruebas reproducible para estudiar el impacto de la cuantizacion selectiva en modelos MoE.
- Despliegue en entornos con VRAM limitada y RAM moderada: la configuracion con `--load-mode none` deja aproximadamente 6,9 GB de RAM libre, lo que permite ejecutar el modelo en equipos con 16 GB de RAM junto a otras aplicaciones.
- Evaluacion comparativa de ficheros GGUF: las instrucciones permiten alternar entre la variante rapida y la de mayor calidad cambiando solo el nombre del fichero y el tamano de la cache de expertos, util para medir el compromiso velocidad-calidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento publicados son de inferencia y perplejidad:

| Metrica | UD-IQ2_XXS-q4att-loopf16 | GSQ-RCO-Q2_K_XL-q4att-loopf16 | UD-IQ2_XXS-q6att-loopf16 |
|---|---|---|---|
| Tamano del fichero | 7,65 GiB (8,21 GB) | 9,00 GiB (9,67 GB) | 7,77 GiB (8,34 GB) |
| Velocidad de escritura (prompt corto) | 63,5 tokens/s (cache 1536 MiB); 60,6-62,4 tokens/s (cache 1300 MiB) | 57,6-58,9 tokens/s (cache 512-768 MiB) | no medido en b13075 |
| Velocidad a contexto largo | 47,1-47,5 tokens/s (44-45K) | 45,7 tokens/s (43,4K) | no medido |
| Lectura de prompt | 747 tokens/s | 700-720 tokens/s | no medido |
| Perplejidad (menor es mejor) | 8,0370 | 7,8549 | 7,8825 (build b12588, no comparable directamente) |

Condiciones de medida: RTX 4060 8 GB, Ryzen 5 5600X, 16 GB de RAM, Windows 11, contexto de 48K, llama.cpp `b13075-mix` de Unsloth con el parche del autor, tail-skip activo, KV cache de 4 bits y flash attention. El error estandar de la perplejidad es de aproximadamente +/-0,33 sobre 16 fragmentos de 512 tokens. Como referencia, el fichero original de Unsloth con ajustes por defecto de llama.cpp escribia a 20,4 tokens/s.

## Requisitos de hardware

- VRAM: 8 GB es el minimo practico para la variante rapida (7,65 GiB de pesos mas cache de expertos de 1300-1536 MiB y KV cache de 4 bits); la variante de mayor calidad (9,00 GiB) excede los 8 GB y requiere que parte de los pesos quede en RAM, con cache de expertos reducida a 512-768 MiB.
- GPU recomendadas: RTX 4060 8 GB (medida por el autor); cualquier GPU con 8 GB o mas de VRAM deberia funcionar, aunque no se han publicado medidas en otros modelos.
- CPU y RAM: Ryzen 5 5600X y 16 GB de RAM en la configuracion medida; con `--load-mode none` quedan unos 6,9 GB de RAM libre. Los expertos de las capas 0-5 y 18-23 se mantienen en RAM mediante `-ot`.
- Cabe en GPU de consumo: si, en GPUs de 8 GB como la RTX 4060. Es critico evitar que la VRAM desborde a la "shared GPU memory" de Windows: un desbordamiento de solo 64 MiB reduce la velocidad de escritura un 11-15 % y la lectura de prompt unas 3,5 veces.
- Opciones de despliegue: llama.cpp (build `b13075-mix-55ce265` de Unsloth con el parche del autor y `build.cmd`), mediante `llama-server`. No se documenta soporte para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 63,5 tokens/s de escritura y 747 tokens/s de lectura de prompt en el mejor caso; 47,1-47,5 tokens/s a 44-45K tokens de contexto. El tail-skip aporta un 4,5 % adicional y puede desactivarse con `LLAMA_MOE_TAIL_SKIP_THRESH=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Velocidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini UD-IQ2_XXS-q4att-loopf16 (este repo) | 26,07 mil millones (MoE) | 49.152 | 2 bits, atencion Q4_K, loop F16 | 63,5 tokens/s (RTX 4060) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini GSQ-RCO-Q2_K_XL-q4att-loopf16 (este repo) | 26,07 mil millones (MoE) | 49.152 | 2 bits, atencion Q4_K, loop F16 | 57,6-58,9 tokens/s (RTX 4060) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini UD-IQ2_XXS original (Unsloth) | 26,07 mil millones (MoE) | 49.152 | 2 bits | 20,4 tokens/s con ajustes por defecto (RTX 4060) | no disponible | Hugging Face |
| Inkling-2-Mini GSQ-RCO-Q2_K_XL original (ISTA-DASLab) | 26,07 mil millones (MoE) | 49.152 | 2 bits | no disponible | no disponible | Hugging Face |

No se dispone de informacion sobre otros modelos de tamano o categoria comparable para ampliar la comparativa.

## Limitaciones y advertencias

- La cuantizacion de 2 bits degrada la calidad: la perplejidad de 7,85-8,04 con error estandar de +/-0,33 debe interpretarse como una senal de que las respuestas pueden ser menos fiables que las del modelo base en tareas de razonamiento o codigo.
- La receta de inferencia depende de un parche no oficial de llama.cpp y de una build concreta (`b13075-mix-55ce265`); cambios de version pueden alterar el rendimiento o romper la configuracion.
- El rendimiento medido corresponde exclusivamente a una RTX 4060 8 GB con Windows 11; no hay datos en Linux, otras GPUs ni otros tamaños de contexto.
- El desbordamiento de VRAM a memoria compartida de Windows degrada drasticamente el rendimiento; es necesario vigilar el Administrador de tareas y ajustar `--moe-cache-mib`.
- El tail-skip descarta expertos con peso de enrutamiento bajo (0,10 o menos), lo que introduce una aproximacion adicional sobre la cuantizacion ya agresiva.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache 2.0 se declara tanto en el repositorio como en la model card, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de un uso comercial en produccion.
- El modelo no debe considerarse apto para tareas que exijan exactitud numerica o factual verificada sin validacion adicional, dado el nivel de compresion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xenecode/Inkling-2-Mini-GGUF-8GB-GPU
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de inferencia y parche: https://github.com/xenecodd/llm-inference-8gb-gpu
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/eyuphandurmus/
- Cuantizacion de referencia Unsloth UD-IQ2_XXS: no disponible como enlace directo en la informacion proporcionada
- Cuantizacion de referencia ISTA-DASLab GSQ-RCO-Q2_K_XL: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-Q2_K_XL
