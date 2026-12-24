# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Qwen/Qwen3-1.7B publicada por Xylolabs, preparada especificamente para ejecutarse en aceleradores de Tenstorrent mediante la pila de software tt-metal/ttnn y el runtime tensix-runner. En lugar de emplear cuantizacion entera convencional, los pesos se almacenan como tiles de bloque en formato de coma flotante de bloque (bfloat4_b y bfloat8_b), lo que permite explotar el hardware Tensix de los chips Blackhole.

El modelo mantiene la arquitectura del Qwen3-1.7B original: un transformer causal denso de 1.700 millones de parametros totales (1.400 millones sin contar embeddings), 28 capas, atencion con GQA (16 cabezas de consulta y 8 de clave/valor) y una ventana de contexto de 32.768 tokens. Xylolabs ofrece dos empaquetados: bfp4-packed (2,402 GB comprimidos) y bfp8-packed (2,758 GB), ambos con distintos compromisos entre fidelidad numerica y velocidad.

Es relevante porque demuestra la viabilidad de ejecutar modelos generativos modernos en hardware que no es GPU convencional, con cifras de rendimiento publicadas sobre TT-QuietBox 2 (Blackhole p300c) y con perdida de calidad medida frente a la version BF16 mediante divergencia KL. El ID del modelo no debe usarse para inferir requisitos de VRAM ni el tamano real de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA 16 Q / 8 KV, 28 capas |
| Parametros totales | 1.7B en el modelo base; no disponible el recuento efectivo tras la cuantizacion |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | bfloat4_b (MLP gate y up) y bfloat8_b (atencion y MLP down) en bfp4-packed; bfloat8_b en atencion y MLP en bfp8-packed; tensores restantes en BF16; tiles Tensix empaquetados |
| Idiomas soportados | en, ko (segun metadatos del repo); el modelo base Qwen3 declara soporte de mas de 100 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (carpetas bfp4-packed/ y bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B: un transformer causal denso con 28 capas y atencion de grupo de consultas (16 cabezas Q y 8 KV), disenado para alternar entre modo de razonamiento y modo directo dentro de un mismo modelo. Sobre esas capacidades originales el autor aplica un proceso de cuantizacion a formatos de bloque compatibles con el hardware Tensix de Tenstorrent, generando dos variantes independientes por carpeta.

En bfp4-packed/ los tensores de gate y up del MLP se cuantizan a bfloat4_b y los de atencion y down del MLP a bfloat8_b, con el resto en BF16; su divergencia KL media respecto a BF16 es 0,04263, medida sobre 16.240 posiciones en ingles y coreano. En bfp8-packed/ la atencion y el MLP completos usan bfloat8_b y el resto BF16, con una KL media de 0,0016. No se detalla en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento del modelo base, ni si se aplico RLHF o DPO especifico en esta cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con hasta 32.768 tokens de contexto.
- Razonamiento con modo de pensamiento y modo directo conmutables en el mismo modelo (etiquetas think en la model card del Qwen3 original).
- Generacion de codigo, matematicas y razonamiento logico-comunes mejorada respecto a Qwen2.5 Instruct en el modelo base.
- Soporte de tool calling y function calling, con integracion de herramientas externas en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Instrucciones multilingues y traduccion en el modelo base (mas de 100 idiomas); en este repo los metadatos limitan a en y ko por la evaluacion de fidelidad.
- Ejecucion sobre hardware Tenstorrent (Blackhole p300c) mediante tensix-runner y tt-metal/ttnn.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de 32.768 tokens, adecuado para hilos largos con historial de pedidos o incidencias.
- Generacion de codigo asistida en entornos con NPU: al soportar tool calling, puede integrarse en pipelines de revision o autocompletado donde no se dispone de GPU NVIDIA pero si de aceleradores Tenstorrent.
- Despliegue en edge o centros de datos con aceleradores Tenstorrent: el empaquetado bfp4 permite ejecutar el modelo en un unico chip Blackhole con 68,3 W de consumo medido y 197,30 tok/s de decodificacion sostenida (tt-quietbox 2, batch 1).
- Clasificacion y extraccion de informacion en documentos: con contexto de 32.768 tokens puede procesar informes extensos y devolver estructuras JSON mediante function calling.
- Razonamiento matematico de apoyo en tutoria o generacion de ejercicios, habilitando el modo de pensamiento cuando se requiere precision y el modo directo para respuestas rapidas.
- Asistentes bilingues en y coreano en produccion, aprovechando la evaluacion de fidelidad realizada sobre posiciones en ambos idiomas y el soporte multilingue del modelo base.
- Prototipado de agentes con herramientas: el modelo puede encadenar llamadas a APIs externas en tareas de varios pasos.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), p300c a 180 W TDP, batch 1, decodificacion con traza, MTP desactivado, ttnn 0.83.0:

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 10.049,47 | 178,04 | 140,94 | 197,30 | 68,3 | 0,346 |
| bfp4-packed/ | 2 | 10.015,56 | 230,64 | 187,95 | 254,79 | 110,5 | 0,433 |
| bfp4-packed/ | 4 | 7.752,57 | 206,49 | 170,13 | 223,03 | 184,7 | 0,828 |
| bfp8-packed/ | 1 | 6.411,89 | 158,44 | 131,13 | 172,67 | 69,6 | 0,403 |
| bfp8-packed/ | 2 | 10.051,21 | 217,54 | 177,83 | 237,90 | 119,7 | 0,503 |
| bfp8-packed/ | 4 | 9.880,00 | 192,74 | 166,15 | 227,79 | 194,1 | 0,852 |

