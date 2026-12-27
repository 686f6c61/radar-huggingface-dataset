# sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en formato IQ3_S del modelo Mistral 5 Nano Preview (NemoChonk Nano 95B A7B Preview), un modelo de tipo Mixture-of-Experts con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, publicado por Mistral AI. Sobre esa cuantizacion, el usuario sergei23090 ha soldado una LoRA de rango 1 llamada Russian-Fix v1 directamente en el tensor de salida (`output.weight`, en Q4_K), de modo que no hace falta cargar un adaptador aparte.

El objetivo del ajuste es corregir un problema concreto observado en respuestas en ruso: aparicion de palabras sueltas en ingles, mezclas de cirilico y latin, caracteres de otros alfabetos (CJK, hangul, kana, arabe, hebreo, devanagari, tailandes) y concatenaciones del tipo `palabraword`. El modelo conserva el ingles tecnico, el codigo y las formulas LaTeX. Segun el autor, el adaptador se valido con un protocolo de 2304 respuestas en otras compilaciones, pero no se ha ejecutado un benchmark completo sobre este GGUF en concreto.

Es relevante ahora porque permite desplegar un MoE de 95B en hardware con unos 37 GiB de pesos en disco o VRAM, manteniendo una ventana de contexto declarada de hasta 1.048.576 tokens, y porque ejemplifica una practica creciente: publicar cuantizaciones de terceros con parches linguisticos integrados en lugar de exigir al usuario gestionar LoRA externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (arquitectura GGUF `nemochonk`), familia Mistral 5 |
| Parametros totales | 95B (~95.000 millones) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | IQ3_S (cuerpo del modelo) con `output.weight` en Q4_K por la LoRA soldada |
| Idiomas soportados | Ruso y ingles (ru, en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiquetada como `other`) |
| Formato de pesos | GGUF v3 (llama.cpp) |

Datos adicionales del archivo:

| Campo | Valor |
|---|---|
| Nombre del archivo | `NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-ru-fix.gguf` |
| Tamano | 39.965.122.144 bytes (37,22 GiB) |
| SHA-256 | `25c2424198edb2b7322c0721c2c46ac25eeb9826dcaf621b965f0f7be384d593` |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Tensor modificado | `output.weight` (Q4_K); resto de tensores y cabecera GGUF sin cambios |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts de tipo transformer perteneciente a la familia Mistral 5 (NemoChonk Nano 95B), con 95.000 millones de parametros totales de los que unos 7.000 millones se activan por token, lo que situa el coste de inferencia en el orden de un modelo denso de 7B. La model card del GGUF no detalla la composicion del dataset, el numero de tokens de entrenamiento, el uso de RLHF o DPO ni innovaciones de atencion; esos datos corresponden a la ficha del modelo base, no disponible en la informacion proporcionada.

Lo especifico de este repositorio es la modificacion: se parte de la cuantizacion GSQ-RCO IQ3_S (no preparada por el autor del repositorio) y se fusiona una LoRA de rango 1, Russian-Fix v1, unicamente en el tensor `output.weight`, manteniendo ese tensor en Q4_K. La verificacion realizada por el autor es estructural: el tamano de archivo y la tabla de tensores coinciden con el original y solo cambia la cabeza de salida. El adaptador v1 se evaluo en un protocolo de 2304 respuestas integrado en otras compilaciones; no se ha medido esta GGUF concreta con un benchmark completo, y el comportamiento puede variar ligeramente en otras cuantizaciones y ajustes del motor.

El modelo base incorpora razonamiento obligatorio previo a la respuesta (etiquetas think, con niveles `low`, `high` y `max` via `reasoning_effort`). El adaptador no corrige el idioma de las etiquetas think internas, solo el texto final de la respuesta.

## Capacidades

