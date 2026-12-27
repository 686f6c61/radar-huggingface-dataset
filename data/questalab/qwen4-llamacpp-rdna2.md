# QuestaLab/qwen4-llamacpp-rdna2

## Resumen

QuestaLab/qwen4-llamacpp-rdna2 no es un modelo con pesos propios, sino un repositorio de parche y documentación para compilar llama.cpp y ejecutar el modelo Qwen4-35B-A3B en GPU integradas AMD RDNA2, concretamente la Radeon 680M (GFX1033, 12 unidades de cómputo). El repositorio no incluye archivos GGUF ni safetensors: los pesos deben obtenerse del modelo base Qwen/Qwen4-35B-A3B (o de su cuantización de Unsloth). La versión publicada, v1.5-rmkq4, es un parche acumulado sobre upstream llama.cpp en el commit `bca9a749` que modifica 12 ficheros (+1255/-37 líneas) y está empaquetado como parche único en el repositorio de GitHub del autor.

El parche ajusta el kernel de multiplicación matricial de Vulkan para decodificación, activa una calibración de expertos (K10) en el modelo MoE, implementa un esquema de decodificación especulativa híbrida entre SuffixDecoding y el cabezal MTP del modelo, corrige la restauración de slot con LoRA y añade una opción de drenado por submit en prefill. Con la cuantización UD-IQ3_S y la misma máquina (Ryzen 7 7735HS con 32 GiB de RAM compartida vía GTT), el parche reporta mejoras del 42,6 % en pp512 y 38,3 % en pp2048, con apenas +/-1 % en generación (tg128). Es relevante porque demuestra que un MoE de clase 35B con 256 expertos y atención híbrida puede ser útil en hardware de consumo muy limitado si se optimiza el backend de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-35B-A3B: Mixture-of-Experts con 256 expertos, 30 capas Gated DeltaNet (GDN) + 10 capas Qwen Sparse Attention (QSA), cabezal MTP (NextN) y Engram (PLE) |
| Parametros totales | 35B (clase 35B-A3B) |
| Parametros activos | 3B (denominacion A3B; el model card no detalla top-k exacto salvo el k=8 por defecto y K10 opcional) |
| Longitud de contexto | 24K-256K citados como objetivo de trabajo; no se indica límite oficial |
| Tipos de cuantizacion | UD-IQ3_S (~3,4 bits/peso, medida por defecto) y UD-IQ4_XS; referencia BF16 (105,06 GiB en 3 shards) |
| Idiomas soportados | no disponible |
| Licencia | MIT (capa del repositorio y parche); la licencia del modelo base Qwen/Qwen4-35B-A3B no se especifica en esta ficha |
| Formato de pesos | GGUF (para llama.cpp); no se incluyen pesos, solo parche y documentación |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Transformer híbrido con dos tipos de capa de atención: 30 capas de Gated DeltaNet, una atención lineal de estado fijo que calcula el siguiente estado a partir del anterior, y 10 capas de Qwen Sparse Attention, que restringe la atención a bloques de 512 tokens. Además incorpora un cabezal NextN/MTP (multi-token prediction) y un módulo Engram (PLE). Esta combinación reduce el coste cuadrático de la atención en contextos largos y es la que permite trabajar con 24K-256K tokens en hardware modesto, siempre con una cuantización agresiva.

El repositorio no versa sobre el entrenamiento del modelo, sino sobre un parche de llama.cpp v1.5-rmkq4 con cinco cambios funcionales: (1) `rm_kq=4`/`rm_iq=8` en los kernels Vulkan de multiplicación matriz-vector para decodificación, que extiende a todos los AMD RDNA2 la elección de 4 filas por grupo de trabajo que upstream solo aplicaba a GCN; (2) una calibración de expertos K10 que, en decodificación a partir de la capa 16 y con lotes de hasta 8 tokens, evalúa 10 expertos en lugar de 8 y normaliza sobre los 10; (3) decodificación especulativa híbrida entre SuffixDecoding (búsqueda de coincidencias de 3 tokens en el contexto de generación) y el cabezal MTP, eligiendo cada paso el que mayor tasa esperada de aceptación por coste ofrece; (4) un sidecar LoRA por slot (`<slot>.lora` en JSON) para restaurar correctamente la caché tras reinicios; (5) drenado por submit en prefill (modo `submit`) para evitar la degradación del 35 % observada al repetir prefill de 24K en un mismo proceso. Todas estas opciones salvo (1) y (4) están desactivadas por defecto. El parche se distribuye como archivo acumulado de 83 765 bytes con SHA-256 `e597af3fc43b2fd2fcc73084a2ad6ad180f118ba8e629fe4df33c858f728eb09`; la reconstrucción completa a partir de upstream fue verificada fichero a fichero (5 247 archivos, 0 diferencias).

