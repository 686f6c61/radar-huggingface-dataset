# WaveCut/Flint-UD-Q4_K_XL-NInfer-all

## Resumen

Flint-UD-Q4_K_XL-NInfer-all es un artefacto de inferencia en formato nativo `.ninfer` (version 3) generado por WaveCut a partir del modelo Flint de RecursiveSI, un modelo de mezcla de expertos (MoE) de 39,8 mil millones de parametros con unos 2,5 mil millones activos por token, disenado para agentes de programacion. El artefacto parte del GGUF UD-Q4_K_XL publicado por Unsloth y conserva los bloques ggml del GGUF byte a byte, sin recuantizar: el motor multiplica los bloques directamente en su representacion original.

Su relevancia es operativa mas que arquitectonica: permite ejecutar el modelo completo en un unico fichero `.ninfer` de 23,4 GiB, con hasta 64 peticiones concurrentes, reutilizacion de prefijo de prompt, canal separado de razonamiento, tool calls en formato OpenAI (compatibles con las de GLM-4.7), salida estructurada, decodificacion especulativa por busqueda en contexto y expertos enrutados ubicados en GPU, en memoria fijada del host o leidos directamente del fichero. La contrapartida es la dependencia estricta de un fork del motor: solo funciona con NInfer-all, no con NInfer upstream.

El modelo subyacente esta orientado a codigo, razonamiento y uso de herramientas, con 49 bloques de atencion de los que 35 son de ventana deslizante de 513 posiciones con RoPE y 14 son de atencion completa sin codificacion posicional, mas 47 bloques MoE con 256 expertos enrutados y 6 activos por token. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida: 49 bloques (35 de ventana deslizante de 513 posiciones con RoPE, 14 de atencion completa sin codificacion posicional); bloques 0 y 1 con MLP denso SwiGLU de 6144; 47 bloques MoE con 256 expertos enrutados, 6 por token y expertos compartidos de 1024 |
| Parametros totales | 39,8 B |
| Parametros activos | Aproximadamente 2,5 B por token |
| Longitud de contexto | No disponible (la ventana de atencion deslizante es de 513 posiciones; el contexto maximo declarado no figura en la informacion) |
| Tipos de cuantizacion | IQ3_S, Q4_K, Q5_K, Q6_K, Q8_0, IQ4_XS y FP32 segun componente; el repositorio contiene 293 objetos FP32, 159 Q8_0, 85 Q5_K, 43 IQ4_XS, 3 Q4_K, 1 Q6_K y 1 IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (NInfer v3), un unico fichero de 25.109.604.096 bytes (23,4 GiB), SHA-256 `601165e76d16a6e9abe46a0cbec007215b47936cc8085a463a872d9fc37d8d97`; derivado del GGUF UD-Q4_K_XL de Unsloth |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con enrutamiento por sigmoid renormado: 256 expertos por bloque, 6 seleccionados por token, mas un experto compartido de dimension 1024 en cada uno de los 47 bloques MoE. Los bancos gate/up de los expertos enrutados se almacenan en IQ4_XS, Q5_K, Q4_K o IQ3_S y los bancos down en Q5_K, IQ4_XS, Q6_K u Q8_0, eligiendo el formato bloque a bloque segun el GGUF de origen; cada experto intercala sus filas gate con las up (2 × 512) y tiene 2048 filas down. La tabla de tokens y la cabeza de salida sin ligar (150.144 tokens) estan en Q8_0, mientras que las filas del router, normas, normas QK por cabeza y attention sinks se mantienen en FP32 (las filas BF16 del router se ensanchan de forma exacta).

El artefacto no entrena ni ajusta nada: es una conversion del GGUF de Unsloth con la receta `flint_gguf` del conversor de NInfer-all, que tarda unos 35 segundos en un contenedor de 64 CPU. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La innovacion tecnica del artefacto esta en el motor: decodificacion especulativa por busqueda en contexto, procesamiento de hasta 64 peticiones concurrentes con reutilizacion de prefijo y colocacion configurable de los expertos enrutados.

## Capacidades