- Generacion de texto en ruso e ingles con correccion de deriva linguistica en el texto final en ruso: elimina palabras sueltas en latin, glifos de alfabetos ajenos y tokenizaciones mixtas cirilico-latinas.
- Preservacion deliberada de terminos tecnicos y abreviaturas frecuentes (`API`, `CPU`, `GPU`, `CUDA`, `Python`, `HTML`, `JSON`, comandos LaTeX), codigo en bloques y formulas matematicas.
- Modo de razonamiento activado por diseno: la familia Mistral 5 siempre genera un bloque de pensamiento interno; `enable_thinking: false` se traduce a `reasoning_effort: low`, pero el bloque think se sigue emitiendo.
- Contexto largo declarado de hasta 1.048.576 tokens, utilizable en `llama-server` mediante el parametro `-c`.
- Soporte de multimodalidad solo si se aporta un `mmproj` compatible de la model family base; este repositorio no incluye archivos de vision ni MTP.
- Tool calling y funcionamiento como agente: no se documenta en la model card de este GGUF; depende del modelo base y del servidor, dato no disponible.
- Capacidades multilingues limitadas de facto a ruso e ingles; el adaptador suprime activamente otras escrituras en contexto ruso, por lo que la generacion en otros idiomas no es un caso de uso valido para esta compilacion.

## Casos de uso

- Asistentes y chatbots en ruso de dominio tecnico: el parche de salida elimina el ruido de caracteres CJK o latinos descontrolados que afea las respuestas, mientras mantiene intactos codigo, comandos LaTeX y siglas como `CUDA` o `JSON`. Aprovecha los ~7B activos para servir la conversacion con coste de un 7B.
- Atencion al cliente en ruso con historiales largos: la ventana de hasta 1.048.576 tokens permite cargar politicas, catalogos o hilos extensos sin truncar, siempre documentando el coste de memoria KV y activando `-c` en `llama-server`.
- Generacion y revision de documentacion tecnica bilingue ruso-ingles: la LoRA esta calibrada para no tocar ingles tecnico ni terminos de dominio, por lo que redactar guias mixtas ruso/ingles no produce los artefactos tipicos.
- Investigacion en inferencia de bajo coste con MoE: el archivo IQ3_S de ~37,22 GiB es un candidato practico para experimentar con un 95B-A7B en una GPU unica de gama alta o en configuraciones repartidas, midiendo calidad frente a cuantizaciones superiores.
- Evaluacion de LoRA soldadas en GGUF: el repositorio sirve como caso de estudio reproducible (con hashes y verificacion de tabla de tensores) para comparar la fusion en `output.weight` frente a cargar el adaptador por separado.
- Procesamiento de documentos tecnicos largos en ruso (por ejemplo, informes con formulas LaTeX): la ventana de 1M de tokens permite pasar informes completos y pedir resumenes o transformaciones manteniendo formulas y terminos tecnicos intactos.
- Uso como componente local en llama.cpp dentro de herramientas de escritorio para desarrolladores hispanohablantes que trabajan con clientes rusos: se integra con `llama-server -m <ruta> --jinja`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica expresamente que no se realizo un benchmark completo sobre esta GGUF y que la validacion del adaptador v1 (protocolo de 2304 respuestas) se hizo en otras compilaciones, por lo que la perfilacion exacta en esta cuantizacion queda sin datos publicados.

## Requisitos de hardware

- Tamanos del archivo: 37,22 GiB (39.965.122.144 bytes) en disco. Convencionalmente, en GPU/VRAM.

| Elemento | VRAM aproximada |
|---|---|
| Pesos IQ3_S completos | ~37,2 GiB |
| KV cache (depende de capas y `-c`) | No disponible en la informacion |
| Overhead de runtime + adaptador LoRA soldado | No disponible (la cabeza ya va en Q4_K dentro del mismo archivo) |

