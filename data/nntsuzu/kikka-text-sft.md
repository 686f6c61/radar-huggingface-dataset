# nntsuzu/kikka-text-sft

## Resumen

kikka-text-sft es un ajuste fino por supervisión (SFT) del modelo base nntsuzu/kikka-2b-base, publicado por el usuario nntsuzu en Hugging Face. Se trata de un modelo de generación de texto de aproximadamente 2.000 millones de parámetros, entrenado con la librería TRL (Transformers Reinforcement Learning) de Hugging Face y empaquetado en formato transformers/safetensors.

El modelo está orientado a conversación de un solo turno o multiturno mediante plantilla de chat, tal como muestra el ejemplo de la model card con el pipeline de text-generation. Su relevancia es limitada: el repositorio no presenta datos de entrenamiento, benchmarks, licencia explícita ni idiomas declarados, y no registra descargas ni likes en el momento de la consulta.

Al ser un derivado directo de kikka-2b-base con un ajuste SFT estándar, su interés principal es como punto de partida reproducible para experimentos de ajuste conversacional sobre una base de 2B parámetros, más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de kikka-2b-base; detalles no disponibles) |
| Parametros totales | Aproximadamente 2.000 millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card incluye el campo "licence: license" sin especificar) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo es un ajuste fino de nntsuzu/kikka-2b-base mediante SFT (supervised fine-tuning) usando TRL 0.29.1, con Transformers 5.13.1, PyTorch 2.14.1+cu130, Datasets 3.6.0 y Tokenizers 0.22.2. No se especifica la arquitectura interna del modelo base (tipo de atención, normalización, activaciones), ni el número de tokens de entrenamiento, ni la composición del dataset de SFT.

Tampoco se documenta si hubo etapas posteriores de alineación como RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. El tamaño del repositorio aparece como 0.0 GB, lo que sugiere que los pesos podrían no estar subidos o que la medición no se ha actualizado, un caveat importante antes de intentar descargarlo.

## Capacidades

- Generación de texto conversacional mediante plantilla de chat (el ejemplo de la model card pasa una lista de mensajes con rol "user").
- Ajuste SFT orientado a seguir instrucciones en formato de diálogo.
- Capacidad de razonamiento, código, matemáticas o visión: no documentada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modos especiales (thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación académica con SFT: el modelo sirve como referencia reproducible para comparar recetas de ajuste supervisado sobre una base de 2B parámetros usando TRL, gracias a las versiones de framework documentadas.
- Prototipado de asistentes conversacionales ligeros: al cargarse con el pipeline de text-generation y una plantilla de mensajes, puede emplearse en demos locales de chat de un turno para validar flujos de integración.
- Generación de respuestas en entornos con recursos limitados: con 2B parámetros, es candidato a ejecutarse en GPU de consumo mediante cuantización, siempre que se publiquen pesos y se verifique su disponibilidad.
- Base para ajustes posteriores específicos de dominio: al ser un checkpoint SFT intermedio, puede servir de punto de partida para continuar el entrenamiento con datos propios.
- Evaluación de calidad de datos de SFT: útil para estudiar cómo afecta una receta SFT concreta al comportamiento del modelo base en tareas de instrucción.
- Integración en pipelines de investigación con transformers: su compatibilidad con la librería transformers y el formato safetensors facilita su carga en scripts de evaluación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa para un modelo de 2B parámetros en fp16, se requerirían del orden de 4-5 GB de VRAM para los pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 2-3 GB; en 4 bits, aproximadamente 1,5-2 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, además de A100/H100 para despliegues de mayor throughput.
- Cabe en consumer GPU: previsiblemente sí, en GPUs con 6 GB o más de VRAM en fp16, y en GPUs de 4 GB con cuantización, sujeto a verificación real.
- Opciones de despliegue: el ejemplo oficial usa el pipeline de transformers con device="cuda". No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer estándar en safetensors serían compatibles si los pesos están disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nntsuzu/kikka-text-sft | ~2B | No disponible | No disponible | Repositorio con 0 descargas y tamaño 0.0 GB |
| nntsuzu/kikka-2b-base | ~2B | No disponible | No disponible | Modelo base del anterior |
| Alternativas de 2B con licencia abierta (p. ej. Qwen2.5-1.5B/3B, Gemma 2 2B, Phi-2) | 1,5B-3B | 4K-128K según modelo | Apache-2.0 / Gemma Terms / MIT según modelo | Ampliamente disponibles con benchmarks publicados |

No se dispone de datos de rendimiento del modelo para realizar una comparativa cuantitativa; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni otras tareas.
- Licencia no especificada: el campo "licence: license" de la model card no concreta términos, por lo que el uso comercial es incierto y requiere contactar con el autor.
- Idiomas no declarados: no se puede asumir soporte multilingüe ni calidad en castellano.
- Tamaño del repositorio de 0.0 GB: es posible que los pesos no estén subidos o que el repositorio esté incompleto, lo que impediría su uso directo.
- Sin datos de entrenamiento: se desconoce el dataset de SFT, su tamaño, composición y posibles sesgos incorporados.
- Riesgo de alucinación: no evaluado; al ser un modelo de 2B ajustado con SFT sin etapa de alineación documentada, es esperable una tendencia a inventar información en tareas factuales.
- Longitud de contexto desconocida: no se puede planificar su uso en escenarios que requieran ventanas largas.
- Sin soporte documentado de tool calling ni agentes: no apto para flujos que dependan de function calling sin validación previa.
- Modelo de autor individual sin historial de descargas ni comunidad: soporte y mantenimiento inciertos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nntsuzu/kikka-text-sft
- Modelo base: https://huggingface.co/nntsuzu/kikka-2b-base
- Repositorio de TRL: https://github.com/huggingface/trl
