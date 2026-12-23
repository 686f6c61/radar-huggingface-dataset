# Outlier-Ai/gemma-3-4b-it-MLX-4bit

## Resumen

`Outlier-Ai/gemma-3-4b-it-MLX-4bit` es una conversion a 4 bits en formato MLX del modelo `google/gemma-3-4b-it`, realizada por Outlier-Ai y publicada en Hugging Face. Se trata de un modelo instruct de 4.000 millones de parametros orientado a generacion de texto conversacional, con soporte declarado de tool calling y function calling, pensado para ejecucion local en Apple Silicon (M1, M2, M3 y M4) mediante el framework MLX y Metal.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 3 en un Mac sin conexion a la nube, con un repositorio de 2,2 GB que cabe en el almacenamiento de un portatil y se carga con `mlx-lm`. El modelo hereda la licencia Gemma del modelo base y cubre 14 idiomas, incluido el espanol.

Es importante senalar que se trata de una conversion de terceros, no de un modelo entrenado desde cero: no se publican datos de entrenamiento propios ni resultados de benchmarks en la informacion disponible, y la propia model card indica que las cifras mencionadas provienen de experimentos internos y no de pruebas de release. El recuento de parametros figura como no verificado en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-3-4b-it; familia Gemma 3) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado en los metadatos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX 4bit) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, ro, cs, hu, sv, da, fi |
| Licencia | gemma |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El modelo es una conversion cuantizada a 4 bits del modelo instruct `google/gemma-3-4b-it`, realizada con la libreria MLX y orientada a inferencia en Apple Silicon mediante Metal. No se especifican en la informacion disponible el numero de capas, la dimension del modelo, el mecanismo de atencion ni la longitud de contexto nativa.

Tampoco se documentan en la model card los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas concretas de la conversion, mas alla de la propia cuantizacion a 4 bits y su integracion con `mlx-lm`. La model card indica que la licencia y los campos de modelo base se heredan del modelo original.

## Capacidades

- Generacion de texto conversacional en modo chat e instruct.
- Soporte declarado de tool calling y function calling (etiquetas `tool-use` y `function-calling`).
- Capacidades multilingues en 14 idiomas: ingles, aleman, frances, espanol, italiano, portugues, neerlandes, polaco, rumano, checo, hungaro, sueco, danes y finlandes.
- Ejecucion local y offline en macOS sobre Apple Silicon, sin necesidad de nube.
- Orientado a edge-ai y despliegue en dispositivo.
- No se documentan en la informacion disponible capacidades de vision, audio, modo de razonamiento explicito ni agentes multi-paso.

## Casos de uso

- Asistente conversacional local en un Mac: el modelo puede mantener conversaciones multi-turno en modo chat cargandose con `mlx-lm` y ejecutandose sin conexion, lo que resulta adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Automatizacion de tareas con tool calling: las etiquetas de la model card indican soporte de function calling, por lo que puede integrarse en flujos donde el modelo decide que funcion invocar y con que argumentos, por ejemplo para consultar APIs locales o ejecutar acciones en un escritorio.
- Prototipado rapido de aplicaciones de IA en Apple Silicon: al ser una conversion MLX 4-bit, permite iterar sobre prompts y flujos conversacionales en un portatil sin aprovisionar GPU dedicada.
- Generacion de texto y resumenes en varios idiomas: con 14 idiomas soportados, incluido el espanol, es adecuado para tareas de redaccion, resumen o reescritura en entornos multilingues de oficina.
- Atencion al cliente en local para pequenos volumenes: un modelo de 4B cuantizado a 4 bits puede atender consultas frecuentes en un Mac mini o Mac Studio, manteniendo los datos dentro de la organizacion.
- Educacion y experimentacion: sirve como modelo de referencia para estudiar el efecto de la cuantizacion 4-bit en MLX y comparar calidad frente al modelo base en tareas de chat y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para esta conversion, y advierte de que las cifras que menciona el autor provienen de experimentos internos y no de pruebas de release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,2 GB, lo que da una referencia del tamano de los pesos en disco.
- GPU recomendadas: no se indican modelos concretos; el modelo esta orientado a Apple Silicon (M1, M2, M3 y M4) con Metal.
- Cabe en hardware de consumo: si, en equipos Mac con chip de la serie M; las etiquetas mencionan Mac mini, Mac Studio, MacBook Air y MacBook Pro.
- Opciones de despliegue: `mlx-lm` (libreria declarada en los metadatos) y la aplicacion Outlier para macOS y Windows.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/gemma-3-4b-it-MLX-4bit | no disponible (base 4B) | no disponible | safetensors MLX 4-bit | gemma | Hugging Face, 97 descargas |
| google/gemma-3-4b-it | no disponible en esta ficha | no disponible | no disponible | gemma | Modelo base en Hugging Face |
| Outlier-Ai/gemma-3-27b-it-MLX-4bit | no disponible (base 27B) | no disponible | safetensors MLX 4-bit | gemma | Hugging Face, 175 descargas |
| Outlier-Ai/Outlier-Nano-4B-MLX-4bit | no disponible | no disponible | safetensors MLX 4-bit | no disponible | Hugging Face, 67 descargas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de terceros: no ha sido entrenada ni validada por Google, y la model card indica que no se distribuye en la aplicacion Outlier.
- No se publican benchmarks ni pruebas de calidad de la cuantizacion 4-bit, por lo que el impacto en precision frente al modelo base es desconocido.
- Riesgo de alucinacion: no se documenta ningun mecanismo especifico de mitigacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Longitud de contexto: no disponible, lo que impide planificar tareas que dependan de ventanas largas.
- Restricciones de licencia: hereda la licencia `gemma` del modelo base; deben revisarse los terminos de uso comercial y las condiciones de redistribucion de dicha licencia antes de desplegar en produccion.
- Dependencia de plataforma: el formato MLX esta orientado a Apple Silicon, por lo que no es directamente portable a GPUs NVIDIA o AMD sin conversion adicional.
- El recuento de parametros figura como no verificado en los metadatos, por lo que no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/gemma-3-4b-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Aplicacion Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
- gemma-3-27b-it (MLX 4-bit): https://huggingface.co/Outlier-Ai/gemma-3-27b-it-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B-Instruct (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
