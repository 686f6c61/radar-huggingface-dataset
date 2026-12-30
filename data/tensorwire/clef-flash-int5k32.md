# tensorwire/Clef-Flash-int5k32

## Resumen

Clef-Flash-int5k32 es una cuantización a 5 bits del modelo Cloudflare/clef-flash, realizada por Tensorwire. El modelo original está pensado para clasificación de texto: recibe un estado y preguntas tipadas, y devuelve una probabilidad para cada opción permitida. No es un modelo conversacional ni de generación libre.

La versión cuantizada reduce los pesos de las capas lineales y la cabeza de salida del modelo de lenguaje al formato int5k32 (5 bits por peso con bloques de escala y mínimo), mientras que el embedding, la torre de visión y la mayoría de las normas se mantienen en FP16. El repositorio incluye la cabeza de esquema conjunto en FP16 y FP32, que el motor de Tensorwire utiliza para verificar la coherencia al arrancar.

Es relevante porque muestra el ecosistema creciente de motores de inferencia especializados y formatos propietarios de cuantización (alternativos a GGUF), así como el coste de comprimir modelos de clasificación estructurada a 5 bits, con una pérdida medida de 1,2 puntos porcentuales frente al original en el conjunto de prueba de decisiones tipadas (69,8 % frente a 71,0 %). El repo ocupa 9,44 GB y requiere obligatoriamente el motor Tensorwire; transformers y vLLM no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal y torre de visión (hereda la del base model Cloudflare/clef-flash); 32 capas |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Máximo 16.384 tokens por petición en el motor Tensorwire |
| Tipos de cuantizacion | int5k32 (5 bits por peso, ~5,5 bits/peso, bloques de 32 con escala y mínimo de 6 bits, grupos de 256 con dos factores FP16); F16; F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (la misma que el modelo original; LICENSE del autor original) |
| Formato de pesos | safetensors por capa (L00000 a L00031, skeleton, vision), head-f16/, head-f32/, chain-freeze.json, model.safetensors.index.json, MANIFEST.md5 |

## Arquitectura y entrenamiento

La arquitectura hereda la del modelo base Cloudflare/clef-flash: un transformer con capas de atención lineal y una torre de visión (vision.safetensors), con 32 capas según el layout de archivos por capa. La cabeza de salida es un "joint schema head" que emite probabilidades sobre un conjunto de opciones tipadas, lo que confirma que la tarea es clasificación estructurada y no generación libre.

No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF/DPO. La cuantización de Tensorwire cambia el formato numérico: las capas lineales y la cabeza del modelo de lenguaje pasan a int5k32, los tensores BF16 se recortan a FP16 (perdiendo precisión en valores muy pequeños) y se reorganizan los tensores en un archivo por capa. En la cabeza FP16 cambian 38.602 de 121.762.820 valores (0,03 %), cada uno en menos de 3e-8; la cabeza FP32 conserva los valores exactos y se usa para verificar la FP16 en cada arranque.

## Capacidades

- Clasificación de texto con decisiones tipadas: recibe un estado y preguntas, y devuelve una probabilidad para cada opción permitida.
- Razonamiento estructurado de opciones múltiples (no genera texto libre).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales: dispone de torre de visión en los archivos, pero el motor Tensorwire rechaza peticiones con imágenes o vídeo.
- Entrada del motor: texto y JSON.
- Ventana máxima de 16.384 tokens por petición.

## Casos de uso

