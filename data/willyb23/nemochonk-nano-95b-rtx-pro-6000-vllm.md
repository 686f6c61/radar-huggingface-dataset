# willyb23/NemoChonk-Nano-95B-RTX-PRO-6000-vLLM

## Resumen

NemoChonk Nano 95B-A7B Preview es un modelo de lenguaje y vision de tipo mixture-of-experts (MoE) desarrollado por Mistral AI, con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token. Este repositorio, publicado por el usuario willyb23, no contiene una copia de los pesos, sino una receta de despliegue para vLLM sobre tarjetas Blackwell de estacion de trabajo (RTX PRO 6000, arquitectura `sm_120`), con parches, Dockerfile y scripts de prueba que aceleran la inferencia.

El objetivo de la receta es optimizar el rendimiento en una sola GPU: segun las mediciones del autor, pasa de 107-109 tok/s a 208-210 tok/s en una peticion de codigo con la RTX PRO 6000 Workstation Edition (400 W), y de 93-94 tok/s a 180-183 tok/s con la Max-Q (300 W). El modelo base esta pensado para tareas de image-text-to-text, tool calling, JSON schema, streaming y ventanas de contexto de hasta 262.144 tokens.

Su relevancia actual radica en que demuestra que un modelo MoE de 95B puede servirse a velocidades competitivas en hardware de estacion de trabajo Blackwell mediante cuantizacion MXFP8/MXFP4, decodificacion especulativa con MTP y kernels especificos de FlashInfer, manteniendo la precision en GSM8K (97,35 %) y MMLU-Pro (85,00 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (linear-attention) y atencion completa; inferida de la model card y la receta |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | Aproximadamente 7B (denominacion A7B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MXFP8, MXFP4, NVFP4 (draft lm head), BF16 (opcional para capas de atencion lineal) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para los parches y scripts; pesos bajo Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Pesos originales de Mistral cargados con `--load-format mistral`; la receta no redistribuye pesos |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95B de parametros totales y unos 7B activos, que combina capas de atencion lineal (linear-attention) con atencion completa y una cabeza de salida de gran tamano. La receta de willyb23 no entrena el modelo: aplica parches a vLLM y kernels de FlashInfer (fork de local-inference-lab, PRs 591, 592 y 593) para acelerar las capas MXFP8, el router y las proyecciones de atencion lineal.

Las innovaciones tecnicas destacables de la receta incluyen: kernel b12x para capas MXFP8, copia NVFP4 de la capa de salida usada solo para drafting (la capa completa sigue verificando cada token), decodificacion especulativa MTP con dos drafts en lugar de tres, kernel de baja latencia para el router y dos capas pequenas, expertos b12x con pesos de 4 bits y activaciones de 8 bits, y conversion a MXFP8 de las proyecciones de atencion lineal en carga (`VLLM_ML5_GDP=mxfp8`). Esta ultima es la unica modificacion aritmetica respecto a lo que distribuye Mistral y se valida con los tests de precision incluidos. Los parches tambien permiten a los agentes de codigo enviar niveles de razonamiento `medium`, `xhigh`, `minimal` y `none`.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con niveles de razonamiento configurables (`medium`, `xhigh`, `minimal`, `none`) mediante parches.
- Generacion de codigo, evaluada con peticiones de codigo y con MMLU-Pro y GSM8K.
- Aritmetica y salida de programas, con 182 aciertos sobre 188 pruebas en prompts largos de hasta 163K tokens.
- Soporte de tool calling y function calling (`--tool-call-parser mistral`, `--enable-auto-tool-choice`).
- Soporte de JSON schema y streaming.
- Capacidades de vision: el pipeline es `image-text-to-text` y la receta indica que las imagenes funcionan.
- Ventana de contexto de 262.144 tokens, con KV cache de 3,8 millones de tokens en una sola tarjeta.
- Decodificacion especulativa MTP con dos drafts y cabeza de borrador cuantizada en NVFP4.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo: con 208-210 tok/s en una sola peticion y soporte de tool calling, el modelo puede integrarse en un IDE o agente de codigo local que ejecute ediciones, ejecute tests y consulte repositorios en una RTX PRO 6000.
- Atencion al cliente automatizada: la ventana de 262.144 tokens y el KV cache de 3,8 millones de tokens permiten mantener conversaciones multi-turno muy largas con historial extenso y documentos adjuntos.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas combinados con texto largo en un unico flujo.
- Agentes multi-paso con tool calling: los niveles de razonamiento configurables y el parser de tool calls de Mistral permiten orquestar agentes que planifican, llaman a herramientas y validan resultados en pipelines de automatizacion.
- Servicio de inferencia en produccion con vLLM: el Dockerfile con vLLM nightly fijado por digest y los parches permiten desplegar un endpoint compatible con la API de vLLM, con 612-670 tok/s agregados a 8 peticiones y 1.120-1.181 tok/s a 32 peticiones.
- Evaluacion de modelos y benchmarking interno: los scripts de `tests/` reproducen GSM8K (1.319), MMLU-Pro (3.000) y pruebas de prompts largos, utiles para validar cambios de cuantizacion antes de desplegar.
- Despliegue en dos tarjetas: con `--tensor-parallel-size 2` y FlashInfer PCIe IPC se alcanzan 231-242 tok/s en una peticion, adecuado para cargas que requieren mas memoria o mayor rendimiento agregado.

## Benchmarks y rendimiento

Resultados medidos por el autor el 2026-12-18 en sus propias tarjetas. "Antes" es el mismo checkpoint con el pull request de vLLM, tres drafts y los expertos Humming.

| Prueba | Antes | Esta receta |
|---|---|---|
| RTX PRO 6000 Workstation Edition (400 W), una peticion de codigo | 107-109 tok/s | 208-210 tok/s |
| RTX PRO 6000 Max-Q (300 W), una peticion de codigo | 93-94 tok/s | 180-183 tok/s |
| Workstation Edition, 8 peticiones, total | 503-531 tok/s | 612-670 tok/s |
| Workstation Edition, 32 peticiones, total | 969-1.094 tok/s | 1.120-1.181 tok/s |
| Ambas tarjetas como un solo motor, una peticion | no disponible | 231-242 tok/s |
| GSM8K (1.319) | 97,27 / 97,12 % | 97,35 % |
| MMLU-Pro (3.000) | 85,00 / 84,70 % | 85,00 % |
| Prompts largos hasta 163K tokens, aritmetica, salida de programas (188) | 179 aciertos | 182 aciertos |

Desglose de la aceleracion en una peticion (tok/s): antes 108; kernel b12x para capas MXFP8 130; copia NVFP4 de la capa de salida para drafting 161; dos drafts en lugar de tres 163; kernel de baja latencia para router y dos capas pequenas 178; expertos b12x con pesos de 4 bits y activaciones de 8 bits 185; proyecciones de atencion lineal en MXFP8 209.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la receta se ejecuta en una RTX PRO 6000 (Workstation Edition de 400 W o Max-Q de 300 W) con `--gpu-memory-utilization 0.90` y KV cache de 3,8 millones de tokens.
- GPU recomendadas: RTX PRO 6000 Workstation Edition (400 W), RTX PRO 6000 Max-Q (300 W); arquitectura Blackwell `sm_120`. Configuracion de dos tarjetas con `--tensor-parallel-size 2` y `VLLM_ALLREDUCE_USE_FLASHINFER_PCIE_IPC=1`.
- Cabe en consumer GPU: no disponible; la receta esta orientada a tarjetas de estacion de trabajo Blackwell.
- Opciones de despliegue: vLLM nightly fijado por digest dentro de un Dockerfile, con parches propios; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 208-210 tok/s en una peticion con Workstation Edition; 180-183 tok/s con Max-Q; 612-670 tok/s agregados con 8 peticiones; 1.120-1.181 tok/s con 32 peticiones; 231-242 tok/s con dos tarjetas en una peticion.
- Imagen Docker: imagen base de 10 GB mas aproximadamente un minuto de construccion.
- Muestreo recomendado por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005`.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La unica comparacion disponible es interna: el mismo checkpoint antes y despues de aplicar la receta, con los resultados de la tabla de benchmarks.

| Aspecto | NemoChonk Nano 95B-A7B Preview (sin receta) | NemoChonk Nano 95B-A7B Preview (con esta receta) |
|---|---|---|
| Parametros | 95B totales, ~7B activos | 95B totales, ~7B activos |
| Contexto | 262.144 tokens | 262.144 tokens |
| Una peticion (Workstation Edition) | 107-109 tok/s | 208-210 tok/s |
| GSM8K | 97,27 / 97,12 % | 97,35 % |
| MMLU-Pro | 85,00 / 84,70 % | 85,00 % |
| Licencia | Mistral 5 Ecosystem Open-Weight License | Apache-2.0 en parches y scripts; pesos bajo licencia de Mistral |

## Limitaciones y advertencias

- La receta esta vinculada a una revision concreta del checkpoint (`734979ee6f2e51b194a223139ce58b00f7a6dde2`); otras revisiones pueden requerir ajustes.
- Depende de kernels y parches de un fork de FlashInfer (PRs 591, 592, 593) y de pull requests de vLLM (75326, 75384, 75378 y otros propios); cambios en vLLM nightly pueden romper la compatibilidad.
- La conversion a MXFP8 de las proyecciones de atencion lineal (`VLLM_ML5_GDP=mxfp8`) modifica la aritmetica respecto a lo que distribuye Mistral; se valida con los tests incluidos, pero conviene repetirlos en el entorno propio.
- El modelo base se distribuye bajo Mistral 5 Ecosystem Open-Weight License, no Apache-2.0; las restricciones de uso comercial deben consultarse en esa licencia.
- No hay datos sobre sesgos, idiomas soportados ni tasas de alucinacion en la informacion disponible.
- El autor no esta afiliado a Mistral ni a NVIDIA; los resultados son mediciones propias en sus tarjetas.
- El repositorio no contiene pesos: es necesario descargar el checkpoint de Mistral por separado.
- El despliegue esta orientado a GPU Blackwell `sm_120`; no se documenta compatibilidad con otras arquitecturas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/willyb23/NemoChonk-Nano-95B-RTX-PRO-6000-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Explicacion detallada de la receta: https://willboyden.github.io/portfolio/ai-engineering/local-recipes/nemochonk-nano-95b-rtx-pro-6000/
- Pull request de vLLM 75326: https://github.com/vllm-project/vllm/pull/75326
- Pull request de vLLM 75384: https://github.com/vllm-project/vllm/pull/75384
- Pull request de vLLM 75378: https://github.com/vllm-project/vllm/pull/75378
- Pull request de FlashInfer 591: https://github.com/local-inference-lab/flashinfer/pull/591
- Pull request de FlashInfer 592: https://github.com/local-inference-lab/flashinfer/pull/592
- Pull request de FlashInfer 593: https://github.com/local-inference-lab/flashinfer/pull/593
