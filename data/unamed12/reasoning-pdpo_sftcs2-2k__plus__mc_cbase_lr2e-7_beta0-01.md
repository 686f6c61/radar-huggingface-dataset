# unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.01

## Resumen

`unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.01` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. Se trata de un experimento de investigación orientado al razonamiento: el nombre del repositorio indica una combinación de entrenamiento supervisado (SFT) sobre un conjunto de aproximadamente 2.200 ejemplos y un ajuste posterior con una variante de DPO (probablemente "pdpo", con beta 0,01 y learning rate 2e-7), entrenado con la herramienta LLaMA-Factory.

El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B original (1.720.574.976 parámetros según los metadatos del Hub), por lo que hereda sus características de contexto, tokenizador y formato de pesos en safetensors. Su relevancia es limitada fuera del ámbito experimental: no tiene descargas ni "likes", el acceso está restringido (gated) y la licencia figura como "other", lo que obliga a revisar las condiciones antes de cualquier uso.

La ficha se basa únicamente en la información pública disponible en el Hub y en las características conocidas del modelo base Qwen3-1.7B; los detalles específicos del dataset de entrenamiento y de los hiperparámetros no están publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior posible via llama.cpp/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.720.574.976 parámetros. El entrenamiento se realizó con LLaMA-Factory (tag `llama-factory`, `full`, `generated_from_trainer`), lo que indica un fine-tuning de todos los pesos y no un adaptador LoRA. El nombre del repositorio sugiere una pipeline en dos fases: primero SFT sobre un conjunto de unos 2.200 ejemplos (`sftcs2.2k`) y después una fase de preferencia tipo DPO (`pdpo`, `beta0.01`, `lr2e-7`), probablemente con una variante de DPO o un esquema de preferencias personalizado.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF adicional ni innovaciones técnicas específicas. Los tags indican `conversational` y `text-generation`, por lo que el modelo está preparado para diálogo multi-turno en formato chat, presumiblemente con las etiquetas think propias de la familia Qwen3.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (`conversational`).
- Razonamiento explícito mediante las etiquetas think heredadas de Qwen3 (modo thinking del modelo base).
- Generación de código y matemáticas: capacidades heredadas de Qwen3-1.7B, aunque no verificadas tras el fine-tuning.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada; depende de la plantilla de chat heredada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma verificada.
- Capacidades multilingües: no disponibles (los idiomas del modelo no están declarados en el Hub).
- Compatibilidad con text-generation-inference y endpoints compatibles (tags `text-generation-inference`, `endpoints_compatible`).

## Casos de uso

- Experimentación en investigación sobre DPO y razonamiento: el modelo sirve como punto de partida para reproducir o comparar configuraciones de SFT + DPO sobre Qwen3-1.7B con beta 0,01 y learning rate 2e-7.
- Evaluación de pipelines de fine-tuning con LLaMA-Factory: útil para validar recetas de entrenamiento completo en modelos de 1,7B antes de escalar a tamaños mayores.
- Generación de texto conversacional en entornos de laboratorio: el tag `conversational` y el formato chat permiten desplegarlo con text-generation-inference para pruebas de diálogo.
- Base para cuantización y despliegue en GPU de consumo: al tener 1,7B parámetros, puede cuantizarse a 4 u 8 bits y ejecutarse en tarjetas como RTX 3060/4060 para pruebas locales.
- Estudio de degradación por fine-tuning: comparar el rendimiento del modelo ajustado frente al Qwen3-1.7B original en tareas de razonamiento y código para medir el efecto del SFT/DPO.
- Prototipado de asistentes con razonamiento: aprovechar el modo thinking heredado para tareas de cadena de pensamiento en entornos controlados, siempre que se acepte la licencia restrictiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada con la lista `results` vacía, por lo que no hay métricas oficiales (MMLU, HumanEval, GSM8K u otras) que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 4-6 GB en total según longitud de contexto).
- VRAM estimada en cuantización 8 bits: aproximadamente 2 GB de pesos; en 4 bits, en torno a 1 GB.
- GPU recomendadas: A100, H100 o L40S para producción con vLLM/TGI; RTX 4090, RTX 3090 o RTX 4080 para inferencia de alta velocidad; RTX 3060/4060 (12/8 GB) suficientes para cuantización 4-8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4-8 bits; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs2.2k+mc_cbase_lr2e-7_beta0.01 | 1,72B | no disponible | other (gated) | Restringida, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible en esta ficha | Apache 2.0 (según el modelo base) | Pública |
| Otros fine-tunes de Qwen3-1.7B | ~1,72B | variable | variable | Pública en su mayoría |

El modelo se compara principalmente con su base Qwen/Qwen3-1.7B: mismo tamaño y arquitectura, pero con licencia Apache 2.0 y acceso abierto, frente a la licencia "other" y acceso restringido de este fine-tune. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia "other": no está claro si permite uso comercial; hay que revisar los términos del repositorio y, en su caso, los del modelo base Qwen3-1.7B.
- Sin benchmarks publicados: no hay evidencia objetiva de mejora frente al modelo base; el fine-tuning podría degradar capacidades generales.
- Dataset de entrenamiento desconocido: no se especifica composición, tamaño real ni posibles sesgos introducidos.
- Riesgo de alucinación: inherente a modelos de 1,7B; el ajuste con DPO no elimina este riesgo.
- Idiomas no declarados: no se garantiza un soporte multilingüe más allá del que herede del modelo base.
- Repositorio de 24,1 GB para un modelo de 1,72B parámetros: el tamaño del repo es anómalo (probablemente incluye checkpoints intermedios), lo que complica la descarga y el almacenamiento.
- Sin descargas ni "likes": no hay validación comunitaria ni informes de uso en producción.
- Fecha de creación futura (2026-12-20): metadato atípico que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.01
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- LLaMA-Factory (herramienta de entrenamiento citada en los tags): https://github.com/hiyouga/LLaMA-Factory
