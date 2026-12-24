# TheAiCollectiveART/Muse-Glimmer-1.5-30B-Anywhere

## Resumen
Muse-Glimmer-1.5-30B-Anywhere es una conversion cuantizada en formato FEQ (Framework, Engine & Quantized Packaging) del modelo base meta-models/Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicado por TheAiCollective.art. El objetivo es permitir la inferencia local de un transformer denso de 52 capas y aproximadamente 30.000 millones de parametros (59,55 GB en BF16) en equipos de consumo con 8 GiB de RAM, incluidas GPU de gama media, portatiles sobredimensionados y moviles mediante el runtime FEQ v4.6+ y Construct U v1.27+.

El empaquetado incluye dos niveles de calidad: el tier Fast con MLP en NVQ2F-68 (2,125 bits por peso) y peso total de aproximadamente 9,1 GiB, y el tier Quality/RVQ92 con MLP en RVQ92_sym10 (2,875 bits por peso) y aproximadamente 10,9 GiB. Las capas de atencion, el lm_head y los embeddings se mantienen en cuantizaciones de mayor precision (4 a 8 bits), lo que conserva la calidad en las componentes mas sensibles del modelo.

Es relevante porque demuestra que un modelo de 30B puede ejecutarse en CPU con pocos GB de memoria sin depender de GPUs de centro de datos, con SNR medidos por componente y licencia Apache-2.0 tanto para el modelo base como para el empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas |
| Parametros totales | No disponible explicitamente; el nombre indica 30B (59,55 GB en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FEQ: Q4_256_FWHT (4,0625 bpw), NVQ2F-68 (2,125 bpw, tier Fast), RVQ92_sym10 (2,875 bpw, tier Quality), Q8_row para embeddings, RMSNorms en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo base y empaquetado FEQ) |
| Formato de pesos | FEQ (codebooks propietarios del runtime FEQ); pesos empaquetados no en safetensors/GGUF estandar |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 52 capas con dimension de ocultos de 6656 y vocabulario de 202.048 tokens, segun las dimensiones de `embed_tokens` y `lm_head` indicadas en la model card. El modelo original ocupa 59,55 GB en BF16, lo que corresponde a un modelo de aproximadamente 30.000 millones de parametros. No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens, las tecnicas de alineacion (RLHF, DPO) ni innovaciones arquitectonicas del modelo base en los datos disponibles.

La contribucion de este repositorio es el empaquetado cuantizado en FEQ, que segmenta el modelo por componentes con precisiones distintas segun su sensibilidad. Las capas de atencion (`q/k/v/gate/o`) y el `lm_head` usan Q4_256_FWHT con 130 bytes por cada 256 pesos (4,0625 bpw) y SNR medidos de 17,979 dB y 18,008 dB respectivamente. El MLP (`gate/up/down`) se degrada a 2,125 bpw en el tier Fast (SNR 10,466 dB) o a 2,875 bpw en el tier Quality (SNR 13,72 dB). Los embeddings usan Q8_row con 8 bpw y se transmiten por streaming con `pread` para no cargar los 1,25 GiB completos en memoria. Los RMSNorms se almacenan en FP32 con precision exacta. La conversacion no indica si las SNR se midieron contra la salida del modelo original en tokens o en logits.

## Capacidades
- Generacion de texto autoregresiva mediante un transformer denso de 52 capas y vocabulario de 202.048 tokens.
- Inferencia en CPU y en equipos con 8 GiB de memoria mediante el runtime FEQ y Construct U.
- Dos niveles de calidad de cuantizacion intercambiables sin reentrenar el modelo.
- Capacidad de ejecucion sobre portatiles, sobremesas y telefonos moviles segundo la model card.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en los datos disponibles.
- No se documentan capacidades multilingues concretas.

## Casos de uso
- Asistentes de escritorio en portatiles con 8 GiB de RAM: el tier Fast (~9,1 GiB de pesos, aunque con streaming de embeddings y gestion por capas puede operar en maquinas con menos de 10 GiB) permite ejecutar un modelo de 30B en local sin GPU dedicada, algo impracticable con BF16.
- Prototipado offline en entornos sin conectividad ni acceso a APIs: el modelo se distribuye con runtime FEQ, por lo que un investigador puede hacer experimentos de generacion de texto sin salida a internet.
- Aplicaciones embebidas en dispositivos moviles o de borde: la model card indica soporte para telefonos moviles, util para interfaces de texto en aplicaciones offline con latencia tolerable.
- Evaluacion academica de tecnicas de cuantizacion agresiva: el repositorio publica SNR medidos por componente (17,9 dB atencion, 10,5 a 13,7 dB MLP), lo que permite reproducir y comparar esquemas de cuantizacion extrema por debajo de 3 bpw.
- Servidores de baja concurrencia en Raspberry Pi o mini-PC: con `feq serve` se expone una API HTTP local para integrar en pipelines internos de generacion de texto.
- Demostraciones y talleres de IA open source sin presupuesto de GPU: permite mostrar en vivo un modelo de 30B en hardware de consumo y comparar visualmente ambos tiers (Fast frente a Quality).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta medidas de reconstruccion por componente (SNR medio), que se resumen a continuacion y no son benchmarks de calidad de tarea:

