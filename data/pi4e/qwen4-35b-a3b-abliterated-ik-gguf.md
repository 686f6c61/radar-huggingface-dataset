# pi4e/Qwen4-35B-A3B-abliterated-IK-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-IK-GGUF es una recuantización en formato GGUF de un modelo Qwen4 de 35.000 millones de parámetros con arquitectura MoE (35B totales, 3B activos), publicado por el usuario pi4e. Parte del modelo base SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, que a su vez es una versión "abliterated" (sin los mecanismos de rechazo del alignment original) del Qwen4-35B-A3B de Alibaba. Esta recuantización está pensada específicamente para el runtime ik_llama.cpp, una bifurcación optimizada para CPU de llama.cpp.

El interés de esta ficha reside en tres factores: el tamaño total (35B con solo 3B activos por token, lo que reduce el coste computacional en inferencia), la cuantización IQ4_KS aplicada a los expertos enrutados con pesos densos en Q8_0, y el uso de una imatrix específica para cargas agénticas. El resultado es un modelo de 20,4 GB en disco que puede ejecutarse en CPU con un consumo de memoria moderado, aunque a costa de perder los mecanismos de seguridad del modelo original.

La licencia declarada es Apache 2.0, lo que permite uso comercial, pero el carácter "abliterated" implica que las salvaguardas del alignment original han sido eliminadas deliberadamente. El autor advierte explícitamente de que la responsabilidad sobre el uso recae en el usuario. No se dispone de información sobre idiomas soportados, datos de entrenamiento ni benchmarks en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parámetros totales | 35.037.607.040 (35B) |
| Parámetros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_KS (expertos enrutados) + Q8_0 (pesos densos); formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (MoE): 35.000 millones de parámetros totales de los que aproximadamente 3.000 millones se activan por token. Esta configuración reduce el coste de inferencia respecto a un modelo denso del mismo tamaño, ya que solo una fracción de los expertos se computa en cada paso. La recuantización de pi4e aplica IQ4_KS a los expertos enrutados y Q8_0 a los pesos densos, una combinación que busca preservar la calidad de las capas densas (más sensibles a la cuantización agresiva) mientras comprime los expertos.

El proceso de cuantización utiliza la imatrix de Unsloth como referencia principal y, como alternativa, la "agentic imatrix" de ji-farthing, diseñada para cargas de trabajo agénticas. Los pesos MTP (multi-token prediction) y la tabla engram deben descargarse por separado, por ejemplo desde el repositorio de Unsloth. El modelo base es una versión "abliterated", lo que significa que se ha aplicado una técnica de eliminación de la dirección de rechazo en el espacio de activaciones, suprimiendo los comportamientos de negativa aprendidos durante el alignment. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional y de formato libre.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base Qwen4 soporta etiquetas think, aunque no se detalla en esta ficha).
- Generación de código y matemáticas (capacidad heredada del Qwen4 base, no verificada en esta recuantización).
- Soporte de tool calling y function calling (heredado del modelo base, no confirmado en la documentación).
- Capacidades agénticas: la imatrix alternativa está específicamente orientada a cargas agénticas, lo que sugiere un uso previsto en pipelines de agentes.
- Modo "uncensored": ausencia deliberada de rechazos de seguridad.
- Ejecución en CPU mediante ik_llama.cpp.
- Capacidades multilingües: no disponibles en la documentación.

## Casos de uso

- Inferencia en CPU sin GPU: el formato GGUF con IQ4_KS y el tamaño de 20,4 GB permiten ejecutar el modelo en servidores sin GPU, usando ik_llama.cpp con memoria RAM suficiente (aproximadamente 24-32 GB recomendados). Adecuado para entornos con restricciones de hardware.
- Investigación sobre alignment y seguridad: al ser un modelo abliterated, sirve para estudiar qué comportamientos se eliminan y cómo afecta la supresión de la dirección de rechazo a la calidad general y a la calibración del modelo.
- Generación de contenido sin filtros en entornos controlados: para aplicaciones de escritura creativa, guiones o generación de texto donde los rechazos del modelo original resultan un obstáculo, siempre con revisión humana posterior.
- Pipelines agénticos en local: la imatrix orientada a agentes sugiere un uso previsto en tareas de razonamiento multi-paso con tool calling, ejecutables en infraestructura propia sin depender de APIs externas.
- Prototipado y evaluación de MoE en CPU: útil para medir el rendimiento real de una arquitectura 35B-A3B cuantizada a 4 bits en hardware de consumo, comparando latencia y calidad frente a alternativas densas.
- Fine-tuning y experimentación: al estar en GGUF y ser Apache 2.0, puede servir como base para experimentos de destilación o evaluación comparativa, aunque el fine-tuning directo sobre GGUF requiere conversión previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 20,4 GB; para inferencia en CPU se recomiendan al menos 24-32 GB de RAM para acomodar el modelo, la tabla engram y los pesos MTP descargados por separado.
- GPU: no se especifican GPU recomendadas; el formato está orientado a ik_llama.cpp en CPU. Podría ejecutarse en GPU con llama.cpp si se dispone de al menos 20-24 GB de VRAM (RTX 3090, RTX 4090, A100, H100), aunque no es el caso de uso principal.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 (24 GB) si se carga completamente en VRAM, con margen ajustado.
- Despliegue: ik_llama.cpp (runtime principal), llama.cpp y potencialmente Ollama si acepta el formato GGUF con esta cuantización. No se menciona soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| pi4e/Qwen4-35B-A3B-abliterated-IK-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF (IQ4_KS + Q8_0) | Objeto de esta ficha; recuantización para ik_llama.cpp |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF (UD-Q8_K_XL) | Modelo base de esta recuantización; mayor tamaño |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF | Versión no abliterated; incluye imatrix y pesos MTP |
| ji-farthing/Qwen4-35B-A3B-Uncensored-ik-llama-GGUF | 35B | 3B | no disponible | no disponible | GGUF (ik_llama.cpp) | Alternativa uncensored con imatrix agéntica |

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido eliminados deliberadamente; puede generar contenido dañino, ofensivo o ilegal sin filtro. El autor declara que la responsabilidad de uso recae exclusivamente en el usuario.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad para esta recuantización; la cuantización IQ4_KS puede degradar ligeramente la precisión respecto al modelo en Q8.
- Idiomas: no se dispone de información sobre cobertura multilingüe; no asumir soporte más allá del inglés sin verificación.
- Contexto: no se ha especificado la longitud de contexto soportada; conviene verificar en el modelo base antes de usarlo en tareas de contexto largo.
- Dependencias externas: los pesos MTP y la tabla engram deben descargarse por separado; sin ellos, el modelo puede no funcionar correctamente en ik_llama.cpp.
- Licencia Apache 2.0: permite uso comercial, pero el carácter uncensored puede incumplir políticas de plataformas o normativas locales; revisar antes de desplegar en producción.
- Compatibilidad: el formato está optimizado para ik_llama.cpp; otros runtimes pueden no interpretar correctamente la combinación IQ4_KS + Q8_0.

## Enlaces

- Hugging Face: https://huggingface.co/pi4e/Qwen4-35B-A3B-abliterated-IK-GGUF
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio de Unsloth (imatrix y pesos MTP): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Imatrix agéntica de ji-farthing: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-Uncensored-ik-llama-GGUF
- ik_llama.cpp: no disponible en la información proporcionada
