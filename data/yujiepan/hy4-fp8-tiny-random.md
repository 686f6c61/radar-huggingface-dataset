# yujiepan/hy4-fp8-tiny-random

## Resumen

`yujiepan/hy4-fp8-tiny-random` es un checkpoint diminuto de inicializacion aleatoria derivado del modelo `tencent/Hy4-FP8`, publicado por el usuario yujiepan. No es un modelo entrenado ni utilizable en produccion: es un artefacto de test y depuracion que reproduce fielmente la arquitectura, el descriptor de cuantizacion y las rutas de tensores del modelo original, pero con dimensiones reducidas para que quepa en un unico fichero de 108,9 MB. Resulta relevante para desarrolladores que necesitan validar pipelines de carga, kernels de cuantizacion FP8 por bloques o integraciones con SGLang sin descargar los 786 GB del checkpoint completo.

El modelo base pertenece a la familia Hy4-VL de Tencent, un transformer multimodal de tipo Mixture-of-Experts con atencion MLA, Hyper-Connections independientes, indexer de atencion dispersa y decodificacion especulativa DFly2. El checkpoint tiny conserva esa estructura con 10 capas de backbone (1 densa + 9 MoE), anchura oculta de 128, 32 expertos enrutados con top-k 8 y un experto compartido, ademas de una torre de vision de 4 capas.

La licencia y los idiomas soportados no estan declarados en la informacion disponible. El repositorio tiene 81 descargas, 0 likes y fue creado el 24 de noviembre de 2026. Al ser un modelo de inicializacion aleatoria, sus salidas no tienen significado semantico; su valor es exclusivamente estructural y de compatibilidad con el stack de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Hy4-VL (MoE con MLA, Hyper-Connections, indexer disperso, DFly2) |
| Parametros totales | 70.017.254 |
| Parametros activos | no disponible (top-k 8 de 32 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible en el modelo tiny; el ejemplo de SGLang usa 4096 |
| Tipos de cuantizacion | Block FP8 E4M3 con escalas F32 en bloques 128x128; matrices de tokens, ViT y atencion de capa 0 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 108,9 MB) |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | tencent/Hy4-FP8 |
| Vocabulario | 120.832 filas, embeddings no atados |
| Capas de backbone | 10 (1 densa + 9 MoE) |
| Anchura oculta | 128 |
| Expertos enrutados / top-k / compartidos | 32 / 8 / 1 |
| Tamano intermedio de experto | 256 |
| Cabezas Q; dimensiones no-RoPE / RoPE / V | 8; 32 / 64 / 32 |
| Rango LoRA Q / KV | 64 / 512 |
| Cabezas de indexer / dimension / top-k | 32 / 128 / 2.048 |
| Capas de vision / anchura / anchura de salida | 4 / 64 / 128 |
| Capas draft DFly2 | 5 capas MLA densas con fusion y correccion oculta |

## Arquitectura y entrenamiento

El checkpoint replica la topologia de Hy4-VL: un backbone transformer con 10 capas, de las cuales la primera es densa y las nueve restantes son Mixture-of-Experts. Cada capa MoE contiene 32 expertos enrutados con top-k 8 y un experto compartido, con tamano intermedio de 256. La atencion usa MLA (Multi-head Latent Attention) con rangos LoRA de 64 para Q y 512 para KV, gating elementwise, sinks aprendidos y clamp SwiGLU con valor 10. Incorpora ademas Hyper-Connections independientes con 4 flujos y pre-ramas con compuerta, y un indexer de atencion dispersa con 32 cabezas, dimension 128 y top-k 2.048, activo en las capas 0, 1 y despues cada cuatro capas.

La cuantizacion es block FP8 E4M3 con escalas F32 en bloques de 128x128, gestionada mediante compressed-tensors. Los expertos enrutados se almacenan por experto con tensores `experts.E.{gate,up,down}_proj.weight` y sus escalas asociadas, con bloques de 128x128 teselados por techo. La restriccion de SM90 de que la dimension de reduccion del GEMM sea multiplo de 128 obliga a que `hidden_size` sea 128 en esta variante. Las matrices de tokens BF16 no atadas dominan el tamano del repositorio (unos 62 MB con anchura 128). Incluye una cabeza draft DFly2 con 5 capas MLA densas para decodificacion especulativa. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO, ya que el modelo es de inicializacion aleatoria.

## Capacidades

- Generacion de texto multimodal: acepta entradas de texto, imagen y video mediante los marcadores `<image>` y `<video>` en el prompt.
- Conversacion multi-turno: pipeline `image-text-to-text` con plantilla conversacional.
- Tool calling: el ejemplo de SGLang activa `--tool-call-parser auto`.
- Razonamiento: el ejemplo de SGLang activa `--reasoning-parser auto`, lo que sugiere soporte de modo de razonamiento con etiquetas think en el modelo base.
- Decodificacion especulativa: estructura DFly2 con 5 capas draft para acelerar la generacion.
- Compatibilidad con endpoints: tag `endpoints_compatible`, pensado para servir via API compatible con OpenAI.
- Capacidades reales: al ser un modelo de inicializacion aleatoria, ninguna de estas capacidades produce salidas coherentes; solo son verificables a nivel de estructura y de carga.

## Casos de uso

