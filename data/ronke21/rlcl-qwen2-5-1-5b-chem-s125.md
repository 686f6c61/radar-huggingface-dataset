# ronke21/rlcl-Qwen2.5-1.5B-chem-s125

## Resumen

`rlcl-Qwen2.5-1.5B-chem-s125` es un modelo de generación de texto de 1.543.714.304 parámetros derivado de `Qwen/Qwen2.5-1.5B` mediante un ajuste fino con LoRA posteriormente fusionado en los pesos base (etiqueta `lora-merged`). Lo publica el usuario `ronke21` en Hugging Face y su nomenclatura sugiere un experimento de *reinforcement learning* o *continual learning* orientado a dominio químico (`chem`) con un paso o configuración `s125`, dentro de una línea de trabajo sobre olvido catastrófico (`forgetting`).

El modelo se distribuye en formato `safetensors` bajo la librería `transformers`, con un tamaño de repositorio de 3,1 GB, y es compatible con `text-generation-inference` y con la API de endpoints de Hugging Face. Su interés es fundamentalmente de investigación: sirve como punto de partida reproducible para estudiar cómo el ajuste fino específico de dominio afecta al rendimiento general de un modelo pequeño de la familia Qwen2.5, y para comparar estrategias de mitigación del olvido.

Al tratarse de un modelo derivado de Qwen2.5-1.5B, hereda la arquitectura transformer decoder-only de Qwen2 y una ventana de contexto nominal de 32.768 tokens (dato de la familia base, no verificado en esta ficha). El acceso está restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajustado con LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la familia base Qwen2.5-1.5B declara 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Tamano del repositorio | 3,1 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria / pipeline | transformers / text-generation |
| Compatibilidad | text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B: un transformer decoder-only denso con normalización RMSNorm, atención con RoPE y capas MLP con activación SwiGLU, tal como se define en la familia Qwen2. El repositorio no incluye una model card con detalles del procedimiento de entrenamiento, por lo que no se dispone de información sobre el número de tokens de ajuste, la composición del dataset químico, ni sobre si se emplearon técnicas de RLHF, DPO o refuerzo por recompensa.

