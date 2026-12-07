# ryugyosoft/onwx-src

## Resumen

onwx-src es el repositorio de código fuente de los programas para la NPU XDNA2 integrada en los procesadores AMD Ryzen AI, publicados por el desarrollador ryugyosoft bajo licencia Apache 2.0. No se trata de un modelo de lenguaje en sí, sino del conjunto de fuentes —kernels en C++ sobre AIE API, scripts de diseño IRON / mlir-aie y utilidades de compilación— a partir de los cuales se generan los artefactos binarios (`*.xclbin` e `insts*.bin` / `*.insts`) que distribuyen los repositorios onwx, onwx-music, onwx-dash y los modelos `*-onwx`.

El material cubre el pipeline completo de inferencia sobre la NPU: el decodificado del LLM (`xd_main`, con soporte declarado para Qwen3.5 / 3.6 / 4, llm-jp, Bonsai 2 y LFM2.5 en variante `lfx`), la verificación MTP de Bonsai 2.5 27B, la atención de prompt (`pfa_attention`), el glue de prompt (`pfx_glue`), GEMM de expertos MoE (`pfx_moe_mx`), GEMM de visión ViT (`vision_mghl`), GEMM para onwx-dash (`halo_gemm`) y los bloques DiT y VAE de onwx-music (`music_xd`). Su relevancia es práctica: permite recompilar y adaptar los binarios a un entorno propio en lugar de depender de artefactos precompilados.