- Generacion de texto orientada a codigo y razonamiento, segun los tags del modelo (`coding`, `reasoning`).
- Tool calling / function calling con llamadas devueltas en el esquema OpenAI, mapeadas desde el formato GLM-4.7 que emite el modelo.
- Uso como agente: soporte de razonamiento multi-paso y decisiones tipadas (typed decisions).
- Canal de razonamiento separado del texto de respuesta.
- Salida estructurada.
- Modo de generacion especulativa mediante busqueda en contexto integrado en el motor.
- Atencion con ventana deslizante de 513 posiciones en 35 de los 49 bloques, lo que reduce coste de atencion en secuencias largas.
- Capacidades multilingues: no disponibles en la informacion.
- Vision y audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Agentes de programacion autonomos: el modelo encadena llamadas a herramientas (lectura de ficheros, ejecucion de comandos, parches) con razonamiento multi-paso y devuelve tool calls en formato OpenAI, lo que permite conectarlo a frameworks de agentes sin capa de traduccion adicional.
- Integracion en IDE y asistentes de codigo con alta concurrencia: hasta 64 peticiones simultaneas con reutilizacion de prefijo de prompt encajan con multiples editores o sesiones compartiendo un mismo prefijo de repositorio o contexto de proyecto.
- Pipelines de CI/CD con salida estructurada: la salida estructurada y las decisiones tipadas permiten generar informes de revision, triaje de fallos o clasificacion de incidencias con un esquema fijo que consume el pipeline.
- Razonamiento sobre repositorios grandes con presupuesto de memoria ajustado: el razonamiento corregido con atencion deslizante de 513 posiciones en la mayoria de bloques reduce el coste de atencion y permite sostener conversaciones largas dentro de los 23,4 GiB del fichero.
- Despliegue en servidor con expertos descargados en caliente: los expertos enrutados pueden residir en GPU, en memoria fijada del host o leerse del propio fichero, lo que permite servir el modelo de 39,8 B en una GPU de consumo a cambio de latencia en los expertos no residentes.
- Generacion asistida con decodificacion especulativa por busqueda en contexto: en tareas repetitivas sobre un mismo repositorio o documentos, el motor reutiliza coincidencias del contexto para acelerar la generacion sin necesidad de un modelo borrador.
- Automatizacion interna de atencion a desarrolladores: un asistente que lee issues, ejecuta consultas a herramientas internas y propone PRs, con trazabilidad del razonamiento en un canal separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de benchmarks de agente.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 23,4 GiB, de modo que la carga total de pesos exige aproximadamente 24 GiB de VRAM si todos los expertos residen en GPU; la colocacion parcial (expertos en memoria fijada del host o leidos del fichero) reduce la VRAM a costa de latencia.
- GPU recomendadas: no disponible en la informacion proporcionada. Las imagenes Docker publicadas apuntan a CUDA 13.4 como opcion principal y CUDA 12.9 para Pascal y Volta.
- Cabe en GPU de consumo: si los pesos caben integramente en 24 GiB o si se usa colocacion parcial de expertos; la informacion no detalla modelos concretos.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), instalado desde sus releases de GitHub o mediante la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. NInfer upstream y el resto de motores (vLLM, llama.cpp, Ollama, TGI) rechazan o no soportan este fichero.
- Latencia y throughput estimados: no disponibles. Se conoce el soporte de hasta 64 peticiones concurrentes con reutilizacion de prefijo y de decodificacion especulativa por busqueda en contexto, sin cifras publicadas.
- Requisito de version: hace falta un build de NInfer-all desde `e1f2d961` en adelante; los anteriores decodifican algunos prompts como basura. La familia Flint solo existe en esa linea desde el commit `25fda583`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Flint-UD-Q4_K_XL-NInfer-all (este) | 39,8 B | ~2,5 B | no disponible (ventana deslizante de 513 en 35 bloques) | Apache 2.0 | `.ninfer` v3, solo NInfer-all |
| RecursiveSI/flint (original) | 39,8 B | ~2,5 B | no disponible | Apache 2.0 | safetensors, revision `2a247be0` |
| unsloth/flint-GGUF (UD-Q4_K_XL) | 39,8 B | ~2,5 B | no disponible | Apache 2.0 | GGUF, revision `20468edf` |

No se dispone de alternativas externas con datos verificables en la informacion proporcionada para comparar rendimiento frente a modelos de otra familia y tamano equivalente.

## Limitaciones y advertencias

- Dependencia de un fork no oficial: el artefacto solo se ejecuta en NInfer-all; NInfer upstream no soporta la familia Flint ni los formatos `gguf_*`. El mantenimiento del motor depende de un solo autor que declara buscar patrocinadores para costear las GPU.
- Riesgo de corrupcion en versiones antiguas: builds anteriores a `e1f2d961` decodifican algunos prompts a texto basura; hay que fijar la version del binario o de la imagen Docker en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue obliga a usar el motor NInfer-all; conviene revisar la licencia y las condiciones del fork antes de integrarlo en un producto.
- Sin datos de calidad: no hay benchmarks publicados del modelo ni del artefacto frente al safetensors original o al GGUF de origen, por lo que no se puede cuantificar la perdida residual de la cuantizacion UD-Q4_K_XL.
- Sesgos y multilingue: no hay informacion sobre sesgos conocidos ni sobre idiomas soportados; el pipeline no declara capacidades multilingues verificadas.
- Alucinacion: no hay evaluaciones publicadas de fidelidad en tareas de agente o tool calling; en codigo y llamadas a herramientas se recomienda validacion de esquemas y ejecucion en sandbox.
- Contexto: no consta la longitud maxima de contexto; la atencion con ventana deslizante de 513 posiciones en 35 de 49 bloques implica que la informacion lejana depende de los 14 bloques de atencion completa y del estado residual.
- Artefacto unico de 23,4 GiB con SHA-256 publicado: conviene verificar la integridad (`SHA256SUMS`, `NOTICE`, informe de conversion) tras la descarga antes de servir en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Flint-UD-Q4_K_XL-NInfer-all
- Modelo base: https://huggingface.co/RecursiveSI/flint
- GGUF de origen: https://huggingface.co/unsloth/flint-GGUF
- Motor NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (CUDA 12.9 para Pascal y Volta)
- Contacto del autor para patrocinio: https://selit.ski/#contact
