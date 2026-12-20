# tensorninja2/muse-glimmer-1.5-30b-caveman-1

## Resumen

`muse-glimmer-1.5-30b-caveman-1` es un adaptador LoRA de prueba publicado por el usuario `tensorninja2` sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. Su unico proposito es verificar que el soporte de LoRA del runtime propietario NInfer-4090 funciona correctamente: fuerza al modelo a responder en un registro de "cavernicola con acento pirata", de forma deliberadamente exagerada, para que sea evidente cuando el adaptador se aplica y cuando no. El propio autor advierte que no debe usarse para trabajo real.

El adaptador tiene rango 16 y `alpha` 32, con sitios en las ocho proyecciones de cada una de las 52 capas del transformer (query, key, value, output gate y output de atencion; gate, up y down del MLP). Se empaqueta como fichero `.ninfer` de 209.715.200 bytes (unos 200 MiB) que se carga por peticion junto a los pesos base cuantizados a INT4, sin necesidad de fusionar pesos.

Su relevancia es acotada pero ilustrativa: demuestra el flujo completo de entrenamiento y despliegue de adaptadores sobre un modelo de 30B en una unica RTX 4090, con un coste medido de 1,10 a 1,38 ms por ronda de decodificacion (aproximadamente un 7%) y sin degradar la latencia de las peticiones al modelo base que comparten el mismo pool.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer denso (modelo base Muse Glimmer 1.5 30B) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 30B (dato nominal del ID) |
| Parametros activos | No aplica (modelo base denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base servido en INT4 con activaciones INT8 por token y KV global `fq4g32`; adaptador en precision nativa del runtime |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta ademas a la Muse Glimmer Usage Policy de Meta) |
| Formato de pesos | `.ninfer` (adaptador propietario de NInfer-4090); no es PEFT, Transformers ni GGUF |
| Rango LoRA | 16, `alpha` 32, plegado en la matriz `B` |
| Sitios adaptados | 8 por capa en 52 capas: q, k, v, output gate, output, MLP gate, up, down |
| Tamano del fichero | 209.715.200 bytes (~200 MiB) |
| SHA-256 | `4177a969cc9b98d9751c6a3b0c3afab169893c8c3afdceefa0950607942c013c` |
| Libreria | ninfer |
| Inferencia | No (marcado `inference: false` en la model card) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 30.000 millones de parametros. Los sitios LoRA cubren las ocho proyecciones lineales de cada una de las 52 capas: atencion (query, key, value, output gate y output) y MLP (gate, up y down). No se adaptan `embed_tokens`, `lm_head`, las normas, el asistente de decodificacion especulativa DFlash-2 ni el modulo de vision del modelo base.

El entrenamiento consistio en 120 pasos de 8 filas con rango 16 y `alpha` 32, sobre el corpus caveman-pirate de 1.093 filas empleado tambien en `qwen3.8-27b-caveman-1`, con `reasoning_effort` en nivel `low`. El modelo base permanecio congelado en su version INT4 servida, con activaciones INT8 por token y KV global `fq4g32`. La perdida de completado sobre 107 filas de validacion bajo de 3,102 a 1,592. La conversion del directorio PEFT a `.ninfer` se realizo con `tools/convert/muse_glimmer_1_5_30b/convert_lora.py`.

Como control de fidelidad, la divergencia KL media entre los logits del entrenador y los del runtime NInfer es de 0,037 nats con el adaptador, frente a 0,070 para los pesos base sin adaptar; la NLL servida baja de 3,103 a 1,597, en linea con la del entrenador. El runtime soporta carga de adaptadores por peticion con `--lora-dir` y `--lora-slots`, y permite mezclar en el mismo lote de decodificacion peticiones al modelo base y a distintos adaptadores. Con `--spec dflash`, el asistente DFlash-2 genera borradores a partir de los pesos base y las capas objetivo adaptadas los verifican.

## Capacidades

- Generacion de texto en registro "cavernicola con acento pirata", con respuestas breves y sin bloque de razonamiento.
- Cambio de estilo controlado por el nombre de modelo en la peticion (`muse-glimmer-1.5-30b-caveman-1`), lo que permite activar o desactivar el adaptador sin recargar el servidor.
- Exposicion mediante APIs compatibles con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Coexistencia en el mismo pool de adaptadores y del modelo base, con batching compartido.
- Decodificacion especulativa compatible con DFlash-2 (7 tokens de borrador), aunque con menor tasa de aceptacion.
- No se declaran capacidades adicionales de tool calling, agentes, vision o multilingueismo propias del adaptador; las del modelo base no estan documentadas en la informacion disponible.

## Casos de uso