El repositorio no incluye pesos de modelo, tokenizador ni pipeline de Hugging Face; es exclusivamente código y scripts. La model card advierte además de que una parte de las fuentes se perdió por un incidente en la carpeta de trabajo y está en proceso de restauración, por lo que la cobertura actual es parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; conjunto de kernels C++ (AIE API) y scripts IRON / mlir-aie para NPU AMD XDNA2 |
| Parametros totales | no disponible (no aplica; repositorio de código) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo onwx que consuma los binarios) |
| Tipos de cuantizacion | no disponible como tal; se mencionan variantes int8 KV en las fuentes pendientes de restaurar |
| Idiomas soportados | no disponible (el código y la documentación están en japonés e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; se generan `*.xclbin` e `insts*.bin` / `*.insts` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Su contenido son implementaciones de kernels para la arquitectura XDNA2 de AMD, escritas en C++ sobre la AIE API y orquestadas mediante IRON y mlir-aie, con compilación a través de llvm-aie (Peano) y XRT. El entorno de referencia declarado es mlir-aie 1.3.4 con llvm-aie y XRT sobre Linux en contenedor Ubuntu; el script de entorno de ejemplo se ubica en `pfa_attention/nas_pfa7/wenv.sh`.

La estructura de carpetas refleja las fases de inferencia: `xd_main` contiene el plan de decodificado (`plans/final.xclbin`), `pfa_attention` los planes de atención de prompt (`pfx/m*/pfa3`, `pfa5r1`, `pfa5r2`, incluida una versión de 64 bloques fechada el 2026-12-07), `pfx_glue` el encadenamiento de prompt, `pfx_moe_mx` los GEMM de expertos MoE (`mx_up`, `mx_dn`), `vision_mghl` los GEMM de ViT, `halo_gemm` los GEMM de onwx-dash y `music_xd` los bloques DiT (`mg_*`, `mghl_*`, `me_*`), VAE (`mv_*`) y fusión de VAE (`cv*`, `fin*`, `ru*`). `bonsai25_dec_vt` aporta el decodificado y la verificación MTP de Bonsai 2.5 27B, y `poc_allnpu` conserva el primer prototipo de prefills íntegramente en NPU como referencia.

## Capacidades

- Generación de binarios de decodificado de LLM para NPU XDNA2, con planes declarados para Qwen3.5, Qwen3.6, Qwen4, llm-jp, Bonsai 2 y LFM2.5 (variante `lfx`).
- Verificación MTP (multi-token prediction) para Bonsai 2.5 27B y para modelos de 9B, esta última pendiente de restauración en su versión int8 KV.
- Atención de prompt optimizada para NPU, con varias generaciones de planes (`pfa3`, `pfa5r1`, `pfa5r2`) y una versión de 64 bloques.
- GEMM de expertos para arquitecturas MoE (`mx_up`, `mx_dn`), aunque sin los scripts de diseño correspondientes.
- GEMM para visión (ViT) y para el pipeline de onwx-dash.
- Bloques DiT, VAE y fusión de VAE para el pipeline de generación musical de onwx-music.
- Soporte de decodificado con caché KV en int8 en algunas variantes (según las fuentes pendientes de restaurar).
- No incluye tool calling, function calling, agentes ni capacidades lingüísticas propias: estas dependen del modelo onwx que consuma los binarios.

## Casos de uso

- Recompilación de binarios para un entorno propio: partiendo de `wenv.sh` y de los scripts de build, un desarrollador puede regenerar `final.xclbin` e `insts*.bin` ajustados a su versión de mlir-aie, llvm-aie y XRT, en lugar de depender de artefactos precompilados.
- Adaptación del decodificado a nuevas variantes de modelo: la carpeta `xd_main` sirve de base para portar el plan de decodificado a otros LLM compatibles con la misma estructura de capas y atención.
- Aceleración de la fase de prompt en Ryzen AI: los planes de `pfa_attention` y `pfx_glue` permiten trasladar la atención y el encadenamiento de prompt a la NPU, reduciendo el coste de prefill en CPU/GPU.
- Investigación sobre MTP en NPU: `bonsai25_dec_vt` ofrece una implementación de referencia de decodificado con verificación multi-token, útil para estudiar el equilibrio entre aceptación especulativa y coste por token.
- Inferencia de visión sobre NPU: los GEMM de `vision_mghl` permiten integrar un codificador ViT en el mismo pipeline acelerado, por ejemplo para tareas de captioning o VQA dentro de onwx.
- Generación musical acelerada: `music_xd` proporciona los bloques DiT y VAE necesarios para ejecutar onwx-music sobre la NPU, con las etapas de fusión de VAE ya implementadas.
- Estudio comparativo de kernels AIE: los scripts de diseño y los kernels C++ constituyen material didáctico para entender cómo se mapean GEMM, atención y convoluciones sobre la matriz de tiles de XDNA2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 integrada en procesadores AMD Ryzen AI; el repositorio no contempla ejecución en otras plataformas.
- Entorno de compilación: Linux (contenedor Ubuntu), mlir-aie 1.3.4 (IRON), llvm-aie (Peano) y XRT.
- VRAM estimada: no disponible; el consumo depende del modelo onwx que use los binarios y de si el decodificado corre íntegramente en NPU o reparte capas con CPU/GPU.
- GPU dedicada: no requerida para la ejecución en NPU; no se documentan requisitos de GPU para el build.
- Opciones de despliegue: los artefactos generados se consumen desde los repositorios onwx, onwx-music, onwx-dash y los modelos `*-onwx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Plataforma objetivo | Tipo de contenido | Licencia | Estado |
|---|---|---|---|---|
| onwx-src (ryugyosoft) | NPU AMD XDNA2 (Ryzen AI) | Fuentes de kernels y scripts de build | Apache 2.0 | Parcial, en restauración |
| onwx (ryugyosoft) | NPU AMD XDNA2 | Modelos y binarios distribuidos | Apache 2.0 | Publicado |
| mlir-aie (AMD) | NPU AMD XDNA / XDNA2 | Compilador y utilidades IRON | no disponible en la información | Proyecto upstream |
| llvm-aie / Peano (AMD) | NPU AMD XDNA / XDNA2 | Toolchain de compilación | no disponible en la información | Proyecto upstream |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio contiene código, no pesos: no puede evaluarse como modelo de lenguaje ni produce salidas de texto por sí mismo.
- Cobertura incompleta: faltan el `ver.xclbin` de verificación MTP de Qwen3.6 / Qwen4, los GEMM de prompt `pfx/m*/gemm*` y `wq`, los planes DeltaNet `pfx/m*/dnp` y `dnr`, el despliegue de pesos `pfx/dqg_at` y `dqg_dn`, la verificación MTP de 9B en versión int8 KV, el prefill antiguo con int8 KV y los scripts de diseño del GEMM MoE.
- Los scripts incluyen rutas absolutas del entorno del autor (`/work`, `%USERPROFILE%\...`), por lo que requieren edición antes de reutilizarse.
- Los scripts de prueba (`q_*.ps1`, `t_*.py`) se distribuyen tal cual, sin limpieza ni garantías de funcionamiento.
- Dependencia estricta de versiones concretas de mlir-aie, llvm-aie y XRT; cambios de versión pueden romper el build.
- Sin métricas publicadas de latencia, throughput ni calidad, no es posible validar el rendimiento en producción.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y conservación del aviso de licencia; no se documentan restricciones adicionales.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas propias, al no ser un modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onwx-src
- Repositorio onwx: https://huggingface.co/ryugyosoft/onwx
- Documentación en inglés del repositorio: `README_en.md` dentro del propio repositorio
- mlir-aie (AMD): no disponible en la información proporcionada
- llvm-aie / Peano (AMD): no disponible en la información proporcionada
- XRT (Xilinx Runtime): no disponible en la información proporcionada
