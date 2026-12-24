# Xylolabs/Qwen3-4B-Base-MLX-3bit

## Resumen

`Xylolabs/Qwen3-4B-Base-MLX-3bit` es una cuantizacion a 3 bits del modelo denso Qwen3-4B-Base en formato MLX, realizada por Xylolabs mediante una combinacion de GPTQ y metodos propios de cuantizacion de pesos. Su proposito es reducir la huella de memoria del modelo hasta aproximadamente 1,7 GB, permitiendo ejecutar un modelo de 4.000 millones de parametros en equipos Apple Silicon con memoria unificada limitada, manteniendo un grado de degradacion controlado.

El modelo base, Qwen/Qwen3-4B-Base, es un transformer causal denso de 4.000 millones de parametros (3,6 B sin embeddings), 36 capas, atencion con GQA (32 cabezas para Q y 8 para KV) y una ventana de contexto de 32.768 tokens. Fue preentrenado sobre 36 billones de tokens en 119 idiomas y es la version base de la generacion Qwen3, sin los ajustes posteriores de instrucciones o de razonamiento adicionales de las variantes instruct.

La relevancia de esta ficha radica en que permite evaluar el compromiso entre memoria y calidad en inferencia local: es una cuantizacion orientada explicitamente a entornos con restriccion de memoria ("below 4.5 bits per weight"), por lo que sus cifras de divergencia de KL respecto a la referencia BF16 son un punto de partida cuantitativo objetivo para decidir si compensa frente a las variantes de 4, 6 y 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 cabezas KV |
| Parametros totales | 4,0 B (3,6 B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 3-bit afines: atencion 3-bit con group_size 64; MLP 3-bit con group_size 128; embeddings y lm_head (tied) 4-bit con group_size 128; pesos de RMSNorm en BF16 |
| Idiomas soportados | no disponible en la informacion del modelo cuantizado (el base reporta 119 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato nativo MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del Qwen3-4B-Base: un modelo denso de 36 capas con atencion de grupo (GQA), qk layernorm en todas las capas, y entrenado en tres fases (conocimiento general, razonamiento STEM y codigo, y extension de contexto hasta 32.000 tokens) sobre un corpus de 36 billones de tokens en 119 idiomas. No se le aplicaron etapas de alineacion posterior en la version base, por lo que su comportamiento es el de un modelo de autocompletado y generacion condicionada, sin modo de razonamiento explicito ni ajuste para instrucciones.

La cuantizacion es el aporte principal de este repositorio. Xylolabs convierte y cuantiza los pesos con GPTQ y usa un mapa de precision heterogeneo: Q/K/V/O en 3 bits con grupo de 64 para preservar sensibilidad en atencion, las proyecciones MLP en 3 bits con grupo de 128, y embeddings y proyeccion de salida (tied) en 4 bits. Las RMSNorm permanecen en BF16. La evaluacion la realiza el autor frente a la referencia en PyTorch BF16 (y evaluacion 8-bit en fp16) sobre WikiText-2 (80x512) y prosa reservada (40x512), con decodificacion greedy en mlx-lm.

## Capacidades

- Generacion de texto y autocompletado en modo base (prompt continuo, sin plantilla de chat).
- Razonamiento y resolucion de problemas STEM y codigo, heredados del preentrenamiento en tres fases del Qwen3 base.
- Comprension de contexto largo hasta 32.768 tokens en la arquitectura original.
- Multilingue en el modelo base (119 idiomas reportados por Qwen).
- Inferencia nativa en Apple Silicon via MLX y mlx-lm.
- No dispone de modo pensamiento activado por defecto ni de plantillas instruct, al ser la variante base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (no se distribuye plantilla de chat ni configuracion de herramientas).

## Casos de uso

- Generacion de texto en local sobre Mac con memoria unificada limitada: con un repositorio de 1,7 GB se puede cargar el modelo en equipos con 8-16 GB de RAM unificada, como asistente de autocompletado o generacion de borradores sin conexion.
- Prototipado rapido de aplicaciones MLX: permite iterar sobre inferencia en Apple Silicon con un modelo de 4 B cuantizado a 3 bits antes de pasar a la variante de 4 u 8 bits en produccion.
- Investigacion sobre tecnicas de cuantizacion: las cifras de KL y top-1 frente a BF16 publicadas en la model card permiten comparar metodos GPTQ/OBS frente a cuantizacion afine estandar en un tamano concreto.
- Evaluacion de degradacion en tareas largas: con 32.768 tokens de contexto en la arquitectura base se pueden lanzar pruebas de resumen o continuacion en documentos extensos para medir el impacto de la cuantizacion a 3 bits en tareas de contexto largo.
- Generacion de codigo en entornos sin GPU dedicada: el modelo base puede servir como backbone para fine-tuning ligero o para tareas de completado en pipelines de desarrollo offline en portatiles Apple.
- Extraccion y reformulacion de informacion en documentos locales: la ventana de 32 K tokens permite procesar informes o expedientes extensos sin fragmentacion agresiva, en escenarios de privacidad donde no se quiere salir a un servicio en la nube.
- Investigacion comparativa de licencia abierta: por su licencia Apache 2.0 y su peso reducido puede integrarse en evaluaciones academicas de modelos open weight en entornos academicos o sin GPU.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 de referencia, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K no se reportan). Se reproducen las cifras proporcionadas:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,713 | 0,219173 | 76,92 % | 0,173488 | 78,52 % | 7/7 |
| Xylolabs MLX 4-bit | 2,482 | 0,027769 | 91,50 % | 0,020365 | 92,55 % | 7/7 |
| Xylolabs MLX 6-bit | 3,366 | 0,004360 | 96,69 % | 0,003641 | 97,08 % | 7/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002198 | 97,20 % | 0,002210 | 97,24 % | no disponible |

Referencia: BF16 obtiene 7/7 en la comprobacion de respuestas. La cuantizacion de 3 bits multiplica por mas de 10 la divergencia KL frente a 4 bits y situa el acuerdo top-1 en torno al 77-78 %, mientras conserve el 7/7 en la comprobacion de respuestas.

## Requisitos de hardware

- Tamano en disco del repo: 1,7 GB (pesos MLX 3-bit); en memoria el pico de carga es ligeramente superior por buffers de ejecucion y cuantizacion.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3 y M4, incluidos los chips Pro, Max y Ultra) mediante MLX; no esta pensado para GPUs CUDA, porque los pesos usan formato MLX.
- Cabe en consumer hardware: si, cualquier Mac Apple Silicon con al menos 8 GB de memoria unificada; con 16 GB o mas es seguro para contexto largo.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Qwen3-4B-Base-MLX-3bit --prompt "Hello"`); no hay pesos GGUF ni safetensors compatibles con transformers en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-3bit | 4,0 B | 32.768 | 3-bit (GPTQ/MLX) | 1,71 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,0 B | 32.768 | 4-bit (MLX) | 2,48 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-4B-Base-MLX-6bit | 4,0 B | 32.768 | 6-bit (MLX) | 3,37 GB | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,0 B | 32.768 | 8-bit (MLX) | 4,27 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-4B-Base | 4,0 B | 32.768 | BF16 | no disponible | Apache 2.0 | Hugging Face, transformers |

La comparativa muestra que la variante de 3 bits reduce el tamano a un 40 % del de la de 4 bits, a costa de un aumento de la KL de 0,0278 a 0,219 y de una caida de top-1 de 91,5 % a 76,9 %. La de 4 bits es el punto medio habitual; la de 3 bits es la opcion para entornos muy restringidos en memoria con validacion de calidad previa.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no incluye plantilla de chat ni ajuste para seguir instrucciones, por lo que se comporta como generador de continuacion de texto.
- La cuantizacion a 3 bits degrada la calidad de forma apreciable: KL 0,219 y acuerdo top-1 de aproximadamente el 77-78 % frente a BF16, segun las propias cifras del autor. No es adecuada para tareas sensibles a precision numerica o de codigo complejo.
- Riesgo de alucinacion: presente como en cualquier modelo base; no hay RLHF ni etapas de alineacion que lo mitiguen.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible; el modelo hereda los sesgos del corpus de preentrenamiento del base.
- Compatibilidad: los pesos estan en formato MLX; no se cargan con `transformers` en GPU CUDA ni con llama.cpp, Ollama o vLLM sin reconversion.
- Licencia Apache 2.0 permite uso comercial, pero es obligacion conservar los avisos de licencia; el modelo base es de Qwen y la cuantizacion es de Xylolabs.
- Sin garantia de soporte en produccion: es un repositorio con 385 descargas y 0 likes en el momento de la ficha; no se detalla proceso de validacion externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Guia de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-base-mlx-3bit/
- mlx-lm (ml-explore): https://github.com/ml-explore/mlx-lm
- Repositorio de metodologia: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe tecnico de Qwen3 (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
