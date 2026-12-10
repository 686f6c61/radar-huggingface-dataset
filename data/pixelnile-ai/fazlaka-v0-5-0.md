# pixelnile-ai/fazlaka-v0.5.0

## Resumen

Fazlaka v0.5.0 es un modelo de lenguaje decoder-only de 33,4 millones de parámetros desarrollado por Pixel Nile AI, diseñado específicamente para responder preguntas cortas en árabe egipcio (código ISO `arz`). Se distribuye como un único fichero ONNX cuantizado a int8 de aproximadamente 42 MB (el repositorio completo ocupa 0,1 GB), pensado para ejecutarse en local dentro de la aplicación móvil Fazlaka. La model card indica que la versión vigente es la v0.5.2 y que el fichero v0.5.0 se conserva únicamente como referencia.

El modelo no pretende ser un asistente de propósito general: está ajustado para saludos, small talk en dialecto egipcio, respuestas de identidad, rechazos temáticos y algunas tareas sencillas de tipo how-to. El autor declara explícitamente que no razona, que falla sistemáticamente en aritmética y que su fiabilidad factual es muy baja (11 de 33 preguntas factuales correctas en un conjunto fijo de 50 preguntas, con solo 3 de 22 aciertos en preguntas no vistas durante el entrenamiento).

