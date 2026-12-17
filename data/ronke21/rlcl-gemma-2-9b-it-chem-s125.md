# ronke21/rlcl-gemma-2-9b-it-chem-s125

## Resumen

`ronke21/rlcl-gemma-2-9b-it-chem-s125` es un ajuste fino (fine-tune) del modelo `google/gemma-2-9b-it` de Google, publicado por el usuario `ronke21` en Hugging Face. Por los tags de la model card (`rlcl`, `forgetting`, `lora-merged`), se trata de un experimento de investigación sobre aprendizaje continuo con regularización (RLCL, del inglés *Regularized Learning with Continual Learning*) aplicado a un dominio de química, con adaptadores LoRA fusionados en los pesos base. El modelo conserva la arquitectura y el tamaño del Gemma 2 9B original (9.241.705.984 parámetros).

Su relevancia es acotada: se trata de una publicación de investigación con 0 descargas y 0 likes en el momento de la consulta, orientada a estudiar el olvido catastrófico (*catastrophic forgetting*) al especializar un modelo de propósito general en un dominio concreto. No es un modelo pensado para producción, sino un artefacto experimental para comparar técnicas de ajuste fino.

El acceso está restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atención por ventanas deslizantes y atención completa alternadas, y logit soft-capping |
| Parametros totales | 9.241.705.984 (~9,24 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Gemma 2 9B base soporta hasta 8192 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (al ser safetensors en bf16/fp16, es convertible a GGUF/AWQ/GPTQ mediante herramientas estandar) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | No disponible en la informacion proporcionada (el modelo base Gemma 2 usa la Gemma Terms of Use) |
| Formato de pesos | safetensors (repo de 18,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-2-9b-it`, un transformer decoder-only denso de 9,24 mil millones de parámetros con atención alternada entre ventanas deslizantes locales y atención global, además de *logit soft-capping* y *grouped-query attention*. Sobre esa base se aplicó un ajuste fino con LoRA (tag `lora-merged`, lo que indica que los adaptadores se fusionaron en los pesos finales) y una técnica de aprendizaje continuo regularizado denominada RLCL, con un parámetro de escala `s125` en el nombre del checkpoint.

Los tags `chem` y `forgetting` sugieren que el ajuste se realizó sobre datos de química y que el objetivo del experimento era medir el olvido de capacidades generales tras la especialización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO adicionales más allá del ajuste instructivo heredado del modelo base.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del Gemma 2 9B IT.
- Razonamiento y conocimiento general (capacidades del modelo base, potencialmente degradadas por el ajuste fino).
- Especialización en dominio de química (según el tag `chem`), aunque no se detalla el alcance exacto.
- Soporte multilingüe heredado del modelo base (Gemma 2 cubre principalmente inglés y varios idiomas europeos), aunque no se documenta en esta ficha.
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación para medir cuánto conocimiento general se pierde al especializar un LLM en un dominio concreto mediante LoRA fusionado.
- Experimentos de aprendizaje continuo: útil para validar técnicas de regularización (RLCL) frente a ajuste fino estándar en tareas de dominio.
- Evaluación de la fusión de adaptadores LoRA: permite estudiar si la fusión de adaptadores preserva el comportamiento del modelo base frente a mantener los adaptadores separados.
- Punto de partida para ajustes posteriores en química: un investigador podría continuar el ajuste sobre este checkpoint para tareas específicas de química computacional.
- Análisis de degradación de capacidades instruct: comparar respuestas del modelo base y de este checkpoint para cuantificar regresiones en instrucciones generales.
- Reproducibilidad de experimentos: al estar publicado con tags explícitos (`rlcl`, `s125`, `lora-merged`), facilita reproducir y comparar resultados de la técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 18,5 GB de pesos, por lo que se necesitan alrededor de 20-22 GB de VRAM contando caché KV y overhead.
- En cuantización de 8 bits (int8): aproximadamente 9-10 GB de VRAM.
- En cuantización de 4 bits (GGUF Q4_K_M o AWQ/GPTQ 4-bit): aproximadamente 5,5-6,5 GB de VRAM.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 6000 Ada para bf16 sin cuantizar; RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado; RTX 3090 (24 GB) también.
- En GPU de consumo con 8-12 GB (RTX 3060 12GB, RTX 4070) solo es viable con cuantización de 4 bits.
- Opciones de despliegue: transformers (librería nativa del repo), vLLM, TGI (el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad), llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-it-chem-s125 | 9,24B | No disponible (base: 8192) | No disponible | Gated, 0 descargas | Fine-tune experimental de investigación |
| google/gemma-2-9b-it | 9,24B | 8192 tokens | Gemma Terms of Use | Público, ampliamente usado | Modelo base instruct de referencia |
| Mistral 7B Instruct | 7,24B | 32K tokens | Apache 2.0 | Público | Alternativa de tamaño similar con contexto mayor |
| Llama 3.1 8B Instruct | 8,03B | 128K tokens | Llama 3.1 Community License | Público | Alternativa con contexto mucho mayor |

## Limitaciones y advertencias

- Es un artefacto de investigación con 0 descargas y 0 likes; no hay evidencia de validación por terceros.
- El ajuste fino en un dominio concreto (química) probablemente degrada capacidades generales del modelo base (el propio tag `forgetting` lo sugiere); no se cuantifica el alcance de esa degradación.
- Riesgo de alucinación en contenidos de química: al ser un fine-tune sobre datos de dominio no documentados, puede generar afirmaciones plausibles pero incorrectas.
- Licencia no disponible en la información proporcionada; el modelo base Gemma 2 está sujeto a las Gemma Terms of Use, que imponen restricciones de uso (incluida la Prohibited Use Policy) y obligaciones de atribución.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; no apto para descarga automatizada sin credenciales.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe tras el ajuste.
- No se documenta soporte de tool calling ni de agentes; no asumir compatibilidad con pipelines que dependan de function calling.
- El nombre `s125` sugiere un hiperparámetro experimental (posiblemente escala o paso de entrenamiento) sin documentación pública que lo explique.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-it-chem-s125
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Perfil del autor: https://huggingface.co/ronke21