## Capacidades

- Generación de texto y código de propósito general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y generación de código con verificación, con la decodificación especulativa MTP+Suffix habilitada.
- Procesamiento de contextos largos de 24K a 256K tokens, con caché de slot restaurable y preservación de la configuración de LoRA.
- Integración en `llama-server` con API HTTP y mecanismos de slot para conversaciones persistentes.
- Soporte de LoRA en tiempo de ejecución (la versión v1.5 corrige su recuperación tras reinicio).
- No hay evidencia en el model card de tool calling, agentes, capacidades de visión o audio; todas ellas quedan como "no disponible" para esta ficha.

## Casos de uso

- Asistente de código en un PC de 32 GiB con iGPU RDNA2: el modelo base más el parche permite generar código a ~21 tok/s (tg128) y aceptar prompts largos a 234-275 tok/s, un perfil viable para autocompletado y revisión interactiva sin GPU dedicada.
- Tareas de análisis de textos largos de 24K-256K tokens: la combinación GDN+QSA y la caché LoRA por slot facilitan sesiones persistentes con documentos extensos, manteniendo la prefix-cache tras los reinicios del servidor.
- Asistente personal o familiar offline en un mini-PC Ryzen 7 7735HS: al no depender de VRAM dedicada (solo 0,5 GiB en BIOS y hasta 26 GiB de GTT), el coste de propiedad es mucho menor que el de una GPU con 24 GiB.
- Entorno de pruebas para desarrolladores que quieran validar llama.cpp con modelos MoE en Vulkan RDNA2, aplicando el parche y comparando con upstream usando los benchmarks documentados.
- Despliegue de experimentos de decodificación especulativa con MTP en modelos MoE, midiendo el impacto del sufijo híbrido sobre la tasa de aceptación y el throughput real.
- Inferencia en contextos regulados o sin conectividad, ejecutando localmente el parche MIT sobre GGUF de Qwen4-35B-A3B en cuantizaciones de 3,4 bits por peso.

## Benchmarks y rendimiento

Mediciones publicadas en el model card sobre la misma máquina (Ryzen 7 7735HS, Radeon 680M, 32 GiB RAM, GTT de 26 GiB) con UD-IQ3_S y upstream `bca9a749`:

| Prueba | Upstream | v1.5-rmkq4 | Variación |
|---|---:|---:|---:|
| llama-bench pp512 | 164,4 tok/s | 234,5 tok/s | +42,6 % |
| llama-bench pp2048 | 198,8 tok/s | 275,0 tok/s | +38,3 % |
| llama-bench tg32 | 20,78 tok/s | 20,93 tok/s | +0,8 % |
| llama-bench tg128 | 20,97 tok/s | 21,17 tok/s | +0,9 % |
| HellaSwag acc_norm, 400 preguntas | 82,00 % | 82,25 % | +0,25 pt |
| UD-IQ4_XS pp512 | 169,8 tok/s | 242,3 tok/s | +42,7 % |
| UD-IQ4_XS pp2048 | 206,0 tok/s | 278,2 tok/s | +35,1 % |
| UD-IQ4_XS tg128 | 19,92 tok/s | 19,97 tok/s | +0,2 % |

Pruebas end-to-end propias (flujo HTTP con `llama-server`), mismo entorno:

| Prueba | Upstream | v1.5-rmkq4 | Variación |
|---|---:|---:|---:|
| 3 tareas de código en inglés | 29,15 tok/s (2/3 correctas) | 30,65 tok/s (3/3 correctas) | +5,2 % |
| 1 tarea LiveCodeBench Medium (`abc397_c`) | 28,52 tok/s | 27,60 tok/s | -3,2 % |
| Descripción técnica en japonés (`epoll`) | 21,37 tok/s | 20,10 tok/s | -6,0 % |
| Prefill de 24K tokens (2.ª pasada consecutiva) | 100,55 s | 103,12 s | +2,6 % |
| Generación tras prefill de 24K | 27,80 tok/s | 27,91 tok/s | +0,4 % |

Referencia BF16 sin cuantizar: `llama-bench` en CPU con `-dev none -ngl 0` y `--no-warmup` dio pp512 = 7,11 tok/s y pp2048 = 20,08 tok/s; el modelo BF16 ocupa 105,06 GiB en 3 shards y no cabe en los 26 GiB de GTT, por lo que no es comparable con las cifras en GPU. El model card menciona, sin recalcularlos, benchmarks oficiales de Qwen4-35B-A3B del tipo GPQA 86,9 y DeepSWE v1.1 61,8 (12 métricas en total), que solo se listan como referencia en el documento completo.

## Requisitos de hardware

