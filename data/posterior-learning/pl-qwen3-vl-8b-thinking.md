# posterior-learning/pl-qwen3-vl-8b-thinking

## Resumen

pl-qwen3-vl-8b-thinking es un modelo multimodal de tipo image-text-to-text publicado por posterior-learning, un proyecto de investigacion asociado al laboratorio DECLARE-Lab. Se trata de un fine-tuning del modelo Qwen/Qwen3-VL-8B-Thinking, sobre el que se ha entrenado un adaptador LoRA y posteriormente se ha fusionado en los pesos base, generando un modelo completo de 8.767.123.696 parametros. El resultado es un checkpoint que conserva la arquitectura, el tokenizador y la configuracion del modelo original, con 252 modulos de pesos modificados respecto a la base.

El modelo forma parte del trabajo de investigacion "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), que propone un metodo de aprendizaje por refuerzo con recompensas verificables (RLVB) orientado a que los agentes actuen segun sus propias creencias verificadas en lugar de responder de forma inconsistente. El entrenamiento se realizo mediante un procedimiento denominado Posterior Learning (PL), con un conjunto de 8 juegos, 50 actualizaciones, learning rate 1e-5, temperatura 1.0 y penalizacion de presencia 1.5.

Su relevancia es doble: por un lado, demuestra una tecnica de fusion de LoRA limpia y reproducible (merge en fp32, almacenamiento en bf16, verificacion byte a byte de los tensores no modificados); por otro, explora el alineamiento de agentes con razonamiento multi-paso mediante senales de recompensa verificables, un area activa de investigacion en 2026. El modelo hereda las capacidades multimodales y de razonamiento del Qwen3-VL-8B-Thinking base, incluyendo modo thinking con un limite de 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-language con modo thinking |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-VL-8B-Thinking) |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene pesos en safetensors bf16 |
| Idiomas soportados | no disponibles (heredados del base, no documentados en esta ficha) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16); repo de 17,5 GB |
| Modelo base | Qwen/Qwen3-VL-8B-Thinking |
| Tipo de ajuste | LoRA fusionado (r=16, lora_alpha=32, escala 2.0) |
| Modulos fusionados | 252 |
| Metodo de entrenamiento | Posterior Learning (PL) con recompensas verificables (RLVB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-VL, un transformer multimodal que procesa imagenes y texto y que en su variante Thinking incorpora un modo de razonamiento extendido con etiquetas think y un limite de 8.192 tokens de pensamiento. Sobre esta base se entreno un adaptador LoRA de rango 16 y alpha 32, aplicado a 252 modulos del modelo. La fusion se realizo con la regla W <- W + (lora_alpha / r) * B @ A (escala 2.0), calculada en fp32 y almacenada en bf16. El resto de tensores (498) son byte-identicos al modelo base, y los ficheros no relacionados con pesos (config, tokenizer, chat template, processor configs, generation config) se mantienen sin cambios.

El entrenamiento sigue el procedimiento Posterior Learning descrito en el paper arXiv:2611.32884. La configuracion del run (suite_qwen3vl_8b_thinking.yaml) emplea 8 juegos, 50 actualizaciones, learning rate 1e-5, temperatura 1.0, penalizacion de presencia 1.5 y una variante de evidencia con orden ff4132a (pack-v64-ff4132a). El objetivo del metodo es que el agente actue de forma consistente con sus creencias verificables, corrigiendo el fenomeno de "lazy agents" que responden en contra de lo que creen. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales mas alla del esquema RLVB.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen + texto) heredados del Qwen3-VL-8B-Thinking.
- Modo thinking con limite de 8.192 tokens de razonamiento interno (etiquetas think).
- Procesamiento de imagenes y texto de forma conjunta (pipeline image-text-to-text).
- Razonamiento multi-paso orientado a agentes, con entrenamiento especifico para actuar segun creencias verificadas.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion proporcionada; se asume heredado del base, pero no confirmado.
- Capacidades multilingues: no documentadas en esta ficha (heredadas del base).
- Capacidades de codigo y matematicas: no documentadas especificamente; heredadas del base Qwen3-VL-8B-Thinking.
- Capacidades de vision (descripcion de imagenes, VQA): heredadas del base.

## Casos de uso

- Agentes con razonamiento verificable: el modelo esta entrenado para actuar segun creencias verificadas, por lo que encaja en pipelines de agentes donde la consistencia entre lo que el modelo "cree" y lo que responde es critica (por ejemplo, sistemas de decision con trazas auditables).
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto, util para extraccion de informacion en entornos documentales.
- Investigacion en alineamiento de agentes: sirve como checkpoint de referencia para reproducir y comparar el metodo RLVB/Posterior Learning frente al modelo base.
- Asistencia multimodal en soporte tecnico: puede interpretar imagenes de errores o pantallas y razonar en modo thinking antes de responder, adecuado para diagnostico de incidencias.
- Evaluacion de tecnicas de fusion LoRA: el modelo incluye verificaciones de merge (MERGE-REPORT.json) que lo hacen util como ejemplo reproducible de fusion limpia para experimentos.
- Prototipado de asistentes con vision y razonamiento: al ser un modelo de 8,7B parametros, puede desplegarse en entornos de desarrollo con GPUs de gama alta para validar flujos multimodales antes de escalar.
- Generacion de explicaciones razonadas sobre imagenes: el modo thinking permite producir cadenas de razonamiento antes de la respuesta final, util en educacion o analisis visual asistido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto corto.
- Cuantizacion: no se documentan GGUF ni otras cuantizaciones en el repo; el modelo se distribuye en safetensors bf16. Para reducir VRAM seria necesario convertir a formatos como GGUF o AWQ por cuenta propia, sin garantia de soporte oficial.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado; en GPUs de 16 GB no cabe en bf16.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB requeriria cuantizacion no oficial.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible, aunque al ser arquitectura Qwen3-VL podrian requerir versiones especificas con soporte para dicha arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| posterior-learning/pl-qwen3-vl-8b-thinking | 8,77B | no disponible | imagen + texto | no disponible | Hugging Face |
| Qwen/Qwen3-VL-8B-Thinking (base) | ~8B | no disponible | imagen + texto | no disponible en esta ficha | Hugging Face |
| Otros fine-tunes de Qwen3-VL-8B | ~8B | no disponible | imagen + texto | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Qwen3-VL-8B-Thinking antes de cualquier despliegue en produccion.
- El modelo es un fine-tune de investigacion con solo 84 descargas y 2 likes en el momento de la consulta; no hay evidencia de validacion externa ni de uso en produccion.
- La fusion en bf16 puede producir diferencias numericas ligeras respecto a la inferencia base + adaptador en tiempo de ejecucion, segun advierte la propia model card.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de tasas de alucinacion; al ser un modelo de 8,7B, el riesgo es comparable al del base y debe mitigarse con verificacion externa.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados en esta ficha; se heredan del base pero no estan confirmados.
- Longitud de contexto: no documentada en la informacion proporcionada; debe consultarse la model card del base.
- El entrenamiento con 50 actualizaciones y 8 juegos es acotado; el ajuste puede ser limitado y no necesariamente generaliza a dominios fuera del esquema RLVB.
- No se documentan cuantizaciones oficiales; el uso en hardware limitado requiere conversion manual sin soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/pl-qwen3-vl-8b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Project page RLVB: https://declare-lab.github.io/RLVB/
