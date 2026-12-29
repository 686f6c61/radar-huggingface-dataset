# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-MLX-3bit es una cuantizacion en 3 bits del modelo multimodal Mistral 5 Flash Preview (familia NemoChonk), publicada por Xylolabs el 18 de diciembre de 2026 y pensada para ejecutarse con el framework MLX de Apple en silicio de Apple con memoria unificada. El modelo base es un transformer de mezcla de expertos (MoE) con 422,1B de parametros totales y 24,1B activos por token, preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. Este repositorio ofrece los pesos cuantizados en formato MLX (safetensors) junto con las vision weights, con un tamano de 198,5 GB.

La relevancia practica de esta ficha es que permite ejecutar un modelo frontier de 422B parametros en un Mac con 256 GB de memoria unificada, algo impensable con los pesos originales. Segun la model card, la cuantizacion a 3 bits mantiene una divergencia KL media de 0,0553 frente al modelo original (MXFP4 + BF16) y una coincidencia Top-1 del 92,5%, lo que la convierte en un punto de equilibrio razonable entre calidad y huella de memoria frente a las variantes de 2 y 4 bits del mismo autor.

El modelo base declara una ventana de contexto de 1M tokens, entrada de texto e imagen con salida de texto, y varios niveles de esfuerzo de razonamiento (low, high, max). Está publicado bajo la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal texto+imagen (family mistral_large5) |
| Parametros totales | 422,1B (modelo base); recuento del repo no verificado |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit (MLX); existentes variantes 2-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (other) |
| Formato de pesos | MLX safetensors (tamano de repo: 198,5 GB) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos (MoE) con 422,1B de parametros totales y 24,1B activos por token, lo que le permite mantener capacidad de escala frontier con un coste de inferencia mucho menor que un denso equivalente. El tokenizador declarado es n4-v6 con vocabulario de aproximadamente 262k tokens. La model card del modelo base indica que Mistral 5 Flash Preview fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition, aunque la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La cuantizacion publicada por Xylolabs emplea un metodo propio de cuantizacion de pesos en MLX (el repo de soporte se llama tensix-bfp-gptq) que comprime el modelo original en precision MXFP4 + BF16 a 3 bits por peso, incluyendo las vision weights. Segun los propios datos del autor, la 3-bit alcanza una KL media de 0,0553 y Top-1 del 92,5%, frente a 0,3089 y 81,6% para la variante 2-bit y 0,0027 y 98,2% para la 4-bit. La carga se realiza mediante un loader propio (`mlx_mistral_large5`) mientras `mlx-lm` no soporte contemporaneamente al modelo base.

## Capacidades

- Generacion de texto multimodal: entrada de texto e imagen, salida de texto.
- Razonamiento configurable por peticion mediante niveles de esfuerzo (low, high, max; por defecto high).
- Workloads agénticos: la model card destaca fortaleza en tareas multi-paso y de horizonte largo, incluido el uso de herramientas en multiples pasos.
- Generacion de codigo y asistencia a programacion, con enfasis declarado en coding copilots y agentic coding.
- Ventana de contexto de 1M tokens, util para documentos extensos y sesiones agénticas largas.
- Capacidad multilingue: idiomas soportados no disponibles en la informacion.
- Capacidades de codificacion de conversaciones via `mistral-common` (ChatCompletionRequest) y tokenizer Tekken/`tekken.json`.
- Extraccion de logits directa con `mlx.core`, permitiendo pipelines propios y decodificacion personalizada.

## Casos de uso

- Asistente de codigo local en Mac Studio o Mac Pro: la ventana de 1M tokens permite cargar un repositorio completo en contexto y realizar cambios multi-archivo guiados por el modelo en un entorno sin GPU NVIDIA.
- Agente de automatizacion de flujos multi-paso: el modelo soporta tool calling y razonamiento en multiples pasos, lo que permite orquestar acciones encadenadas (busqueda, ejecucion, verificacion) en pipelines controlados por un runner propio en MLX.
- Analisis de documentos extensos con imagenes: contratos, informes o papers de cientos de miles de tokens pueden analizarse junto con capturas o figuras dentro de la ventana de 1M tokens.
- Prototipado rapido e investigacion sobre cuantizacion: el repo incluye curvas de KL y Top-1 entre las variantes de 2, 3 y 4 bits, lo que lo convierte en un banco de pruebas para estudios sobre degradacion de modelos frontier al cuantizar.
- Revisión de codigo y asistencia en CI en un entorno de escritorio: gracias al formato MLX se puede integrar en herramientas locales de desarrollo sin acceso a la nube.
- Sistemas de investigacion agéntica sobre silicio de Apple: equipos que necesiten probar tecnicas agénticas con modelos de escala frontier sin disponer de GPU profesional pueden usar esta cuantizacion en un nodo unico con 256 GB de memoria unificada.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base ni de la variante cuantizada. Si se publican metricas propias del autor sobre calidad de la cuantizacion, recogidas en la model card:

