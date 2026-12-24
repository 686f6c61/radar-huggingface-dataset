# paulccg/DeepSeek-V4.1-Flash-1214-Engram-PTQ1_0-GGUF

## Resumen

El repositorio paulccg/DeepSeek-V4.1-Flash-1214-Engram-PTQ1_0-GGUF es una tabla de busqueda (lookup table) opcional y experimentada para el mecanismo Engram de DeepSeek-V4.1-Flash-1214, empaquetada en formato GGUF para llama.cpp. No es un modelo completo: se trata de un unico fichero de 43,01 GB que sustituye la tabla original de MXFP8 (202,76 GB) del export de Unsloth y permite reducir la descarga total de 506,85 GB a 340,96 GB cuando se combina con los pesos UD-Q4_K_XL.

La tabla se ha generado con un esquema de cuantizacion ternaria PTQ1_0 con escalas por grupo de 128 valores: cada fila de 256 valores ocupa 56 bytes. El autor reporta un error relativo RMSE de 0,43280 frente al MXFP8 decodificado, frente a 0,76739 del encoder PTQ1_0 estandar de llama.cpp en la misma bateria de pruebas, lo que sugiere una reconstruccion mas fiel de las proyecciones key y value.

Es relevante ahora porque DeepSeek-V4.1-Flash-1214 es un modelo de gran tamano cuyos exports GGUF superan los 500 GB, lo que dificulta el despliegue en maquinas con disco limitado. Esta tabla reduce en 165,89 GB el espacio necesario para la variante UD-Q4_K_XL, a costa de una perdida de fidelidad cuantificada y sin evaluacion de calidad de respuestas publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tabla de busqueda Engram para llama.cpp; el modelo base no se describe en la informacion) |
| Parametros totales | no disponible (la tabla contiene 768.022.850 filas de 256 valores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa 32.768 tokens) |
| Tipos de cuantizacion | PTQ1_0 ternaria con escala por grupo de 128 (56 bytes por fila de 256 valores) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (extension .gguf_file para la tabla) |

## Arquitectura y entrenamiento

La arquitectura del modelo base DeepSeek-V4.1-Flash-1214 no se detalla en la informacion disponible. Lo que si se describe es el componente que contiene este repositorio: una tabla Engram de busqueda dispersa con 768.022.850 filas de 256 valores, integrada en el modelo mediante llama.cpp y cargada con el flag --ple. En el ejemplo facilitado, el plan de memoria a 32.768 tokens de contexto asciende a 317,77 GiB, de los cuales 40,06 GiB corresponden a la tabla.

La conversion parte del export MXFP8 de Unsloth (202,76 GB) y aplica un esquema PTQ1_0: para cada grupo de 128 numeros se ajustan una escala y codigos ternarios. El autor compara dos encoders sobre las mismas filas de origen: el suyo y el encoder PTQ1_0 de referencia de llama.cpp. En 393.216 busquedas de filas (con repeticiones), el error relativo frente al MXFP8 decodificado es de 0,43278 en este fichero frente a 0,76739 en el encoder estandar; en valores proyectados de capas 1 y 14, 0,41811 frente a 0,73574. En claves proyectadas la diferencia es menor (0,21209 frente a 0,22154) y por capa la tendencia se invierte en la capa 14 (0,20728 en el estandar frente a 0,20834). La prueba se detiene antes de la mezcla con el estado oculto, por lo que no permite concluir cual produce mejores respuestas.

## Capacidades

- Generacion de texto mediante el modelo base DeepSeek-V4.1-Flash-1214 en llama.cpp, una vez cargada la tabla con --ple.
- Sustitucion de la tabla Engram original para ahorrar espacio en disco: reduce la descarga UD-Q4_K_XL de 506,85 GB a 340,96 GB y la UD-IQ1_S de 232,98 GB a 165,39 GB.
- Compatibilidad con el arreglo del problema de MXFP8 en llama.cpp estandar: la tabla original de Unsloth en UD-Q8_K_XL presenta problemas de compatibilidad con el build oficial.
- Verificacion de integridad: el repositorio publica hashes SHA-256 del fichero (ea56ccb27a674f662025b2a9f7c71f252f198880d8a73d4d2c084692831f1ecd) para el modelo en la revision 23f66c04cdcf45950005a072502ba014b90d5281.
- Capacidades del modelo base (razonamiento, codigo, uso de herramientas, vision, multilingue, agentes) no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash-1214 en disco limitado: sustituir el shard de tabla Engram por esta de 43,01 GB permite pasar de 506,85 GB a 340,96 GB totales con los pesos UD-Q4_K_XL, lo que encaja en NVMe de 512 GB a 2 TB que no soportarian la descarga original.
- Entornos con llama.cpp en CPU: el autor proporciona un comando completo de llama-server con --ple, -ngl 0, -fa on, contextos de 32.768 tokens y cuantizacion f16 del KV; la tabla se carga por paginas desde el sistema operativo, de modo que no requiere residencia completa en RAM.
- Descarga incremental en maquinas con los pesos ya presentes: si se dispone del export UD-Q4_K_XL, solo hay que anadir 43,01 GB en lugar de descargar de nuevo el paquete completo de 506,85 GB.
- Comparativa experimental de cuantizacion: el autor anima a conservar la tabla original de Q8_0 para contrastar respuestas entre ambas variantes, util para equipos de investigacion que estudien el impacto de la cuantizacion en la calidad del modelo.
- Arreglo de builds incompatibles: la nota de Unsloth sobre MXFP8 indica que el build oficial de llama.cpp no carga la tabla original de UD-Q8_K_XL; esta tabla PTQ1_0 es una alternativa mas pequena que puede probarse cuando se necesita un fichero compatible con una version concreta de llama.cpp.
- Replicacion de la conversion: el codigo en github.com/paul-cch/which-gguf/tree/main/tools/deepseek y los ficheros conversion.json, audit.json, projection.json y replay.md permiten reproducir el proceso y auditar 321.012 filas en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor mide exclusivamente error de reconstruccion de la tabla frente al MXFP8 decodificado:

