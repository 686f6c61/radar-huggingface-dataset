# sophiloop/Qwen3.6-35B-A3B-GGUF

## Resumen

Qwen3.6-35B-A3B-GGUF es un espejo de cuantizaciones GGUF del modelo Qwen3.6-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 34.660.610.688 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la denominación "A3B"). El repositorio está publicado por el usuario sophiloop y no es el repositorio oficial: se trata de una copia byte a byte de los ficheros del repositorio ggml-org/Qwen3.6-35B-A3B-GGUF, creada para que la aplicación SoPhi Companion pueda descargar los pesos desde una fuente controlada.

Al ser un espejo, la model card no aporta documentación técnica propia: remite a la página upstream para la descripción del modelo y la licencia. La información disponible se limita a los metadatos del Hub (licencia Apache 2.0, etiquetas gguf, endpoints_compatible, conversational, tamaño del repositorio de 20,5 GB y fecha de creación en diciembre de 2026).

Su relevancia práctica es la de cualquier distribución GGUF de un modelo MoE de ~35B totales: permite ejecutar inferencia local con llama.cpp y derivados (Ollama, LM Studio, entre otros) activando solo una fracción de los parámetros por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según la denominación del modelo; detalles de capas y configuración no disponibles |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B (deducido de la nomenclatura "A3B"; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos de cuantización no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo emplea una arquitectura Mixture of Experts con ~34,7B parámetros totales y una fracción activa del orden de 3B por token, según la nomenclatura "35B-A3B". No se dispone de datos sobre número de capas, dimensión del modelo, número de expertos, mecanismo de enrutamiento, función de activación ni tipo de atención.

Tampoco hay información sobre el proceso de entrenamiento: número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO u otras), ni innovaciones técnicas destacables. La model card del repositorio espejo no incluye ninguno de estos datos y remite a la página upstream de ggml-org/Qwen3.6-35B-A3B-GGUF.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del Hub indica que el modelo está orientado a diálogo.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que el repositorio puede servirse mediante la infraestructura de inference endpoints del Hub.
- Ejecución local en formato GGUF mediante llama.cpp y herramientas compatibles.
- No se dispone de información sobre razonamiento, generación de código, matemáticas, visión, tool calling, uso de agentes, capacidades multilingües ni modos especiales (por ejemplo, etiquetas think).

## Casos de uso

- Inferencia local en estación de trabajo: el formato GGUF permite cargar el modelo con llama.cpp o Ollama y ejecutar conversaciones en local sin depender de API externas, aprovechando que solo se activan ~3B parámetros por token.
- Integración en la aplicación SoPhi Companion: el propósito declarado del espejo es servir los ficheros desde una fuente controlada para la descarga dentro de esa aplicación.
- Despliegue en servidores con recursos limitados: al ser MoE, el coste por token es inferior al de un modelo denso de 35B, lo que facilita servirlo con GPUs de gama media si la cuantización elegida lo permite.
- Experimentación y evaluación de cuantizaciones: investigadores que necesiten comparar el impacto de distintas cuantizaciones GGUF sobre la calidad de salida pueden usar este espejo como fuente estable de ficheros.
- Prototipado de asistentes conversacionales: la orientación conversacional del modelo lo hace apto para pruebas de chatbots de uso interno antes de pasar a un despliegue gestionado.
- Reproducibilidad de despliegues: al ser una copia byte a byte de un commit concreto del repositorio upstream, permite fijar versiones exactas de los pesos en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que se desconocen los niveles de cuantización incluidos. Como referencia, el repositorio completo ocupa 20,5 GB, por lo que una cuantización de 4 bits rondaría los 18-20 GB y una de 8 bits superaría los 35 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; con cuantizaciones de 4 bits o inferiores el modelo podría caber en GPUs de consumo con 24 GB de VRAM, pero no hay datos que lo verifiquen.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, entre otros) por el formato GGUF; también endpoints compatibles del Hub según las etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Repositorio espejo no oficial: la model card no documenta el modelo; cualquier decisión técnica debe contrastarse con la página upstream de ggml-org/Qwen3.6-35B-A3B-GGUF.
- Sin datos de benchmarks ni de evaluación: no es posible verificar la calidad del modelo con la información disponible.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Longitud de contexto e idiomas soportados: no disponibles, lo que impide planificar usos que dependan de ventanas largas o de cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no obstante, al ser un espejo, conviene verificar que la licencia del modelo upstream coincide.
- Fecha de creación del repositorio en diciembre de 2026: conviene confirmar la vigencia y el commit exacto espejado antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sophiloop/Qwen3.6-35B-A3B-GGUF
- Repositorio upstream: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF
- Commit espejado: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF/tree/52f9f9b8052fb9c8b69bba4a95eda0f319ac3d2a
