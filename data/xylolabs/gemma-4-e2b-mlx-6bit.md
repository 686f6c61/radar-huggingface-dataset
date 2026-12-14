# Xylolabs/gemma-4-E2B-MLX-6bit

## Resumen

gemma-4-E2B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo google/gemma-4-E2B, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo base es Gemma 4 E2B, de Google, y esta distribucion se centra exclusivamente en los pesos de texto: las torres de vision y audio del modelo original se han omitido deliberadamente, por lo que se trata de un modelo unicamente de generacion de texto.

La relevancia de esta publicacion esta en su metodo de cuantizacion: no es una cuantizacion affine estandar, sino que emplea OBS/GPTQ sobre el esquema affine de MLX (escalas float16, group size 64/32 con embeddings y cabeza en 8 bits). El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 del propio MLX, lo que permite evaluar la perdida de calidad de forma objetiva frente a las variantes de 8, 4 y 3 bits del mismo modelo.

El resultado es un artefacto de 3,886 GB pensado para equipos con 8 GB de memoria unificada (MacBook Air, Mac mini), donde la variante de 8 bits no cabria con holgura. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E2B); pesos de texto unicamente |
| Parametros totales | no disponible (el recuento del Hub figura sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits affine MLX (escalas float16, group size 64/32, embeddings y cabeza en 8 bits), cuantizado con OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento. El modelo base es google/gemma-4-E2B, del que no se aportan en la informacion disponible detalles sobre arquitectura interna, numero de tokens de entrenamiento, composicion del dataset ni etapas de alineacion (RLHF/DPO). La model card solo confirma que el modelo original incluye torres de vision y audio, que en esta distribucion se han eliminado.

La innovacion tecnica de esta publicacion es el procedimiento de cuantizacion: se aplica OBS/GPTQ sobre el esquema affine de MLX, con escalas en float16 y tamanos de grupo de 64 y 32, manteniendo embeddings y cabeza de salida en 8 bits. El autor evalua la fidelidad midiendo divergencia KL de tres textos y acuerdo top-1 contra la referencia exacta MLX BF16 (bos=2, fragmentos de 512 tokens: 40 fragmentos de WikiText-2, 20 de Chat y 20 de Held-out). No se documentan tecnicas de decodificacion especulativa ni variantes de atencion.

## Capacidades

- Generacion de texto autoregresiva mediante `mlx-lm` (version fijada a 0.32.2 en el ejemplo de uso).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Gemma 4 E2B, aunque no se detallan en la informacion disponible.
- Sin vision: las torres de vision del modelo original se han omitido en esta distribucion.
- Sin audio: las torres de audio del modelo original se han omitido en esta distribucion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en MacBook Air o Mac mini con 8 GB de memoria unificada: el peso de 3,886 GB deja margen para el contexto y el runtime de `mlx-lm`, y es el caso que el propio autor recomienda para ese hardware.
- Prototipado rapido de aplicaciones de texto en Apple Silicon: al instalarse con `pip install mlx-lm==0.32.2` y ejecutarse con `mlx_lm.generate`, permite validar prompts y flujos sin GPU dedicada.
- Evaluacion de la perdida por cuantizacion: las metricas de KL y top-1 publicadas (0,004587 de KL medio y 96,39 % de acuerdo top-1) permiten comparar esta variante con las de 8, 4 y 3 bits antes de elegir una para produccion.
- Generacion de texto en entornos con restricciones de memoria: cuando la variante de 8 bits (4,918 GB) no cabe junto con el resto del sistema, esta de 6 bits es la alternativa intermedia con mejor relacion tamano-calidad de la familia.
- Tareas de texto sin requisito multimodal: al haberse eliminado las torres de vision y audio, el artefacto es adecuado para pipelines puramente textuales donde no se necesita procesar imagenes ni audio.
- Despliegue en flujos de desarrollo reproducibles: la fijacion de la version de `mlx-lm` y la publicacion de un `MANIFEST` canonico facilitan la reproducibilidad del entorno.

## Benchmarks y rendimiento

Metricas publicadas por el autor en la model card, medidas en `mlx-lm` contra la referencia exacta MLX BF16 (bos=2, fragmentos de 512 tokens):

| Cuantizacion | Tamano | KL medio | KL WikiText-2 | top-1 | KL Chat | top-1 | KL Held-out | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,918 GB | 0,002538 | 0,002460 | 97,44 % | 0,002426 | 98,08 % | 0,002728 | 97,18 % | 6/7 |
| Xylolabs MLX 6-bit | 3,886 GB | 0,004587 | 0,004603 | 96,39 % | 0,004071 | 97,02 % | 0,005087 | 95,94 % | 7/7 |
| Xylolabs MLX 4-bit | 3,160 GB | 0,027182 | 0,026901 | 92,80 % | 0,026750 | 93,04 % | 0,027896 | 92,06 % | 6/7 |
| Xylolabs MLX 3-bit | 2,542 GB | 0,176556 | 0,189982 | 80,97 % | 0,166531 | 82,80 % | 0,173156 | 79,23 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: aproximadamente 3,886 GB solo para los pesos; el autor recomienda esta variante para equipos con 8 GB de memoria unificada.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon. El autor cita MacBook Air y Mac mini (8 GB) para esta variante, y MacBook Pro o Mac Studio (16 GB o mas) para la de 8 bits.
- Cabe en GPU de consumo (NVIDIA/AMD): no, el formato MLX requiere el runtime de Apple; para GPU dedicada habria que recurrir a otras distribuciones del modelo base.
- Opciones de despliegue: `mlx-lm` version 0.32.2, con el comando `mlx_lm.generate --model Xylolabs/gemma-4-E2B-MLX-6bit`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

Comparacion dentro de la propia familia de cuantizaciones publicadas por Xylolabs para el mismo modelo base:

| Modelo | Tamano | KL medio | top-1 | Licencia | Hardware objetivo |
|---|---:|---:|---:|---|---|
| Xylolabs MLX 8-bit | 4,918 GB | 0,002538 | 97,44 % | Apache 2.0 | 16 GB o mas unificados |
| Xylolabs MLX 6-bit | 3,886 GB | 0,004587 | 96,39 % | Apache 2.0 | 8 GB unificados |
| Xylolabs MLX 4-bit | 3,160 GB | 0,027182 | 92,80 % | Apache 2.0 | no indicado |
| Xylolabs MLX 3-bit | 2,542 GB | 0,176556 | 80,97 % | Apache 2.0 | no indicado |

Comparativa con modelos de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo de texto: las torres de vision y audio del modelo base se han omitido, por lo que no puede procesar imagenes ni audio.
- Perdida de calidad medible frente a BF16: 0,004587 de divergencia KL media y 96,39 % de acuerdo top-1; la variante de 8 bits es mas fiel (0,002538 y 97,44 %) pero ocupa 1,032 GB mas.
- El "answer check" de 6 bits es 7/7, superior al 6/7 de la variante de 8 bits en la muestra publicada; es una muestra pequena y no debe interpretarse como superioridad general.
- Dependencia estricta de `mlx-lm==0.32.2`: otras versiones de la libreria pueden no cargar los pesos correctamente.
- Exclusivo de Apple Silicon: no es desplegable en GPU NVIDIA, AMD ni en CPU convencional sin conversion a otro formato.
- El recuento de parametros del Hub figura sin verificar; no debe usarse para inferir tamano de pesos ni VRAM.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base google/gemma-4-E2B.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el archivo `NOTICE` con los cambios respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante de 8 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Variante de 3 bits: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
- Datos de precision por tamano: accuracy-by-size.csv en el repositorio del modelo
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
