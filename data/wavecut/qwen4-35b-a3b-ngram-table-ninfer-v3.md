# WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino las tablas n-gram del modelo Qwen4-35B-A3B empaquetadas como artefactos del motor de inferencia NInfer en su version v3. Las tablas corresponden al embedding por capa (PLE, per-layer embedding) del modelo base y se han copiado byte a byte desde las cuantizaciones publicadas por Unsloth en `unsloth/Qwen4-35B-A3B-GGUF`. El autor, WaveCut, las distribuye para que cualquier conversion NInfer de Qwen4-35B-A3B que se publique sin su tabla pueda leer las filas desde estos ficheros.

La tabla contiene 160.003.584 filas de 128 valores cada una, lo que equivale a 20,5 mil millones de parametros, organizadas en 16 cabeceras hash sobre los n-gramas de 2 y 3 tokens del contexto. Cada token lee las 16 filas que direccionan sus n-gramas. Se ofrecen dos formatos de fila: IQ4_NL (10,73 GiB) y Q8_0 (20,27 GiB), con sumas SHA-256 documentadas para verificar la integridad.

La relevancia de este artefacto es operativa: las builds estandar de NInfer no pueden leer estas tablas, ya que la familia de modelos y los formatos `gguf_*` solo existen en la rama `master` de NInfer-all. Por tanto, es un componente necesario para ejecutar Qwen4-35B-A3B bajo ese motor concreto, no un modelo autonomo que pueda usarse con llama.cpp, vLLM u otros runners.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla n-gram del embedding por capa (PLE) de Qwen4-35B-A3B; 16 cabeceras hash sobre n-gramas de 2 y 3 tokens |
| Parametros totales | 20,5 B en la tabla (160.003.584 filas x 128 valores); el modelo base Qwen4-35B-A3B es MoE de 35 B totales y 3 B activos (segun su denominacion) |
| Parametros activos | No disponible para la tabla; el modelo base se denomina A3B (3 B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa `--max-context 32768` |
| Tipos de cuantizacion | Dos formatos de fila: IQ4_NL (72 bytes por fila) y Q8_0 (136 bytes por fila) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefactos NInfer v3); no es safetensors ni GGUF, aunque las filas proceden de GGUF de Unsloth |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de forma independiente, sino una extraccion de las filas de `per_layer_token_embd` de las publicaciones GGUF de Unsloth para Qwen4-35B-A3B. La tabla se estructura en 16 cabeceras hash que cubren los n-gramas de 2 y 3 tokens del contexto; cada cabecera mantiene sus filas en su propio offset y cada token consulta las 16 filas que le corresponden segun sus n-gramas. El total es de 160.003.584 filas de 128 valores (20,5 B de parametros).

Los dos ficheros publicados reproducen byte a byte el segundo shard de las cuantizaciones de Unsloth: el de IQ4_NL proviene de UD-IQ1_S a UD-Q4_K_XL y el de Q8_0 de Q8_0, UD-Q6_K, UD-Q6_K_XL y UD-Q8_K_XL. Las tablas de Flash-Next y Edge0 no son compatibles porque tienen 160 valores por fila en lugar de 128. La conversion se realiza con `tools.convert` usando la receta `qwen3_8_flash_next_gguf` y el componente `ngram`, con `--rows-per-chunk 65536` y ejecucion en CPU. No se documenta entrenamiento adicional, RLHF ni DPO para este artefacto.

## Capacidades

- Proporciona las filas n-gram necesarias para que las conversiones NInfer de Qwen4-35B-A3B funcionen sin depender de los GGUF originales de Unsloth.
- Soporta dos formatos de fila intercambiables (IQ4_NL y Q8_0) con verificacion por SHA-256 de las filas.
- Permite a NInfer-all leer cualquier tabla que coincida en constantes hash y geometria, avisando cuando no es la que el modelo declara.
- No aporta capacidades generativas por si misma: hereda las del modelo base Qwen4-35B-A3B (generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue), que no se detallan en la informacion disponible.
- No incluye vision, audio ni modo thinking documentados en este repositorio.