- Validacion de kernels FP8 en SGLang: permite comprobar que la ruta de block FP8 E4M3 con bloques 128x128 y las exclusiones BF16 se cargan correctamente en GPUs SM90 sin necesidad de descargar el checkpoint completo de 786 GB.
- Test de integracion continua: al ocupar 108,9 MB, se puede incluir en suites de CI para verificar que los cambios en el cargador de transformers o en el parser de configuracion no rompen modelos Hy4-VL.
- Depuracion de la torre de vision: con 4 capas y anchura 64, permite trazar el flujo de tensores de imagen y video a traves del proyector y del backbone sin coste computacional relevante.
- Desarrollo de parsers de tool calling y razonamiento: sirve para probar el comportamiento de `--tool-call-parser auto` y `--reasoning-parser auto` en SGLang antes de desplegar el modelo real.
- Verificacion de decodificacion especulativa DFly2: la estructura draft de 5 capas MLA densas permite validar la logica de fusion y correccion oculta en un entorno controlado.
- Pruebas de compatibilidad de endpoints: valida el servidor OpenAI-compatible de SGLang con peticiones de chat, imagen y video antes de migrar al checkpoint completo.
- Referencia de arquitectura para investigadores: documenta de forma compacta las dimensiones, el cadence del indexer y el layout de expertos de Hy4-VL para reproducir la topologia en otros experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo de inicializacion aleatoria, cualquier metrica de calidad seria carente de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para los 70 millones de parametros; el fichero de pesos ocupa 108,9 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA capaz de ejecutar los kernels FP8 de SGLang; el autor verifico el ejemplo en una H20 con driver 535 y pila CUDA 13.
- GPU de consumo: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante), aunque la ruta block FP8 de SM90 puede no estar disponible en todas ellas.
- Opciones de despliegue: SGLang con el PR #51672 (no incluido en wheel publicado), instalado sobre torch 2.14.1+cu130, flashinfer 0.7.4, `sgl-fa3` y `sgl-flash-mla`, con `SGLANG_SKIP_SGL_KERNEL_VERSION_CHECK=1`. Tambien es cargable con transformers al ser la libreria declarada.
- Configuracion de ejemplo: `--tp 2 --dtype bfloat16 --context-length 4096`.
- Latencia y throughput: no disponibles; al ser un modelo tiny, las mediciones no serian representativas del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Proposito |
|---|---|---|---|---|---|
| yujiepan/hy4-fp8-tiny-random | 70 M | no disponible (ejemplo a 4096) | no disponible | Hugging Face, 81 descargas | Test y depuracion de la arquitectura Hy4-VL FP8 |
| tencent/Hy4-FP8 | 11,58 B BF16 + 77,35 M F32 + 762,82 B F8_E4M3 en tensores | no disponible | no disponible | Hugging Face, 786,31 GB en 245 ficheros | Modelo multimodal de produccion |
| Otros checkpoints tiny-random de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (modelos tiny de test) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de inicializacion aleatoria: no ha sido entrenado, por lo que genera salidas sin sentido y no debe usarse para inferencia real ni para evaluar calidad.
- Sesgos: no aplicables al no haber entrenamiento; no obstante, hereda la estructura del modelo base, cuyos sesgos no estan documentados en esta informacion.
- Alucinacion: irrelevante en el sentido estadistico, pero cualquier salida es esencialmente ruido.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan declarados; el ejemplo de SGLang usa 4096 tokens.
- Licencia: no disponible, lo que impide confirmar si el uso comercial esta permitido. Conviene consultar la licencia de `tencent/Hy4-FP8` antes de cualquier uso derivado.
- Dependencia de un PR no publicado: el soporte block FP8 de Hy4-VL en SGLang vive en el PR #51672 y requiere instalar desde un commit concreto, no desde un wheel estable.
- Requisitos de entorno estrictos: CUDA 13, torch 2.14.1+cu130, flashinfer 0.7.4 y variables de entorno especificas; en H20 con driver 535 hay que anteponer `libcuda.so.1` de `cuda-compat-13` a `LD_LIBRARY_PATH` y `LIBRARY_PATH`.
- Restriccion de forma: la variante tiny usa `hidden_size=128` por la exigencia de SM90 de que la dimension de reduccion del GEMM sea multiplo de 128, por lo que no puede reutilizar la anchura del hermano BF16.
- Generado automaticamente: el repositorio indica que fue creado por DeepSeek-V4.1-Flash, lo que conviene tener en cuenta al auditar su contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yujiepan/hy4-fp8-tiny-random
- Modelo base: https://huggingface.co/tencent/Hy4-FP8
- Codigo de creacion: https://huggingface.co/yujiepan/hy4-fp8-tiny-random/blob/main/.meta/create_model.py
- Estructura del modelo: https://huggingface.co/yujiepan/hy4-fp8-tiny-random/blob/main/.meta/model.log
- Entorno de creacion: https://huggingface.co/yujiepan/hy4-fp8-tiny-random/blob/main/.meta/env.json
- PR de SGLang con soporte Hy4-VL block FP8: https://github.com/sgl-project/sglang/pull/51672
- Commit de SGLang usado en el ejemplo: https://github.com/sgl-project/sglang/commit/a0804a2f99719f5666ed2018e5d00a75645de6a8