| Variante MLX | Tamano (GB) | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 2-bit | 125,392 | 0,3089 | 0,4340 | 0,1487 | 0,3439 | 81,6% |
| Xylolabs MLX 3-bit | 198,484 | 0,0553 | 0,0783 | 0,0230 | 0,0644 | 92,5% |
| Xylolabs MLX 4-bit | 236,535 | 0,0027 | 0,0027 | 0,0017 | 0,0038 | 98,2% |

Las metricas de KL se calculan frente al modelo original MXFP4 + BF16 sobre WikiText-2, chat de Mistral v15 y prosa reservada. Un valor menor indica mayor fidelidad al original. Top-1 corresponde a la fraccion de tokens que coinciden con el modelo base. El metodo detallado esta en el fichero BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Unico entorno de ejecucion soportado: Apple silicon con MLX. La model card indica explicitamente que los pesos caben en 256 GB de memoria unificada, incluida la parte de vision.
- No se documentan requisitos minimos de memoria unificada inferiores a 256 GB, aunque el repo ocupa 198,5 GB en disco; se requieren al menos esos 198,5 GB de memoria unificada para cargar los pesos en memoria.
- GPU profesionales recomendadas para el modelo base sin cuantizar: 8x H100, 4x H200, 2x B200 o 2x B300, segun la model card del modelo base. No aplica a esta cuantizacion MLX, que no esta pensada para esas GPUs.
- Cabe en Apple silicon con 256 GB de memoria unificada (Mac Studio / Mac Pro tope de gama); no cabe en consumer GPU convencionales como RTX 4090, ni en MacBook con 64 o 128 GB.
- Despliegue: MLX (`mlx`, `mlx_mistral_large5` bundleado), `mistral-common` para el tokenizer (`tekken.json`), `huggingface-hub` para descargar pesos. No se menciona soporte con vLLM, TGI, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput no disponibles. El modelo expone esfuerzo de razonamiento (low, high, max) como mecanismo para canjear tiempo de respuesta por precision, pero no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-MLX-3bit | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MLX safetensors (3-bit) | Hugging Face, 198,5 GB |
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-MLX-2bit | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MLX safetensors (2-bit) | Hugging Face, 125,4 GB |
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-MLX-4bit | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MLX safetensors (4-bit) | Hugging Face, 236,5 GB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MXFP4 + BF16 | Hugging Face |

No se han aportado datos comparativos frente a modelos de otros proveedores en la informacion disponible. Las alternativas mas directas son las otras cuantizaciones del mismo autor, cuyo equilibrio calidad/memoria se resume en la tabla de benchmarks.

## Limitaciones y advertencias

- Cuantizacion en 3 bits: aunque la fidelidad al original es alta (KL 0,0553, Top-1 92,5%), existe degradacion medible respecto al original y frente a la variante 4-bit; tareas muy sensibles al detalle (razonamiento matematico fino, codigo de sintaxis estricta) pueden verse afectadas.
- Restriccion de hardware: solo ejecutable en Apple silicon con memoria unificada de 256 GB o superior; no es apto para GPUs consumer ni para servidores con vLLM o TGI en el estado actual del repo.
- Requiere un loader propio (`mlx_mistral_large5`) porque `mlx-lm` no soporta el modelo todavia; esto implica mantenimiento external al ecosistema estandar.
- El pipeline asociado es image-text-to-text pero la model card no documenta la resolucion de imagen aceptada ni restricciones de la vision tower.
- Idiomas soportados no disponibles: no se puede verificar cobertura multilingue real fuera de los idiomas habituales del modelo base.
- Licencia Mistral 5 Ecosystem Open-Weight License (categoria "other"): revisar el texto completo (LICENSE.md y NOTICE) antes de uso comercial o redistribucion; las condiciones exactas de atribucion y posibles restricciones de despliegue no quedan resumidas en la informacion disponible.
- Uso previsto: la model card del modelo base excluye explicitamente diagnosticos medicos, asesoramiento legal y otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion inherente a modelos frontier y agravado, en la cuantizacion, por la perdida de precision en pesos de baja magnitud; se recomienda evaluar con un set de pruebas propio antes de produccion.
- El recuento de parametros del repo aparece sin verificar en la metadata de Hugging Face; el dato 422,1B / 24,1B proviene de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante MLX 2-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-mlx-3bit/
- Repositorio de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Metricas comparativas: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit/blob/main/BENCHMARKS.md
- Grafica de KL: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de Top-1: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit/blob/main/NOTICE
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
