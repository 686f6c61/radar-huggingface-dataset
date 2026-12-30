# Xylolabs/GLM-5.4-MLX-4bit

## Resumen

GLM-5.4-MLX-4bit es la cuantizacion a 4 bits en formato MLX del modelo GLM-5.4 de Z.ai (org `zai-org`), publicada por Xylolabs para su uso con la libreria mlx-vlm en Apple Silicon. El modelo original es el primer buque insignia de Z.ai construido sobre la arquitectura Loop Transformer, un diseno con capas iteradas que, segun la model card, alcanza niveles de inteligencia comparables a modelos de 2T-3T parametros. Es multimodal (entrada de texto e imagen) y esta orientado a razonamiento y a lo que Z.ai denomina "Generalized Coding".

Esta publicacion concreta es una conversion cuantizada del checkpoint base `zai-org/GLM-5.4-BF16` a 4 bits, con un peso de descarga de 422,2 GB y una divergencia KL frente al modelo BF16 de 0,0222 en respuestas A y 0,0460 en WikiText-2 (Top-1 del 96,3%). Incluye codigo remoto (`glm_loop.py`) requerido para cargar la arquitectura, y no incluye el drafter MTP porque mlx-vlm 0.8.6 no lo soporta para este modelo. Su relevancia radica en que permite ejecutar localmente un modelo de escala frontera en hardware Apple Silicon con memoria unificada muy grande, algo inedito hasta ahora para modelos de esta categoria.

El modelo esta etiquetado para ingles y chino, bajo licencia propia `glm-5.4`, y se distribuye como pesos MLX en safetensors. El volumen de descarga (422,2 GB) lo situa fuera del alcance de cualquier equipo consumer convencional y lo restringe a Mac con 512 GB o mas de memoria unificada o a granjas de servidores con GPU de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (capas iteradas) con mezcla de expertos (MoE), multimodal texto-imagen |
| Parametros totales | No disponible (recuento sin verificar; la model card no lo publica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); existe variante 3 bits mixta en otro repo del mismo autor |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | `glm-5.4` (licencia propia de Z.ai); `glm_loop.py` bajo MIT |
| Formato de pesos | Safetensors en formato MLX (4-bit), libreria `mlx-vlm` |
| Tamano del repositorio | 422,2 GB |
| Modelo base | `zai-org/GLM-5.4-BF16` |
| Pipeline | `image-text-to-text` |
| Libreria | mlx / mlx-vlm 0.8.6 |
| Descargas | 659 |

## Arquitectura y entrenamiento

GLM-5.4 se construye sobre la Loop Transformer, una arquitectura en la que los bloques se ejecutan de forma iterada, combinada con mezcla de expertos (MoE) y un modulo multimodal que acepta imagenes ademas de texto. La model card del modelo base indica que esta arquitectura permite alcanzar niveles de inteligencia comparables a modelos de 2T-3T parametros, y cita el informe tecnico `arXiv:2602.15763` ("GLM-5: from Vibe Coding to Agentic Engineering") para los detalles de entrenamiento y composicion del dataset. No se facilita en la informacion disponible el numero de tokens de entrenamiento, la mezcla de datos ni si se aplico RLHF o DPO.

El autor de la cuantizacion describe el proceso como una cuantizacion MLX con precision 4 bits que preserva la fidelidad numerica respecto al checkpoint BF16, documentada mediante divergencia KL sobre cinco textos (respuestas A, respuestas B, WikiText-2 y un conjunto held-out) y tasa de coincidencia Top-1 del 96,3%. El codigo de la arquitectura (`glm_loop.py`) proviene de `nativ-community/GLM-5.4-4bit` y se distribuye bajo licencia MIT. Se menciona que el drafter MTP (multi-token prediction) del modelo original no esta incluido en esta conversion.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (etiquetas think); es posible reducir el esfuerzo de razonamiento enviando `"reasoning_effort": "low"` en la peticion.
- Comprension de imagenes y texto (pipeline `image-text-to-text`).
- Razonamiento de multiples pasos y comportamiento de agente, segun la orientacion "Agentic Engineering" del informe tecnico.
- Generacion de codigo y tareas de "Generalized Coding" (el modelo base se describe orientado a codigo como base para resolver un rango amplio de tareas).
- Conversacion multi-turno.
- Soporte multilingue limitado a ingles y chino.
- Integracion con `mlx-vlm.server`, que expone una API HTTP compatible con clientes tipo OpenAI.
- Soporte de tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac con memoria unificada muy alta: sirviendo con `python -m mlx_vlm.server` se puede integrar en el IDE o en un agente de programacion que llame al endpoint local, evitando enviar codigo propietario a la nube.
- Analisis de imagenes en flujos de trabajo tecnicos: el pipeline `image-text-to-text` permite pasar capturas de pantalla de paneles de control o diagramas junto a una pregunta en texto para obtener explicaciones o diagnosticos, dentro de una maquina local.
- Generacion de codigo asistida en pipelines de desarrollo: el modelo base esta enfocado en "Generalized Coding", por lo que puede utilizarse como generador en tareas de refactorizacion, escritura de tests y explicacion de codigo heredado.
- Investigacion con modelos de gran escala en local: util para grupos que quieran experimentar con la arquitectura Loop Transformer y comparar su comportamiento frente a modelos densos de menor tamano, sin depender de API.
- Prototipado de agentes multimodal en entornos controlados: el modo de razonamiento configurable (`reasoning_effort`) permite ajustar el coste computacional por peticion en escenarios de agente.
- Despliegue de servicio experimental de chat multilingue (ingles y chino) en un nodo de servidor con 512 GB de memoria unificada o mas, por ejemplo para evaluacion interna de calidad frente a modelos propietarios.
- Evaluacion de cuantizacion: gracias a los datos de divergencia KL publicados, sirve como caso de estudio para medir el impacto de la cuantizacion 4-bit frente al modelo BF16 en tareas reales.