- Prueba de integracion del soporte LoRA en NInfer-4090: sirve para verificar de extremo a extremo que un adaptador se carga, se enruta por nombre de modelo y produce logits distintos a los del base, con una senal visible e inequivoca en la salida.
- Validacion de batching mixto: permite comprobar que peticiones al modelo base y a un adaptador pueden compartirse en el mismo lote de decodificacion sin interferencias, midiendo el sobrecoste de 0,4 ms por ronda que el pool anadido impone al modelo base.
- Benchmark de latencia de adaptadores: con las cifras publicadas (1,10 a 1,38 ms adicionales por ronda en decodificacion plana y 1,19 a 3,33 ms con DFlash-2 y 7 borradores) se puede reproducir la curva de coste de un adaptador de rango 16 sobre una RTX 4090.
- Prueba de regresion de decodificacion especulativa: la caida de aceptacion de borradores del 27,0% al 11,3% convierte a este adaptador en un caso de prueba util para detectar cambios en el asistente DFlash-2 o en la verificacion de capas adaptadas.
- Demostracion de conversion PEFT a `.ninfer`: el flujo documentado (`convert_lora.py`, carga con `--lora-dir`, exposicion como modelo propio) sirve de plantilla reproducible para adaptadores reales sobre el mismo base.
- Evaluacion de cuantizacion INT4 con adaptadores: la comparacion KL entre entrenador y runtime (0,037 frente a 0,070 nats) es un metodo reutilizable para medir cuanto degrada la cuantizacion a un adaptador concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de entrenamiento y de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Perdida de completado en validacion (107 filas) | 3,102 (base) -> 1,592 (adaptador) |
| NLL servida en NInfer | 3,103 (base) -> 1,597 (adaptador) |
| KL media entrenador frente a NInfer | 0,037 nats (adaptador) / 0,070 nats (base) |
| Sobrecoste por ronda de decodificacion plana (1 a 8 carriles) | 1,10 a 1,38 ms (~7%) |
| Sobrecoste por ronda con DFlash-2 y 7 borradores | 1,19 a 3,33 ms |
| Coste del pool cargado para peticiones al base | ~0,4 ms por ronda |
| Aceptacion de borradores DFlash-2 (7 tokens) | 11,3% (adaptador) frente a 27,0% (base) |
| Aceleracion de DFlash-2 sobre decodificacion plana con adaptador | 1,46x |
| Ocupacion en dispositivo del adaptador | 199,88 MiB |

## Requisitos de hardware

- VRAM del adaptador: 199,88 MiB de slot en dispositivo, independiente de la cuantizacion del base.
- VRAM del modelo base: no disponible en la informacion proporcionada; el base se sirve en INT4 con activaciones INT8 por token y KV `fq4g32`, y el entorno de referencia es una unica RTX 4090.
- GPU objetivo: RTX 4090 (arquitectura sm89, segun el binario `build-sm89` de NInfer-4090). No se documenta soporte para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 4090, que es el hardware de referencia del proyecto.
- Despliegue: exclusivamente mediante NInfer-4090 (`ninfer-serve`), con `--kv-capacity auto`, `--spec dflash --draft-tokens 7`, `--lora-dir` y `--lora-slots`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: el adaptador anade 1,10 a 1,38 ms por ronda de decodificacion plana con 1 a 8 carriles y 1,19 a 3,33 ms con DFlash-2; el throughput absoluto no esta disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `muse-glimmer-1.5-30b-caveman-1` | Adaptador LoRA de estilo | Base 30B; adaptador ~200 MiB | No disponible | Apache-2.0 | `.ninfer` | Solo NInfer-4090; uso de prueba |
| `qwen3.8-27b-caveman-1` | Adaptador LoRA de estilo | Base 27B | No disponible | No disponible | No disponible | Mismo corpus de entrenamiento (1.093 filas), mismo autor |
| `meta-models/Muse-Glimmer-1.5-30B` | Modelo base denso | 30B | No disponible | Apache-2.0 + Usage Policy | No disponible | Base sin adaptar; registro y razonamiento normales |
| `tensorninja2/Muse-Glimmer-1.5-30B-NInfer` | Artefacto de inferencia | 30B en INT4 | No disponible | Apache-2.0 | `.ninfer` | Requisito previo para cargar el adaptador |

## Limitaciones y advertencias

- El autor declara explicitamente que es un adaptador de prueba sin uso real previsto; no hay precision de tarea establecida.
- El adaptador solo cambia el registro de la respuesta; no mejora razonamiento, codigo ni matematicas.
- La tasa de aceptacion de borradores DFlash-2 cae del 27,0% al 11,3%, porque el asistente no esta adaptado; el rendimiento con decodificacion especulativa se degrada respecto al base.
- No se adaptan `embed_tokens`, `lm_head`, las normas, el asistente DFlash-2 ni el modulo de vision, por lo que estos componentes mantienen el comportamiento del base.
- Dependencia total de NInfer-4090 y de una GPU sm89 (RTX 4090); el fichero `.ninfer` no es portable a PEFT, Transformers, GGUF ni a otros runtimes.
- El pool de adaptadores rechaza adaptadores convertidos para otro modelo, por lo que el directorio debe contener solo adaptadores de Muse Glimmer 1.5 30B.
- La licencia Apache-2.0 del adaptador no exime del cumplimiento de la Muse Glimmer Usage Policy de Meta, aplicable al modelo base.
- El modelo esta marcado con `inference: false` en la model card y registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Idiomas soportados y longitud de contexto no estan documentados, lo que impide garantizar comportamiento fuera del ingles ni con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/tensorninja2/muse-glimmer-1.5-30b-caveman-1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Base en INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Artefacto NInfer del base: https://huggingface.co/tensorninja2/Muse-Glimmer-1.5-30B-NInfer
- Adaptador hermano sobre Qwen: https://huggingface.co/tensorninja2/qwen3.8-27b-caveman-1
- Repositorio NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Muse Glimmer Usage Policy: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
