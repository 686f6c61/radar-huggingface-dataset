# Xylolabs/Qwen3.6-27B-MLX-4bit

## Resumen

Qwen3.6-27B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3.6-27B, publicada por Xylolabs y convertida al formato MLX para su uso con la libreria `mlx-lm` en hardware Apple Silicon. El modelo conserva unicamente la torre de texto: la torre de vision y la capa MTP (multi-token prediction) del modelo original quedan fuera de esta conversion, tal y como indica el autor en la model card. Con 26.895.993.856 parametros reales en safetensors y un tamano de repositorio de 15,5 GB, esta pensado para ejecutarse en equipos con memoria unificada de 36 GB o superior.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de ~27B en un Mac Studio sin GPU dedicada, manteniendo una calidad cercana al modelo en BF16. El autor reporta una divergencia KL de 0,028544 en WikiText-2 y un acuerdo top-1 del 93,56 %, frente al 0,056691 y 90,11 % de una cuantizacion RTN 4-bit convencional con el mismo mapa de bits. Es, por tanto, una cuantizacion mixta 4/6 bits refinada con metodos de segundo orden (OBS con Hessiano completo), no un simple redondeo.

La licencia Apache 2.0 y la disponibilidad publica en Hugging Face facilitan su adopcion tanto en prototipado como en produccion sobre infraestructura Apple. El modelo piensa por defecto (etiquetas think), lo que conviene tener en cuenta al disenar prompts y flujos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.6; el autor no detalla la arquitectura interna en la model card) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K tokens segun hardware; 140K en configuracion de 36 GB con 4-bit (segun tabla del autor) |
| Tipos de cuantizacion | MLX 4-bit mixto con 6-bit en 20 proyecciones sensibles; tambien disponible MLX 8-bit en repo separado |
| Idiomas soportados | No disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.6-27B ni los datos de entrenamiento (numero de tokens, composicion del corpus, si hubo RLHF o DPO). Lo que si se detalla es el proceso de cuantizacion: la release 4-bit emplea 6 bits en 20 proyecciones consideradas sensibles (`mlp.down_proj` en las capas 0-7 y 56-63, y `self_attn.v_proj` en las capas 3, 7, 59 y 63) y 4 bits en el resto. El refinamiento se realiza con OBS (Optimal Brain Surgeon) ordenado por Hessiano en dos pasadas y un reajuste completo de escalas y sesgos mediante el Hessiano completo. Esta es la innovacion tecnica destacable de la ficha: no es una cuantizacion RTN, sino una optimizacion con informacion de segundo orden que reduce la perdida de calidad.

La conversion elimina la torre de vision y la capa MTP del modelo original, por lo que el resultado es estrictamente texto. El modelo base Qwen3.6-27B es de tipo denso (no MoE), segun se deduce de la ausencia de parametros activos y del tamano de pesos. No se dispone de informacion sobre la composicion del dataset de entrenamiento ni sobre el uso de tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen3.6-27B.
- Modo de razonamiento activado por defecto (etiquetas think); se puede desactivar con `--chat-template-config '{"enable_thinking": false}'`.
- Razonamiento multi-paso y tareas de codigo y matematicas, presumiblemente por herencia del modelo base (no verificado en la model card).
- Soporte de plantilla de chat conversacional mediante `mlx_lm.chat`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida (la torre de vision se elimina en la conversion).
- Tool calling / function calling: no confirmado en la model card.
- Capacidades de agente: no confirmadas.

## Casos de uso