## Benchmarks y rendimiento

La model card publica datos de fidelidad de cuantizacion (divergencia KL respecto al modelo BF16 y coincidencia Top-1), no resultados de benchmarks academicos como MMLU, HumanEval o GSM8K. La informacion disponible no incluye tablas de rendimiento de tareas.

| Cuantizacion | Tamano | KL respuestas A | KL respuestas B | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (mixta) | 362,6 GB | 0,0408 | 0,0365 | 0,1029 | 0,0772 | 95,0% |
| Xylolabs MLX 4-bit | 422,2 GB | 0,0222 | 0,0214 | 0,0460 | 0,0387 | 96,3% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor indica que se necesitan 422,2 GB para los pesos mas el contexto; esto supera el limite "wired" por defecto de un Mac de 512 GB, por lo que hay que ajustar el limite de memoria segun la documentacion de MLX para modelos grandes.
- GPU recomendadas: Apple Silicon con 512 GB o mas de memoria unificada es el unico destino realista con MLX; no es viable en tarjetas consumer como RTX 4090 (24 GB). En servidor con GPU habria que usar el modelo BF16 original con SGLang, vLLM o TokenSpeed, no esta cuantizacion MLX.
- ¿Cabe en GPU consumer? No. Ni siquiera la variante 3-bit (362,6 GB) entra en un Mac de 512 GB convencional sin ajustes, y queda muy lejos de una GPU consumer.
- Opciones de despliegue: `mlx-vlm 0.8.6` con `mlx==0.33.0` (servidor HTTP con `mlx_vlm.server`); para el modelo original, SGLang, vLLM, TokenSpeed y Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Notas de despliegue: requiere `--trust-remote-code` por `glm_loop.py`; sin drafter MTP en esta conversion.

## Comparativa con modelos similares

| Modelo | Autor | Tamano (pesos) | Modalidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **GLM-5.4-MLX-4bit** | Xylolabs (cuantizacion de Z.ai) | 422,2 GB | Texto + imagen | No disponible | `glm-5.4` | Hugging Face |
| GLM-5.4-MLX-3bit | Xylolabs | 362,6 GB | Texto + imagen | No disponible | `glm-5.4` | Hugging Face |
| GLM-5.4-BF16 | zai-org | No disponible | Texto + imagen | No disponible | `glm-5.4` | Hugging Face |
| GLM-5.4 (API) | Z.ai | No disponible | Texto + imagen | No disponible | Servicio propietario | Plataforma Z.ai |

Las alternativas de otros fabricantes comparables por escala y arquitectura (MoE de gran tamano orientados a codigo y agentes) no aparecen en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles y chino, es previsible un rendimiento inferior en castellano.
- Riesgo de alucinacion: inherente a los modelos de gran escala; la model card no aporta tasas de alucinacion.
- Idioma y contexto: cobertura declarada unicamente para ingles y chino; la longitud de contexto no se publica, lo que complica dimensionar memoria adicional para el contexto.
- Acceso a memoria: con 422,2 GB de pesos, el despliegue exige un Mac con al menos 512 GB de memoria unificada y ajustar el limite `wired`; en la practica es un modelo de evaluacion para entornos de gran capacidad, no de produccion masiva.
- Licencia: `glm-5.4` es una licencia propia con posibles restricciones de uso comercial no detalladas aqui; hay que leer `LICENSE` antes de producción. El codigo `glm_loop.py` esta bajo MIT.
- Codigo remoto: exige `--trust-remote-code`, lo que supone ejecutar codigo del repositorio y es un riesgo de seguridad a limpiar/auditar antes de servir.
- Sin drafter MTP: la ausencia del drafter en la conversion puede implicar menor throughput que el modelo original en vLLM/SGLang.
- Cuantizacion: el 3-bit previo tiene mayor divergencia KL (0,0460 en WikiText-2 frente a 0,0222 en 4-bit); para investigacion conviene usar 4-bit como referencia.
- Datos no verificados: el recuento de parametros no esta verificado y no debe inferirse tamano de pesos o VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/GLM-5.4-MLX-3bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/glm-5.4-mlx-4bit/
- mlx-vlm (fork Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- mlx-vlm (upstream): https://github.com/Blaizzy/mlx-vlm
- Codigo de arquitectura (origen): https://huggingface.co/nativ-community/GLM-5.4-4bit
- Informe tecnico arXiv: https://arxiv.org/abs/2602.15763
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Documentacion de GLM-5.4 en Transformers: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Recetas vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- Cookbook SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentacion MLX para modelos grandes: https://github.com/ml-explore/mlx-lm#large-models
- Plataforma API Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
