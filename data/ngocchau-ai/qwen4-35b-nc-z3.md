# ngocchau-ai/Qwen4-35b-NC-z3

## Resumen

Qwen4-35b-NC-z3 es una distribucion experimental de Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 publicado por el equipo Qwen. La prepara el usuario ngocchau-ai y aplica un proceso propio de "compresion asimetrica" sobre la tabla n-gram (`per_layer_token_embd`, 20.5 mil millones de valores) del modelo base, reduciendola de 40.96 GB en BF16 (o 11.52 GB en la version IQ4_NL de Unsloth) a 7.68 GB con 3 bits por valor. El nucleo del modelo es el GGUF UD-IQ1_S publicado por Unsloth y copiado byte a byte sin cambios; solo se modifica la tabla.

El resultado es un paquete de 17.4 GB que se ejecuta con llama.cpp sin modificar mediante un pequeno programa auxiliar (`z3run`, distribuido como binario compilado para Linux x64 y Windows) que presenta la tabla comprimida como un archivo normal y descodifica solo las filas leidas. Segun el autor, la perdida de perplejidad respecto a la misma version con tabla IQ4_NL es del 0.49% (media geometrica, 32 ventanas, Linux). Se trata de una prueba de concepto para evaluar el metodo de compresion, no de un build recomendado para produccion.

La relevancia es doble: por un lado, muestra una tecnica de compresion de tablas de embeddings n-gram en modelos MoE de gran tamano activo reducido; por otro, ejemplifica el ecosistema de cuantizaciones comunitarias sobre modelos Qwen, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B) con tabla n-gram `per_layer_token_embd` por capa; no se detalla mas en la informacion disponible |
| Parametros totales | 35 mil millones en el modelo base (35B); 20.5 mil millones de valores en la tabla n-gram |
| Parametros activos | 3 mil millones (A3B) segun el nombre del modelo base |
| Longitud de contexto | No disponible en la ficha; los ejemplos de ejecucion usan `-c 4096` |
| Tipos de cuantizacion | Nucleo GGUF UD-IQ1_S (Unsloth, IQ1_S con dynamic quantization); tabla n-gram a 3 bits por valor; tabla de referencia IQ4_NL |
| Idiomas soportados | No disponibles (la model card menciona evaluaciones en vietnamita, matematicas, codigo y Wikitext) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards de 2 partes) + archivo `.z3` para la tabla n-gram |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B original, un transformer MoE con 35 mil millones de parametros totales y 3 mil millones activos por token, segun la nomenclatura del ID. La particularidad de esta distribucion es la tabla n-gram `per_layer_token_embd`, compuesta por 20.5 mil millones de valores que se almacenan en BF16 en el modelo original. Ngocchau-ai la recompone a partir de la tabla BF16 leida del repositorio de Unsloth y la recomprime a 3 bits por valor, pasando de 11.52 GB en IQ4_NL a 7.68 GB. El nucleo UD-IQ1_S de Unsloth no se toca.

No hay datos de entrenamiento propios: es un build derivado, no se ha reentrenado. El metodo de compresion no esta publicado; `z3run` se entrega como binario. En Linux se apoya en FUSE (`fusermount3`, paquete `fuse3`) y en Windows en el driver Dokan 2 (2.3.1 probado, LGPL, instalacion separada). El helper anade la opcion `--ple <tabla>` a llama.cpp y desmonta al finalizar; el binario requiere un build de llama.cpp con soporte de Qwen4 y la opcion `--ple`. El autor indica que `--check` verifica la tabla completa y que la huella debe ser `04641588df158ebb`.

## Capacidades

- Generacion de texto con llama.cpp (`llama-server`, `llama-cli`, etc.) y pipeline de text-generation.
- Razonamiento, matematicas y codigo: la model card reporta evaluaciones de perplejidad en esos dominios, aunque no se ejecutaron benchmarks de tareas.
- Capacidades multilingues, incluido vietnamita, segun las pruebas del autor.
- Integracion con llama.cpp mediante el flag `--ple` del helper `z3run`, sin parchear el runtime.
- Descodificacion bajo demanda de filas de la tabla n-gram, sin desempaquetar a disco.
- No se documentan tool calling, function calling, modo thinking, vision ni audio en la informacion disponible, aunque el modelo base Qwen4-35B-A3B podria soportarlos.

