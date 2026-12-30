# tigew/NemoChonk-Nano-draft-IQ2_S-GGUF

## Resumen

NemoChonk-Nano draft layer en IQ2_S es un fichero GGUF de 1,1 GB publicado por el usuario tigew que contiene unicamente la capa draft (MTP, multi-token prediction) del modelo mixto de expertos mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE de 95B parametros totales y 7B activos. No se trata de un modelo completo: falta la tabla de vocabulario y la matriz de salida, por lo que solo es utilizable como componente auxiliar de decodificacion especulativa.

Su relevancia es acotada pero tecnica: permite acelerar la inferencia del modelo base en equipos con VRAM limitada, concretamente en el fork tigweld de llama.cpp orientado a un PC con una RTX 2070 de 8 GB. El modelo base se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License, que restringe el uso como Model as a Service y el uso por empresas de gran tamano.

El repositorio se creo el 29 de diciembre de 2026, no registra descargas ni likes, y no declara idiomas ni pipeline de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa draft MTP (multi-token prediction) de un transformer MoE; fichero parcial, no modelo completo |
| Parametros totales | No disponible para el fichero draft; el modelo base declara 95B totales (valor sin verificar) |
| Parametros activos | No disponible para el fichero draft; el modelo base declara A7B (7B activos, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_S (conversion de matrices de expertos desde MXFP4) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,1 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

El fichero contiene exclusivamente la capa draft basada en multi-token prediction (etiqueta `mtp`) del modelo NemoChonk-Nano-95B-A7B-Preview. No incluye la tabla de tokens ni la matriz de proyeccion de salida, por lo que no puede generar texto por si solo. Su funcion es proponer tokens candidatos que el modelo principal verifica, dentro de un esquema de decodificacion especulativa.

No hubo entrenamiento ni ajuste alguno: la conversion parte del fichero `mtp-NemoChonk-Nano-95B-A7B-Preview-MXFP4.gguf` de ISTA-DASLab, y cada matriz de expertos se transformo de MXFP4 a IQ2_S. Al tratarse de una cuantizacion de un artefacto derivado de un modelo Mistral, la unica innovacion tecnica relevante es el formato de cuantizacion de 2 bits con escalado IQ2_S aplicado a las matrices de expertos de la capa draft. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- No genera texto de forma autonoma: es una capa draft auxiliar y requiere el modelo completo.
- Decodificacion especulativa mediante prediccion multi-token (MTP) para acelerar la inferencia del modelo principal.
- Integracion prevista con el fork tigweld de llama.cpp y su script de arranque `run-nano.sh`.
- Uso junto a `NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ2_S.gguf` de ISTA-DASLab.
- No se declaran capacidades de tool calling, agentes, vision, audio ni multilingues para este fichero.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Aceleracion de la inferencia del modelo base en un PC con una RTX 2070 de 8 GB: la capa draft propone tokens que el modelo de 95B verifica, reduciendo el numero de pasos de decodificacion completa.
- Pruebas de decodificacion especulativa en entornos de VRAM muy ajustada: al ocupar solo 1,1 GB, deja casi toda la memoria disponible para el modelo principal cuantizado.
- Investigacion sobre MTP y estrategias de draft en llama.cpp: permite estudiar como se comporta una capa MTP cuantizada a 2 bits frente a la version MXFP4 original.
- Reproduccion del arranque documentado en tigweld con `MODELS=~/models scripts/tigweld/run-nano.sh` para validar pipelines de ejecucion local.
- Comparacion de calidad de cuantizacion: analizar la degradacion de la tasa de aceptacion de tokens draft al pasar de MXFP4 a IQ2_S.
- Experimentos de despliegue local de un MoE de gran tamano en hardware de consumo, usando el draft como complemento del fichero de ISTA-DASLab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se han publicado tasas de aceptacion de tokens draft, latencias ni throughput.

## Requisitos de hardware

- VRAM estimada para el fichero draft: 1,1 GB en disco; la carga en memoria se aproxima a ese tamano, sin datos oficiales.
- VRAM adicional necesaria para el modelo principal `NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ2_S.gguf`, no incluida en este repositorio y no disponible en la informacion proporcionada.
- Entorno de referencia declarado: un PC con una RTX 2070 de 8 GB.
- GPUs recomendadas: no disponibles.
- Opciones de despliegue: tigweld, fork de llama.cpp con script `scripts/tigweld/run-nano.sh`. El autor indica que no lo ha probado con otros programas; vLLM, Ollama o TGI no mencionados.
- Compatibilidad con endpoints: el tag `endpoints_compatible` aparece en el repositorio, pero no se documenta el procedimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tigew/NemoChonk-Nano-draft-IQ2_S-GGUF | Capa draft parcial; base 95B/A7B sin verificar | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas | Fichero auxiliar de decodificacion especulativa, 1,1 GB |
| istA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | Base 95B/A7B sin verificar | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Contraparte cuantizada GS-RCO, incluye capa draft en MXFP4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Base 95B/A7B sin verificar | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face | Modelo original del que derivan las cuantizaciones |

No se dispone de datos de rendimiento comparativos entre estas variantes.

## Limitaciones y advertencias

- No es un modelo completo: carece de tabla de vocabulario y de matriz de salida, por lo que la inferencia con este fichero por separado falla.
- Solo se ha probado con el fork tigweld de llama.cpp y los ficheros de ISTA-DASLab indicados; no hay garantias de compatibilidad con otras herramientas.
- La cuantizacion IQ2_S introduce perdida de precision en las matrices de expertos de la capa draft, con impacto desconocido en la tasa de aceptacion.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con restricciones para uso como Model as a Service y para empresas de gran tamano. Revisar `LICENSE.md` antes de un uso comercial.
- Sesgos: no disponibles en la informacion proporcionada; al derivar de un modelo Mistral, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado; la capa draft puede generar candidatos incorrectos que el modelo principal debe descartar.
- Idiomas y contexto no declarados para este artefacto.
- Repositorio reciente (29 de diciembre de 2026) con 0 descargas y 0 likes: madurez y soporte comunitario no contrastados.
- El alcance del recuento de parametros no esta verificado; no debe inferirse el tamano del modelo base a partir de estos datos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tigew/NemoChonk-Nano-draft-IQ2_S-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizacion GS-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Repositorio tigweld: https://github.com/tigew/tigweld
- Scripts de arranque: https://github.com/tigew/tigweld/blob/main/scripts/tigweld/README.md