Su relevancia actual es acotada pero concreta: demuestra un caso de modelo ultracompacto, ejecutable on-device sin conexión, entrenado sobre texto de Wikipedia en árabe egipcio con licencia compatible. Es útil como referencia para quien quiera construir asistentes de bolsillo en dialectos con pocos recursos, no como sustituto de un LLM generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 33,4 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (block size de 256 tokens en el fichero ONNX) |
| Tipos de cuantizacion | int8 (único formato publicado) |
| Idiomas soportados | árabe egipcio (`arz`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`fazlaka_v052_int8.onnx`, 41.931.060 bytes, sha256 `1de82d3754edad500200c1e114545a1d20084cb9e706281dadc6592216c8307a`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con vocabulario de 16.000 tokens construido con SentencePiece. La entrada del grafo ONNX es `input_ids` de tipo int64 con forma `[batch, seq]` y la salida es `logits` de forma `[batch, seq, 16000]`. El block size es de 256 tokens. La decodificación recomendada por el autor es greedy con bloqueo de repetición de 3-gramas y parada en el primer límite de frase o salto de línea.

El entrenamiento se realizó sobre 9.710 pares cortos extraídos de Wikipedia en árabe egipcio (Bayanat-Labs/arabic-wikipedia-monthly, dump 2026-10-01, configuración `arz`, generación humana, licencia CC BY-SA 4.0, conservando el page id por par) más 103 pares escritos a mano que cubren saludos, identidad, rechazos, how-tos, aritmética y 7 correcciones. No se documenta en la información disponible el uso de RLHF, DPO ni de técnicas de alineación adicionales. La licencia del modelo (CC BY-SA 4.0) se deriva directamente de la del corpus Wikipedia empleado.

## Capacidades

- Generación de texto corto en árabe egipcio conversacional.
- Saludos y small talk en dialecto egipcio (por ejemplo, "إزيك؟" → "أنا تمام، إزيكى؟").
- Respuestas de identidad: se presenta como "فذلكة" y atribuye su creación a Pixel Nile.
- Declaración de modo offline: indica que no tiene conexión a internet y que opera dentro de la app.
- Rechazos temáticos que nombran el tema (por ejemplo, preguntas sobre el tiempo).
- How-tos sencillos enseñados explícitamente durante el ajuste (por ejemplo, cómo preparar un té).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No soporta visión, audio ni modo thinking.
- Multilingüismo: únicamente árabe egipcio; no se documenta soporte de árabe estándar moderno ni de otros idiomas.

## Casos de uso

- Asistente conversacional on-device en una app móvil: el modelo está pensado para ejecutarse localmente dentro de la aplicación Fazlaka, sin red, sobre un fichero ONNX int8 de 42 MB, lo que permite integrarlo en dispositivos de gama baja.
- Saludos y onboarding en apps para usuarios egipcios: responde en dialecto `arz` a fórmulas de cortesía y presentación, adecuado para pantallas de bienvenida o chatbots de primer contacto.
- Respuestas de identidad y transparencia: útil para que una app explique quién es el asistente, quién lo ha creado y que funciona offline, con frases preentrenadas fiables.
- Rechazos controlados con nombre de tema: cuando el usuario pregunta por información que el modelo no puede cubrir (por ejemplo, el tiempo), devuelve un rechazo explícito en lugar de alucinar, lo que reduce el riesgo en producción.
- Micro-tutoriales de tareas domésticas sencillas: puede responder a how-tos básicos aprendidos (preparar té, etc.) en formato de una sola frase, útil como tarjeta informativa dentro de la app.
- Demostración educativa de modelos de bolsillo: sirve como ejemplo reproducible de pipeline Wikipedia → pares QA → fine-tuning → export ONNX int8 para investigadores que trabajen con dialectos de bajos recursos.
- Prototipado rápido de asistentes dialectales: al ser un único fichero ONNX de 42 MB, se puede cargar con ONNX Runtime en entornos embebidos para validar UX antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta dos métricas internas:

| Evaluación interna | Resultado |
|---|---|
| Preguntas factuales correctas (conjunto fijo de 50 preguntas) | 11 de 33 |
| De las 11 correctas, vistas en entrenamiento | 8 |
| Preguntas factuales no vistas correctas | 3 de 22 |
| Preguntas aritméticas correctas | 0 (todas incorrectas) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que los pesos int8 ocupan unos 42 MB y el contexto máximo es de 256 tokens; el grueso del consumo es el runtime de ONNX Runtime.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en dispositivos móviles (Android/iOS) mediante ONNX Runtime Mobile.
- Opciones de despliegue: ONNX Runtime (CPU, Mobile o Web), integración directa en apps móviles; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (33,4 M parámetros, int8, contexto 256) se espera decodificación en milisegundos por token en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Fazlaka v0.5.0 | 33,4 M | 256 (block size) | árabe egipcio | CC BY-SA 4.0 | ONNX int8 | Asistente de bolsillo offline, sin razonamiento |
| Modelos tipo TinyLlama / Qwen2.5-0.5B | 0,5 B aprox. | 2K–32K | multilingüe | Apache 2.0 / otras | safetensors, GGUF | Mucho mayores, requieren más recursos, pero con capacidades generales reales |
| Modelos dialectales árabes de tamaño pequeño publicados en HF | variable | variable | árabe / dialectos | variable | variable | No disponible una comparación directa publicada |

No se dispone de una comparación directa con alternativas del mismo tamaño y mismo dialecto en la información proporcionada. La comparativa con modelos de 0,5 B se incluye solo como referencia de categoría (asistentes pequeños), no como equivalencia funcional.

## Limitaciones y advertencias

- No es un asistente general: el autor declara que no razona y que falla en toda la aritmética evaluada.
- Fiabilidad factual muy baja: 3 de 22 preguntas factuales no vistas correctas; el modelo afirma capitales erróneas con total confianza (por ejemplo, sitúa la capital de Sudán en El Cairo).
- Tendencia a seguir hablando: las respuestas deben cortarse en el primer límite de frase o salto de línea; de lo contrario, el modelo continúa generando.
- Contexto muy limitado (block size 256) y vocabulario de 16.000 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo árabe egipcio (`arz`); no se documenta soporte de árabe estándar ni de otros idiomas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero impone compartir-al-igual y atribución; conviene revisar obligaciones de distribución de obras derivadas.
- Riesgo de alucinación en cualquier tema fuera del conjunto estrecho de pares entrenados.
- Sesgos: no documentados por el autor; al derivarse de Wikipedia en árabe egipcio, hereda los sesgos de cobertura y redacción de esa fuente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción más allá de la app del propio autor.
- La model card indica que la versión vigente es la v0.5.2 y que el fichero v0.5.0 se mantiene solo como referencia; conviene usar la versión actualizada si está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pixelnile-ai/fazlaka-v0.5.0
- Corpus de entrenamiento: https://huggingface.co/datasets/Bayanat-Labs/arabic-wikipedia-monthly
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