## Casos de uso

- Evaluacion de metodos de compresion de tablas n-gram: usar el modelo como banco de pruebas para medir la perdida de perplejidad de la compresion a 3 bits en tareas de matematicas, codigo, vietnamita y Wikitext antes de adoptar el metodo en otros modelos.
- Inferencia en CPU con memoria ajustada: el paquete cabe en 17.4 GB de disco y 16 GB de RAM, permitiendo ejecutar un MoE de 35B en portatiles o VMs sin GPU (por ejemplo, con `-ngl 0 -c 4096` y 4 hilos).
- Experimentacion con modelos Qwen4 en entornos de investigacion: probar el comportamiento de Qwen4-35B-A3B en local con llama.cpp sin necesidad de GPU ni de descargar los 21.27 GB de la version completa con tabla IQ4_NL.
- Reproducir los datos de perplejidad publicados: el autor da la configuracion exacta (contexto 256, 32 ventanas, 4 hilos) para replicar las cifras en Linux y Windows.
- Prototipos de generacion de texto multilingue (en especial vietnamita) en CPU, con conocimiento de que existe una tasa baja de palabras chinas espurias.
- Formacion y validacion de tecnicas de almacenamiento comprimido presentado como archivo estandar a un runtime: el patron de `z3run` + FUSE/Dokan sirve como referencia para integrar tablas comprimidas en otros motores.
- Uso educativo sobre cuantizacion UD-IQ1_S y tablas de embeddings de gran tamano en arquitecturas MoE.

## Benchmarks y rendimiento

Los datos publicados miden la perdida de perplejidad anadida por la tabla comprimida respecto a la misma version con tabla IQ4_NL, no el rendimiento frente al modelo original. Contexto 256, solo CPU.

| Cambio de perplejidad (menor es mejor) | Linux, 32 ventanas | Linux, 8 ventanas | Windows, 32 ventanas | Windows, 8 ventanas |
|---|---|---|---|---|
| Matematicas | +0.62% | +2.33% | +0.80% | +2.48% |
| Vietnamita | -0.01% | +0.07% | -0.15% | -0.21% |
| Codigo | +0.72% | +0.06% | +0.78% | +0.53% |
| Wikitext | +0.62% | +0.10% | +0.96% | +0.05% |
| **Media geometrica** | **+0.49%** | **+0.63%** | **+0.60%** | **+0.70%** |

El intervalo de confianza del 95% para la media Linux con 32 ventanas es de +0.11% a +0.86%. Las 8 ventanas son el primer cuarto de las 32.

Comparativa de tamano y velocidad frente a Unsloth UD-IQ1_S con su tabla IQ4_NL:

| | Unsloth UD-IQ1_S | Este modelo |
|---|---|---|
| Tabla | 11.52 GB | 7.68 GB |
| Total en disco | 21.27 GB | 17.43 GB |
| Generacion, VM Linux, 4 hilos (media de 4 ejecuciones) | 5.53 tok/s | 5.44 tok/s |
| Generacion, portatil Windows, 4 hilos (media de 9 ejecuciones) | 11.42 tok/s | 11.04 tok/s |

