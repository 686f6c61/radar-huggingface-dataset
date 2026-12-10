# OzLabs/newton-rl

## Resumen

Newton-rl es un ajuste fino (fine-tune) del modelo open-weight `openai/gpt-oss-20b` publicado por el usuario OzLabs en Hugging Face. Se trata de una variante especializada del modelo base de OpenAI, orientada a generación de texto conversacional y con soporte para despliegue mediante vLLM y Unsloth. El modelo conserva la licencia permisiva Apache 2.0 del original y mantiene la arquitectura Mixture-of-Experts (MoE) característica de la familia gpt-oss.

El modelo base gpt-oss-20b es un transformer MoE con 21 mil millones de parámetros totales y aproximadamente 3,6 mil millones de parámetros activos por token, diseñado por OpenAI para razonamiento, tareas agénticas y uso local o especializado. Emplea cuantización nativa MXFP4 en las capas MoE, lo que permite ejecutarlo en torno a 16 GB de memoria, y utiliza el formato de respuesta *harmony* como protocolo de conversación.

La relevancia de esta ficha radica en que newton-rl es un derivado de comunidad con muy poca tracción (21 descargas, 0 likes en el momento de la consulta) y sin model card propia más allá de la heredada del modelo base. No se documentan en la información disponible los detalles del ajuste fino, el dataset empleado ni los objetivos concretos del mismo, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de gpt-oss-20b |
| Parametros totales | 20.914.757.184 (≈20,9 B) |
| Parametros activos | ≈3,6 B (heredado del modelo base gpt-oss-20b) |
| Longitud de contexto | no disponible (el modelo base gpt-oss-20b soporta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | MXFP4 nativa en capas MoE (modelo base); otras cuantizaciones no documentadas para este fine-tune |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Newton-rl hereda la arquitectura del modelo base `openai/gpt-oss-20b`: un transformer con capas Mixture-of-Experts, 20,9 mil millones de parámetros totales y aproximadamente 3,6 mil millones activos por token. El modelo base fue entrenado por OpenAI con cuantización nativa MXFP4 en las capas MoE y utiliza el formato de respuesta *harmony* para estructurar las conversaciones, incluyendo las etiquetas think para el razonamiento interno.

No se dispone de información sobre el proceso de ajuste fino aplicado por OzLabs: se desconoce el volumen de datos, la composición del dataset, si se emplearon técnicas de RLHF, DPO o SFT, y qué capacidades se pretendían reforzar. La model card del repositorio es una copia de la del modelo base y no aporta detalles específicos del fine-tune. Tampoco se documentan innovaciones técnicas adicionales más allá de las heredadas (formato harmony, niveles de esfuerzo de razonamiento configurables y cuantización MXFP4).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables (low, medium, high), heredado del modelo base.
- Cadena de pensamiento completa accesible mediante etiquetas think.
- Soporte de function calling y tool calling (capacidad nativa del modelo base).
- Capacidades agénticas: navegación web y ejecución de código Python según la documentación del modelo base.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino adicional posible sobre esta variante (fine-tunable).
- Capacidades multilingües: no confirmadas para este fine-tune.

## Casos de uso

- Asistente conversacional especializado: al ser un fine-tune del gpt-oss-20b, puede emplearse en diálogos multi-turno donde se requiera el dominio concreto sobre el que OzLabs haya ajustado el modelo, aunque dicho dominio no está documentado.
- Despliegue local en hardware de consumo: gracias a la cuantización MXFP4 heredada, el modelo puede ejecutarse en GPUs con 16 GB de VRAM mediante Ollama o llama.cpp, lo que lo hace apto para prototipos en estaciones de trabajo.
- Razonamiento con esfuerzo configurable: útil en pipelines donde se necesite alternar entre respuestas rápidas (low) y respuestas con cadena de pensamiento extendida (high) según la criticidad de la consulta.
- Integración en servidores compatibles con OpenAI: mediante vLLM se puede exponer una API compatible con el esquema de OpenAI, facilitando su incorporación en aplicaciones existentes.
- Experimentación e investigación: al ser Apache 2.0 y de pequeño tamaño relativo, sirve como base para estudiar efectos de fine-tuning sobre modelos MoE.
- Generación de código asistida: el modelo base soporta ejecución de Python y tool calling, por lo que puede integrarse en asistentes de programación, aunque el fine-tune no documenta refuerzo específico en código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 16 GB con cuantización MXFP4 nativa (dato heredado del modelo base gpt-oss-20b); otras cuantizaciones no documentadas.
- GPU recomendadas: H100 para despliegue de producción del modelo base; para este fine-tune de 20,9 B, GPUs con al menos 16-24 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y modelos con 16 GB o más, según la documentación del modelo base.
- Opciones de despliegue: vLLM (con wheels específicos gpt-oss), Transformers, Ollama (`ollama pull gpt-oss:20b` como referencia del base), LM Studio y llama.cpp.
- Latencia y throughput: no disponibles para este fine-tune concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OzLabs/newton-rl | 20,9 B (3,6 B activos) | no disponible | Apache 2.0 | Hugging Face (21 descargas) |
| openai/gpt-oss-20b | 21 B (3,6 B activos) | 131.072 tokens | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| openai/gpt-oss-120b | 117 B (5,1 B activos) | 131.072 tokens | Apache 2.0 | Hugging Face, vLLM |

## Limitaciones y advertencias

- Fine-tune de comunidad con muy poca validación: 21 descargas y 0 likes en el momento de la consulta, sin documentación del proceso de ajuste.
- La model card es una copia de la del modelo base y no describe el fine-tune, por lo que se desconoce qué comportamiento se ha modificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin benchmarks publicados no se puede acotar su magnitud en esta variante.
- Sesgos: no documentados para este fine-tune; hereda los del modelo base de OpenAI.
- Idiomas soportados no confirmados; el uso multilingüe no está garantizado.
- Longitud de contexto no confirmada para esta variante, aunque el modelo base soporta 131.072 tokens.
- Requiere el formato harmony para funcionar correctamente; su uso fuera de dicho formato puede degradar los resultados.
- Licencia Apache 2.0 permisiva para uso comercial, pero al ser un derivado de comunidad conviene verificar la procedencia y reproducibilidad de los pesos antes de desplegarlo en producción.

## Enlaces

- [Hugging Face: OzLabs/newton-rl](https://huggingface.co/OzLabs/newton-rl)
- [Modelo base: openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [Modelo base: openai/gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b)
- [Sitio oficial gpt-oss](https://gpt-oss.com)
- [Guías y cookbook de gpt-oss](https://cookbook.openai.com/topic/gpt-oss)
- [System card de gpt-oss](https://openai.com/index/gpt-oss-model-card)
- [Blog de presentación de OpenAI](https://openai.com/index/introducing-gpt-oss/)
- [Repositorio openai/harmony](https://github.com/openai/harmony)
- [Repositorio openai/gpt-oss](https://github.com/openai/gpt-oss)
