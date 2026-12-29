# tensorwire/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-int5k32

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-int5k32 es una version cuantizada a 5 bits del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, realizada por Tensorwire y publicada en Hugging Face bajo la licencia OpenMDW-1.1. Se trata de un modelo de generacion de texto conversacional con arquitectura `nemotron_h`, que combina capas Mamba con atencion y una estructura de mezcla de expertos (MoE), segun se desprende del nombre del modelo (30B de parametros totales y aproximadamente 3B activos, dato inferido del nombre pero no verificado en la informacion proporcionada).

La relevancia de esta ficha radica en que no se trata de un modelo original, sino de una reformateo y cuantizacion con un formato de pesos propietario (`int5k32`) y una disposicion de archivos por capas (52 ficheros `L00000.safetensors` a `L00051.safetensors` mas `skeleton.safetensors`) que solo puede cargar el motor Tensorwire. Ni `transformers` ni `vLLM` pueden cargar esta disposicion como modelo, por lo que su uso esta restringido a ese ecosistema concreto.

El repositorio ocupa 22,72 GB, con 6.028 tensores en formato int5k32 (21,55 GB), 77 tensores en F16 (0,70 GB) y 138 en F32 (menos de 0,01 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, con capas Mamba y atencion; mezcla de expertos segun el nombre del modelo) |
| Parametros totales | no disponible (el nombre indica 30B, dato no verificado) |
| Parametros activos | no disponible (el nombre indica A3B, dato no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso, bloques de 32 con escala y minimo de 6 bits, grupos de 256 con dos factores FP16); F16 para embeddings, normas y bias del router; F32 para seis tensores pequenos de cada capa Mamba |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors con disposicion propia de Tensorwire (un fichero por capa, 52 capas, mas skeleton.safetensors); no compatible con GGUF ni con la carga estandar de transformers o vLLM |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, de NVIDIA, en revision `a9904d24bcc1d289a1950fa9d2b978c47cf903b9`. La arquitectura declarada es `nemotron_h`, que en esta familia combina capas de espacio de estados (Mamba) con capas de atencion y una mezcla de expertos; la model card del repositorio cuantizado no detalla la composicion exacta de capas, el numero de tokens de entrenamiento, el dataset ni si hubo etapas de RLHF o DPO.

La intervencion de Tensorwire consiste en cuantizar a `int5k32` las capas lineales, los expertos, el router y la cabeza de salida; convertir a FP16 los tensores que estaban en BF16 (lo que provoca perdida de bits en valores muy pequenos); reducir el bias del router (`e_score_correction_bias`) de FP32 a FP16; reorganizar los tensores en un fichero por capa; y eliminar las capas draft del original (`mtp.layers.*`, 270 tensores). El `config.json` es el de NVIDIA y sigue declarando esas capas en `num_nextn_predict_layers`, por lo que existe una discrepancia entre configuracion y pesos presentes.

