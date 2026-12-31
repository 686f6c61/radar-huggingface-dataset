# Trecto/Inkling-2-Mini-Unbound-v3.1-MiniPlus-R2-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3.1-MiniPlus-R2-GGUF es una cuantizacion GGUF de la comunidad del modelo nokeepai/Inkling-2-Mini-Unbound (version v3.1), un fine-tune sin censura ("abliterated") del modelo base thinkingmachines/Inkling-2-Mini. El modelo original emplea una arquitectura MoE con capas "looped" (loops en el bloque de mezcla de expertos), lo que plantea un reto particular a la hora de cuantizar sin degradar en exceso la calidad.

La cuantizacion la firma Trecto y sigue la receta "MiniPlus-R2", inspirada en el trabajo de IsValorum (APEX-I-MiniPlus), con un mapa de tipos por tensor calibrado mediante una matriz de importancia (imatrix) especifica para las capas looped de `inkling2`. El objetivo es reducir la divergencia KL respecto al checkpoint BF16 de referencia: segun los datos del autor de la receta, la KLD media baja de 0,0323 a 0,0221 (un 32 % menos) sobre el modelo base con wikitext-2.

Con alrededor de 26.000 millones de parametros totales y un archivo de 12,40 GiB en cuantizacion mixta (Q8_0 por defecto con overrides Q6_K, Q4_K e IQ4_NL), el modelo esta pensado para ejecutarse localmente con `llama-cpp` en hardware de consumo o semipro, y se distribuye bajo licencia Apache-2.0. Su relevancia actual radica en que combina un MoE de 26B con receta de cuantizacion afinada, permitiendo un despliegue local de una familia de modelos con capas recursivas de forma mucho mas fiable que con cuantizaciones estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas looped (familia Inkling-2) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta tipo MiniPlus-R2: Q8_0 por defecto, atención Q6_K, loop `ffn_gate_up_exps` (bloques 6..11) Q4_K, `ffn_down_exps` no-loop IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 12,40 GiB / 13.315.429.920 B) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts perteneciente a la familia thinkingmachines/Inkling-2-Mini, que incorpora capas "looped": bloques de mezcla de expertos que se reutilizan iterativamente (bloques 6..11 identificados en la receta). Esta estructura de bucle es la razon por la que las cuantizaciones estandar tienden a degradarse mas de lo habitual, y de ahi el enfasis en un tratamiento tensor a tensor distinto para las capas looped.

La cuantizacion se ha realizado desde el checkpoint `Inkling-2-Mini-Unbound-v3.1-BF16.gguf` (52.226.509.504 B, SHA-256 `faf1781adc3bf9f871bfce97685fd55ffe34d61e7f0201b4ea00b4bc9377406b`) con `llama-quantize` (commit `afe77e18f`, que incluye el fix de `inkling2` loop `#32704`/`19bc41dbb`) usando la matriz de importancia `ggml-org`/`inkling2-loop-calibration-v6` (1770 chunks) y el fichero de receta `types-R2.txt` (704 tensores). Respecto a la receta previa MiniPlus-V2.1, R2 cambia la atencion de Q4_K a Q6_K, los `ffn_gate_up_exps` looped de IQ3_XXS a Q4_K y los `ffn_down_exps` no-loop de Q5_0 a IQ4_NL, con un coste de +0,31 GiB.

El fine-tune intermedio (nokeepai/Inkling-2-Mini-Unbound) es una variante "uncensored/abliterated", es decir, se ha intervenido en el comportamiento de rechazo del modelo. No se han publicado detalles sobre el dataset de ese fine-tune, el numero de tokens de entrenamiento del modelo base, ni procesos de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag `conversational`).
- Instrucciones en formato chat con plantilla de conversacion (compatible con llama-cpp).
- Variante sin censura ("abliterated"), lo que reduce los rechazos ante peticiones que el modelo base filtraria.
- Arquitectura MoE con razonamiento recursivo interno mediante capas looped.
- Compatible con endpoints (tag `endpoints_compatible`), es decir, pensada para servidores de inferencia tipo OpenAI-compatible.
- Capacidades multilingues: no disponibles en la ficha.

## Casos de uso