Limitaciones declaradas por el autor: los datos muestran la perdida de la tabla, no la del nucleo UD-IQ1_S frente al modelo original; los textos son cortos (8,192 tokens por dominio); solo se midio este nucleo; no se ejecutaron benchmarks de tareas. Las pruebas en Linux usaron el commit oficial `d5805a3` de llama.cpp; las de Windows, un build basado en `9b63a3c` con un formato de tabla adicional no relacionado. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Disco: 17.4 GB libres (18 GB recomendados), idealmente SSD.
- RAM: 16 GB minimo recomendado; el autor indica 32 GB en el portatil de pruebas (Core i5-12450H, Windows 10).
- CPU: 64 bits Intel o AMD con AVX2, FMA y F16C, 4 nucleos o mas. macOS y ARM no estan soportados todavia.
- GPU: no se documenta uso de GPU; los ejemplos usan `-ngl 0` (todo en CPU). No hay datos de VRAM estimada ni de ejecucion en A100, H100 o RTX 4090.
- Despliegue: llama.cpp con soporte de Qwen4 y la opcion `--ple`, mediante `z3run-linux-x64` (FUSE, `fusermount3`) o `z3run.exe` (Dokan 2, 2.3.1). Se puede lanzar `llama-server`, `llama-cli` u otros binarios de llama.cpp a traves del helper.
- Rendimiento: 5.44 tok/s en VM Linux con 4 hilos y 11.04 tok/s en portatil Windows con 4 hilos, medias de 4 y 9 ejecuciones respectivamente, con contexto 256.
- Opciones de vLLM, TGI, Ollama u otros no se mencionan en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35b-NC-z3 (este) | 35B totales / 3B activos | No disponible (ejemplos con 4096) | 17.43 GB (nucleo UD-IQ1_S + tabla 3 bits) | +0.49% perplejidad vs tabla IQ4_NL; 5.44 tok/s Linux VM, 11.04 tok/s Windows | Apache-2.0 | Hugging Face, llama.cpp con `z3run` |
| Unsloth UD-IQ1_S (Qwen4-35B-A3B-GGUF) | 35B totales / 3B activos | No disponible | 21.27 GB con tabla IQ4_NL | Referencia base; 5.53 tok/s Linux VM, 11.42 tok/s Windows | Apache-2.0 | Hugging Face, llama.cpp estandar |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | No disponible (tabla BF16 de 40.96 GB) | No medido en esta ficha | Apache-2.0 | Hugging Face, transformers |

Las tres variantes comparten arquitectura y licencia; difieren en el formato de la tabla n-gram y en el runtime necesario. No hay datos de benchmarks de tareas para ninguna de ellas en la informacion disponible.

## Limitaciones y advertencias

- Release experimental: el propio autor indica que no es para produccion y que sirve para evaluar el proceso de compresion.
- Procedimiento no reproducible: el metodo de compresion no esta publicado y `z3run` se distribuye solo como binario compilado, lo que impide auditar su correccion.
- Dependencias de sistema: Linux requiere FUSE (`fusermount3`); Windows requiere el driver Dokan (LGPL, instalacion separada con permisos de administrador). macOS y ARM no estan soportados.
- Perdida de calidad medida solo en perplejidad y en textos cortos (8,192 tokens por dominio), con un nucleo concreto; no hay benchmarks de tareas ni evaluacion frente al modelo original.
- Problema conocido: en vietnamita aparecen ocasionalmente palabras chinas espurias. En 60 prompts, 3 respuestas con este modelo y 2 con el UD-IQ1_S original; la muestra es demasiado pequena para distinguirlos estadisticamente.
- El nuclo UD-IQ1_S ya es una cuantizacion muy agresiva (IQ1_S), con la perdida de precision que ello implica frente al modelo BF16.
- La licencia Apache-2.0 se hereda de Qwen y Unsloth, pero la tabla modificada y el helper son obra de ngocchau-ai; conviene revisar atribuciones antes de redistribuir.
- Recepcion practicamente nula en Hugging Face (0 descargas, 0 likes) y tamano del repo de 17.4 GB; no hay historial de mantenimiento.
- Riesgo de alucinacion tipico de un modelo de lenguaje cuantizado de 35B/3B activos: no se han publicado evaluaciones especificas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ngocchau-ai/Qwen4-35b-NC-z3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Driver Dokan para Windows: https://github.com/dokan-dev/dokany/releases
- llama.cpp (commit de referencia Linux): `d5805a3`; build Windows: `9b63a3c`
