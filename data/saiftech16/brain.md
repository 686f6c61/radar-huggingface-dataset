# saiftech16/Brain

## Resumen

Apertus 1.5 es una familia de modelos de lenguaje de 8B y 70B parametros desarrollada por Swiss AI (swiss-ai) con el objetivo de avanzar en IA multilingue, multimodal y completamente abierta y transparente. El repositorio `saiftech16/Brain` aloja una instancia de 72.001.620.738 parametros (la variante de 70B) en formato safetensors, con pipeline `image-text-to-text` y licencia Apache 2.0. Los modelos surgen de un preentrenamiento continuado sobre Apertus 1.0, anadiendo una mezcla multimodal de 4T tokens al modelo de 8B y 2T tokens al de 70B.

La arquitectura es un transformer decoder-only con la funcion de activacion xIELU y entrenado con el optimizador AdEMAMix, manteniendo la misma base que la version 1.0. La innovacion principal de esta version es la incorporacion de entradas multimodales (imagen, audio y texto) con salida de texto, ademas de un modo de razonamiento (thinking mode) activable y una ventana de contexto de hasta 262.144 tokens, cuatro veces mayor que la de Apertus 1.0.

El modelo es relevante porque combina pesos abiertos, datos de entrenamiento abiertos y recetas completas de entrenamiento, respetando el consentimiento de opt-out de los propietarios de datos y aplicando tecnicas para prevenir la memorizacion. La model card indica que el informe tecnico con resultados de benchmarks y checkpoints intermedios se publicara en las proximas semanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con activacion xIELU |
| Parametros totales | 72.001.620.738 (variante 70B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (lista concreta no disponible) |
| Licencia | Apache 2.0 (con Acceptable Use Policy adicional) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Apertus 1.5 emplea una arquitectura transformer decoder-only que conserva la base de Apertus 1.0, con la funcion de activacion xIELU y entrenamiento mediante el optimizador AdEMAMix. El modelo parte de un preentrenamiento continuado: se anadieron 2T tokens de mezcla multimodal al modelo de 70B (y 4T al de 8B). La model card no detalla la composicion exacta del dataset ni el numero total de tokens de preentrenamiento original, aunque enfatiza el uso de datos de entrenamiento completamente abiertos y el respeto al consentimiento de opt-out de los propietarios de datos, incluso de forma retroactiva.

La receta de post-entrenamiento se ha mejorado para reforzar el seguimiento de instrucciones y las capacidades de uso de herramientas (tool use). Como novedad, se incorpora un modo de razonamiento (thinking mode) que el desarrollador puede activar para mejorar el rendimiento en tareas de razonamiento. La model card no especifica si se emplearon RLHF, DPO u otras tecnicas de alineacion concretas, ni los detalles del pipeline multimodal (codificadores de imagen y audio). El informe tecnico con estos detalles esta pendiente de publicacion.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento (thinking mode) activable por el desarrollador.
- Comprension nativa de imagenes y audio como entrada, con generacion de texto como salida (multimodal image-text-to-text y audio-text-to-text).
- Soporte de tool calling / function calling mejorado respecto a la version anterior; vLLM incluye un parser de tool calls especifico (`--tool-call-parser apertus`).
- Capacidades multilingues amplias, aunque la lista concreta de idiomas no esta disponible.
- Seguimiento de instrucciones reforzado en el post-entrenamiento.
- Ventana de contexto larga de 262.144 tokens para documentos extensos o conversaciones multi-turno prolongadas.
- Capacidad de agentes y razonamiento multi-paso derivada del soporte de tool use y del modo de razonamiento.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a sus 262.144 tokens de contexto, manteniendo el hilo de la conversacion y consultando documentacion interna larga sin truncar.
- Analisis de documentos con imagenes: al aceptar entradas de imagen y texto, puede procesar facturas, capturas de pantalla o formularios escaneados junto con instrucciones textuales para extraer y resumir informacion.
- Transcripcion y analisis de audio: la entrada de audio permite construir pipelines de resumen de reuniones, analisis de llamadas o generacion de actas a partir de grabaciones.
- Generacion de codigo en produccion: el soporte de tool calling y el parser dedicado en vLLM permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o consulta de APIs externas.
- Agentes autonomos multi-paso: el modo de razonamiento y el uso de herramientas permiten orquestar tareas que requieren planificacion, llamadas a APIs y sintesis de resultados.
- Razonamiento sobre documentacion tecnica larga: con 262.144 tokens de contexto puede ingerir manuales, especificaciones o bases de conocimiento completas para responder preguntas con trazabilidad.
- Asistentes multilingues: al ser un modelo multilingue, sirve para atencion y traduccion en entornos con varios idiomas, aunque la cobertura exacta debe validarse por idioma.
- Investigacion reproducible: al publicarse pesos, datos y recetas, es adecuado para experimentos academicos que requieran auditar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el informe tecnico con resultados de benchmarks, pipelines de entrenamiento y checkpoints intermedios se publicara en las proximas semanas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 72.001.620.738 parametros, en precision BF16 se requieren aproximadamente 144 GB solo para pesos, mas memoria para KV cache y activaciones; en cuantizacion de 8 bits rondaria los 72 GB y en 4 bits unos 36 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: para BF16 se necesitan multiples aceleradores profesionales (A100 80GB, H100 80GB, H200) con paralelismo tensorial; la configuracion oficial de vLLM para el 70B usa `--tensor-parallel-size 4` y `--gpu-memory-utilization 0.8`.
- Cabe en GPU de consumo: no en BF16; en cuantizaciones agresivas de 4 bits podria aproximarse a una RTX 4090 de 24 GB solo para pesos, pero no hay soporte oficial documentado de cuantizacion en la informacion disponible.
- Opciones de despliegue: Transformers y vLLM. La model card indica que se esta trabajando en el soporte upstream y que, mientras tanto, deben usarse las bifurcaciones modificadas de vLLM y Transformers de swiss-ai, o la imagen Docker oficial `ghcr.io/swiss-ai/vllm_apertus_1.5_release` (amd64 y arm64).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus 1.5 70B (este repo) | 72B | 262.144 | Imagen, audio y texto | Apache 2.0 + AUP | Pesos abiertos en HF, gated |
| Apertus 1.0 70B | ~70B | 65.536 (segun model card, cuatro veces menor) | No | Abierta | Pesos abiertos |
| Modelos comparables de 70B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos alternativos concretos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card no publica tasas de error ni evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos web abiertos es esperable que herede sesgos de esas fuentes.
- Cobertura idiomatica: se anuncia como multilingue, pero no se detalla la lista de idiomas ni su calidad relativa; conviene validar el rendimiento en el idioma objetivo.
- Restricciones de licencia: aunque la licencia es Apache 2.0, el acceso es gated y requiere aceptar la Acceptable Use Policy (AUP) y la politica de privacidad de Apertus 1.5, ademas de compartir email y nombre de usuario con los autores.
- Dependencia de versiones modificadas: el soporte en vLLM y Transformers upstream esta pendiente; en produccion hay que usar las bifurcaciones de swiss-ai o la imagen Docker oficial, lo que anade riesgo de mantenimiento.
- Contexto largo: aunque se soportan 262.144 tokens, el coste de memoria del KV cache crece linealmente con la longitud y puede limitar el despliegue en hardware modesto.
- Documentacion incompleta: el informe tecnico, los benchmarks y los checkpoints intermedios estan pendientes de publicacion, lo que dificulta la evaluacion rigurosa antes de adoptarlo.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saiftech16/Brain
- Paper (arXiv): https://arxiv.org/abs/2610.15542
- Pagina del paper en HF: https://huggingface.co/papers/2610.15542
- Documentacion oficial: https://apertus-ai.org/pages/documentation/
- Politica de uso (AUP): https://github.com/swiss-ai/apertus-legal/blob/main/apertus_1.5/USAGE_POLICY.pdf
- Politica de privacidad: https://github.com/swiss-ai/apertus-legal/blob/main/apertus_1.5/PRIVACY_POLICY.pdf
- Bifurcacion de vLLM: https://github.com/swiss-ai/vllm/tree/a601a9d998ddeb488f0c17e8512874b116aa7658
- Bifurcacion de Transformers: https://github.com/swiss-ai/transformers/tree/3797303dda74844e3d1f8977ff5518bb91f818b4
- Imagen Docker: https://github.com/swiss-ai/model-launch/pkgs/container/vllm_apertus_1.5_release
- Dockerfile: https://github.com/swiss-ai/model-launch/blob/main/images/vllm_apertus_1.5_release/Dockerfile