Las etiquetas del repositorio indican que el ajuste se realizó con LoRA y que los adaptadores se fusionaron en los pesos base (`lora-merged`), de modo que la inferencia no requiere cargar adaptadores adicionales. Las etiquetas `rlcl`, `forgetting` y `chem-s125` apuntan a un experimento de aprendizaje continuo o por refuerzo con evaluación de olvido catastrófico en un dominio químico, pero no hay documentación pública que concrete el algoritmo, la tasa de aprendizaje, el rango del LoRA ni el conjunto de evaluación utilizado. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en el formato de chat de Qwen2.5 (etiquetas de plantilla de chat de la familia Qwen).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen2.5-1.5B.
- Generación de código y matemáticas básicas, en la medida en que las conserva el modelo base tras el ajuste.
- Capacidad multilingüe heredada del modelo base (Qwen2.5 cubre decenas de idiomas), aunque no se documenta el impacto del ajuste sobre idiomas distintos del inglés.
- Especialización declarada en dominio químico (`chem`), sin especificación pública del alcance (nomenclatura, reacciones, estequiometría, etc.).
- Soporte de tool calling y function calling: no documentado en la información disponible; el modelo base Qwen2.5 lo soporta, pero no se garantiza que el ajuste lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de visión o audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como sujeto experimental para medir cuánto rendimiento general se pierde tras un ajuste fino de dominio, comparando sus resultados en benchmarks generales (MMLU, GSM8K) frente al Qwen2.5-1.5B original. Es adecuado porque el repositorio declara explícitamente la etiqueta `forgetting` y el ajuste está fusionado, lo que simplifica la evaluación.
- Experimentos de ajuste continuo con LoRA: al estar los adaptadores fusionados, se puede partir de estos pesos para aplicar un segundo LoRA y estudiar estrategias de recuperación de capacidades (replay, regularización, mezcla de datos). El tamaño de 1,5B permite iterar en una sola GPU consumer.
- Evaluación de dominio químico en preguntas de respuesta corta: el modelo puede emplearse para generar respuestas a preguntas de química en formato conversacional y comparar su precisión frente al modelo base, siempre que se valide con un conjunto de test propio, ya que no hay benchmarks publicados.
- Prototipado de asistentes de chat especializados: con 1,5B parámetros y pesos en safetensors, se puede desplegar con `text-generation-inference` o `transformers` en un servidor pequeño para probar flujos conversacionales de dominio técnico antes de escalar a un modelo mayor.
- Generación de datos sintéticos para aumento de dataset: el modelo puede producir borradores de texto químico que luego se filtran manualmente o con un modelo mayor, útil para construir corpus de ajuste en un dominio concreto.
- Docencia y reproducción de experimentos: el repositorio, con 3,1 GB de pesos y acceso gated, permite reproducir un pipeline completo de ajuste LoRA fusionado y evaluar el efecto del dominio en un modelo pequeño, como material de laboratorio en cursos de fine-tuning.
- Integración en pipelines de inferencia compatibles con la API de endpoints de Hugging Face: la etiqueta `endpoints_compatible` permite desplegarlo como endpoint gestionado para pruebas de integración sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8-1 GB de pesos. No obstante, el repositorio no publica variantes cuantizadas, por lo que habría que generarlas localmente.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); A100 y H100 son sobredimensionadas para este tamaño y solo tendrían sentido para evaluación por lotes a gran escala.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más en fp16 y en GPU de 4-6 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (etiqueta `text-generation-inference`), endpoints gestionados de Hugging Face (`endpoints_compatible`). No se declara compatibilidad con llama.cpp, Ollama, vLLM ni TGI en formato GGUF; sería necesario convertir los pesos.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-chem-s125 | 1,54B | No disponible (base: 32.768) | Sin benchmarks publicados | No disponible | Gated en Hugging Face |
| Qwen/Qwen2.5-1.5B (base) | 1,54B | 32.768 tokens | Benchmarks publicados por Qwen (MMLU, GSM8K, HumanEval, etc.) | Apache 2.0 (según la model card de Qwen2.5) | Abierto en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Benchmarks publicados por Qwen; ajustado con SFT y preferencias | Apache 2.0 (según la model card de Qwen2.5) | Abierto en Hugging Face |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Benchmarks publicados por Meta | Llama 3.2 Community License | Abierto con aceptación de licencia |

La comparativa se limita a modelos de la misma escala (1-2B parámetros) porque no hay datos de rendimiento del modelo evaluado. La diferencia principal frente al Qwen2.5-1.5B original es el ajuste de dominio y el acceso restringido; frente a Llama 3.2 1B, el contexto nominal es menor (32.768 frente a 128.000 tokens) y la licencia no está documentada en este repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base Qwen2.5-1.5B, arrastra los sesgos de su corpus de entrenamiento, pero no hay evaluación específica publicada.
- Riesgo de alucinación: alto en un modelo de 1,5B, especialmente en dominio químico, donde puede inventar nomenclatura, reacciones o constantes; no se ha validado su precisión factual.
- Limitaciones de contexto e idioma: no se documenta el impacto del ajuste sobre el contexto efectivo ni sobre idiomas distintos del inglés; el ajuste de dominio puede degradar el rendimiento multilingüe.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede asumir uso comercial libre. Además, el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveat de producción: no hay model card con detalles de entrenamiento, datos, hiperparámetros ni evaluación; el modelo tiene 0 descargas y 0 likes, sin evidencia de uso o validación por terceros. No se recomienda su uso en producción sin una evaluación propia.
- Riesgo de olvido catastrófico: la propia etiqueta `forgetting` sugiere que el ajuste puede haber degradado capacidades generales del modelo base; cualquier uso fuera del dominio químico debe validarse contra Qwen2.5-1.5B.
- Compatibilidad de tool calling y agentes: no garantizada tras el ajuste, aunque el modelo base la soporte.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-chem-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Familia Qwen2.5 (repositorio de Qwen): https://huggingface.co/Qwen
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
