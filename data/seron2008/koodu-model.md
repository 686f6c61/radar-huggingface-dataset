# seron2008/koodu-model

## Resumen

Koodu Model es una cuantización comunitaria en formato GGUF (Q4_K_M) del modelo Qwen2.5-0.5B-Instruct, publicada por el usuario seron2008. No se trata de un modelo entrenado desde cero ni de un ajuste fino: la model card indica explícitamente que es una copia sin modificar de los pesos de Qwen, replicada para que el asistente Koodu pueda descargarla desde un único repositorio. Su función declarada es la de "cerebro de reserva" offline para Koodu, un bot de auto-respuesta de WhatsApp que genera contestaciones breves en tamil de Sri Lanka y tanglish.

El modelo base, Qwen2.5-0.5B-Instruct, es un transformer decoder-only denso de 0,5 mil millones de parámetros desarrollado por Alibaba Qwen. Con ese tamaño, el modelo está pensado para ejecución en CPU y entornos con recursos muy limitados, no para tareas de razonamiento complejo. El repositorio ocupa aproximadamente 0,5 GB y el archivo GGUF pesa unos 0,4 GB.

Su relevancia es acotada y muy específica: sirve como ejemplo de despliegue de un LLM mínimo vía llama.cpp con endpoint compatible con la API de OpenAI, orientado a un caso de uso de nicho (respuestas cortas multilingües tamil/inglés en mensajería). Para cualquier evaluador que busque capacidades generales, conviene remitirse directamente al modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 630.167.424 (dato del repositorio) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 tokens en el ejemplo de ejecución de la model card; el máximo nativo del modelo base no se especifica en la información disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en el repositorio) |
| Idiomas soportados | tamil (ta), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `qwen2.5-0.5b-instruct-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos ni componentes híbridos. El repositorio no aporta detalles adicionales sobre capas, dimensiones ocultas, cabezas de atención ni vocabulario; esa información debe consultarse en la model card del modelo original de Qwen.

En cuanto al entrenamiento, este repositorio no documenta ningún proceso propio: no hay ajuste fino, no hay RLHF adicional ni destilación. Los pesos son los de Qwen2.5-0.5B-Instruct, un modelo instructivo de Alibaba Qwen entrenado con datos multilingües y posteriores etapas de alineación (el detalle exacto de las etapas de preferencia no se recoge en la información disponible). La única transformación aplicada es la cuantización a Q4_K_M para reducir el tamaño a aproximadamente 0,4 GB y permitir inferencia en CPU.

## Capacidades

- Generación de texto conversacional breve, orientada a respuestas cortas de mensajería.
- Comprensión y generación en tamil de Sri Lanka e inglés, con mezcla de ambos (tanglish) según el propósito declarado del proyecto Koodu.
- Instrucciones de tipo chat mediante plantilla conversacional del modelo base.
- Servicio vía `llama-server` con endpoint compatible con `/v1/chat/completions` de la API de OpenAI.
- Ejecución en CPU sin GPU, con contexto configurable (2048 tokens en el ejemplo documentado).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Auto-respuesta de WhatsApp en tamil y tanglish: es el caso de uso original; el modelo genera contestaciones cortas en un bot que necesita un motor local sin dependencia de la nube, y su tamaño de 0,4 GB permite ejecutarlo en el mismo servidor del bot.
- Respuesta de reserva (fallback) cuando el servicio principal no está disponible: al ser un GGUF que corre en CPU, puede desplegarse como plan B en un contenedor ligero sin GPU y activarse solo si falla el backend principal.
- Prototipado rápido de chatbots conversacionales: permite levantar un endpoint compatible con OpenAI en minutos con `llama-server`, útil para validar flujos de conversación antes de invertir en un modelo mayor.
- Entornos de borde o hardware modesto: un servidor pequeño o una Raspberry Pi con suficiente RAM puede servir respuestas conversacionales básicas sin acelerador, gracias a la cuantización Q4_K_M.
- Pruebas de integración de pipelines compatibles con OpenAI: sirve para validar clientes, SDK y orquestadores que esperan la API de chat completions, sustituyendo el modelo real por uno de coste casi nulo.
- Generación de textos cortos de relleno o clasificación simple de mensajes: con contexto de 2048 tokens y respuestas breves, encaja en tareas de etiquetado ligero o respuestas plantilla dentro de un flujo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está pensado para CPU. En GPU, el archivo Q4_K_M de ~0,4 GB ocupa menos de 1 GB de memoria, pero no es el escenario documentado.
- RAM estimada: en torno a 0,5-1 GB para el archivo más el contexto de 2048 tokens; suficiente en cualquier máquina moderna.
- GPU recomendadas: no aplica; la model card indica explícitamente que no necesita GPU. Cualquier GPU consumer podría alojarlo, pero no aporta ventaja significativa frente a CPU para este tamaño.
- Cabe en cualquier GPU consumer y en la mayoría de sistemas con CPU y 1 GB de RAM libre.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`), endpoint compatible con OpenAI; no se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Koodu Model (este) | 630 M | 2048 en ejemplo | Apache 2.0 | GGUF Q4_K_M | Cuantización comunitaria de Qwen2.5-0.5B-Instruct |
| Qwen2.5-0.5B-Instruct (original) | 494 M aprox. según model card de Qwen | no disponible aquí | Apache 2.0 | safetensors, GGUF | Modelo base sin modificar; referencia directa |
| Qwen2.5-1.5B-Instruct | no disponible aquí | no disponible aquí | Apache 2.0 | safetensors, GGUF | Alternativa de mayor tamaño del mismo fabricante |
| SmolLM2-360M-Instruct | no disponible aquí | no disponible aquí | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar orientada a dispositivos |

Los datos de los modelos alternativos no se detallan en la información proporcionada; la comparación se limita a categoría y licencia.

## Limitaciones y advertencias

- Con 630 millones de parámetros, la capacidad de razonamiento, matemáticas y código es muy limitada; no es adecuado para tareas que requieran precisión factual o lógica compleja.
- Riesgo elevado de alucinación, especialmente fuera del dominio de conversación breve para el que se seleccionó.
- El soporte de idiomas declarado es tamil e inglés; el rendimiento en otros idiomas no está garantizado ni documentado.
- El contexto de 2048 tokens del ejemplo de ejecución es corto para conversaciones largas o documentos extensos.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.
- Licencia Apache 2.0, que permite uso comercial, pero al tratarse de una cuantización comunitaria conviene verificar la procedencia y los pesos originales de Qwen antes de desplegar en producción.
- La model card advierte de que es una copia sin modificar; cualquier mejora o comportamiento esperado debe atribuirse al modelo base, no a este repositorio.
- El repositorio tiene muy poca tracción (350 descargas, 0 likes) y no hay garantía de mantenimiento o actualización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/seron2008/koodu-model
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
