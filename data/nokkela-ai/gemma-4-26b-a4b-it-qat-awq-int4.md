# nokkela-ai/gemma-4-26B-A4B-it-qat-AWQ-INT4

## Resumen

Gemma 4 26B A4B IT QAT AWQ INT4 es una cuantización de 4 bits del checkpoint instruction-tuned Gemma 4 26B A4B de Google DeepMind, publicada por nokkela-ai como fork independiente de la versión de cyankiwi. El modelo base es un transformer multimodal de tipo mixture-of-experts (MoE) con 25.805.936.206 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token (de ahí la designación A4B), entrenado con Quantization-Aware Training (QAT) para preservar la calidad de bfloat16 con una huella de memoria mucho menor. Esta variante aplica además Activation-aware Weight Quantization (AWQ) en INT4 sobre los pesos ya preparados por QAT, reduciendo el repositorio a 17,2 GB.

El modelo acepta entradas de texto e imagen y genera texto (pipeline image-text-to-text), con una ventana de contexto de hasta 256K tokens y soporte declarado de más de 140 idiomas en la familia Gemma 4. La relevancia de esta ficha concreta es práctica: permite desplegar un MoE multimodal de 26B en GPUs de gama alta para consumidores y en nodos de inferencia modestos, gracias a la combinación de cuantización INT4 y activación dispersa.

Al tratarse de una cuantización de terceros, conviene tratarla como artefacto de despliegue y no como el modelo de referencia: la licencia declarada es Apache 2.0 según la model card, aunque el enlace de licencia apunta a los términos específicos de Gemma 4 de Google, lo que exige verificar las condiciones reales antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mixture-of-experts (MoE), familia Gemma 4 |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | Aproximadamente 4B por token (designación A4B) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | INT4 AWQ sobre checkpoint QAT Q4_0; existen variantes GGUF Q4_0, compressed-tensors w4a16 y wNa8o8 móvil en la familia |
| Idiomas soportados | Más de 140 idiomas (dato de la familia Gemma 4); lista concreta no disponible |
| Licencia | Apache 2.0 (model card), con enlace a la licencia Gemma 4 de Google |
| Formato de pesos | safetensors con compressed-tensors (AWQ INT4), 17,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google DeepMind con mezcla de expertos: 25,8B parámetros totales de los que se activan alrededor de 4B por token, lo que reduce el coste computacional por paso manteniendo la capacidad del modelo completo. Procesa texto e imagen como entrada y genera texto; el audio está soportado en las variantes E2B, E4B y 12B, no en esta. La ventana de contexto alcanza los 256K tokens.

El pipeline de entrenamiento combina preentrenamiento e instruction tuning, seguido de Quantization-Aware Training (QAT) para producir checkpoints Q4_0 que preservan una calidad cercana a bfloat16. Sobre ese checkpoint QAT, esta versión aplica AWQ INT4 con calibración orientada a dominios STEM y agénticos (dataset de calibración de cyankiwi, versión 26.05.01). La model card advierte que, al usar decodificación especulativa con un modelo asistente, este debe ser también un checkpoint QAT con la misma precisión para garantizar compatibilidad.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 256K tokens.
- Comprensión de imágenes (image-text-to-text): descripción, extracción de información y preguntas sobre documentos visuales.
- Generación y edición de código, con soporte para tareas de ingeniería de software.
- Razonamiento matemático y tareas STEM, favorecido por la calibración del proceso AWQ.
- Soporte multilingüe amplio (más de 140 idiomas declarados en la familia).
- Capacidades agénticas y de razonamiento multi-paso, con calibración específica para escenarios de agentes.
- Compatibilidad con decodificación especulativa mediante modelos asistente QAT de la misma precisión.
- No incluye entrada de audio en esta variante.

## Casos de uso

