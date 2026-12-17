# ronke21/rlcl-gemma-2-2b-igbo-s125

## Resumen

`ronke21/rlcl-gemma-2-2b-igbo-s125` es un ajuste fino (fine-tune) del modelo `google/gemma-2-2b` publicado por el usuario `ronke21` en Hugging Face. Los tags del repositorio indican que se trata de un experimento de *reinforcement learning with contrastive learning* (RLCL) orientado a mitigar el olvido catastrófico (*forgetting*) en un escenario de adaptacion al idioma igbo, con un adaptador LoRA ya fusionado en los pesos finales (`lora-merged`).

El modelo conserva la arquitectura y el tamano del Gemma 2 2B original: 2.614.341.888 parametros, ventana de contexto de 8192 tokens (heredada del modelo base) y formato de pesos `safetensors`. El repositorio ocupa 5.3 GB y esta marcado como *gated* (acceso restringido), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada pero tecnica: sirve como artefacto de investigacion para estudiar tecnicas de preservacion de capacidades al adaptar modelos multilingues a idiomas de bajos recursos como el igbo, y como punto de partida reproducible para quien quiera evaluar el equilibrio entre especializacion linguistica y retencion de conocimiento general en modelos de 2B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, con atencion alterna local/global y logit soft-capping) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (heredada de google/gemma-2-2b) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con cuantizacion estandar de safetensors: int8, int4, GGUF) |
| Idiomas soportados | No disponibles en los metadatos; el ajuste se orienta al igbo, pero el modelo base es multilingue |
| Licencia | No disponible en la informacion proporcionada (el modelo base Gemma 2 usa Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | google/gemma-2-2b |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 5.3 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-2b`, un transformer decoder-only de 2.6B parametros que en su version original emplea atencion con ventanas locales y globales alternadas, *grouped-query attention*, activaciones GeGLU y *logit soft-capping* para estabilizar el entrenamiento. La ventana de contexto nativa es de 8192 tokens.

Sobre esa base, `ronke21` aplica un ajuste fino con LoRA que posteriormente fusiona en los pesos (`lora-merged`). Los tags `rlcl` y `forgetting` sugieren el uso de *reinforcement learning with contrastive learning* como metodo para preservar capacidades previas mientras se adapta el modelo al igbo. El sufijo `s125` probablemente identifica un paso, semilla o configuracion experimental concreta, pero no hay documentacion publicada que lo confirme. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Adaptacion al idioma igbo como objetivo declarado del ajuste.
- Preservacion de capacidades del modelo base (razonamiento, codigo, matematicas) como hipotesis del enfoque RLCL, no verificada en la informacion disponible.
- Compatible con `text-generation-inference` y `endpoints_compatible`, lo que facilita su despliegue en infraestructura de Hugging Face.
- Soporte de tool calling, agentes y modo *thinking*: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (Gemma 2 2B es un modelo solo de texto).

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como punto de comparacion para medir cuanto conocimiento general se pierde tras un ajuste LoRA orientado a un idioma de bajos recursos, comparando contra el Gemma 2 2B original en benchmarks como MMLU o GSM8K.
- Generacion de texto en igbo: aplicaciones de traduccion, resumen o generacion de contenido en igbo donde se necesite un modelo compacto desplegable en hardware modesto.
- Evaluacion de tecnicas RLCL: reproducir o extender el experimento cambiando el dataset, el rango del LoRA o la estrategia de contrastive learning y midiendo la retencion de capacidades.
- Fine-tuning continuado: al estar en formato `safetensors` y con arquitectura Gemma 2 estandar, puede cargarse en `transformers` y servir de base para nuevos adaptadores LoRA sin reentrenar desde cero.
- Despliegue en entornos con recursos limitados: con 2.6B parametros, cabe en una GPU consumer de 8-12 GB en cuantizacion int4 o int8, lo que permite servir el modelo en local para pruebas de idioma.
- Docencia y prototipado de pipelines multilingues: util para demostrar el flujo completo de adaptar un modelo abierto a un idioma concreto y evaluar el compromiso entre especializacion y regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5.2-6 GB solo para pesos, mas overhead de KV cache (depende de la longitud de contexto; a 8192 tokens el KV cache anade varios cientos de MB).
- VRAM estimada en cuantizacion int8: aproximadamente 3 GB de pesos.
- VRAM estimada en cuantizacion int4 (GGUF Q4_K_M): aproximadamente 1.8-2 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores en fp16, y en tarjetas de 4-6 GB con cuantizacion int4.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference`), y por compatibilidad de arquitectura con Gemma 2, tambien `vLLM`, `llama.cpp` u `Ollama` tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-2b-igbo-s125 | 2.6B | 8192 | Ajuste RLCL + LoRA fusionado para igbo | No disponible | Gated en Hugging Face |
| google/gemma-2-2b | 2.6B | 8192 | Modelo base multilingue | Gemma Terms of Use | Publico en Hugging Face |
| google/gemma-2-2b-it | 2.6B | 8192 | Version instruida del base | Gemma Terms of Use | Publico en Hugging Face |
| Qwen2.5-3B | 3.1B | 32768 | Modelo multilingue con contexto extendido | Apache 2.0 (segun variante) | Publico en Hugging Face |

La comparativa se limita a caracteristicas estructurales: no hay datos de rendimiento publicados para el modelo de `ronke21`, por lo que no es posible comparar calidad de generacion frente a las alternativas.

## Limitaciones y advertencias

- No hay model card ni documentacion tecnica publicada: se desconocen el dataset de entrenamiento, la receta exacta de RLCL y los hiperparametros del LoRA.
- La licencia no esta declarada en los metadatos del repositorio; al derivar de Gemma 2, es probable que apliquen los Gemma Terms of Use, pero conviene verificarlo antes de cualquier uso comercial.
- El acceso es restringido (gated): hay que aceptar condiciones en Hugging Face para descargar los pesos.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un ajuste sobre un modelo base pequeno (2.6B), es esperable un rendimiento inferior a modelos mas grandes en tareas de razonamiento complejo.
- El ajuste a un idioma de bajos recursos puede degradar el rendimiento en otros idiomas o tareas; el objetivo declarado del enfoque RLCL es precisamente mitigar ese olvido, pero no hay evidencia publicada de que lo consiga.
- El numero de descargas y likes es cero en el momento de la consulta, lo que sugiere un artefacto de investigacion sin validacion comunitaria.
- No se recomienda su uso en produccion sin una evaluacion propia en las tareas objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-2b-igbo-s125
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
