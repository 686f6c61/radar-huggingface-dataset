# Xylolabs/clef-2-MLX-6bit

## Resumen
clef-2-MLX-6bit es una cuantizacion en 6 bits del modelo Cloudflare/clef-2 realizada por Xylolabs, empaquetada en formato MLX para su uso con la libreria `mlx-vlm` en hardware Apple Silicon. El modelo base es un transformer MoE de la familia Qwen4 con capacidad multimodal de entrada imagen-texto, orientado segun sus etiquetas a toma de decisiones ("decision-model") ademas de generacion de texto. Esta version reduce el peso de descarga de 113,87 GB en BF16 a 49,091 GB manteniendo el codificador de vision en BF16.

La ficha tecnica de Hugging Face registra 264 descargas y 1 like, con una ultima actualizacion el 28 de diciembre de 2026. La cuantizacion reporta una divergencia KL media de 0,0426 frente al BF16 original sobre WikiText-2, chat multilingue y texto y codigo reservados, con un 92,7 % de acuerdo en el token top-1 y un 100 % en las decisiones de texto e imagen evaluadas (114 de texto y 5 de imagen).

El interes para desarrolladores radica en que permite ejecutar localmente en Mac un modelo multimodal de gran tamano que en BF16 exigiria mas de 110 GB de almacenamiento, con licencia Apache 2.0 y un head de decisiones separado en BF16 (`joint_head.safetensors`) para tareas de clasificacion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`), multimodal imagen-texto |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (pesos principales en MLX 6-bit; codificador de vision en BF16; drafter MTP oMLX 8-bit) |
| Idiomas soportados | no disponible (la model card menciona evaluacion sobre chat multilingue) |
| Licencia | Apache 2.0 con atribucion obligatoria segun NOTICE |
| Formato de pesos | safetensors en formato MLX; `joint_head.safetensors` en BF16; `model-mtp.safetensors` (913 MB, 76 tensores `mtp.*`) |

Datos adicionales de empaquetado: tamano del repositorio 49,1 GB, libreria `mlx`, pipeline `image-text-to-text`, version recomendada de `mlx-vlm` 0.8.6.

## Arquitectura y entrenamiento
El modelo base Cloudflare/clef-2 es un transformer con mezcla de expertos (MoE) de la familia Qwen4, segun las etiquetas `qwen4`, `qwen4_moe` y la presencia de archivos de procesamiento `processing_qwen4.py` y `tokenization_qwen4.py` que requieren ejecutarse con `--trust-remote-code`. Dispone de un codificador de vision (mantenido en BF16 en esta cuantizacion) que lo habilita para entradas imagen-texto, y de un head de decisiones independiente (`joint_head.safetensors`) entrenado para emitir decisiones sobre un conjunto de opciones, lo que justifica la etiqueta `decision-model`.

Esta publicacion concreta es una cuantizacion de pesos realizada por Xylolabs, no un modelo entrenado desde cero: no se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Si se documenta la metodologia de evaluacion de la cuantizacion: comparacion de divergencia KL por token frente al BF16 en WikiText-2, chat multilingue y texto y codigo reservados. El 20 de diciembre de 2026 se anadio un drafter MTP (multi-token prediction) en 8 bits `oMLX` para decodificacion especulativa, lo que sugiere soporte de generacion acelerada.

## Capacidades
- Generacion de texto autoregresiva en formato MLX mediante `mlx_vlm.generate`.
- Procesamiento de entradas que combinan imagen y texto (`image-text-to-text`).
- Emision de decisiones estructuradas mediante `joint_schema_model.py` con el head BF16 `joint_head.safetensors`, evaluado sobre 114 decisiones de texto y 5 de imagen.
- Soporte multilingue segun la evaluacion reportada sobre chat multilingue.
- Descodificacion especulativa mediante drafter MTP en 8 bits incluido en el repositorio.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, uso como agente multi-paso ni modo de razonamiento extendido.

## Casos de uso
- Clasificacion de decisiones en producto: utilizar `joint_schema_model.py` con el head BF16 para categorizar entradas de texto entre opciones predefinidas, aprovechando el 100 % de acuerdo reportado en las decisiones de texto evaluadas.
- Triage visual con texto: procesar imagenes acompanadas de instrucciones en Mac locales para tareas de etiquetado o verificacion, aprovechando que el codificador de vision se mantiene en BF16.
- Analisis de documentos en local: ejecutar el modelo en un Apple Silicon sin depender de la nube, con 49,091 GB en disco frente a los 113,87 GB del BF16.
- Prototipado de agentes con prediccion de tokens acelerada: emplear el drafter MTP de 913 MB para reducir el coste de generacion en bucles iterativos.
- Evaluacion comparativa de cuantizaciones: usar las metricas de KL y top-1 publicadas (0,0426 y 92,7 %) para decidir si el 6-bit es aceptable frente al 8-bit o al BF16 en un pipeline concreto.
- Despliegue de chat multilingue en estaciones de trabajo Apple: el modelo se evaluo sobre chat multilingue y puede servir como base para asistencia conversacional en local.
- Investigacion sobre modelos de decision multimodal: el repositorio incluye `joint_schema_model.py` y el head de decisiones, lo que facilita reproducir la metodologia de evaluacion de 114 decisiones de texto y 5 de imagen.

## Benchmarks y rendimiento

| MLX checkpoint | Descarga | Mean token KL | Token Top-1 | Decision KL | Mean option probability gap | Text decision Top-1 | Image decision Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 49,091 GB | 0,0426 | 92,7 % | 0,0004 | 0,00200 | 100,0 % | 100,0 % |

Las metricas provienen de la model card y comparan esta cuantizacion con el BF16 original sobre WikiText-2, chat multilingue, texto y codigo reservados. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El resto de publicadores y metodos se remite a `BENCHMARKS.md` dentro del repositorio.

## Requisitos de hardware
- Almacenamiento: 49,091 GB de descarga para los pesos 6-bit, mas 913 MB del drafter MTP y el `joint_head.safetensors` en BF16.
- Entorno: exclusivamente Apple Silicon, ya que el formato MLX no es portable a CUDA.
- Metodo de ejecucion: `mlx-vlm==0.8.6` junto con `tiktoken`, `xgrammar`, `torch` y `torchvision`; se requiere `--trust-remote-code` para cargar `processing_qwen4.py` y `tokenization_qwen4.py`.
- VRAM unificada estimada: no disponible de forma explicita; el peso de los tensores en disco (49 GB) es una cota inferior razonable de la memoria unificada necesaria.
- GPU recomendadas: no disponible; el autor no publica requisitos minimos de memoria unificada.
- Latencia y throughput: no disponible; el unico indicio de optimizacion es la inclusion del drafter MTP.
- Opciones de despliegue: `mlx-vlm` (Python), con guia de ejecucion en `modelzoo.xylolabs.com/m/clef-2-mlx-6bit/`; no se documentan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de descarga | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/clef-2-MLX-6bit | MLX 6-bit | 49,091 GB | no disponible | Apache 2.0 | Cuantizacion 6-bit; token top-1 92,7 % frente a BF16 |
| Cloudflare/clef-2 (BF16) | safetensors BF16 | 113,87 GB | no disponible | Apache 2.0 | Modelo base; referencia de calidad |
| Otros checkpoints MLX del mismo modelo | MLX 8-bit y variantes | no disponible | no disponible | Apache 2.0 | Publicados por otros autores y comparados en `BENCHMARKS.md` |

No se dispone de datos sobre alternativas comparables de otras familias (por ejemplo, cuantizaciones de otros modelos MoE multimodales) en la informacion proporcionada.

## Limitaciones y advertencias
- El recuento de parametros del repositorio no esta verificado; no debe inferirse de el el tamano real del modelo ni el consumo de memoria.
- La ejecucion requiere `--trust-remote-code` para cargar codigo de Cloudflare (`processing_qwen4.py`, `tokenization_qwen4.py`), lo que implica ejecutar codigo arbitrario del repositorio.
- El ejemplo de inicio rapido solo genera texto; las tareas de decision requieren usar `joint_schema_model.py` y el archivo BF16 `joint_head.safetensors`, que no forma parte del ejemplo rapido.
- La cuantizacion a 6 bits introduce divergencia frente a BF16 (KL media 0,0426 y 92,7 % de top-1); no es equivalente al modelo original.
- Las metricas de decision (KL 0,0004, 100 % top-1) se calculan sobre un conjunto reducido de 114 decisiones de texto y 5 de imagen.
- No se documentan sesgos, tasas de alucinacion, longitud de contexto ni lista de idiomas soportados, por lo que la evaluacion de estos riesgos queda pendiente.
- La licencia Apache 2.0 exige conservar la atribucion indicada en el archivo NOTICE.
- El formato MLX limita el despliegue a entorno Apple; no se ha publicado una version para CUDA en este repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-6bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Documentacion de benchmarks del repositorio: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/Xylolabs/clef-2-MLX-6bit/blob/main/NOTICE
