# yabel/stealth-sheep-27b

## Resumen

Stealth Sheep 27B es un modelo de decisión derivado de Qwen/Qwen3.8-27B, publicado por el usuario yabel en Hugging Face. No es un modelo generativo al uso: su propósito es responder preguntas de clasificación sobre un estado de entrada (texto o JSON), con soporte opcional de imágenes, devolviendo una de entre un máximo de 255 opciones predefinidas. Internamente combina un backbone transformer en BF16 con pesos de visión y una cabeza de decisión (readout) de 255 vías en FP32.

El modelo resuelve un problema concreto: la evaluación estructurada y determinista de decisiones discretas (elección múltiple, sí/no y puntuaciones) sobre estados de sistemas, en lugar de la generación libre de texto. Esto lo hace adecuado para enrutamiento, clasificación y evaluación automática dentro de pipelines, donde se necesita una salida acotada y verificable en lugar de una respuesta abierta.

Con 26.085.330.160 parámetros reales según safetensors y un repositorio de 104,4 GB, el modelo está pensado para ejecutarse en una única GPU de al menos 80 GB de VRAM (unos 53 GB cargados en el entorno probado). Su licencia Apache 2.0 y su runtime propio de inferencia (sin `trust_remote_code`) facilitan su integración en entornos controlados, aunque su adopción pública es todavía muy reducida (78 descargas, 0 likes).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.8-27B) con cabeza de decisión de 255 vías; el autor menciona dependencias de flash-linear-attention y causal-conv1d, compatibles con capas de atención lineal y convolución causal |
| Parámetros totales | 26.085.330.160 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card indica que las peticiones que superan el límite de entrada se rechazan con HTTP 422, pero no especifica el valor) |
| Tipos de cuantización | no disponible (pesos publicados en BF16; el readout en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards), con tokenizer y ficheros de configuración incluidos en el paquete |

## Arquitectura y entrenamiento

La información disponible no detalla el proceso de entrenamiento ni la composición del dataset. El modelo se presenta como un derivado de Qwen/Qwen3.8-27B, con un backbone en BF16, pesos de visión y una cabeza de decisión de 255 vías en FP32. La presencia de `flash-linear-attention` y `causal-conv1d` entre las dependencias apunta a un backbone híbrido con capas de atención lineal y convolución causal, aunque el autor no lo confirma explícitamente.

El rasgo técnico más distintivo es el formato de salida: en lugar de generar texto, el modelo evalúa un estado (`state`) frente a un conjunto de preguntas tipadas (`choice`, `noul` para sí/no y preguntas de puntuación) y devuelve una decisión entre las opciones proporcionadas. El runtime propio (`stealth_sheep_runtime.py`) gestiona la carga del paquete completo (shards, tokenizer, config) sin recurrir a `trust_remote_code`. No se documentan detalles sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Clasificación zero-shot sobre texto o estados JSON, con hasta 255 opciones por pregunta.
- Preguntas de elección múltiple (`choice`), de sí/no (`noul`) y de puntuación.
- Entrada multimodal opcional: acepta imágenes junto al estado textual.
- Enrutamiento y toma de decisiones estructuradas dentro de pipelines (por ejemplo, selección de equipo de soporte).
- Evaluación automática mediante el arnés JevBench y el motor Decision Index.
- Servidor HTTP integrado con endpoints `/health` y `/v1/systemone`.
- No se documentan capacidades de generación libre de texto, tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como `state` y una pregunta `choice` con los equipos disponibles como criterios, devolviendo el equipo adecuado; es adecuado porque la salida está acotada a las opciones definidas y evita respuestas abiertas.
- Moderación y clasificación de contenido: con preguntas de sí/no (`noul`) sobre políticas concretas, permite filtrar contenido de forma determinista antes de pasarlo a un revisor humano.
- Evaluación automática de respuestas en pipelines de CI: integrado con JevBench, sirve para puntuar salidas de otros modelos o sistemas contra criterios predefinidos.
- Clasificación de estados de sistemas en JSON: al aceptar estados en JSON, puede decidir acciones sobre el estado de una aplicación (por ejemplo, si escalar o no una alerta) con criterios explícitos.
- Inspección multimodal de capturas o documentos: con entrada de imagen opcional, puede clasificar capturas de pantalla o documentos escaneados según criterios definidos.
- Puntuación de calidad en procesos de anotación: las preguntas de puntuación permiten asignar valores numéricos a estados de entrada, útiles para priorización o ranking.
- Decisión en entornos de investigación con GPU de 80 GB: su runtime propio y su licencia Apache 2.0 permiten desplegarlo en infraestructura controlada sin dependencias de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia del arnés JevBench y del motor Decision Index, e incluye instrucciones para ejecutarlos, pero no aporta cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada: unos 53 GB cargados en el entorno probado; el autor recomienda una GPU con al menos 80 GB.
- GPU recomendadas: NVIDIA H100 80 GB (configuración oficial de evaluación con 8 GPU, un proceso por GPU); cualquier GPU con 80 GB o más de memoria.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) con los pesos en BF16 tal como se publican.
- Opciones de despliegue: servidor propio incluido (`stealth_sheep_server.py`) con FastAPI y Uvicorn; también admite el motor en proceso de Decision Index. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de referencia usa batch size 1.
- Software: Python 3.12, PyTorch 2.10.0+cu126, torchvision 0.25.0, Transformers 5.17.0, flash-linear-attention 0.5.2, causal-conv1d 1.7.0, Triton 3.8.0, fastapi 0.115.12, uvicorn 0.34.2.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión con readout acotado). Como referencia de tamaño, el modelo base declarado es Qwen/Qwen3.8-27B, pero no se han proporcionado sus especificaciones ni las de alternativas, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stealth Sheep 27B | 26.085.330.160 | no disponible | Apache 2.0 | Hugging Face (78 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Adopción muy baja: 78 descargas y 0 likes en el momento de la consulta, sin validación independiente conocida.
- No es un modelo generativo: no produce texto libre, solo decisiones entre opciones predefinidas; no debe usarse para tareas de generación.
- La model card no documenta sesgos, composición del dataset ni proceso de alineación, por lo que el riesgo de sesgo es desconocido.
- Riesgo de alucinación no evaluado: al tratarse de un modelo de decisión, el modo de fallo relevante es la elección incorrecta entre opciones, sin datos publicados sobre su tasa de error.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto no especificada: las peticiones que la superan se rechazan con HTTP 422, lo que exige validar el tamaño de entrada en producción.
- Requiere GPU de 80 GB o más en BF16; no hay versiones cuantizadas publicadas.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el fichero NOTICE para la atribución del checkpoint base y las licencias de software de terceros.
- El despliegue depende de un runtime propio y de versiones muy concretas de PyTorch, Transformers y librerías CUDA; la incompatibilidad de versiones puede impedir la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yabel/stealth-sheep-27b
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