- VRAM/GTT: el entorno validado reserva 0,5 GiB de VRAM dedicada en BIOS y usa 26 GiB de GTT sobre 32 GiB de RAM del sistema. UD-IQ3_S (~3,4 bits) entra holgadamente; UD-IQ4_XS entra también; BF16 (105,06 GiB) no cabe y solo se ejecutó parcialmente en CPU.
- GPU validadas: AMD Radeon 680M (RDNA2, GFX1033, 12 CU). El cambio principal (`rm_kq=4`) aplica a toda la familia AMD RDNA2, pero no hay cifras publicadas para otras iGPU ni para GPU dedicadas.
- GPU dedicadas: no hay datos para A100, H100, RTX 4090 u otros modelos; el card únicamente documenta la iGPU de consumo.
- Opciones de despliegue: compilación manual de llama.cpp aplicando `patches/v1.5-rmkq4.patch` sobre `bca9a749`, con `llama-server` como servidor HTTP, y `llama-bench` para repetir las mediciones. No se documentan paquetes Ollama, compatibilidad con vLLM ni TGI.
- Latencia y throughput: prefill entre 234 y 278 tok/s en los escenarios medidos; decodificación entre 19,9 y 21,2 tok/s en tg128; prefill de 24K tokens en ~100-103 segundos; generación tras 24K en ~27,8-27,9 tok/s.
- Requerimientos adicionales: 32 GiB de RAM totales en la máquina de referencia para sostener la ventana de GTT de 26 GiB y el contexto de 24K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (oficial) | 35B totales / 3B activos | no disponible en esta fuente | no disponible en esta fuente | Hugging Face (`Qwen/Qwen4-35B-A3B`) | Modelo base; precisión BF16 ~105 GiB |
| qwen4-llamacpp-rdna2 (este repo) | Mismo modelo base | 24K-256K citados | MIT (código y parche) | No contiene pesos; solo parche | Rinde ~20-21 tok/s en tg128 y ~235-275 tok/s en pp512 en Radeon 680M |
| Quantización estándar (p. ej. Unsloth GGUF) | Mismo modelo base | no disponible | Según modelo base | GGUF UD-IQ3_S y UD-IQ4_XS | Base usada por este repo; sin parche v1.5, el prefill cae ~38-43 % |

No hay información en el material proporcionado para comparar con modelos equivalentes de otros fabricantes (MoE de 30-40B activos ~3B) ni con implementaciones alternativas (SGLang, TensorRT-LLM, ROCm nativo en estas iGPU); indicar "no disponible".

## Limitaciones y advertencias

- No se incluyen los pesos del modelo: el repositorio solo distribuye el parche y la documentación; hay que descargar Qwen4-35B-A3B o sus cuantizaciones GGUF por separado.
- Las medidas de rendimiento provienen de un único equipo (Ryzen 7 7735HS + Radeon 680M) y de cuantizaciones de baja precisión (IQ3_S/IQ4_XS), lo que introduce degradación potencial frente al BF16.
- HellaSwag acc_norm (82,25 % vs 82,00 %) se midió sobre una submuestra aleatoria de 400 preguntas; la diferencia de 0,25 pt equivale a una sola pregunta y debe considerarse ruido.
- Varias mejoras del parche están desactivadas por defecto (`QWEN4_HYBRID_SUFFIX=1`, `QWEN4_MOE_K_EXEC=10`, `QWEN4_VK_PREFILL_DRAIN_MODE=submit`), por lo que los resultados pueden no ser reproducibles sin leer `config/env/iq4xs-q8engram.env` y `config/run-qwen4.sh`.
- Las pruebas end-to-end propias muestran retrocesos en algunos casos: la tarea LiveCodeBench cae un 3,2 % en generación y el prefill de 24K pasa de 100,55 s a 103,12 s en la segunda pasada (+2,6 %). No son mejoras universales.
- La licencia MIT cubre el parche y los scripts del repositorio; la licencia del modelo base Qwen/Qwen4-35B-A3B no se indica en la información disponible y debe verificarse antes de uso comercial.
- No se proporciona información sobre sesgos, riesgos de alucinación específicos del modelo, ni idiomas cubiertos más allá de las pruebas en inglés y japonés; las pruebas no permiten inferir calidad multilingüe.
- El parche se aplica a un commit concreto (`bca9a749`); con versiones posteriores de llama.cpp las rutas y kernels pueden haber cambiado y el parche no aplicar.
- Longitud de contexto efectiva en producción: aunque se cita 256K, las pruebas documentadas sólo llegan a 24K tokens, así que no hay evidencia publicada de calidad a más de 24K.

## Enlaces

- Hugging Face: https://huggingface.co/QuestaLab/qwen4-llamacpp-rdna2
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del parche y scripts: https://github.com/lykeion-dev/llama-cpp-qwen4-rdna2
- Cuantizaciones GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
