# plnguyen2908/ConnectorQwenVL2_5

## Resumen

QwenVLConnector es un modelo de visión-lenguaje (VLM) especializado en el ámbito médico, desarrollado por el autor plnguyen2908 y presentado en el paper "QwenVLConnector: A Fast, Unified Medical VLM Chatbot for Fine-Grained Clinical Perception and Text Generation". Se construye sobre la base de Qwen2.5-VL y su objetivo es unificar bajo un único objetivo de predicción de siguiente token tareas muy diversas: clasificación simple, clasificación multietiqueta, detección textualizada, conteo, regresión y generación libre de informes clínicos.

El componente diferencial es un conector denso multicapa y ligero que agrega características visuales de bajo y alto nivel, las alinea mediante el merger visual preentrenado de Qwen2.5-VL y las fusiona con la representación visual final sin incrementar la longitud de la secuencia. Esto permite un procesamiento más rápido de imágenes en contextos clínicos donde el detalle fino importa.

El modelo cuenta con aproximadamente 8.340 millones de parámetros (8,34 B) según los pesos en safetensors, un repositorio de 16,7 GB y licencia Apache 2.0. Está pensado para investigadores y desarrolladores que necesiten un chatbot médico multimodal capaz de percibir detalles clínicos finos y generar texto estructurado en un solo paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL con conector denso multicapa (Connector) sobre el vision merger |
| Parametros totales | 8.343.554.048 (8,34 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL, un transformer multimodal que combina un codificador visual con un decoder de lenguaje. Sobre esta base, QwenVLConnector introduce un conector denso multicapa que agrega características visuales de bajo y alto nivel, las alinea a través del merger visual preentrenado y las fusiona con la representación visual final sin aumentar la longitud de la secuencia de tokens visuales. Esta innovación busca mejorar la percepción de detalles clínicos finos manteniendo la eficiencia computacional.

El entrenamiento unifica múltiples tareas médicas (clasificación, multietiqueta, detección textualizada, conteo, regresión y generación de informes) bajo un único objetivo de siguiente token, lo que simplifica el pipeline y permite al modelo alternar entre tareas sin cabeceras específicas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Se menciona un adaptador LoRA específico para FLARE en un repositorio separado.

## Capacidades

- Generación de texto libre y razonamiento clínico en formato de informe médico.
- Clasificación simple y clasificación multietiqueta de imágenes médicas.
- Detección textualizada de hallazgos (descripción de localización y categoría en texto).
- Conteo de estructuras o lesiones en imágenes.
- Regresión sobre variables continuas a partir de imagen.
- Generación de informes clínicos estructurados.
- Procesamiento image-text-to-text (entrada de imagen y texto, salida de texto).
- Integración con la librería transformers y compatible con text-generation-inference y endpoints.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación automática de informes radiológicos: el modelo recibe una imagen médica y genera un informe textual estructurado, adecuado para asistir a radiólogos en la redacción preliminar.
- Clasificación multietiqueta de hallazgos patológicos: permite etiquetar una imagen con múltiples condiciones simultáneamente, útil en sistemas de triaje y priorización de estudios.
- Detección textualizada de lesiones: describe en lenguaje natural la localización y características de hallazgos, facilitando la revisión por parte de clínicos que prefieren texto a coordenadas.
- Conteo de estructuras anatómicas o lesiones: aplicable en estudios donde el número de elementos es relevante (por ejemplo, recuento de nódulos).
- Regresión de medidas clínicas: estimación de variables continuas (tamaños, densidades) a partir de imagen, útil en cuantificación automatizada.
- Chatbot médico conversacional: al estar basado en Qwen2.5-VL, puede mantener diálogos multi-turno sobre imágenes médicas, aunque la longitud de contexto no está especificada.
- Investigación en percepción clínica fina: sirve como base para experimentos que requieran alinear características visuales de bajo y alto nivel sin aumentar la secuencia visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 16,7 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta como RTX 3090/4090 (24 GB) para fp16 con batch pequeño.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con 24 GB en fp16 para batch 1; en cuantización de 8 bits o 4 bits podría caber en GPUs de 16 GB, aunque no se especifican cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (TGI) según tags, y potencialmente vLLM o llama.cpp si se generan pesos compatibles (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| QwenVLConnector | 8,34 B | no disponible | Apache 2.0 | VLM médico unificado |
| Qwen2.5-VL (base) | ~7-8 B (variantes) | no disponible | Apache 2.0 | VLM generalista |
| LLaVA-Med | ~7 B | no disponible | no disponible | VLM médico |
| Med-Flamingo | ~9 B | no disponible | no disponible | VLM médico few-shot |

La comparativa se limita a la categoría de VLMs médicos; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo médico, puede heredar sesgos de los datos clínicos de entrenamiento (demográficos, de equipamiento, de institución).
- Riesgo de alucinación: presente en cualquier modelo generativo; en contexto clínico es crítico y requiere validación humana.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están especificados; no se garantiza un rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso clínico real está sujeto a regulaciones sanitarias (marcado CE, FDA) que el modelo no cubre por sí mismo.
- Caveat para producción: no es un dispositivo médico; no debe usarse para diagnóstico autónomo sin supervisión profesional. El número de descargas (6) y likes (0) sugiere baja validación comunitaria.
- El adaptador LoRA para FLARE está en un repositorio separado; su integración no está detallada.

## Enlaces

- Hugging Face: https://huggingface.co/plnguyen2908/ConnectorQwenVL2_5
- Paper: https://huggingface.co/papers/2609.23139
- Código: https://github.com/plnguyen2908/QwenConnector
- Adaptador LoRA FLARE: https://huggingface.co/plnguyen2908/qwen_connector_flare_lora
