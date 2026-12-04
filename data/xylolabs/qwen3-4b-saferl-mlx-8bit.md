# Xylolabs/Qwen3-4B-SafeRL-MLX-8bit

## Resumen

Qwen3-4B-SafeRL-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs. El objetivo es ofrecer una version del modelo base optimizada para inferencia en Apple Silicon, manteniendo una fidelidad numerica muy alta respecto a la referencia en BF16. El modelo base es un Qwen3 de 4.022.468.096 parametros (aproximadamente 4B), con licencia Apache 2.0, orientado a generacion de texto y conversacion.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 4B en equipos Mac con memoria unificada desde 16 GB, con una ventana de contexto de 32K segun la model card. La cuantizacion de 8 bits (afin de grupo 64, con normas, escalas y sesgos en BF16) alcanza una divergencia KL media de 0,001678 en WikiText-2 y un 97,84% de acuerdo top-1 respecto a la referencia BF16, lo que la situa como una opcion de alta fidelidad frente a la variante de 4 bits del mismo autor.

El sufijo "SafeRL" del modelo base sugiere un ajuste orientado a seguridad mediante aprendizaje por refuerzo, aunque la model card de esta cuantizacion no detalla el proceso de entrenamiento del modelo original. Esta ficha se limita a los datos disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), cuantizada en MLX |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin, grupo 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-4B-SafeRL (commit `1b95ccb8`), que a su vez es un transformer Qwen3 de aproximadamente 4B parametros. La cuantizacion aplica un esquema de 8 bits afin con tamano de grupo 64, manteniendo las normas, escalas y sesgos en BF16. El resultado ocupa 4,27 GB en disco (el repo completo son 4,3 GB). El autor indica que la calibracion de la variante de 4 bits uso OBS con informacion de Hessiano, pero no se detalla el metodo de calibracion de la variante de 8 bits mas alla del esquema de cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO del modelo base en la informacion proporcionada. El nombre "SafeRL" sugiere un ajuste por refuerzo orientado a seguridad, pero no hay detalles tecnicos en la model card. La evaluacion de fidelidad se realizo comparando contra la referencia BF16 en WikiText-2 y en prosa reservada (held-out), reportando divergencia KL media y acuerdo top-1.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y generacion de codigo: heredadas del modelo base Qwen3-4B, aunque no se detallan en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada (el modelo base Qwen3 lo incorpora habitualmente, pero no se confirma aqui).
- Vision o audio: no disponible; el pipeline es solo de texto.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en equipos Apple Silicon con 16 GB o mas de memoria unificada, con contexto de hasta 32K, sin depender de servicios en la nube. Es adecuado por su tamano de 4B y su cuantizacion de 8 bits de alta fidelidad.
- Prototipado y evaluacion de modelos Qwen3 en local: util para desarrolladores que quieran probar el comportamiento del modelo base SafeRL en hardware Apple antes de desplegarlo en infraestructura mayor, gracias al 97,84% de acuerdo top-1 con la referencia BF16.
- Generacion de texto y redaccion asistida en escritorio: integrable en aplicaciones macOS mediante la libreria mlx, con latencia baja al ejecutarse en memoria unificada y sin necesidad de GPU dedicada.
- Investigacion sobre cuantizacion: sirve como referencia de fidelidad de un esquema de 8 bits (KL 0,001678 en WikiText-2) frente a la variante de 4 bits (KL 0,059755), para estudiar el compromiso entre tamano y calidad.
- Filtrado y moderacion de contenido: al derivar de un modelo con ajuste "SafeRL", puede emplearse como componente de generacion controlada en pipelines de contenido, aunque requiere validacion propia.
- Educacion y demostraciones offline: permite ejecutar un modelo de 4B en portatiles Mac para talleres o demos sin conexion, con contexto de 32K para documentos largos.
- Desarrollo de asistentes de codigo locales: si el modelo base conserva las capacidades de codigo de Qwen3, podria integrarse en editores o terminales en Mac, aunque no hay confirmacion en la model card.

## Benchmarks y rendimiento

La model card reporta unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 4,27 GB | 2,32 GB |
| WikiText-2 KL | 0,001678 | 0,059755 |
| WikiText-2 top-1 | 97,84% | 89,38% |
| Held-out KL | 0,001728 | 0,066354 |
| Held-out top-1 | 97,82% | 88,84% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para la variante de 8 bits con contexto de 32K, segun la model card (MacBook Air, Mac mini).
- Equipos recomendados: MacBook Pro o Mac mini con 24 GB, 36 GB o 48 GB; MacBook Pro o Mac Studio con 64 GB; Mac Studio con 128 GB; Mac Studio Ultra con 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX para Apple Silicon; no se proporcionan requisitos para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 16 GB o mas; no se documenta soporte para GPU NVIDIA de consumo.
- Opciones de despliegue: `mlx_lm.generate` (libreria mlx). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato de pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4,02B | 32K | 4,27 GB | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4,02B | 32K | 2,32 GB | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3-4B-SafeRL (base) | 4,02B | no disponible | no disponible | Apache 2.0 | safetensors (BF16) |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor. No se dispone de datos de rendimiento en tareas para comparar con otros modelos de 4B de la misma categoria.

## Limitaciones y advertencias

- Solo es ejecutable en Apple Silicon mediante la libreria MLX; no es compatible con ecosistemas CUDA (vLLM, TGI) ni con llama.cpp u Ollama sin conversion adicional.
- La fidelidad de cuantizacion es alta pero no perfecta: 97,84% de acuerdo top-1 en WikiText-2 implica que aproximadamente 2 de cada 100 tokens predichos difieren de la referencia BF16.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base en la informacion disponible.
- El ajuste "SafeRL" del modelo base sugiere un entrenamiento orientado a seguridad, pero no se documenta su alcance ni sus posibles efectos secundarios (por ejemplo, rechazos excesivos).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3-4B-SafeRL, ya que esta cuantizacion hereda sus obligaciones.
- El numero de descargas (2) y likes (0) indica que es una publicacion muy reciente y poco validada por la comunidad; conviene realizar evaluaciones propias antes de usarla en produccion.
- No hay informacion sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Imagenes de evaluacion: accuracy-mean-kl-dark.png y accuracy-top1-dark.png (incluidas en el repo del modelo)
