# twenim/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es una conversión de cuantización NV4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario twenim bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero ni de un fine-tuning con datos nuevos, sino de una reempaquetación de los pesos originales en un formato nativo del runtime Gizlang, optimizado para GPUs NVIDIA Blackwell. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de conversión de pesos orientada a un runtime propietario (Gizlang) que expone un endpoint compatible con la API de OpenAI, lo que permite integrar el modelo en stacks existentes sin reescribir clientes. Por otro, sirve como ejemplo de las dependencias que introduce este tipo de artefactos: el repositorio contiene solo pesos y metadatos, mientras que el compilador, los kernels y el servidor Gizlang quedan fuera del alcance del usuario.

La información pública disponible es muy limitada: la model card no detalla la composición del dataset, los resultados de benchmarks ni los idiomas soportados. Las cifras de arquitectura y contexto que se recogen a continuación provienen del modelo base declarado (Qwen/Qwen4-35B-A3B) y deben tratarse como referencia, no como mediciones verificadas de esta conversión concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | ~3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | NV4 (cuantización con pérdida, optimizada para NVIDIA Blackwell); el runtime Gizlang puede seleccionar otras conversiones sobre el repositorio BF16 original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (hereda la del modelo base; la conversión no la modifica) |
| Formato de pesos | Formato nativo Gizlang NV4 (no safetensors ni GGUF); metadatos y pesos únicamente |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token, lo que sitúa el coste computacional de inferencia en un orden de magnitud inferior al de un modelo denso de 35B. La model card de esta conversión no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base Qwen4-35B-A3B y no se reproducen aquí porque no están incluidos en la información proporcionada.

La innovación técnica de este artefacto no está en el entrenamiento, sino en el empaquetado: NV4 es una cuantización con pérdida diseñada específicamente para GPUs NVIDIA Blackwell y ejecutada por el runtime Gizlang. El repositorio menciona un modelo draft opcional (RadixArk/Qwen4-35B-A3B-Dflash2) que sugiere decodificación especulativa, aunque la model card no confirma explícitamente el mecanismo. El servidor `giz ai serve` expone un endpoint compatible con OpenAI y admite configuración de slots de concurrencia y precisión de KV, lo que indica soporte de caché KV cuantizada a nivel de runtime.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y matemáticas: capacidad esperable del modelo base, aunque no se documentan resultados específicos para esta conversión.
- Generación de código: no verificada en la información proporcionada, pero plausible dado el perfil del modelo base.
- Tool calling y function calling: la model card no lo confirma explícitamente; el endpoint OpenAI-compatible facilita su integración si el modelo base lo soporta.
- Despliegue como servicio concurrente: `giz ai serve` permite configurar un número de slots (por ejemplo, 8) para atender peticiones simultáneas.
- Decodificación especulativa opcional mediante un modelo draft externo (Dflash2), sujeta a la aceptación del draft y al hardware.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat compatible con OpenAI: desplegar el modelo con `giz ai serve` y apuntar clientes existentes (SDK de OpenAI, LangChain, LlamaIndex) al endpoint local sin cambios de código, aprovechando la compatibilidad de la API.
- Inferencia de bajo coste por token en Blackwell: al activar solo ~3B parámetros por token, el modelo permite servir cargas conversacionales con un coste computacional muy inferior al de un denso de 35B, adecuado para entornos con presupuesto de GPU ajustado.
- Evaluación comparativa de runtimes: usar el manifiesto de reproducibilidad de la model card (commit, SHA-256, GPU, driver, contexto, slots, precisión KV, política de draft, parámetros de muestreo) para comparar Gizlang frente a vLLM, SGLang y llama.cpp con el script `bench/ai/llm/run.giz`.
- Prototipado de agentes con decodificación especulativa: emparejar el modelo con el draft Dflash2 para reducir latencia en flujos multi-paso donde la aceptación del draft sea alta, midiendo siempre la tasa de aceptación en el prompt mix real.
- Despliegue en clústeres con GPUs Blackwell: entornos que ya dispongan de hardware NVIDIA de última generación y quieran un artefacto listo para el runtime Gizlang sin convertir pesos manualmente.
- Investigación sobre cuantización NV4: estudiar la degradación de calidad respecto al BF16 original en tareas concretas, dado que la propia model card advierte que NV4 es una cuantización con pérdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de release deben incluir un manifiesto completo (commit, SHA-256 de ficheros, GPU y driver, estado de reloj, contexto, slots, precisión de KV, política de draft, manifiesto de prompts, parámetros de muestreo y límite de tokens de salida) y que los resultados sin ese manifiesto no constituyen claims oficiales.

## Requisitos de hardware

- GPU: optimizado para NVIDIA Blackwell. En otras arquitecturas la model card recomienda usar el repositorio BF16 original (Qwen/Qwen4-35B-A3B) y dejar que Gizlang seleccione una conversión soportada.
- VRAM estimada: no disponible. Depende de la cuantización NV4, del contexto configurado, del número de slots y de la precisión de KV; la model card no publica cifras.
- GPU consumer: no confirmado. Al no publicarse el tamaño efectivo de los pesos NV4, no es posible afirmar si cabe en una RTX 4090 u otras consumer.
- Despliegue: runtime Gizlang mediante `giz ai serve` (endpoint OpenAI-compatible). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto; para esos runtimes habría que partir del modelo base.
- Latencia y throughput: no disponibles. La model card advierte que dependen de hardware, contexto, concurrencia, mezcla de prompts y tasa de aceptación del draft especulativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 | 35B totales / ~3B activos | no disponible | Apache-2.0 | NV4 nativo Gizlang | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache-2.0 | BF16, safetensors | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos (draft) | no disponible | no disponible | no disponible | Hugging Face (modelo draft) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización con pérdida: NV4 degrada la calidad respecto al BF16 original; la magnitud de la degradación no está documentada.
- Dependencia de hardware: solo está optimizado para NVIDIA Blackwell. En otras GPUs hay que recurrir al modelo base y a otra conversión.
- Dependencia de runtime: requiere el CLI `@gizai/cli` y el servidor Gizlang, cuyo código fuente no se incluye en el repositorio. Es un ecosistema cerrado en la práctica.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni reportes independientes de calidad.
- Idiomas soportados no documentados: no se puede garantizar el comportamiento en castellano ni en otros idiomas sin evaluación propia.
- Riesgo de alucinación: inherente al modelo base y no cuantificado para esta conversión.
- Licencia Apache-2.0 permite uso comercial, pero obliga a cumplir también la model card del modelo base y la legislación aplicable.
- Las cifras de benchmark sin manifiesto de reproducibilidad no deben tratarse como claims del autor.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/twenim/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo draft opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
