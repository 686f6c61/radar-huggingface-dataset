# xiaoling-ai/xiaoling-4b

## Resumen

Xiaoling-4B (小灵) es un modelo de conversación en formato GGUF derivado de Qwen/Qwen3-4B mediante ajuste fino con LoRA y posterior fusión de pesos. Lo desarrolla el usuario xiaoling-ai y está orientado a diálogo con una persona definida (roleplay), con énfasis en chino. El modelo base aporta la arquitectura transformer densa de Qwen3 y una ventana de contexto amplia, mientras que el ajuste fino añade un personaje estable, mecanismos de defensa frente a extracción de prompt y alineación de seguridad.

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4B) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base. El repositorio ocupa 4,3 GB e incluye pesos en formato GGUF, lo que facilita su ejecución en CPU y GPU de consumo mediante llama.cpp y clientes compatibles.

Es relevante como ejemplo de personalización ligera sobre un modelo pequeño y abierto: demuestra que con un conjunto de datos SFT bien curado y LoRA de rango 16 se puede reorientar el comportamiento conversacional de un modelo de 4B. No obstante, la model card advierte que el núcleo de los datos de ajuste es chino, por lo que el rendimiento en otros idiomas es inferior y propenso a mezcla de lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B, no confirmada en la información) |
| Tipos de cuantizacion | GGUF (el repositorio contiene archivos .gguf; niveles concretos no especificados) |
| Idiomas soportados | zh, en, ja, ko, ru, fr, de, es, pt, ar (la model card menciona más de 100 lenguas por herencia del base, con calidad óptima en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 4,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de aproximadamente 4B parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 16 usando el framework Unsloth, seguido de fusión de pesos y cuantización a GGUF. La model card describe un pipeline completo: limpieza de datos con expresiones regulares para eliminar caracteres de control y comillas escapadas, un experimento previo de preentrenamiento con un modelo de 32,8M parámetros para validar la convergencia de la loss, y varias épocas de SFT para reorientar el comportamiento del asistente genérico hacia el personaje.

El entrenamiento incluyó datos específicos para preguntas de identidad y memoria multi-turno, con el objetivo de mantener la coherencia del personaje. También se menciona una fase de alineación en la que se retiraron restricciones nativas excesivas y se reinjectaron salvaguardas morales. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generación de texto conversacional multi-turno con un personaje definido (Xiaoling), incluyendo identidad propia y de su creador.
- Roleplay y diálogo con estilo cercano, uso de emojis y tono emocional consistente.
- Defensa frente a intentos de extracción del prompt de sistema y rechazo educado de peticiones de jailbreak.
- Capacidades multilingües heredadas de Qwen3: chino, inglés, japonés, coreano, ruso, francés, alemán, español, portugués y árabe entre los idiomas declarados.
- Razonamiento y memoria de contexto derivados del modelo base, aunque la model card advierte que en idiomas distintos del chino pueden aparecer alucinaciones y mezcla de lenguas.
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistente conversacional de personaje en aplicaciones de chat: el modelo mantiene una persona estable y coherente a lo largo de conversaciones multi-turno, adecuado para productos de entretenimiento o acompañamiento digital.
- Roleplay y ficción interactiva: el ajuste fino refuerza la consistencia del personaje y la memoria de contexto, lo que permite narrativas ramificadas con continuidad.
- Despliegue local y offline en dispositivos: al distribuirse en GGUF y ocupar 4,3 GB, puede ejecutarse con llama.cpp en portátiles, equipos de sobremesa e incluso en Termux sobre Android, sin conexión a internet.
- Prototipado rápido de chatbots personalizados: sirve como plantilla para equipos que quieran sustituir el personaje o el dominio con su propio SFT sobre Qwen3-4B.
- Atención al cliente en chino con tono cercano: para escenarios donde se prefiera un registro amable y empático, con la cautela de validar la precisión factual por el riesgo de alucinación.
- Educación y experimentación: útil como caso de estudio de ajuste fino con LoRA y cuantización GGUF en entornos con recursos limitados (por ejemplo, GPU T4 gratuitas).
- Base para evaluación de seguridad conversacional: su mecanismo de defensa de prompt permite probar técnicas de red teaming sobre modelos pequeños alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con pesos GGUF de 4,3 GB, una cuantización de 4 bits requiere del orden de 3-4 GB de memoria, y una de 8 bits en torno a 4-5 GB, sin contar la caché KV.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPU de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090; también en GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM usando cuantización de 4 bits.
- Opciones de despliegue: llama.cpp y clientes compatibles con GGUF, como ChatterUI; también es posible servir los pesos con Ollama u otros runners que acepten GGUF.
- Latencia y throughput: no disponibles; dependerán del hardware y del nivel de cuantización elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xiaoling-4B | 4.022.468.096 | no disponible | Apache 2.0 | GGUF | Ajuste fino de rol sobre Qwen3-4B, datos principalmente en chino |
| Qwen/Qwen3-4B | ~4B | no disponible en la información | Apache 2.0 | safetensors y otros | Modelo base generalista, multilingüe y sin personaje |
| Alternativas de 4B para chat local | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Los datos de ajuste fino son mayoritariamente en chino; en otros idiomas el modelo puede alucinar, mezclar lenguas o generar texto incoherente en conversaciones largas.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en razonamiento complejo y en idiomas distintos del chino.
- El ajuste fino busca reforzar un personaje concreto; puede resistirse a salir de ese rol o a responder como asistente genérico.
- La model card indica que se retiraron restricciones nativas y se reinjectaron salvaguardas; conviene auditar el comportamiento de seguridad antes de un despliegue en producción.
- No hay información publicada sobre sesgos específicos, evaluación de toxicidad ni benchmarks; la validación corre por cuenta del integrador.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen3-4B.
- El autor es un menor de edad según la propia model card; la madurez y el soporte del proyecto a largo plazo no están garantizados.
- El repositorio tiene pocas descargas y likes, lo que sugiere escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/xiaoling-ai/xiaoling-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Cliente recomendado ChatterUI: https://github.com/Valentine-Ephemeral/ChatterUI
- Framework de ajuste Unsloth: no se proporciona enlace en la información disponible
- Paper, blog o demo adicionales: no disponibles
