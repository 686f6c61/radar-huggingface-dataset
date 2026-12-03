# samsungzone/AS3N

## Resumen

AS3N es un repositorio publicado en Hugging Face por el usuario `samsungzone` mediante la herramienta ComputeBridge GPU Orchestrator, que lo generó automáticamente a partir de una ejecución de inferencia remota en Modal sobre una GPU A10G de 24 GB. El repositorio no es un modelo entrenado por el autor: contiene los pesos de un modelo etiquetado internamente como `DeepSeek-R1-32B`, distribuidos en ocho ficheros safetensors dentro del subdirectorio `DeepSeek-R1-32B/`, junto con su `config.json` y `generation_config.json`. El peso total declarado en safetensors es de 25.233.142.046 parámetros, coherente con un modelo denso de la familia de 32B.

La relevancia de este repositorio es fundamentalmente documental y de trazabilidad, no técnica: la model card no describe arquitectura, datos de entrenamiento, licencia ni idiomas, y se limita a reproducir la salida de un job de inferencia que falló con HTTP 402 (falta de créditos en HF Router). No hay evidencia de que el autor haya entrenado, ajustado o evaluado el modelo; se trata de un espejo de pesos subido por un pipeline automatizado.

Para un desarrollador o investigador, AS3N debe tratarse como un artefacto de procedencia incierta: el nombre del subdirectorio sugiere un origen DeepSeek-R1-32B, pero la licencia, la composición del dataset y las capacidades reales no están verificadas en la información disponible. Cualquier uso en producción exige auditar los pesos y contrastarlos con el modelo original antes de desplegarlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el subdirectorio de pesos se denomina `DeepSeek-R1-32B`; no se confirma en la model card) |
| Parámetros totales | 25.233.142.046 (según safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo incluye tags `gguf`, pero no se detallan ficheros GGUF en el listado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (8 shards en `DeepSeek-R1-32B/`), con tags `onnx` y `gguf` sin ficheros confirmados |
| Tamaño del repositorio | 1.817,1 GB |
| Pipeline declarado | no disponible (la librería indicada es `diffusers`, incoherente con un LLM) |
| Hardware de la ejecución registrada | Modal A10G-24GB |
| Job ID | `job_2a4f78ce8d` |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna del modelo. El único indicio es el nombre del subdirectorio que contiene los pesos, `DeepSeek-R1-32B`, que apunta a un transformer denso de la familia DeepSeek-R1 con aproximadamente 32B de parámetros; el recuento real de safetensors (25.233.142.046) es inferior a 32B, lo que podría deberse a un recuento parcial de shards o a una variante recortada, pero no se puede confirmar con los datos disponibles.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o entrenamiento con razonamiento explícito (thinking mode). La model card es una plantilla generada por ComputeBridge que solo registra metadatos del job de inferencia remota, no del entrenamiento. Cualquier afirmación sobre decodificación especulativa, atención lineal o innovaciones técnicas del modelo original debe verificarse en la documentación oficial de DeepSeek, no en este repositorio.

## Capacidades

- Generación de texto conversacional: el tag `conversational` está presente en el repositorio, lo que sugiere uso previsto para diálogo multi-turno.
- Razonamiento: presumiblemente heredado del modelo base DeepSeek-R1-32B, pero no verificado en la información disponible.
- Generación de código y matemáticas: no confirmado en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Inferencia remota: el repositorio está etiquetado con `remote_inference`, `computebridge`, `modal` y `endpoints_compatible`, lo que indica que fue preparado para ejecución serverless, aunque el job registrado falló por falta de créditos.

## Casos de uso

- Auditoría y forense de pesos: descargar los ocho shards safetensors y comparar hashes y shapes con el modelo DeepSeek-R1-32B oficial para determinar si AS3N es un espejo fiel, una variante cuantizada o un artefacto alterado. Es el uso más realista dada la falta de documentación.
- Reproducción de pipelines de ComputeBridge: usar el repositorio como caso de estudio de cómo la herramienta publica automáticamente artefactos en Hugging Face desde Modal, incluyendo los mensajes de error HTTP 402 y la estructura de subdirectorios.
- Despliegue experimental en GPU propia: cargar los pesos con `transformers` o `vLLM` en una GPU de 24 GB o superior (A10G, L4, RTX 4090) para validar que el modelo arranca y responde, siempre que se resuelva antes la ambigüedad de licencia.
- Evaluación comparativa de espejos no oficiales: medir la perplejidad o la calidad de respuestas frente al DeepSeek-R1-32B canónico para detectar degradación introducida por el pipeline de publicación.
- Base para fine-tuning interno: si la licencia del modelo original lo permite, usar los pesos como punto de partida para ajuste supervisado en dominios verticales, con la cautela de que la procedencia no está garantizada.
- Pruebas de integración con endpoints compatibles: el tag `endpoints_compatible` permite ensayar el despliegue en infraestructuras que esperan el esquema de Hugging Face Endpoints, útil para validar tooling de orquestación antes de mover cargas a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 50 GB para 25,2B parámetros, lo que exige GPU de clase A100 80GB, H100 80GB o dos A10G/L4 en paralelo.
- VRAM estimada en cuantización de 8 bits: en torno a 25-28 GB, al límite de una A10G-24GB o una RTX 4090 de 24 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 13-16 GB, apto para RTX 4090, RTX 3090, L4 y A10G.
- GPU recomendadas: A100 80GB o H100 para FP16 sin cuantizar; A10G-24GB, L4-24GB o RTX 4090 para 8 bits; RTX 3090/4090 para 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 con cuantización de 4 u 8 bits, siempre que se generen los ficheros GGUF o AWQ/GPTQ correspondientes (no confirmados en el repo).
- Opciones de despliegue: `transformers` con `accelerate`, `vLLM` para serving de alto throughput, `llama.cpp`/`Ollama` si se dispone de GGUF, y `TGI` para endpoints compatibles. El tag `endpoints_compatible` sugiere compatibilidad con el esquema de Hugging Face Endpoints.
- Latencia y throughput: no disponibles. La ejecución registrada en Modal sobre A10G-24GB falló por HTTP 402 antes de completar inferencia, por lo que no hay métricas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AS3N (`samsungzone/AS3N`) | 25,2B (safetensors) | no disponible | no disponible | Hugging Face, repo de 1,8 TB | Espejo no documentado, sin benchmarks |
| DeepSeek-R1-32B (original) | ~32B | no disponible en esta ficha | licencia del modelo original (verificar) | Hugging Face y repos oficiales | Modelo de razonamiento con thinking mode; referencia para comparar |
| Qwen2.5-32B-Instruct | ~32B | 128K (según documentación del modelo) | Apache 2.0 (verificar versión) | Hugging Face, vLLM, Ollama | Alternativa densa de tamaño similar con licencia permisiva |
| Llama 3.3 70B | 70B | 128K (según documentación del modelo) | Llama Community License | Hugging Face, múltiples proveedores | Mayor tamaño, requiere más VRAM; útil como referencia de calidad |

La comparativa es aproximada: los datos de contexto, licencia y benchmarks de los modelos alternativos deben contrastarse con sus model cards oficiales, ya que en la información proporcionada no se detallan.

## Limitaciones y advertencias

- Procedencia no verificada: el repositorio fue publicado automáticamente por ComputeBridge desde Modal; no hay evidencia de que el autor haya entrenado o validado los pesos.
- Licencia ausente: no se declara licencia, lo que impide determinar si el uso comercial está permitido. Tratar como no apto para producción hasta aclararlo.
- Idiomas no declarados: no se puede garantizar calidad multilingüe ni cobertura de castellano.
- Contexto desconocido: sin `config.json` legible en la información proporcionada, no se puede planificar el uso con ventanas largas.
- Riesgo de alucinación: no evaluado; al no haber benchmarks ni evals, no hay garantías de fiabilidad factual.
- Incoherencia de metadatos: la librería declarada es `diffusers` (propia de modelos de difusión) para un LLM, y el tag `gguf` no se corresponde con ficheros GGUF listados; esto sugiere un pipeline de publicación poco cuidadoso.
- Tamaño del repositorio: 1,8 TB, lo que encarece la descarga y el almacenamiento; conviene descargar solo los shards necesarios.
- Fallo de inferencia registrado: el job de Modal devolvió HTTP 402 por falta de créditos, por lo que no hay evidencia de que el modelo haya inferido correctamente en ese entorno.
- Sesgos: no documentados; al desconocer el dataset de entrenamiento, no se pueden evaluar sesgos de género, idioma o dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/samsungzone/AS3N
- Modelo base presumible (DeepSeek-R1): https://huggingface.co/deepseek-ai/DeepSeek-R1
- Documentación de ComputeBridge: no disponible en la información proporcionada
- Modal (plataforma de ejecución): https://modal.com
- Hugging Face Inference Providers (contexto del error HTTP 402): https://huggingface.co/docs/inference-providers
