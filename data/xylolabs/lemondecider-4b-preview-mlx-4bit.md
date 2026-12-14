# Xylolabs/LemonDecider-4B-preview-MLX-4bit

## Resumen

LemonDecider-4B-preview-MLX-4bit es una cuantizacion calibrada de 4 bits para Apple Silicon (formato MLX) del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs. No es un modelo generativo al uso: se trata de un clasificador de decisiones que responde preguntas tipadas sobre un estado de entrada (texto o JSON estructurado) y devuelve probabilidades calibradas sobre opciones, una probabilidad si/no (noul) o una puntuacion ordinal, todo en un unico paso forward sin generar texto de respuesta ni mantener un bucle de chat.

El modelo subyacente se construye sobre un backbone Qwen3.5-4B hibrido (atencion lineal combinada con atencion completa periodica) y anade una cabeza de lectura lineal sobre el estado oculto final que permite hasta 255 opciones por pregunta. La version aqui descrita aplica cuantizacion MLX de 4 bits con group_size=64 y esquema affine, con capas selectivas en 8 bits, 6 bits y precision sin perdida para preservar la calibracion de las probabilidades.

Su relevancia practica esta en el despliegue local en equipos Apple Silicon con memoria unificada limitada: el archivo principal ocupa 2,53 GB (4,81 bits efectivos por peso) y se ejecuta con un runtime nativo MLX que no requiere PyTorch ni transformers. Esto lo hace util para pipelines de enrutamiento, moderacion o toma de decisiones estructurada que necesitan baja latencia y privacidad en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-4B hibrido (atencion lineal + atencion completa periodica) con cabeza de decision lineal sobre el estado oculto final |
| Parametros totales | no disponible (el recuento sin verificar no debe usarse para inferir tamano; el nombre comercial indica 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida); las entradas que exceden el limite lanzan error en lugar de truncarse |
| Tipos de cuantizacion | 4 bits MLX affine group_size=64 en 200 proyecciones de lenguaje; 8 bits en 48 puertas de recurrencia Gated DeltaNet (in_proj_a, in_proj_b); 6 bits en embed_tokens; BF16/FP32 sin perdida en readout.weight, layer norms, conv1d, A_log y dt_bias |
| Idiomas soportados | no disponible oficialmente; la calibracion de cuantizacion uso prompts de decision en EN/ZH/KO |
| Licencia | Apache 2.0 (pesos del backbone, Qwen3.5, Copyright 2026 Alibaba Cloud); componentes del protocolo de decision bajo MIT (Copyright 2026 Denis Yarats) |
| Formato de pesos | safetensors (MLX), 2,53 GB, 4,81 bpw efectivos |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B en configuracion hibrida: alterna capas de atencion lineal con capas de atencion completa periodica, y en estas ultimas la atencion es no causal con SDPA. Sobre el estado oculto del ultimo token no de padding se aplica una cabeza de lectura lineal que produce logits sobre hasta 255 opciones; el postprocesado de probabilidades se hace en FP32 para preservar la calibracion. El modelo acepta exclusivamente texto y JSON estructurado; las entradas multimodales se rechazan.

La cuantizacion se realizo con calibracion OBS/GPTQ sobre 128 prompts de decision en ingles, chino y coreano, y se aplico una precision diferenciada por clase de tensor (4 bits en proyecciones principales, 8 bits en las puertas de recurrencia, 6 bits en embeddings y sin perdida en la cabeza de lectura y normalizaciones). Los pesos del backbone visual (297 tensores, 0,67 GB) se omitieron por ser un modelo solo de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Clasificacion de decisiones tipadas: preguntas de tipo choice (seleccion entre opciones), noul (probabilidad si/no) y score (puntuacion ordinal), en un unico paso forward.
- Salida de probabilidades calibradas, no texto generado: ideal para sistemas que necesitan umbrales y confianza cuantificable.
- Procesamiento de estado en texto libre o JSON estructurado.
- Hasta 255 opciones por pregunta y hasta 262.144 tokens de contexto por pregunta.
- Multilingue parcial: la calibracion cubre EN/ZH/KO; el soporte real de otros idiomas no esta documentado.
- Sin soporte de imagenes ni video (las entradas multimodales se rechazan explicitamente).
- No es un modelo de chat ni de generacion de texto; no implementa tool calling ni razonamiento multi-paso generativo.