- Prototipado local en Mac: desarrolladores que quieran probar un modelo de ~27B sin GPU dedicada pueden ejecutarlo con `mlx_lm.chat` en un Mac Studio de 36 GB o mas, gracias a los 15,5 GB del checkpoint 4-bit.
- Asistente de codigo en el portatil o escritorio: el modelo hereda las capacidades de generacion de codigo del base Qwen3.6-27B y puede integrarse en editores o scripts mediante la API de `mlx-lm`, con contexto amplio para incluir varios ficheros.
- Procesamiento de documentos largos: la configuracion de 4-bit permite hasta 140K tokens de contexto en 36 GB de memoria unificada, adecuado para resumir o extraer informacion de contratos, informes o transcripciones extensas.
- Razonamiento con modo think para tareas analiticas: al activar el modo de razonamiento por defecto, es util para depuracion logica, analisis de problemas y generacion de explicaciones paso a paso en entornos de investigacion.
- Chatbot conversacional de uso interno: con la plantilla de chat de `mlx-lm` se puede desplegar un asistente multi-turno en una estacion de trabajo Apple, sin coste de API y con datos que no salen del equipo.
- Evaluacion comparativa de cuantizaciones: investigadores que quieran medir el impacto de la cuantizacion 4/6 bits frente a 8-bit o BF16 pueden usar este checkpoint junto con las metricas KL y top-1 reportadas por el autor.
- Fines educativos y de investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para experimentar con tecnicas de cuantizacion y con el comportamiento de modelos de ~27B en entornos academicos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval). Se miden contra el mismo modelo en BF16, con WikiText-2 (80 fragmentos de 512 tokens) y texto retenido (40 fragmentos de 512 tokens).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Retenido KL | Retenido top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,58 GB | 0,002949 | 98,00 % | 0,001016 | 98,56 % |
| MLX 4-bit (esta ficha) | 15,49 GB | 0,028544 | 93,56 % | 0,036375 | 94,11 % |
| mlx-lm RTN 4-bit (mismo mapa de bits) | 15,49 GB | 0,056691 | 90,11 % | 0,065961 | 90,03 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,5 GB para el checkpoint 4-bit; 28,6 GB para el 8-bit.
- Hardware recomendado segun el autor:
  - Mac Studio M5 Max, GPU de 32 nucleos, 36 GB unificados: 4-bit con contexto de 140K.
  - Mac Studio M5 Max, GPU de 40 nucleos, 48 GB: 8-bit con contexto de 80K.
  - Mac Studio M5 Max, GPU de 40 nucleos, 64 GB o mas: 8-bit con contexto de 256K.
  - Mac Studio M5 Ultra, 96 GB o mas: 8-bit con contexto de 256K.
  - Mac Studio M5 Ultra, GPU de 80 nucleos, 512 GB: 8-bit con contexto de 256K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y esta pensado para Apple Silicon. Para CUDA habria que buscar una conversion GGUF o AWQ del modelo base.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con memoria unificada de al menos 36 GB para la version 4-bit.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior, con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-4bit (esta ficha) | ~26,9B | Hasta 256K (segun hardware) | MLX safetensors 4/6-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | ~27B | No disponible en la informacion | BF16 (presumiblemente) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-27B-MLX-8bit | ~26,9B | Hasta 256K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (repo separado) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de vision y la capa MTP del modelo original se han eliminado, por lo que no hay capacidades multimodales ni de prediccion multi-token.
- Cuantizacion con perdida: el acuerdo top-1 frente a BF16 es del 93,56 % en WikiText-2 y del 94,11 % en texto retenido; para tareas de alta precision puede ser preferible la version 8-bit.
- Modo de razonamiento por defecto: si no se desactiva, el modelo genera etiquetas think y consume mas tokens, lo que afecta a la latencia y al coste computacional.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue sin evaluacion previa.
- Dependencia de hardware Apple: el formato MLX no es portable a CUDA sin reconversion; limita el despliegue a Mac con Apple Silicon.
- Riesgo de alucinacion: no se documenta en la model card, pero es inherente a los modelos de lenguaje de esta escala; conviene validar las salidas en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el fichero NOTICE del autor.
- Popularidad baja: 40 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- Fecha de creacion futura (2026-12-01): conviene verificar la vigencia y posibles actualizaciones del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Imagen de precision KL: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Imagen de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit/resolve/main/accuracy-top1-dark.png