## Casos de uso

- Ejecucion de Qwen4-35B-A3B con NInfer-all: descargar la tabla junto con una conversion NInfer del modelo y pasarla con `--ngram-table` para que el motor resuelva las filas PLE.
- Despliegue en servidor con `ninfer-serve`: el ejemplo de la model card arranca el modelo UD-Q4_K_M con residencia de expertos en host y contexto maximo de 32768, usando la tabla IQ4_NL.
- Verificacion de integridad en produccion: comparar el SHA-256 de las filas con `SHA256SUMS` antes de desplegar para garantizar que la tabla no se ha corrompido.
- Reproducibilidad de conversiones: regenerar las tablas con los comandos documentados a partir de la revision `85a51187` de `unsloth/Qwen4-35B-A3B-GGUF` y contrastar el resultado con los ficheros publicados.
- Evaluacion de calidad con perplexity: usar la tabla IQ4_NL o Q8_0 segun el modelo y medir sobre el sample WikiText del repositorio para comparar configuraciones.
- Ahorro de almacenamiento: elegir la tabla IQ4_NL (10,73 GiB) frente a la Q8_0 (20,27 GiB) cuando el espacio en disco o el ancho de banda de carga sean limitantes, aceptando la ligera diferencia de perplexity.

## Benchmarks y rendimiento

La model card incluye perplexity sobre los primeros 40 KB del sample WikiText del repositorio, con KV en BF16 y una RTX A6000:

| Modelo | Tabla IQ4_NL | Tabla Q8_0 |
|---|---:|---:|
| UD-Q4_K_M | 6,586407 | 6,582979 |
| Q8_0 | 6,560306 | 6,565311 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 10,73 GiB para la tabla IQ4_NL y 20,27 GiB para la Q8_0, adicionales al modelo NInfer correspondiente.
- VRAM: no disponible de forma directa; la perplexity se midio en una RTX A6000 (48 GB) con KV en BF16.
- GPU recomendadas: RTX A6000 segun la medicion publicada; no se documentan otras.
- Cabe en GPU de consumo: no disponible.
- Despliegue: exclusivamente mediante NInfer-all (rama `master`, commit `e626020593` o posterior); las builds estandar de NInfer no leen estos ficheros. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Contenido | Filas | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3 | Tabla n-gram PLE de Qwen4-35B-A3B | 160.003.584 x 128 | IQ4_NL y Q8_0 (.ninfer) | Apache 2.0 | NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF | Modelo completo cuantizado (origen de las filas) | No disponible | GGUF | Apache 2.0 | llama.cpp y derivados |
| WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3 | Conversion NInfer del modelo que referencia esta tabla | No disponible | .ninfer | Apache 2.0 | NInfer-all |

No se dispone de artefactos equivalentes de otros autores para comparar directamente.

## Limitaciones y advertencias

- No es un modelo autonomo: sin una conversion NInfer de Qwen4-35B-A3B no sirve para generar texto.
- Solo funciona con NInfer-all; las builds estandar de NInfer no reconocen la familia de modelos ni los formatos `gguf_*`.
- Las tablas de Flash-Next y Edge0 tienen 160 valores por fila y no encajan con estos modelos; usar una tabla incompatible provoca aviso del motor y resultados incorrectos.
- La tabla IQ4_NL introduce una perdida de calidad minima pero medible frente a Q8_0 (perplexity 6,586 frente a 6,583 en UD-Q4_K_M).
- Dependencia de la revision `85a51187` de `unsloth/Qwen4-35B-A3B-GGUF` para reproducir la conversion; cambios en esa revision pueden invalidar los SHA-256.
- El proyecto NInfer-all se financia con recursos propios del autor, que solicita patrocinio; existe riesgo de continuidad del mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero la atribucion a Unsloth y al equipo Qwen de Alibaba Cloud debe conservarse segun `NOTICE`.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas del modelo base en esta informacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Conversion UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Conversion UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Conversion UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Conversion Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