- Asistencia técnica sobre documentación visual: el modelo puede recibir capturas de pantalla, diagramas o PDFs renderizados junto con la pregunta del usuario y responder con el contexto de 256K tokens necesario para manuales extensos.
- Generación de código en pipelines de CI/CD: con 4B parámetros activos por token, el coste de inferencia por petición es bajo, lo que permite integrarlo en revisiones automáticas de pull requests o generación de tests sin saturar el clúster.
- Agentes autónomos de navegación y extracción de datos: la calibración orientada a tareas agénticas y el soporte de contexto largo lo hacen adecuado para flujos multi-paso que acumulan historial de herramientas y observaciones.
- Análisis de documentos escaneados y facturas: la combinación de visión y contexto largo permite procesar lotes de imágenes con instrucciones extensas en una sola ventana.
- Atención al cliente multilingüe: el soporte de más de 140 idiomas y el contexto largo permiten conversaciones multi-turno con historial de tickets y base de conocimiento adjunta.
- Despliegue en servidores de gama alta para consumidores: los 17,2 GB en INT4 caben en GPUs con 24 GB de VRAM, lo que habilita prototipos y entornos de desarrollo sin infraestructura de centro de datos.
- Investigación sobre cuantización: al ser un fork documentado de un checkpoint QAT, sirve para comparar la degradación de AWQ INT4 frente a la referencia bfloat16 en tareas STEM y agénticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,2 GB solo para pesos en INT4; con caché KV para contexto largo (hasta 256K tokens) el requisito crece de forma significativa y puede superar los 24 GB en ventanas muy grandes.
- GPU recomendadas: A100 40/80 GB, H100, L40S y RTX 6000 Ada para contexto largo; RTX 4090 (24 GB) para ventanas moderadas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 5090 y tarjetas con 24 GB o más, siempre que se limite la longitud de contexto.
- Opciones de despliegue: vLLM con soporte compressed-tensors, transformers con el stack de compressed-tensors, y variantes GGUF Q4_0 de la familia para llama.cpp u Ollama (esta versión AWQ concreta no es GGUF).
- Latencia y throughput: no disponibles; la activación de solo 4B parámetros por token debería reducir el coste por paso frente a un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B A4B IT QAT AWQ INT4 (esta ficha) | 25,8B totales / ~4B activos | 256K | Texto e imagen | Apache 2.0 (con enlace a licencia Gemma 4) | Hugging Face, 158 descargas |
| Gemma 4 26B A4B IT QAT q4_0 unquantized (base) | 25,8B totales / ~4B activos | 256K | Texto e imagen | Apache 2.0 | Hugging Face, colección oficial de Google |
| Gemma 4 12B (QAT) | 12B densos | 256K | Texto, imagen y audio | Apache 2.0 | Hugging Face |
| Gemma 4 31B (QAT) | 31B densos | 256K | Texto e imagen | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es una cuantización de terceros: la calidad puede diferir de la referencia bfloat16 y de la versión QAT sin AWQ, especialmente en tareas fuera del dominio de calibración (STEM y agentes).
- Riesgo de alucinación inherente a los modelos generativos, agravado en contextos muy largos donde la recuperación de información distante puede degradarse.
- La lista concreta de idiomas soportados no está publicada en esta ficha; el dato de más de 140 idiomas corresponde a la familia, no a una verificación de esta cuantización.
- La licencia declarada es Apache 2.0, pero el enlace apunta a los términos de Gemma 4 de Google; conviene revisar las condiciones de uso comercial y las obligaciones de atribución antes de producción.
- Sin soporte de audio en esta variante.
- La decodificación especulativa requiere un modelo asistente QAT de la misma precisión; mezclar precisiones puede producir resultados incorrectos.
- El contexto de 256K no es gratuito en memoria: la caché KV puede hacer inviable la ventana completa en GPU de 24 GB.
- Repositorio con muy poca tracción (158 descargas, 0 likes) y creado recientemente; no hay validación comunitaria extensa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/gemma-4-26B-A4B-it-qat-AWQ-INT4
- Modelo original del que es fork: https://huggingface.co/cyankiwi/gemma-4-26B-A4B-it-qat-AWQ-INT4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Colección QAT Q4_0 de Gemma 4: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- Blog de lanzamiento de QAT en Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration
- Web de cyankiwi: https://cyan.kiwi/
- Despliegue en endpoints de cyan.kiwi: https://cyan.kiwi/workspace?prompt=Deploy%20cyankiwi/gemma-4-26B-A4B-it-qat-AWQ-INT4
