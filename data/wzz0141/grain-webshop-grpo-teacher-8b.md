# wzz0141/grain-webshop-grpo-teacher-8b

## Resumen

Grain WebShop GRPO Teacher 8B es un ajuste fino del modelo Qwen3-8B publicado por el usuario wzz0141 en Hugging Face. El nombre del repositorio indica que se ha entrenado con GRPO (Group Relative Policy Optimization) sobre el entorno WebShop, un benchmark de compra de productos en una tienda web simulada, con el rol de "teacher" dentro de un esquema de destilación o generación de datos de entrenamiento. Se trata, por tanto, de un modelo derivado orientado a tareas de agente conversacional y toma de decisiones secuenciales en entornos web, no de un modelo de propósito general nuevo.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales según los pesos en safetensors, y se distribuye en formato bfloat16 (16,4 GB de repositorio). La model card únicamente documenta el proceso de descarga e inferencia con `transformers`; no aporta detalles sobre el dataset de entrenamiento, hiperparámetros de GRPO, ni resultados de evaluación.

Su relevancia es acotada: es un artefacto de investigación sobre entrenamiento por refuerzo para agentes, útil para quien quiera reproducir o estudiar pipelines de GRPO aplicados a WebShop, pero sin datos públicos de rendimiento ni idiomas declarados. La licencia Apache 2.0 facilita su reutilización, aunque la ausencia de documentación técnica limita su adopción en producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B, sin confirmar en la model card) |
| Tipos de cuantizacion | No disponible en el repositorio (pesos en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), compatible con `transformers` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer decoder-only denso con atención por causalidad estándar. El modelo se ha ajustado mediante GRPO, un algoritmo de optimización de política relativa a grupos que prescinde del modelo crítico y estima la ventaja comparando recompensas dentro de un grupo de muestras para la misma entrada. El dominio de entrenamiento es WebShop, un entorno de compra online simulado en el que el agente debe navegar por instrucciones en lenguaje natural, buscar productos y seleccionar el artículo correcto.

Según el nombre del repositorio, el modelo actúa como "teacher", lo que sugiere su uso para generar trayectorias o respuestas de alta calidad que sirvan como datos de destilación hacia un modelo alumno. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO adicional ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se documentan las etiquetas think propias de la familia Qwen3 ni si se han conservado en este ajuste.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-8B.
- Toma de decisiones secuenciales en entornos web simulados (WebShop): búsqueda, navegación y selección de productos.
- Razonamiento orientado a objetivos de compra a partir de instrucciones en lenguaje natural.
- Posible soporte de tool calling y function calling heredado de Qwen3-8B (no verificado en este ajuste).
- Capacidades multilingües presumiblemente heredadas del modelo base, aunque no declaradas en la model card.
- No se documenta soporte explícito de visión, audio ni modo de razonamiento extendido en este repositorio.

## Casos de uso

- Investigación en RL para agentes: servir como referencia o punto de partida para estudiar cómo GRPO modifica el comportamiento de un LLM en tareas de decisión secuencial como WebShop.
- Generación de datos sintéticos de trayectorias: al ser un modelo "teacher", puede emplearse para producir demostraciones de compra y navegación que alimenten el entrenamiento de modelos más pequeños.
- Evaluación de agentes web: usar el modelo como baseline en pipelines de evaluación de agentes que interactúan con tiendas simuladas o entornos tipo navegador.
- Prototipado de asistentes de compra: construir un asistente que interprete una petición ("busca una chaqueta impermeable talla M por menos de 80 euros") y ejecute pasos de búsqueda y filtrado.
- Reproducción de experimentos de RL: comparar el comportamiento del modelo ajustado con GRPO frente al Qwen3-8B original para medir el efecto del entrenamiento por refuerzo.
- Fine-tuning posterior: utilizar los pesos como inicialización para tareas de agente en dominios adyacentes (reserva de viajes, atención al cliente con acciones) gracias a la licencia Apache 2.0.
- Docencia y formación: ejemplo práctico de un pipeline completo de GRPO sobre un entorno de simulación para cursos de IA aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB; en 4 bits, en torno a 5-6 GB (requiere cuantizar el modelo, ya que el repositorio solo publica bfloat16).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para producción; RTX 4090 (24 GB) para bfloat16 en una sola GPU consumer.
- GPU consumer: cabe en RTX 4090 y RTX 3090 en bfloat16; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) sería necesario cuantizar.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado por el autor), vLLM, TGI (el repositorio incluye la etiqueta `text-generation-inference`), llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grain WebShop GRPO Teacher 8B | 8,19 B | No disponible | GRPO sobre WebShop | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-8B | ~8 B | No confirmado en esta ficha | Preentrenamiento + post-entrenamiento general | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos de agente web tipo WebGPT/WebShop baselines | Variable | Variable | RL sobre entornos web | Variable | Papers y repos de investigación |

La comparación cuantitativa con alternativas no es posible porque el autor no publica métricas de WebShop ni de benchmarks estándar. Frente al Qwen3-8B original, la diferencia esperable es un sesgo hacia el dominio de compra online, a costa de posible pérdida de generalidad.

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento, hiperparámetros y evaluación: no se puede verificar la calidad ni la robustez del ajuste.
- Riesgo de sobreajuste al entorno WebShop, con degradación del rendimiento en tareas generales respecto al Qwen3-8B original.
- Riesgo de alucinación en la selección de productos o en la interpretación de instrucciones ambiguas, especialmente fuera del dominio de entrenamiento.
- Idiomas soportados no declarados; el entrenamiento en WebShop suele ser predominantemente en inglés, lo que puede degradar el rendimiento en castellano.
- Contexto máximo no confirmado en la model card; conviene verificar la configuración del tokenizador y del `config.json` antes de asumir la ventana de Qwen3-8B.
- Sin cuantizaciones oficiales publicadas: el despliegue en GPUs de menos de 16 GB requiere cuantización manual y validación posterior.
- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad; su uso en producción exige una evaluación propia exhaustiva.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento (WebShop) debe revisarse según el uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wzz0141/grain-webshop-grpo-teacher-8b
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Documentación de `huggingface_hub`: https://huggingface.co/docs/huggingface_hub
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Entorno WebShop: https://webshop-pnlp.github.io/
