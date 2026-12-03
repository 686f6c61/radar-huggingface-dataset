# QuaintDrawer/Inkling-2-Mini-Unbound-v3.1-IQ4_XS-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3.1-IQ4_XS-GGUF es una cuantizacion GGUF en formato IQ4_XS del modelo nokeepai/Inkling-2-Mini-Unbound v3.1, que a su vez es un fine-tune del modelo base Inkling 2 Mini de Thinking Machines. El autor de esta cuantizacion es QuaintDrawer, que publica el archivo como reemplazo directo del IQ4_XS de bartowski, con el mismo layout de tensores y el mismo uso de memoria. El modelo base tiene aproximadamente 26.070 millones de parametros y una arquitectura de tipo MoE con bloques looped (segun se deduce de las referencias a "looped blocks' experts" en la model card).

El problema que resuelve esta publicacion es concreto: el repositorio oficial de GGUF de Unbound solo ofrecia Q4_K_M (17,8 GB) e IQ3_M (13,3 GB), sin un punto intermedio. Este archivo, de 15,09 GB, se situa entre ambos y permite ejecutar el modelo en una GPU de 8 GB de VRAM junto con 16 GB de RAM del sistema, colocando los expertos de los bloques looped en la GPU.

La relevancia actual del modelo radica en su naturaleza "abliterated" y "uncensored", orientada a usos donde los rechazos del modelo base resultan un obstaculo, y en su soporte de razonamiento con esfuerzo configurable mediante el parametro `reasoning_effort` de la plantilla de chat. La licencia es Apache-2.0, lo que facilita el uso comercial. El pipeline declarado es image-text-to-text, aunque este archivo GGUF concreto es solo texto: para entrada de imagen hay que anadir el proyector multimodal `mmproj-Inkling-2-Mini-Q8_0.gguf` del repositorio GGUF de Unbound.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloques looped (detalles completos no disponibles; inferido de la model card) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (este archivo); el repositorio oficial ofrece Q4_K_M e IQ3_M; el modelo base permite otras cuantizaciones GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors y BF16 GGUF |

Detalle de la mezcla de cuantizacion de este archivo:

| Tensores | Tipo |
|---|---|
| `ffn_gate_up_exps` | IQ4_XS |
| `ffn_down_exps` | IQ4_NL |
| `attn_q/k/v/output/gate/rel`, `token_embd`, `output` | Q8_0 |
| `attn_sink_proj`, `attn_k_conv_proj`, `attn_v_conv_proj`, normas, etc. | F32 |

## Arquitectura y entrenamiento

La arquitectura del modelo base Inkling 2 Mini no se detalla en la informacion proporcionada mas alla de las referencias a "looped blocks' experts", lo que sugiere una variante de mezcla de expertos con bloques recurrentes o repetidos. Los tensores presentes en el GGUF (`attn_sink_proj`, `attn_k_conv_proj`, `attn_v_conv_proj`, `attn_rel`, `attn_gate`) indican mecanismos de atencion con proyecciones convolucionales de clave y valor, un proyector de sink de atencion y compuertas de atencion, lo que apunta a una atencion hibrida o lineal con componentes convolucionales, no a un transformer clasico de atencion cuadratica pura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