## Casos de uso

- Enrutamiento de intenciones en atencion al cliente: dado un mensaje o hilo de conversacion como estado, el modelo devuelve la distribucion de probabilidad sobre categorias (reembolso, logistica, cuenta) en un solo forward, lo que permite umbrales de derivacion a humano cuando la confianza es baja.
- Moderacion de contenido y politicas: formular preguntas si/no (noul) sobre un texto o JSON de metadatos para decidir si un contenido requiere revision, con probabilidad calibrada en lugar de una respuesta binaria opaca.
- Priorizacion de tickets: usar preguntas de tipo score para asignar urgencia ordinal a incidencias descritas en texto, aprovechando el contexto largo para incluir historial completo del caso.
- Extraccion de decisiones en pipelines de datos: clasificar registros JSON estructurados (por ejemplo, estados de pedido) con preguntas tipadas, integrándose en procesos batch sin generacion de texto.
- Agentes de decision local en Apple Silicon: ejecutar el modelo en un Mac con 8-16 GB de memoria unificada para tomar decisiones de enrutamiento dentro de un agente, sin enviar datos a la nube.
- Clasificacion de documentos largos: gracias a los 262.144 tokens de contexto, evaluar contratos o informes completos con preguntas de eleccion multiple sin truncar el contenido.
- Control de calidad en produccion: verificar con preguntas noul si una salida cumple criterios definidos, usando la probabilidad como metrica de confianza.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a PyTorch BF16 sobre 75 solicitudes de decision retenidas (choice, noul y score en EN/ZH/KO mas example.json):

| Variante | Tamano | KL de decision | Acuerdo top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00% (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00% (75/75) | 0,999905 | 3/3 |
| MLX 4-bit (esta ficha) | 2,53 GB | 0,005883 | 100,00% (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden unicamente la degradacion introducida por la cuantizacion, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo pesa 2,53 GB; la model card lo indica para Apple Silicon con 8-16 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (MLX); no hay soporte documentado para CUDA.
- Cabe en consumer GPU: si, en equipos Apple con 8 GB o mas de memoria unificada; no aplica a GPUs NVIDIA/AMD.
- Opciones de despliegue: runtime nativo incluido lemondecider_mlx.py con mlx>=0.24, numpy, tokenizers y jinja2; no requiere PyTorch ni transformers. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-4bit | 4B (nominal) | 262.144 tokens | Clasificador de decisiones, solo Apple Silicon | Apache 2.0 + MIT | Hugging Face, 51 descargas |
| LemonDecider-4B-preview (original) | 4B (nominal) | 262.144 tokens | Clasificador de decisiones, PyTorch | Apache 2.0 + MIT | Hugging Face |
| LemonDecider-4B-preview-MLX-8bit / 6bit | 4B (nominal) | 262.144 tokens | Misma tarea, mayor precision y tamano | Apache 2.0 + MIT | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores para esta tarea especifica de clasificacion de decisiones tipadas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta chat, tool calling ni razonamiento multi-paso.
- Solo acepta texto y JSON; rechaza imagenes y video.
- Las entradas que superan el limite de contexto lanzan error en lugar de truncarse, lo que exige gestion explicita en produccion.
- La calibracion de la cuantizacion se realizo con prompts en EN/ZH/KO; el rendimiento en castellano u otros idiomas no esta documentado.
- La KL de decision de la variante 4 bits (0,005883) es dos ordenes de magnitud superior a la de 8 bits (0,000076), lo que puede afectar a la calibracion fina de probabilidades en umbrales ajustados.
- Riesgo de sesgos y alucinacion del modelo base no documentado en la informacion disponible.
- Licencia Apache 2.0 para los pesos del backbone y MIT para los componentes del protocolo; conviene revisar el archivo NOTICE para obligaciones de atribucion en uso comercial.
- Dependencia de Apple Silicon y MLX: no hay ruta de despliegue documentada en CUDA ni en servidores x86.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Benchmarks detallados: BENCHMARKS.md (en el repositorio del modelo)
- Metricas por tamano: accuracy-by-size.csv (en el repositorio del modelo)
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
