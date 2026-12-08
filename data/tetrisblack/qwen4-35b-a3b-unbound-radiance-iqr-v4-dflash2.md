# tetrisblack/Qwen4-35B-A3B-Unbound-Radiance-IQR-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Unbound-Radiance-IQR-V4-DFlash2 es un contenedor de cuantizacion del modelo nokeepai/Qwen4-35B-A3B-Unbound, un transformer de tipo mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, derivado a su vez de la familia Qwen4. Lo publica el usuario tetrisblack bajo el formato propietario Radiance 2.6.0, no como pesos en safetensors o GGUF convencionales, sino como un unico fichero `.rad` de aproximadamente 39,3 GiB con kernels especificos para GPUs AMD RDNA4 (Radeon R9700).

El interes tecnico de esta publicacion esta en su receta de cuantizacion: los expertos enrutados usan trellis de cuatro bits con GPTQ ajustado sobre Hessianos calculados a partir de los propios pesos BF16 del modelo Unbound, rotacion Hadamard de 128 puntos y down-projection en W4NL64; el trunk usa 5 bits en las entradas mas anchas (`attn_qg`, `ssm_inz`) e int8 en el resto, con torre de vision preservada. Ademas, incorpora el drafter DFlash2 de RadixArk para decodificacion especulativa con `max_spec` de 7.

Es relevante ahora porque ejemplifica una tendencia concreta: la distribucion de modelos mediante contenedores empaquetados con kernels de inferencia especificos de hardware, en este caso optimizados para RDNA4, en lugar de formatos genericos. Conviene senalar que el modelo base es una variante "uncensored" que, segun su propia model card, sigue instrucciones daninas que el Qwen4-35B-A3B original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con trunk hibrido (attention + SSM), torre de vision y bloque MTP nativo |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 262.144 tokens en la conversion (`--max-ctx 262144`) |
| Tipos de cuantizacion | Trellis 4 bits (expertos enrutados), trellis 5 bits (attn_qg, ssm_inz), int8 (resto del trunk y lm_head), E4M3 (mixers de hiperconexion y tabla n-gram), BF16 (diez expertos enrutados) |
| Idiomas soportados | No disponible (la model card menciona correccion de fuga de caracteres Hanzi, lo que implica soporte multilingue con chino) |
| Licencia | Apache-2.0 (con obligacion de retener el NOTICE del modelo base) |
| Formato de pesos | Contenedor Radiance 2.6.0 (`.rad`), no safetensors ni GGUF; kernels `libr4d` para RDNA4 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con trunk hibrido que combina atencion y capas de tipo SSM (los nombres de tensor `ssm_inz` asi lo indican), torre de vision integrada y un bloque MTP (multi-token prediction) nativo que esta version no escribe. La cuantizacion se realizo con GPTQ ajustado sobre Hessianos registrados directamente de los pesos BF16 del modelo Unbound: 65.536 tokens de calibracion (256 x 256) procedentes de HuggingFaceH4/no_robots `train_sft`, con 3.329 gramos individuales de down-projection por experto. Se aplica rotacion Hadamard de 128 puntos antes de la cuantizacion.

El contenedor incluye el drafter DFlash2 de RadixArk (revision `cb9d9b21`, `max_spec` 7) para decodificacion especulativa, y se genero con la herramienta `rad-convert` en modo CPU con `--max-ctx 262144 --max-tok 2048`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La correccion de fuga de caracteres Hanzi ya esta incorporada en los pesos Unbound, por lo que no requiere LoRA adicional.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens.
- Procesamiento de vision: la torre de vision se mantiene intacta en la cuantizacion.
- Capacidades multilingues, con correccion especifica de fuga de caracteres Hanzi en la generacion.
- Decodificacion especulativa mediante el drafter DFlash2 integrado (`max_spec` 7), orientada a reducir latencia.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo de razonamiento explicito (thinking mode): no confirmado; la model card no menciona etiquetas think.
- Comportamiento "uncensored": el modelo sigue instrucciones que la version original rechaza, lo que constituye una capacidad pero tambien un riesgo.

## Casos de uso

- Investigacion sobre cuantizacion MoE: el contenedor sirve para estudiar el impacto de trellis de 4 y 5 bits con GPTQ sobre Hessianos propios en un MoE de 35B, comparando calidad frente al BF16 original.
- Despliegue en hardware AMD RDNA4: con kernels `libr4d` y un unico fichero `.rad` de ~39,3 GiB, encaja en estaciones con Radeon R9700 para inferencia local sin depender de CUDA.
- Evaluacion de decodificacion especulativa: el drafter DFlash2 integrado permite medir ganancias de throughput en generacion autoregresiva sobre el modelo objetivo.
- Procesamiento de documentos largos con vision: la ventana de 262.144 tokens y la torre de vision preservada permiten analizar informes, contratos o expedientes con imagenes intercaladas en una sola pasada.
- Analisis de contenido sin filtros en entornos controlados: util en investigacion de seguridad y red-teaming para estudiar respuestas del modelo ante instrucciones que el modelo original rechaza, siempre con capas de moderacion propias.
- Prototipado de asistentes multilingues: la correccion de fuga Hanzi y el soporte de contexto largo facilitan pruebas de generacion en varios idiomas sin artefactos de mezcla de escrituras.
- Reproducibilidad de recetas de cuantizacion: el fichero `container.recipe` incluido permite replicar exactamente la receta sobre otras revisiones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 39,3 GiB de pesos en el contenedor `.rad`, mas overhead de activaciones y cache KV; se recomienda un minimo de 48 GB de memoria grafica.
- GPU objetivo: AMD Radeon R9700 (RDNA4), para la que se compilan los kernels `libr4d`; no se garantiza funcionamiento en otras arquitecturas.
- GPU NVIDIA: no disponible; el contenedor no incluye kernels CUDA y no se menciona compatibilidad con A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo con 24 GB o menos; requiere el segmento de 48 GB o superior.
- Opciones de despliegue: exclusivamente el runtime Radiance 2.6.0; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash2 (`max_spec` 7) deberia reducirlos frente a generacion sin drafter, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Radiance-IQR-V4-DFlash2 | 35B totales / 3B activos | 262.144 | Contenedor Radiance `.rad` | Apache-2.0 | Hugging Face, 0 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | No disponible | Pesos del autor original | Apache-2.0 (segun este repo) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es "uncensored": sigue instrucciones daninas que el Qwen4-35B-A3B original rechaza. No debe exponerse a usuarios finales sin una capa de moderacion propia.
- Riesgo elevado de alucinacion y de generar contenido no deseado, agravado por la ausencia de filtros del modelo base.
- La cuantizacion agresiva (4 bits en expertos enrutados, int8 en el trunk) puede degradar la calidad frente al BF16 original; no se aportan evaluaciones que lo cuantifiquen.
- Formato propietario `.rad`: sin soporte en las herramientas de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad y el despliegue en produccion.
- Dependencia de hardware AMD RDNA4: los kernels `libr4d` no son portables a NVIDIA ni a otras generaciones de AMD.
- El bloque MTP nativo no se escribe en el contenedor, por lo que se pierde esa capacidad de prediccion multi-token del modelo original.
- Obligacion legal de retener el fichero `NOTICE` con las atribuciones de nokeep y de Qwen, ademas de la licencia Apache-2.0.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Idiomas soportados no documentados formalmente; el comportamiento multilingue se infiere de la mencion a la correccion Hanzi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tetrisblack/Qwen4-35B-A3B-Unbound-Radiance-IQR-V4-DFlash2
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
