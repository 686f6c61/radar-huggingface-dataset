# Xylolabs/Phi-4-mini-reasoning-MLX-4bit

## Resumen

Phi-4-mini-reasoning-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-mini-reasoning, realizada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. Se trata de un modelo de generacion de texto orientado al razonamiento, derivado de la familia Phi-4 de Microsoft, y redistribuido bajo licencia MIT. El repositorio ocupa 2,6 GB y emplea una cuantizacion mixta 4/6/8 bits con calibracion Hessian OBS (affine, grupo de 64, normas, escalas y sesgos en BF16).

El modelo resuelve el problema de desplegar un modelo de razonamiento de la familia Phi-4 en equipos Mac con memoria unificada limitada, manteniendo una calidad cercana a la referencia BF16 segun las metricas publicadas por el autor (divergencia KL media de 0,941641 en WikiText-2 y 0,602771 en prosa reservada). La ficha se centra en la version cuantizada publicada por Xylolabs, que referencia como base al modelo original de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | phi3 (transformer decoder-only, segun el tag del repositorio) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta affine, grupo de 64, con normas, escalas y sesgos en BF16; calibracion Hessian OBS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El repositorio corresponde a una cuantizacion post-entrenamiento del modelo microsoft/Phi-4-mini-reasoning (revision `0e3b1e2d`), no a un entrenamiento desde cero. La arquitectura subyacente es la familia Phi-4-mini, etiquetada como `phi3` en los metadatos del repositorio, es decir, un transformer decoder-only. El proceso de cuantizacion aplica una mezcla de precisiones 4/6/8 bits con calibracion Hessian OBS (Optimal Brain Surgeon), manteniendo normas, escalas y sesgos en BF16 y usando cuantizacion affine con grupo de 64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de RLHF o DPO en el modelo original; esos datos no estan incluidos en la informacion proporcionada. El autor publica metricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,941641 y acuerdo top-1 del 66,40 % en WikiText-2, y divergencia KL de 0,602771 con acuerdo top-1 del 67,52 % en prosa reservada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, dado que el modelo base es de la familia reasoning de Phi-4-mini.
- Conversacion multi-turno (tag `conversational`).
- Ventana de contexto de hasta 32K tokens segun la tabla de hardware del autor.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX y `mlx-lm`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Razonamiento local en Mac: ejecutar tareas de razonamiento y resolucion de problemas directamente en un MacBook Air o Mac mini con 16 GB de memoria unificada, gracias a la cuantizacion de 2,55 GB y a la ventana de 32K tokens.
- Asistente de desarrollo en portatil Apple Silicon: integrar el modelo via `mlx-lm` para autocompletado, explicacion de codigo o generacion de borradores sin depender de la nube.
- Procesamiento de documentos largos: aprovechar el contexto de 32K tokens para resumir o extraer informacion de documentos extensos en local.
- Prototipado de agentes conversacionales: usar el modelo como base para conversaciones multi-turno en entornos de investigacion o demos, con la ventaja de la licencia MIT para redistribucion.
- Evaluacion comparativa de cuantizaciones: el repositorio se publica junto a una version 8-bit y metricas KL/top-1 frente a BF16, lo que lo hace util para estudiar el impacto de la cuantizacion en modelos de razonamiento.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con MLX, permite procesar texto sensible sin salida a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Metrica | Valor |
|---|---|
| Tamano | 2,55 GB |
| WikiText-2 KL | 0,941641 |
| WikiText-2 top-1 | 66,40 % |
| Held-out KL | 0,602771 |
| Held-out top-1 | 67,52 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,6 GB y el autor indica que la version 4-bit cabe en equipos con 16 GB de memoria unificada y contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra), segun la tabla del autor para 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada.
- Cabe en consumer GPU: si, en equipos Apple Silicon consumer; no se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: `mlx_lm.generate` de ml-explore/mlx-lm; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | no disponible | 32K | MLX safetensors 4-bit | MIT | Hugging Face |
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | no disponible | no disponible | MLX safetensors 8-bit | MIT | Hugging Face |
| microsoft/Phi-4-mini-reasoning | no disponible | no disponible | safetensors BF16 | no disponible en esta ficha | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base referenciadas en la informacion proporcionada; no se dispone de datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: el acuerdo top-1 frente a BF16 es del 66,40 % en WikiText-2 y del 67,52 % en prosa reservada, con divergencias KL de 0,94 y 0,60 respectivamente.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- No se documentan los idiomas soportados; se desconoce el rendimiento en castellano.
- No se documentan capacidades de tool calling, function calling ni agentes.
- El formato MLX esta orientado a Apple Silicon; no hay indicacion de compatibilidad con CUDA u otras plataformas.
- La licencia MIT permite uso comercial, pero el modelo base de Microsoft puede tener condiciones adicionales no reflejadas en esta ficha.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta version cuantizada.
- El numero de descargas (205) y likes (0) indica un modelo poco adoptado, sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-mlx-4bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