Fidelidad: la decodificacion greedy coincide con Transformers en 32/32 posiciones en las filas 2c/4c y bfp4 1c, y 31+1/32 en bfp8 1c, con una PCC minima de capa de 0,999947. KL media frente a BF16: 0,04263 para bfp4-packed (16.240 posiciones en ingles y coreano) y 0,0016 para bfp8-packed.

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole, concretamente p300c (180 W TDP) en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- Tamano en disco: 2,402 GB comprimidos para bfp4-packed y 2,758 GB para bfp8-packed.
- No cabe en GPU convencional: los pesos estan en formato de tiles Tensix empaquetados y requieren el runtime tensix-runner o la descompresion previa a BF16 mediante `tensix_bfp.packed unpack`.
- Despliegue: tensix-runner v0.2.0 o superior, con tt-metal/ttnn 0.83.0 documentado.
- Rendimiento observado: hasta 254,79 tok/s de decodificacion sostenida con bfp4 y 2 chips; el pico de prefill es de 10.051 tok/s en pp512 con bfp4 y 1 chip.
- Eficiencia energetica: 0,346 J/tok con bfp4 en 1 chip, el valor mas bajo de la tabla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion objetivo | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4 | 1.7B (base) | 32.768 | bfloat4_b / bfloat8_b Tensix | Tenstorrent Blackhole | apache-2.0 |
| Qwen/Qwen3-1.7B | 1.7B | 32.768 | BF16 original | GPU / CPU | apache-2.0 |
| Qwen3-1.7B en GGUF (generico) | 1.7B | 32.768 | Q4_K_M y otras | CPU / GPU / Apple Silicon | apache-2.0 |

La comparativa con cuantizaciones GGUF convencionales no esta documentada en la informacion disponible; se incluye por ser la alternativa natural, pero no hay datos de rendimiento equiparables publicados en este repo.

## Limitaciones y advertencias

- Este repo no es ejecutable en GPU ni CPU convencionales: los pesos son tiles Tensix empaquetados y requieren hardware Tenstorrent o la descompresion a BF16.
- La variante bfp4-packed reduce fidelidad numerica (KL media de 0,04263 frente a 0,0016 de bfp8-packed); en tareas sensibles al detalle numerico o de codigo conviene validar con bfp8.
- El modelo base escribe etiquetas think en modo razonamiento; en produccion debe gestionarse la temperatura y los parametros de muestreo recomendados por Qwen para evitar repeticiones sin fin.
- Riesgo de alucinacion propio de un modelo de 1.7B; no debe usarse como fuente de verdad en dominios sensibles sin verificacion externa.
- La evaluacion de fidelidad se hizo sobre ingles y coreano; el rendimiento en otros idiomas del modelo base no esta verificado para estas cuantizaciones.
- Licencia Apache 2.0 heredada del modelo base, con cambios documentados en NOTICE; el autor se declara proyecto comunitario independiente, no afiliado a Tenstorrent.
- Aviso sobre el recuento de parametros: es una cifra del modelo base sin verificar; no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de Qwen3 (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