| Componente | Formato | bits/peso | Tamano | SNR medio |
|---|---|---|---|---|
| Atencion (q/k/v/gate/o), 52 capas | Q4_256_FWHT | 4,0625 bpw | 2,10 GiB | 17,979 dB |
| MLP, 52 capas, tier Fast | NVQ2F-68 | 2,125 bpw | 5,13 GiB | 10,466 dB |
| MLP, 52 capas, tier Quality | RVQ92_sym10 | 2,875 bpw | 6,94 GiB | 13,72 dB |
| lm_head [202048, 6656] | Q4_256_FWHT | 4,0625 bpw | 0,64 GiB | 18,008 dB |
| embed_tokens [202048, 6656] | Q8_row (streaming) | 8,0 bpw | 1,25 GiB | Exactiv |
| RMSNorms | FP32 | 32 bpw | 5,3 MiB | Exacto |

## Requisitos de hardware
- Tamano en disco: aproximadamente 9,1 GiB para el tier Fast NVQ2F-68 y aproximadamente 10,9 GiB para el tier Quality RVQ92_sym10 (mas 1,25 GiB de embeddings que se transmiten en streaming).
- Memoria de trabajo: la model card indica ejecucion en portatiles, sobremesas y telefonos con 8 GiB, apoyandose en el streaming de `embed_tokens` y del runtime FEQ v4.6+ / Construct U v1.27+. No se detalla la RAM pico exacta.
- GPU recomendadas: no se indica ninguna en concreto; el foco del empaquetado es CPU y hardware de consumo.
- Compatibilidad con GPU de consumo: no se documenta soporte descentralizado o Altas capacidades en RTX 4090, A100 ni H100; la ejecucion descrita es mediante runtime FEQ, no vLLM ni llama.cpp.
- Opciones de despliegue: FEQ (https://github.com/DannyB-bit/Framework-Engine-Quantized) con los comandos `feq download` y `feq serve`, y Construct U v1.27+. No se menciona compatibilidad con Ollama, TGI, llama.cpp ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. En la informacion proporcionada no se mencionan modelos comparables de la misma categoria, y no se dispone de datos de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias
- Riesgo de degradacion de calidad por cuantizacion extrema: el tier Fast usa 2,125 bpw con SNR de 10,466 dB en MLP (equivalente a una relacion de ~10 veces mayor energia de senal que de error, muy inferior a los 17,9 dB de atencion), lo que puede producir artefactos en tareas sensibles.
- No hay benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) que validen calidad frente al modelo base.
- El runtime es propio (FEQ, Construct U) y el formato de pesos no es safetensors ni GGUF, por lo que no es compatible con la mayoria de herramientas del ecosistema de inferencia. Pese a estar descrito como CPU-inference, no se documenta soporte para llama.cpp ni Ollama.
- No se han documentado sesgos, idiomas soportados, longitud de contexto ni protocolos de seguridad; los usuarios no pueden evaluar los riesgos de alucinacion o sesgo con datos
- La licencia Apache-2.0 permite uso comercial y modicacion con atribucion, pero exige mantener `LICENSE` y `NOTICE` con las atribuciones a Meta Superintelligence Labs y TheAiCollective.art; es necesario verificarla por el usuario en produccion.
- La conversión es una publicacion de un tercero (TheAiCollective.art) sobre un modelo base de Meta Superintelligence Labs, sin validacion publica ni custodia independiente de los pesos cuantizados.
- El numero de descargas y likes es 0 en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/TheAiCollectiveART/Muse-Glimmer-1.5-30B-Anywhere
- Proyecto TheAiCollective.art: https://TheAiCollective.art
- Runtime FEQ en GitHub: https://github.com/DannyB-bit/Framework-Engine-Quantized
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado como `meta-models/Muse-Glimmer-1.5-30B`, no se verifica su existencia en los datos disponibles)
- No se dispone de otros enlaces a papers, blogs, demos o repositorios en la informacion proporcionada.