- Clasificación de tickets de soporte: se envía el texto del ticket como estado y un JSON de preguntas tipadas (categoría, urgencia, sentimiento); el modelo devuelve probabilidades por opción y se aplica umbral para enrutar automáticamente.
- Moderación de contenido: para cada documento o mensaje se definen opciones de política y el modelo asigna probabilidad de incumplimiento, útil para sistemas de revisión priorizada.
- Extracción de campos estructurados: en pipelines de documentos, el modelo puntúa esquemas JSON (tipo de contrato, jurisdicción, cláusulas presentes) como cabeza de clasificación, combinada con reglas.
- Enrutamiento de intenciones en asistentes: dado el turno del usuario y un esquema de intenciones predefinido, se obtiene la probabilidad de cada intención para decidir el flujo del diálogo.
- Clasificación de riesgo en seguros o crédito: el modelo puntúa opciones discretas sobre el perfil presentado, con la probabilidad como señal de apoyo a un sistema de decisiones basado en reglas.
- Anotación asistida para investigación: en datasets de evaluación anotados manualmente, el modelo preclasifica cada ejemplo entre opciones tipadas para reducir el trabajo de revisión humana.
- Verificación de consistencia de salidas: usando el esquema de opciones permitidas, se comprueba si una respuesta generada por otro modelo encaja con la opción más probable.

## Benchmarks y rendimiento

| Prueba | Modelo original (pesos originales) | Clef-Flash-int5k32 (motor Tensorwire) |
|---|---|---|
| Conjunto de decisiones tipadas (2.000 decisiones) | 71,0 % | 69,8 % |

La evaluación de la versión cuantizada se hizo con KV cache de 8 bits y con KV cache FP16 completo, obteniendo la misma precisión. Los demas benchmarks no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el repo pesa 9,44 GB en disco (5,46 GB en int5k32, 3,19 GB en FP16, 0,49 GB en FP32) más overhead del KV cache (hasta 16.384 tokens) y del motor Tensorwire.
- GPU recomendadas: no disponibles en la información proporcionada (el motor de Tensorwire usa una GPU para ejecutar la cabeza FP16).
- Cabe en GPU de consumo: no disponible; con 9,44 GB de pesos totales más KV cache, previsiblemente requiere al menos 16 GB si se carga el conjunto completo.
- Opciones de despliegue: exclusivamente el motor Tensorwire; transformers y vLLM no pueden cargar este layout. No es un GGUF y no funciona en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / motor | Cuantización | Puntuación (decisiones tipadas) | Licencia | Comentarios |
|---|---|---|---|---|---|
| Cloudflare/clef-flash (original) | Transformers / motores estándar | BF16/FP16 y otros según autor | 71,0 % | Apache-2.0 | Modelo base; carga en transformers y vLLM |
| tensorwire/Clef-Flash-int5k32 | Tensorwire Engine | int5k32 (5 bits) | 69,8 % | Apache-2.0 | Este repositorio; solo motor Tensorwire; 9,44 GB |
| Otros modelos de clasificación comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de comparables en la información |

## Limitaciones y advertencias

- Los pesos de 5 bits se aproximan a los originales pero no son iguales; las respuestas pueden diferir.
- El modelo decide; no es un modelo de chat ni de generación libre.
- El motor Tensorwire rechaza solicitudes con imágenes o vídeo aunque la torre de visión esté en los archivos.
- Máximo de 16.384 tokens por petición en el motor Tensorwire.
- Los archivos requieren el motor Tensorwire; no son GGUF y no cargan en transformers, vLLM, llama.cpp ni Ollama.
- No se incluyen processor_config.json ni joint_schema_model.py del autor original.
- Los benchmarks publicados en la tarjeta original corresponden al modelo original en el software del autor, no a esta versión.
- Licencia Apache-2.0: uso comercial permitido, con obligaciones de atribución y aviso; la cuantización es trabajo de Tensorwire y Cloudflare no lo ha revisado.
- Sesgos y riesgo de alucinación: se heredan los del modelo original; no hay información específica en los datos proporcionados.
- Idiomas: no especificados, por lo que no se puede garantizar rendimiento multilingüe.
- Las etiquetas de razonamiento del modelo original (si las usa) no aplican a esta tarea de clasificación; no hay más información.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/Clef-Flash-int5k32
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Revisión del modelo base: fb4417d31c1d0f9e7e77f1141b40aaede7491e00
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
