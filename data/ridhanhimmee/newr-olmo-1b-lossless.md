# ridhanhimmee/NEWR-OLMo-1B-Lossless

## Resumen

NEWR-OLMo-1B-Lossless es un artefacto de compresion sin perdidas de pesos neuronales, no un modelo de lenguaje entrenado de forma independiente. Lo publica el autor ridhanhimmee bajo el proyecto de investigacion Kyvelix, y su unico contenido es un archivo comprimido (formato propietario `.newrx`) que, aplicando un codec diferencial sobre dos checkpoints de referencia, reconstruye bit a bit los pesos BF16 del modelo base allenai/OLMo-2-0425-1B-Instruct (revision step_600). El modelo subyacente es, por tanto, un transformer decoder de aproximadamente 1.000 millones de parametros desarrollado por el Allen Institute for AI.

El problema que aborda es el almacenamiento y la distribucion de checkpoints: el checkpoint original ocupa 2.969.854.224 bytes (unos 2,77 GiB) y el archivo comprimido 117.841.374 bytes (unos 112 MiB), una reduccion del 96,03 % y un ratio de 25,2x. La reconstruccion se verifica sin errores de bit y con paridad exacta de tokens de salida frente al original.

Es relevante ahora como prueba de concepto de compresion diferencial de pesos en BF16 sin cuantizacion ni reentrenamiento, aunque su utilidad practica esta limitada: el archivo no es autonomo y requiere descargar los checkpoints de referencia step_400 y step_200 del modelo base para poder restaurar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (OLMo 2); el artefacto es un codec de compresion diferencial de pesos |
| Parametros totales | Aproximadamente 1.000 millones (modelo base OLMo-2-0425-1B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (atribuible al modelo base OLMo 2 1B) |
| Tipos de cuantizacion | No disponible; el artefacto opera sobre pesos BF16 sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Archivo `.newrx` (codec NEWR); los pesos restaurados son `model.safetensors` en BF16 |
| Tamano del checkpoint original | 2.969.854.224 bytes |
| Tamano del archivo comprimido | 117.841.374 bytes |
| Ratio de compresion | 25,201x (reduccion del 96,032082 %) |
| Errores de bit en reconstruccion | 0 |
| SHA-256 esperado tras restaurar | c6ce3338b9d4443db475fc3e7cf4c11f7aae1bdfe85b8f64d92a75ee9d58cae9 |
| Revision objetivo / referencias | step_600 / step_400 y step_200 |

## Arquitectura y entrenamiento

El modelo subyacente, OLMo-2-0425-1B-Instruct, es un transformer decoder de aproximadamente 1.000 millones de parametros publicado por el Allen Institute for AI, afinado para instrucciones. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base.

La innovacion del artefacto no esta en el modelo sino en el codec NEWR: una compresion diferencial dependiente de referencia que explota la similitud entre checkpoints de distintas etapas de entrenamiento del mismo modelo. Para reconstruir step_600 se usan step_400 como referencia principal y step_200 como prior, aplicando el script `codec/newr_p41_context.py` con verificacion (`--verify`) y restauracion (`--restore`). No hay cuantizacion, poda ni reentrenamiento: los pesos restaurados son identicos bit a bit a los originales en BF16.

## Capacidades

- El artefacto en si no ejecuta inferencia: solo comprime y restaura pesos.
- Una vez reconstruidos los pesos, hereda las capacidades del modelo base OLMo-2-0425-1B-Instruct (generacion de texto y seguimiento de instrucciones).
- Verificacion de integridad criptografica mediante SHA-256 del checkpoint reconstruido.
- Paridad exacta de tokens de salida entre el modelo original y el restaurado.
- No soporta inferencia directa sobre el archivo comprimido (limitacion declarada por el autor).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Archivado de checkpoints intermedios: almacenar variantes de un mismo modelo (por ejemplo, distintos steps de entrenamiento) como deltas comprimidos contra una referencia comun, reduciendo el espacio en repositorios y sistemas de backup.
- Distribucion de actualizaciones de pesos: enviar solo el delta comprimido (unos 112 MiB frente a 2,77 GiB) a nodos que ya disponen del checkpoint de referencia, util en clusters con ancho de banda limitado.
- Investigacion en compresion de pesos: banco de pruebas reproducible para comparar tecnicas de compresion sin perdidas frente a cuantizacion, con metricas de ratio y verificacion de errores de bit.
- Auditoria de integridad de modelos: el SHA-256 esperado y la verificacion integrada permiten comprobar que un checkpoint restaurado coincide exactamente con el publicado por el proveedor original.
- Reproducibilidad en entornos de investigacion: reconstruir el checkpoint exacto a partir de referencias publicas sin depender de una copia unica del peso objetivo.
- Docencia y experimentacion con codecs: ejemplo practico de compresion diferencial aplicada a tensores BF16, con pipeline de reconstruccion documentado paso a paso.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones del propio codec, no benchmarks de calidad del modelo:

| Metrica | Resultado |
|---|---:|
| Checkpoint original | 2.969.854.224 bytes |
| Archivo comprimido | 117.841.374 bytes |
| Reduccion de almacenamiento | 96,032082 % |
| Ratio de compresion | 25,201x |
| Errores de bit en reconstruccion | 0 |
| Inferencia CPU original | 8,169 tokens/s |
| Inferencia CPU restaurada | 9,883 tokens/s |
| Paridad de tokens de salida | Identica |
| RSS pico original | 2833,22 MiB |
| RSS pico restaurado | 2817,82 MiB |

El propio autor advierte que las diferencias de velocidad observadas no estan establecidas como mejoras inducidas por la compresion. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: unos 112 MiB para el archivo `.newrx`, mas los checkpoints de referencia step_400 y step_200 (varios GiB) y el checkpoint reconstruido (unos 2,77 GiB).
- Memoria para reconstruccion: RSS pico medido de aproximadamente 2818 MiB en CPU.
- VRAM para inferencia tras restaurar: no disponible en la informacion proporcionada; un modelo de 1B en BF16 requiere del orden de 2 GB de pesos, pero no se confirma en la fuente.
- GPU: no se documentan GPU recomendadas ni pruebas en A100, H100 o RTX 4090.
- Cabe en GPU de consumo tras restaurar los pesos (tamano de 1B), aunque no hay mediciones publicadas en la fuente.
- Despliegue: el autor solo documenta inferencia en CPU con los pesos reconstruidos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 8,169 tokens/s (original) y 9,883 tokens/s (restaurado) en CPU.

## Comparativa con modelos similares

No hay modelos comparables directos: NEWR no es un modelo de lenguaje sino un codec de pesos. La comparacion relevante es con el checkpoint sin comprimir del que deriva.

| Aspecto | NEWR-OLMo-1B-Lossless | OLMo-2-0425-1B-Instruct (original) | Cuantizacion (referencia generica) |
|---|---|---|---|
| Naturaleza | Codec diferencial de pesos | Modelo de lenguaje | Tecnica de reduccion de precision |
| Tamano en disco | 117.841.374 bytes (mas referencias) | 2.969.854.224 bytes | Variable segun bits |
| Perdida de informacion | Ninguna (0 errores de bit) | Ninguna | Con perdida |
| Autonomia | Requiere checkpoints de referencia | Autonoma | Autonoma |
| Inferencia directa | No soportada | Si | Si |
| Licencia | No disponible | No disponible en la fuente | No aplica |

## Limitaciones y advertencias

- No es compresion autonoma: el archivo `.newrx` no puede restaurarse sin los checkpoints de referencia step_400 y step_200.
- No soporta inferencia directa sobre el formato comprimido; hay que reconstruir los pesos BF16 primero.
- No se realizo cuantizacion ni reentrenamiento; el beneficio es exclusivamente de almacenamiento y transferencia.
- Las diferencias de velocidad medidas (8,169 frente a 9,883 tokens/s) no deben interpretarse como mejora por compresion.
- La licencia no esta declarada en la informacion disponible, lo que impide evaluar el uso comercial del artefacto; la del modelo base debe consultarse en su repositorio original.
- Riesgo de alucinacion y sesgos: no documentados para este artefacto; serian los heredados del modelo base OLMo 2 1B Instruct.
- Idiomas soportados no declarados.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026: madurez y mantenimiento no verificables.
- El codec depende de un script concreto (`codec/newr_p41_context.py`) y de revisiones especificas del modelo base; cambios en esas revisiones romperian la reconstruccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridhanhimmee/NEWR-OLMo-1B-Lossless
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Allen Institute for AI (OLMo): https://allenai.org/olmo