- GPU recomendadas: una H100 de 80 GB o A100 de 80 GB permite los pesos con margen para KV cache y contexto largo; una RTX 4090 (24 GB) no puede alojar los 37,22 GiB solo, aunque si es viable con offload a RAM/SSD via llama.cpp o repartiendo capas en dos GPUs. No se especifican configuraciones validas en la model card.
- Consumer GPU: cabe la cuantizacion en GPU de escritorio de 48 GB o 64 GB (por ejemplo, un sistema con 2x24 GB) con margen escaso; con 24 GB habria que repartir capas en CPU.
- Opciones de despliegue: `llama.cpp` / `llama-server` (libreria declarada), con el flag `--jinja` recomendado por el autor; Ollama, vLLM o TGI no estan validados aqui para esta arquitectura `nemochonk`.
- Latencia y throughput: no disponibles. Con ~7B activos y cuantizacion IQ3_S cabe esperar un coste de decodificacion cercano a un modelo 7B, pero es una estimacion no respaldada por mediciones publicadas.
- Notas de contexto largo: para contextos proximos a 1.048.576 tokens hay que valorar el KV cache (requisito de memoria adicional) y usar `-c` explicito.
- Nota de dependencia: la multimodalidad requiere un `mmproj` adecuado del modelo base, no incluido en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Este GGUF (NemoChonk Nano 95B A7B P.\u0072\u0065\u0076\u0069\u0065\u0077, IQ3_S + Russian-Fix) | 95B totales, ~7B activos | 1.048.576 | GGUF v3 | Mistral 5 Ecosystem Open-Weight | LoRA rusa v1 soldada en `output.weight`; cuantizacion preparada por terceros |
| GGUF original `...GSQ-RCO-IQ3_S.gguf` | 95B / ~7B | 1.048.576 | GGUF v3 | Mistral 5 Ecosystem Open-Weight | Sin el parche ruso; SHA-256 origen `39f1a2f2...` |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / ~7B | No disponible | Pesos originales (no GGUF) | Mistral 5 Ecosystem Open-Weight | Modelo base autorizado; requiere cuantizar por cuenta propia |
| LoRA `sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA` | Adaptador rango 1 sobre `output.weight` | N/A | Adaptador | Mistral 5 Ecosystem Open-Weight | Permite aplicar el parche a otras cuantizaciones; este repo lo integra |

No se han incluido otras alternativas de la misma categoria (MoE de 95B con cuantizacion especifica en ruso) porque no hay datos de comparacion en la informacion proporcionada.

## Limitaciones y advertencias

- La LoRA no aporta conocimiento nuevo: solo cambia la distribucion de tokens en la cabeza de salida. No esperes mejores respuestas tecnicas por usarla.
- En texto ruso puede suprimir palabras inglesas, nombres propios y terminos poco frecuentes fuera del conjunto tecnico comun. Revisa la salida cuando el prompt requiera terminos especializados.
- En contexto ruso se suprimen de forma intencionada otros idiomas y alfabetos; no es un modelo destinado a generar en otros idiomas distintos de ruso e ingles.
- El modelo siempre emite un bloque de razonamiento (etiquetas think) antes de la respuesta. `reasoning_effort` admite `low`, `high` y `max`; `enable_thinking: false` no elimina el bloque y equivale a `reasoning_effort: low`. El idioma interno de las etiquetas think no se controla; el parche solo actua sobre el texto final.
- No hay garantia de que desaparezcan todas las fugas de otros alfabetos en cualquier prompt.
- Cuantizacion IQ3_S de 3 bits: perdida de calidad frente a cuantizaciones superiores (Q4, Q5, Q8) no medida en esta build; los datos del modelo base sobre benchmark no estan disponibles aqui.
- El archivo original GSQ-RCO IQ3_S fue preparado por terceros distintos del autor del repositorio; la revision solo valida la integracion de la LoRA por coincidencia estructural (tamano y tabla de tensores).
- Sin MMPROJ ni MTP incluidos: si se necesita vision o decodificacion especulativa, hay que obtenerlos aparte del modelo base.
- Contexto maximo declarado de 1.048.576 tokens, pero sin mediciones de rendimiento ni de calidad en longitudes extremas; la memoria KV puede ser un cuello de botella.
- Licencia Mistral 5 Ecosystem Open-Weight: restricciones para uso comercial según `LICENSE.md`. Conviene revisarla antes de desplegar el modelo o derivados.
- No se han publicado benchmarks de este GGUF ni del adaptador en esta build; solo el protocolo interno de 2304 respuestas del adaptador v1 en otras compilaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la redaccion; mantiene la consideracion de artefacto no validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Adaptador LoRA original: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Licencia (Mistral 5 Ecosystem Open-Weight License): `LICENSE.md` en el repositorio
- Cuantizacion IQ3_S de origen (GSQ-RCO): no disponible como enlace directo en la informacion proporcionada
- Documentacion de llama.cpp: no disponible en la informacion proporcionada