- Desarrollo local y experimentacion con MoE de 26B: el archivo de 12,40 GiB cabe en una GPU de 16 GB con cuantizacion apropiada o se puede dividir entre GPU y CPU con `llama-cpp`, lo que permite evaluar un modelo grande sin infraestructura de cluster.
- Fine-tuning de segundo nivel sobre un modelo sin censura: al estar bajo Apache-2.0, es una base legalmente comoda para investigacion en alineacion, red-teaming o estudio de comportamientos de rechazo.
- Asistentes de escritorio offline: el modelo se ejecuta con Ollama o llama.cpp en un portatil con 24 GB de VRAM o con offload parcial, gestionando conversaciones multi-turno.
- Generacion creativa sin filtros editoriales: el "abliterate" reduce la probabilidad de respuestas plantilla de rechazo en escritura creativa y generacion de ficcion.
- Evaluacion de calidad de cuantizaciones: los datos de KLD y de acuerdo en el top-token (ver seccion de arquitectura) convierten al modelo en un punto de referencia para comparar recetas de cuantizacion sobre arquitecturas looped.
- Servidores privados tipo OpenAI: al ser `endpoints_compatible`, se puede exponer via `llama-server` para integrarlo en aplicaciones que ya consumen la API de OpenAI, con la comodidad de que la licencia Apache-2.0 permite su reempaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Unico dato cuantitativo publicado: sobre el modelo base thinkingmachines/Inkling-2-Mini, con wikitext-2 y 40×512 contra referencia Q8/Q6_K, la receta R2 reduce la KLD media a 0,0221 frente a 0,0323 de MiniPlus-V2.1 (32 % menos), y eleva el acuerdo en el top-token del 92,07 % al 93,55 %. El autor indica que esta metrica no se ha medido de forma separada sobre la variante Unbound v3.1.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 12,40 GiB; se recomienda margen para la cache KV y buffers, por lo que al menos 14-16 GB estan disponibles en inferencia pura.
- GPU recomendadas: H100/A100 de 80 GB (sobrada), L40S 48 GB, RTX 4090 24 GB (cabe con holgura), RTX 3090 24 GB, RTX 4080 16 GB (justa).
- Cabe en GPU de consumo: si en RTX 4090/3090 (24 GB) y con margen en GPUs de 16 GB si se reduce la ventana de contexto.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (importando el GGUF), cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles. Dependen del reparto GPU/CPU, del contexto y del numero de hilos. El formato GGUF mixto dificulta dar un unico valor; como orientacion, un 26B MoE con cuantizacion de ~4,7 bits por peso suele ser sensible al ancho de banda de la memoria, pero no hay datos publicados por este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Diferencias clave |
|---|---|---|---|---|---|
| Trecto MiniPlus-R2 (este) | 26,07 B | no disponible | GGUF (12,40 GiB) | apache-2.0 | Receta R2 con atencion Q6_K, loop Q4_K, IQ4_NL no-loop; KLD reducida un 32 % frente a MiniPlus-V2.1 en base Inkling-2-Mini |
| IsValorum APEX-I-MiniPlus-V2.1-GGUF | 26,07 B (mismo base) | no disponible | GGUF (12,09 GiB) | apache-2.0 | Misma familia; atencion Q4_K, loop IQ3_XXS; ligeramente menor (0,31 GiB) pero mayor KLD |
| nokeepai/Inkling-2-Mini-Unbound (BF16 original) | 26,07 B | no disponible | BF16 GGUF (52,23 GB) | apache-2.0 | Referencia de calidad; impractical para consumer GPU |
| thinkingmachines/Inkling-2-Mini (base) | ~26 B | no disponible | safetensors/GGUF | apache-2.0 | Sin abliterate; util para comparativas de comportamiento |

## Limitaciones y advertencias

- Sesgos: no hay evaluacion publicada de sesgos; la variante "abliterated" suele aumentar la probabilidad de generar contenido sensible o inapropiado, y conviene revisar los casos de uso legales y de producto antes de desplegarla.
- Alucinacion: como cualquier modelo de 26B sin benchmarks publicados, el riesgo de alucinacion no esta cuantificado; se recomienda validar con tareas de grounding antes de uso en produccion.
- Contexto: la longitud de contexto no se indica en la ficha; el limite real puede ser menor del que acepta el formato chat para conversaciones muy largas.
- Idiomas: no se especifican idiomas soportados; el comportamiento multilingue no esta garantizado.
- Licencia: Apache-2.0 permite uso comercial y modificacion, pero el modelo original y el fine-tune tambien declararon Apache-2.0, lo que mantiene la cadena compatible; pese a ello, el usuario asume la responsabilidad sobre el contenido generado por una variante sin censura.
- Receta de cuantizacion: los tensores looped se cuantizan a Q4_K, por lo que puede haber degradacion en tareas de razonamiento largo; se recomienda comparar contra el BF16 antes de fijar la version en produccion.
- Disponibilidad de hardware: con 12,40 GiB no cabe en GPUs de 8 GB; los usuarios con hardware pequeno deben recurrir a offload parcial, con la caida de velocidad correspondiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Trecto/Inkling-2-Mini-Unbound-v3.1-MiniPlus-R2-GGUF
- Modelo base del fine-tune (GGUF): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Fine-tune original: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base de thinkingmachines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Receta previa (APEX-I-MiniPlus-V2.1): https://huggingface.co/IsValorum/Inkling-2-Mini-Unbound-APEX-I-MiniPlus-V2.1-GGUF
- Perfil del autor en X: https://x.com/Trecto34