El fine-tune Unbound v3.1 aplica dos adaptadores LoRA sobre el modelo original (segun la model card, "the same two adapters applied as runtime LoRAs to the original IQ4_XS gave 3.022" de perplejidad), orientados a eliminar el comportamiento de rechazo (abliteration) y a reforzar el razonamiento con esfuerzo configurable. La cuantizacion se realizo con `llama-quantize` en el commit `8e23278c7` de llama.cpp, usando la imatrix de bartowski (calibracion v6, 1770 fragmentos) calculada sobre el Inkling 2 Mini original, y respetando el layout de tensores del IQ4_XS de bartowski para que sea un reemplazo directo.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` en la plantilla de chat (valores como `medium`), que ajusta el numero de tokens de razonamiento empleados.
- Razonamiento aritmetico multi-paso: en la prueba del autor, con 3 semillas y esfuerzo medio, respondio correctamente 3 de 3 preguntas usando 202 tokens por respuesta de media.
- Capacidad multimodal de imagen a texto en el modelo base, disponible en este archivo solo si se anade el proyector `mmproj-Inkling-2-Mini-Q8_0.gguf`.
- Comportamiento "uncensored" y "abliterated": no aplica los rechazos tipicos del modelo alineado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al razonamiento interno con esfuerzo configurable; no se documentan capacidades de agente.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en equipos modestos: gracias a sus 15,09 GB y a la colocacion de los expertos de los bloques looped en la GPU, se puede ejecutar en una GPU de 8 GB con 16 GB de RAM del sistema, lo que permite desplegar un modelo de 26 mil millones de parametros en hardware de consumo.
- Sustitucion directa del IQ4_XS de bartowski: al compartir layout de tensores, tamano y uso de memoria, sirve para cambiar de cuantizacion sin modificar configuracion de llama.cpp ni scripts de despliegue.
- Razonamiento aritmetico y logico con coste controlado: el parametro `reasoning_effort` permite reducir el numero de tokens de razonamiento (202 frente a 373 en la prueba del autor) manteniendo la precision, util en pipelines donde el coste por consulta importa.
- Experimentacion con modelos sin censura: para investigacion sobre comportamiento de modelos abliterated, evaluacion de sesgos y estudios de alineacion, donde se necesita un modelo que no rechace peticiones.
- Prototipado de asistentes conversacionales: el pipeline declarado es conversational y el modelo soporta conversaciones multi-turno, adecuado para demos y pruebas de concepto en local.
- Procesamiento de imagenes en local: anadiendo el proyector multimodal Q8_0 del repositorio de Unbound, se habilita la entrada de imagen para tareas de descripcion o extraccion de informacion, con el mismo presupuesto de memoria del archivo de texto.
- Evaluacion comparativa de cuantizaciones: al estar publicado con perplexity medida (3,031 frente a 2,880 del IQ4_XS original), sirve como referencia para estudiar el impacto de la cuantizacion y del fine-tune en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye comprobaciones rapidas que no son benchmarks:

| Prueba | Este archivo (IQ4_XS Unbound v3.1) | IQ4_XS Inkling 2 Mini original (bartowski) |
|---|---|---|
| Perplejidad (llama-perplexity, 12 x 512 tokens de documentacion de llama.cpp) | 3,031 | 2,880 |
| Tokens por respuesta en aritmetica multi-paso (3 semillas, esfuerzo medio) | 202 | 373 |
| Aciertos en aritmetica multi-paso | 3/3 | 3/3 |
| Velocidad | Similar (0,1 T/s menos, atribuido a ruido) | Referencia |

La diferencia de perplejidad (3,031 frente a 2,880) se atribuye al fine-tune: aplicar los mismos dos adaptadores como LoRA en tiempo de ejecucion sobre el IQ4_XS original dio 3,022, un valor coherente con el observado.

## Requisitos de hardware

- VRAM estimada: 8 GB de VRAM con 16 GB de RAM del sistema, colocando los expertos de los bloques looped en la GPU (segun el autor).
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una GPU de 8 GB. Por el tamano del archivo, una RTX 3060 Ti, RTX 4060 Ti de 8 GB o superior seria suficiente en el papel, aunque no se confirma en la informacion.
- Cabe en GPU de consumo: si, en GPU de 8 GB con el esquema de offload descrito.
- Opciones de despliegue: llama.cpp (requiere una build con soporte de Inkling 2; el autor uso un fork y recomienda la version mas reciente por velocidad). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que la velocidad es practicamente identica al IQ4_XS de Inkling 2 Mini (0,1 T/s menos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este archivo (Inkling-2-Mini-Unbound v3.1 IQ4_XS) | 26,07 mil millones | no disponible | IQ4_XS | 15,09 GB | Apache-2.0 | Uncensored, razonamiento con esfuerzo configurable |
| Inkling-2-Mini-Unbound Q4_K_M (repo oficial) | 26,07 mil millones | no disponible | Q4_K_M | 17,8 GB | Apache-2.0 | Misma familia, mayor tamano |
| Inkling-2-Mini-Unbound IQ3_M (repo oficial) | 26,07 mil millones | no disponible | IQ3_M | 13,3 GB | Apache-2.0 | Misma familia, menor tamano y probablemente menor calidad |
| Inkling 2 Mini IQ4_XS (bartowski) | 26,07 mil millones | no disponible | IQ4_XS | mismo tamano | Apache-2.0 | Modelo original sin abliteration; perplejidad 2,880 |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored y abliterated: no aplica los rechazos del modelo alineado, por lo que puede generar contenido inapropiado, danino o ilegal. El autor declara que la responsabilidad de uso recae en el usuario.
- La model card de Unbound describe las limitaciones del proceso de abliteration; no se reproducen aqui por no estar incluidas en la informacion proporcionada.
- Perplejidad superior al modelo original (3,031 frente a 2,880), lo que indica una degradacion medible de la calidad del lenguaje tras el fine-tune y la cuantizacion.
- Este archivo es solo texto: sin el proyector `mmproj-Inkling-2-Mini-Q8_0.gguf` no procesa imagenes, pese a que el pipeline declarado sea image-text-to-text.
- Requiere una build de llama.cpp con soporte de Inkling 2; versiones antiguas pueden no cargar el modelo o hacerlo con menor rendimiento.
- El razonamiento con esfuerzo configurable depende de pasar `reasoning_effort` en `--chat-template-kwargs`; sin esa configuracion el comportamiento puede diferir del documentado.
- Idiomas soportados no documentados: no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin consultar la model card de Unbound.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable en un modelo de 26 mil millones de parametros cuantizado a 4 bits.
- Licencia Apache-2.0 permite uso comercial, pero el caracter uncensored puede implicar obligaciones legales adicionales segun la jurisdiccion y el uso previsto.

## Enlaces

- Repositorio de este archivo: https://huggingface.co/QuaintDrawer/Inkling-2-Mini-Unbound-v3.1-IQ4_XS-GGUF
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio GGUF de Unbound (incluye el proyector multimodal): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion IQ4_XS de referencia de bartowski: https://huggingface.co/bartowski/Inkling-2-Mini-GGUF
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