El formato `int5k32` replica la estructura de bloques de Q5_K de llama.cpp (grupos de 256 pesos divididos en 8 bloques de 32, cada peso en 5 bits, cada bloque con escala y minimo de 6 bits, y cada grupo con dos factores FP16), pero con un orden de bytes propio de Tensorwire.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`) y el tag `conversational`.
- Incluye `chat_template.jinja`, `tokenizer.json` y `generation_config.json` del modelo original, por lo que conserva la plantilla de chat de NVIDIA.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para esta variante.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible en la informacion proporcionada.
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de cuantizacion: cargar el modelo en el motor Tensorwire y comparar sus respuestas frente al BF16 original para medir la degradacion introducida por los 5,5 bits por peso y por el truncado a FP16 de los tensores auxiliares.
- Despliegue en entornos con VRAM limitada: el conjunto de 22,72 GB permite cargar el modelo en GPUs de 24 GB o en configuraciones de 32 GB, algo inviable con los pesos BF16 originales, siempre que la aplicacion pueda usar el motor Tensorwire.
- Generacion de texto conversacional autoalojada: con la plantilla de chat del original, puede servir como backend de un asistente interno en despliegues on-premise que no admitan dependencias de `transformers` o `vLLM`.
- Integracion en pipelines de inferencia propios: al estar los tensores divididos por capa, el motor puede precargar o descargar capas individuales, lo que facilita estrategias de offload a CPU o de carga progresiva.
- Verificacion de integridad en distribucion: el repositorio incluye `MANIFEST.md5` y `chain-freeze.json` con el formato, origen y forma de cada tensor, utiles para auditar copias en espejos internos antes de desplegar.
- Estudio de formatos de cuantizacion: los detalles de `int5k32` (bloques de 32, grupos de 256, escala y minimo de 6 bits, factores FP16) sirven como referencia para investigar el impacto de cuantizaciones sub-8 bits en modelos hibridos Mamba/MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante cuantizada. La propia model card advierte de que las puntuaciones del modelo original corresponden a los pesos originales ejecutados con el software de NVIDIA y no a esta version.

## Requisitos de hardware

- Almacenamiento: 22,72 GB de ficheros de modelo, mas espacio para el runtime del motor Tensorwire y la cache del tokenizador.
- VRAM estimada para inferencia: no disponible de forma verificada; el peso almacenado es de 22,72 GB, a lo que hay que sumar activaciones y cache KV. La model card advierte explicitamente de no inferir el tamano de pesos ni la VRAM a partir del recuento de parametros.
- GPUs recomendadas: no disponible en la informacion proporcionada. Por el tamano de los ficheros, serian necesarias GPUs con al menos 24 GB de VRAM si se carga todo en memoria, o configuraciones con offload.
- Encaje en GPU de consumo: no confirmado; la viabilidad en tarjetas de 24 GB depende de las activaciones y del soporte de offload del motor Tensorwire.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es un GGUF y no funciona en llama.cpp, `transformers` ni `vLLM`; para esos programas hay que usar el repositorio original de NVIDIA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Carga con herramientas estandar |
|---|---|---|---|---|---|
| tensorwire/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-int5k32 | no disponible (30B/A3B segun nombre) | no disponible | safetensors con disposicion Tensorwire, int5k32 | OpenMDW-1.1 | No (solo motor Tensorwire) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | no disponible (30B/A3B segun nombre) | no disponible | safetensors BF16 | OpenMDW-1.1 | Si (transformers, vLLM) |
| Otras cuantizaciones GGUF del mismo modelo base | no disponible | no disponible | GGUF (Q5_K, Q4_K, etc.) | OpenMDW-1.1 | Si (llama.cpp, Ollama) |

No se dispone de datos de rendimiento para la comparativa.

## Limitaciones y advertencias

- Los pesos de 5 bits se aproximan a los originales pero no son identicos; las respuestas pueden diferir de las del modelo BF16.
- Los tensores convertidos de BF16 a FP16 pierden bits en valores muy pequenos, y el bias del router cambia ligeramente al pasar de FP32 a FP16.
- Se han eliminado 270 tensores de capas draft (`mtp.layers.*`), pero el `config.json` original sigue declarando esas capas en `num_nextn_predict_layers`, lo que puede provocar inconsistencias si una herramienta intenta leer esa configuracion.
- El formato es propietario: no es un GGUF y no se carga con `transformers` ni `vLLM`; el repositorio solo es utilizable con el motor Tensorwire.
- Las advertencias, sesgos y riesgos de la model card original de NVIDIA se aplican tambien a esta variante.
- La model card indica que Tensorwire realizo los cambios y que NVIDIA no los ha revisado.
- Licencia OpenMDW-1.1, la misma que el original; el fichero `LICENSE` conserva la linea de copyright de NVIDIA. Las condiciones de uso comercial y las restricciones asociadas deben consultarse en ese fichero.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia publica de pruebas de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-int5k32
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia (OpenMDW-1.1): fichero `LICENSE` del repositorio y enlace `license_link` de la model card.
- No se han proporcionado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