| Metrica | Este fichero | PTQ1_0 estandar |
|---|---:|---:|
| Error relativo RMSE global (768.022.850 filas) | 0,43280 | no disponible |
| Busquedas de filas (393.216, con repeticiones) | 0,43278 | 0,76739 |
| Claves proyectadas, capas 1 y 14 agrupadas | 0,21209 | 0,22154 |
| Valores proyectados, capas 1 y 14 agrupadas | 0,41811 | 0,73574 |
| Claves proyectadas, capa 14 | 0,20834 | 0,20728 |

El autor indica que estos tests no establecen calidad de respuesta y que no ha probado inferencia en GPU.

## Requisitos de hardware

- Tamano del fichero de tabla: 43,01 GB (decimal). Variante UD-IQ1_S: 165,39 GB totales; UD-Q4_K_XL: 340,96 GB; UD-Q8_K_XL: 348,63 GB.
- Memoria planificada a 32.768 tokens de contexto con UD-Q4_K_XL, KV f16 y la tabla PTQ1_0: 317,77 GiB de buffers, de los cuales 40,06 GiB son la tabla. No incluye el coste del sistema operativo ni del runtime.
- Carga de la tabla: el SO puede cargarla pagina a pagina, por lo que el tamano del fichero no predice por si solo la memoria residente ni la velocidad.
- GPU recomendadas: no disponibles. El autor no ha probado inferencia en GPU; el ejemplo usa -ngl 0 (todo en CPU) con llama-server.
- Opciones de despliegue: llama.cpp build b13638 o superior (llama-server con --ple). vLLM, TGI y Ollama no aparecen en la informacion como soportados por este fichero.
- Latencia y throughput: no disponibles.
- Descarga: se recomienda la CLI de Hugging Face y se incluyen comprobaciones SHA-256. Para conservar los pesos originales hay que descargar 297,95 GB de UD-Q4_K_XL excluyendo el shard 00008-of-00009.

## Comparativa con modelos similares

| Variante | Tamano del shard de tabla | Tamano de descarga con UD-Q4_K_XL | Error relativo en busquedas | Estado |
|---|---:|---:|---:|---|
| Engram PTQ1_0 (este repo) | 43,01 GB | 340,96 GB | 0,43278 | experimental, verificada en CPU |
| Tabla Q8_0 de Unsloth | no disponible en la informacion | 506,85 GB | no medida en la comparativa | build valido |
| Tabla MXFP8 de Unsloth (UD-Q8_K_XL) | 202,76 GB | 508,38 GB | referencia (0) | problema de compatibilidad con llama.cpp estandar |

No se dispone de datos sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La conversion es con perdida: el error relativo RMSE global es de 0,43280 frente al MXFP8 decodificado.
- El autor no ha publicado evaluaciones de calidad de respuesta; las pruebas se detienen antes de mezclar las proyecciones con el estado oculto y no predicen la calidad final.
- No se ha medido rendimiento en GPU ni throughput en CPU.
- La tabla necesita los pesos principales del modelo para generar texto; no es un modelo autonomo.
- Para UD-Q4_K_XL hay que conservar la parte 9 (00009-of-00009) del export de Unsloth, que contiene pesos necesarios; la tabla reemplaza solo el shard numerado correspondiente.
- El fichero debe cargarse con la extension .gguf_file y el flag --ple; un uso inadecuado o una version antigua de llama.cpp dara errores.
- El problema de compatibilidad de MXFP8 descrito por Unsloth afecta a la tabla original de UD-Q8_K_XL; esta tabla es una alternativa experimental, no una solucion oficial.
- La licencia MIT aplica al repositorio de la tabla; la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no se detalla en la informacion disponible y debe comprobarse antes de uso comercial.
- El repositorio no registra descargas ni likes (0/0) y su actualizacion mas reciente es del 24 de diciembre de 2026; debe tratarse como material experimental.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni restricciones especificas de contenido del modelo base.

## Enlaces

- Repositorio: https://huggingface.co/paulccg/DeepSeek-V4.1-Flash-1214-Engram-PTQ1_0-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Export GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Revision UD-Q4_K_XL de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/tree/d84dcdef7b153330554f89c54070152486b12b8f/UD-Q4_K_XL
- Nota sobre MXFP8: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/blob/d84dcdef7b153330554f89c54070152486b12b8f/engram/README.md#mxfp8-note
- Tabla original MXFP8: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF/blob/d84dcdef7b153330554f89c54070152486b12b8f/engram/DeepSeek-V4.1-Flash-1214-engram-MXFP8.gguf_file
- Herramienta de seleccion de build: https://paul-cch.github.io/which-gguf/deepseek-v4-1-flash/
- Descarga directa del fichero: https://huggingface.co/paulccg/DeepSeek-V4.1-Flash-1214-Engram-PTQ1_0-GGUF/resolve/main/DeepSeek-V4.1-Flash-1214-Engram-PTQ1_0.gguf_file
- Conversor y pruebas: https://github.com/paul-cch/which-gguf/tree/main/tools/deepseek
- Guia de reproduccion: https://github.com/paul-cch/which-gguf/blob/main/tools/deepseek/replay.md
- Release de llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Compilacion CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
