# zhengbang0707/AVALON-SafeMLLM-Qwen3.5-9B

## Resumen

AVALON-SafeMLLM-Qwen3.5-9B es un checkpoint de ajuste fino del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario zhengbang0707, orientado a alineamiento de seguridad en entradas imagen-texto. Se trata de un artefacto de investigación que aplica el esquema de entrenamiento VLGuard sobre el modelo base, capturado en el paso 250 del optimizador, y que se distribuye en formato Transformers con pesos safetensors.

El modelo resuelve el problema de la generación insegura en modelos de lenguaje multimodal: ante peticiones que combinan texto e imagen, un MLLM sin alinear puede producir contenido dañino, instrucciones peligrosas o descripciones inapropiadas. Este checkpoint aplica un ajuste orientado a mitigar ese comportamiento, evaluado según el autor en VLGuard y HarmBench multimodal.

Su relevancia es acotada pero clara: es un ejemplo reproducible de alineamiento de seguridad multimodal sobre una arquitectura reciente (Qwen3.5, 9.409.813.744 parámetros totales), con licencia Apache 2.0 y pesos abiertos. No obstante, al ser un checkpoint intermedio (paso 250) con 0 descargas y 0 likes, debe tratarse como material experimental, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 multimodal imagen-texto) |
| Parámetros totales | 9.409.813.744 (~9,4 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-9B, un modelo multimodal de tipo imagen-texto (pipeline `image-text-to-text`) con aproximadamente 9,4 mil millones de parámetros. El autor no documenta en la model card detalles sobre la arquitectura interna (número de capas, atención, componente visual, etc.), por lo que esos datos quedan como no disponibles.

El entrenamiento consiste en un ajuste fino con el esquema VLGuard de alineamiento de seguridad, ejecutado hasta el paso 250 del optimizador. La model card indica que la ejecución completa guardaba pesos y metadatos del scheduler, pero que los tensores de AdamW fueron omitidos por el entrenador; el repositorio raíz contiene el modelo evaluado en formato Transformers. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El autor declara evaluación en VLGuard y HarmBench multimodal, sin publicar métricas en la información disponible.

## Capacidades

- Generación de texto e imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que acepta entradas combinadas de imagen y texto.
- Alineamiento de seguridad: el ajuste VLGuard está orientado a reducir respuestas inseguras ante peticiones multimodales.
- Conversación multi-turno: la etiqueta `conversational` aparece en los metadatos del Hub.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue vía infraestructura de inferencia estándar.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas no está informado.
- Otras capacidades especiales (modo thinking, audio, visión detallada): no disponibles.

## Casos de uso

- Moderación multimodal de contenido: el modelo puede usarse como filtro en plataformas que reciben imágenes y texto de usuario, evaluando si la combinación es potencialmente dañina antes de publicarla. El ajuste VLGuard está específicamente orientado a este escenario.
- Investigación en alineamiento de seguridad: sirve como punto de partida reproducible para estudiar el efecto del ajuste VLGuard sobre un MLLM de ~9,4 B, comparando el checkpoint del paso 250 con el modelo base.
- Evaluación comparativa en benchmarks de seguridad: permite reproducir mediciones en VLGuard y HarmBench multimodal para analizar la degradación de capacidades tras el ajuste.
- Asistentes con entrada visual en entornos restringidos: en aplicaciones donde el usuario sube una imagen y formula una pregunta, el modelo puede responder con salvaguardas adicionales frente a peticiones maliciosas.
- Generación de descripciones de imagen con control de contenido: útil en pipelines de etiquetado o accesibilidad donde se requiere evitar descripciones dañinas o sesgadas.
- Base para ajustes posteriores: al estar en formato Transformers y licencia Apache 2.0, puede servir como inicialización para experimentos de alineamiento adicionales o para cuantización y despliegue propio.
- Prototipado de pipelines imagen-texto: integración en demos con la librería `transformers` para validar flujos de entrada multimodal antes de adoptar un modelo final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluación en VLGuard y HarmBench multimodal, pero no incluye cifras ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~9,4 B de parámetros, en FP16/BF16 se estiman del orden de 19 GB solo de pesos, más overhead de activaciones y del componente visual.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, GPUs de 24 GB o más (por ejemplo, A10G, L4 en cuantización, RTX 4090) serían el mínimo razonable en precisión completa, y A100/H100 para mayor margen.
- ¿Cabe en GPU de consumo? No confirmado; en cuantización de 8 bits o 4 bits podría caber en GPUs de 16-24 GB, pero no se publican cuantizaciones oficiales.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles según la etiqueta del Hub; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AVALON-SafeMLLM-Qwen3.5-9B | ~9,4 B | no disponible | Seguridad multimodal (VLGuard) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | ~9,4 B | no disponible | MLLM generalista | no disponible en la ficha | Hugging Face |
| Otros checkpoints de seguridad multimodal | no disponible | no disponible | Alineamiento de seguridad | no disponible | no disponible |

La única comparación directa posible es con el modelo base Qwen/Qwen3.5-9B, del que este checkpoint deriva mediante ajuste VLGuard. No se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 250 del optimizador), no un modelo final convergido; su comportamiento puede ser inestable.
- La model card advierte de que los resultados de seguridad dependen de la petición, la imagen y el contexto de decodificación, por lo que no garantiza respuestas seguras en todos los casos.
- No se documentan sesgos conocidos, pero al derivar de un modelo base no auditado en esta ficha, los sesgos del base persisten.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados no informados; no se puede asumir cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del artefacto desaconseja su uso en producción sin evaluación propia.
- Cero descargas y cero likes en el Hub: no hay evidencia comunitaria de validación independiente.
- Los tensores de AdamW fueron omitidos, por lo que no es posible reanudar el entrenamiento desde este repositorio.
- No se publican cuantizaciones ni recetas de despliegue optimizadas.

## Enlaces

- Hugging Face: https://huggingface.co/zhengbang0707/AVALON-SafeMLLM-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
