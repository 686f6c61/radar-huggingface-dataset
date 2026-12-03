# pranil00/ONIX-Mistral-Nemo-Instruct-2407-GGUF

## Resumen

ONIX-Mistral-Nemo-Instruct-2407-GGUF es una cuantización en formato GGUF (concretamente Q4_K_M) del modelo Mistral-Nemo-Instruct-2407 desarrollado originalmente por Mistral AI y NVIDIA. La publicación corre a cargo de pranil00 bajo la etiqueta "ONIX Community", que presenta el artefacto como una conversión verificada de tensores mediante llama.cpp, realizada en hardware Apple Silicon con Metal. El modelo base es un transformer denso de 12.247.782.400 parámetros (aproximadamente 12,2 mil millones), diseñado para generación de texto conversacional e instrucciones.

El interés de esta ficha radica en que ofrece el modelo Mistral-Nemo en un formato listo para inferencia local en hardware de consumo: el archivo Q4_K_M ocupa 6,96 GB, lo que lo hace viable en GPUs con 8-12 GB de VRAM o incluso en CPU con suficiente RAM. Al derivar de Mistral-Nemo-Instruct-2407, hereda la ventana de contexto larga y el soporte multilingüe del modelo original, aunque el autor no documenta estos extremos en la model card.

La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales según los términos de dicha licencia. No obstante, la información publicada por el autor es mínima: no se detallan idiomas, benchmarks ni composición del dataset, por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 (~12,2 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Mistral-Nemo-Instruct-2407 soporta 128.000 tokens, pero el autor no lo confirma para esta cuantizacion) |
| Tipos de cuantizacion | Q4_K_M (unico publicado en el repo) |
| Idiomas soportados | no disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Q4_K_M de 6,96 GB) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion Q4_K_M del modelo Mistral-Nemo-Instruct-2407, que a su vez es un transformer denso de aproximadamente 12,2 mil millones de parametros entrenado por Mistral AI en colaboracion con NVIDIA. La model card del repositorio no aporta detalles sobre la arquitectura interna del modelo base (número de capas, dimensiones de atención, uso de GQA, etc.), por lo que no se puede confirmar aquí si emplea atención con consultas agrupadas, RoPE u otras innovaciones del modelo original. Tampoco se documenta el proceso de entrenamiento: número de tokens, composición del dataset, fases de SFT, RLHF o DPO quedan fuera de la información publicada.

La única información técnica concreta sobre el proceso de esta publicación es que la conversión a GGUF se realizó con llama.cpp y que el autor la describe como "verificada auténtica" mediante conversión de tensores, ejecutada en Apple Silicon con Metal. No se especifica la versión de llama.cpp, el método de calibración de la cuantizacion ni si se comparó la perplejidad frente al modelo original. El tamaño del repositorio (7,5 GB) es coherente con un único archivo GGUF Q4_K_M de 6,96 GB más metadatos.

## Capacidades

- Generación de texto conversacional e instrucciones: el modelo base está afinado para seguir instrucciones y mantener diálogos multi-turno.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, aunque no se documentan resultados específicos en esta cuantizacion.
- Generación de código: el modelo base Mistral-Nemo-Instruct-2407 incluye entrenamiento en código, pero el autor no aporta detalles ni evaluaciones.
- Soporte multilingüe: el modelo base es multilingüe (incluye inglés, francés, español, alemán, italiano, portugués, entre otros), aunque la model card de esta cuantizacion no lista idiomas.
- Tool calling / function calling: no documentado en esta model card; el modelo base soporta plantillas de tool calling, pero no se confirma su preservación tras la cuantizacion.
- Modo thinking: no disponible.
- Visión: no disponible (el modelo base es solo texto).
- Audio: no disponible.

## Casos de uso

- Asistente conversacional local: desplegar el GGUF con Ollama o llama.cpp para un chatbot de escritorio que funcione sin conexión, aprovechando los 6,96 GB del archivo para caber en una GPU de consumo de 8 GB o en CPU con 16 GB de RAM.
- Generación de texto en entornos con recursos limitados: usar el modelo en portátiles o estaciones de trabajo sin GPU dedicada mediante llama.cpp en CPU, con velocidad de decodificación moderada pero suficiente para tareas por lotes.
- Prototipado rápido de aplicaciones de instrucciones: integrar el modelo en un pipeline de generación de texto con la API compatible de Ollama para validar prompts y flujos antes de migrar a una versión de mayor precisión.
- Procesamiento de documentos y resúmenes: emplear la ventana de contexto del modelo base (hasta 128k tokens según Mistral AI, aunque no confirmado aquí) para resumir contratos, informes o artículos largos en local.
- Educación y experimentación: servir como modelo de referencia para comparar el efecto de la cuantizacion Q4_K_M frente al modelo original en tareas de razonamiento y generación de código.
- Traducción y generación multilingüe: aprovechar las capacidades multilingües heredadas del modelo base para tareas de traducción o redacción en varios idiomas, siempre que se valide el comportamiento tras la cuantizacion.
- Automatización de correos y respuestas: generar borradores de correo o respuestas de atención al cliente en un servicio interno sin depender de APIs externas, gracias a la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para el archivo Q4_K_M (6,96 GB de pesos más overhead de contexto y KV cache). Con contexto largo, la VRAM necesaria aumenta de forma proporcional.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. En GPUs de 8 GB (RTX 3070, RTX 4060) puede caber con contexto corto, pero es ajustado.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM, y también en CPU con al menos 16 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-Mistral-Nemo-Instruct-2407-GGUF`), llama.cpp (`llama-cli -m Mistral-Nemo-Instruct-2407-Q4_K_M.gguf`), y cualquier runtime compatible con GGUF (LM Studio, text-generation-webui, koboldcpp). No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend. Como referencia orientativa, un modelo de 12B en Q4_K_M suele generar entre 20 y 60 tokens/s en GPUs de consumo modernas y entre 5 y 15 tokens/s en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-Mistral-Nemo-Instruct-2407-GGUF (este) | ~12,2 B | no disponible (base: 128k) | Apache 2.0 | GGUF Q4_K_M | Cuantizacion de Mistral-Nemo; 148 descargas, 0 likes |
| mistralai/Mistral-Nemo-Instruct-2407 | ~12,2 B | 128k tokens | Apache 2.0 | safetensors | Modelo original de Mistral AI y NVIDIA; referencia para comparar calidad |
| Mistral-7B-Instruct-v0.3 (GGUF) | ~7,2 B | 32k tokens | Apache 2.0 | GGUF | Alternativa mas ligera, menor calidad en tareas complejas |
| Llama-3.1-8B-Instruct (GGUF) | ~8 B | 128k tokens | Llama 3.1 Community License | GGUF | Alternativa popular con contexto largo, licencia con restricciones de uso |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; el modelo base puede reflejar sesgos presentes en sus datos de entrenamiento, no auditados en esta cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion Q4_K_M puede incrementar ligeramente la degradacion en tareas de razonamiento fino frente al modelo original, aunque no se aportan mediciones.
- Limitaciones de contexto: el autor no confirma la ventana de contexto efectiva tras la cuantizacion; el modelo base soporta 128k tokens, pero el uso de contexto muy largo en Q4_K_M aumenta la VRAM y puede degradar la calidad.
- Idiomas: no se listan idiomas soportados en esta model card; se asume el multilingüismo del modelo base, pero sin verificación.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias (llama.cpp) para produccion.
- Repositorio con muy poca traccion (148 descargas, 0 likes) y sin verificación independiente de la calidad de la cuantizacion; para producción se recomienda validar contra el modelo original o usar cuantizaciones de autores con más reputación.
- No se documenta soporte de tool calling ni de plantillas de chat específicas en el README, por lo que la integración en agentes requiere pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Mistral-Nemo-Instruct-2407-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- llama.cpp (herramienta de cuantizacion y runtime): https://github.com/ggerganov/llama.cpp
- Ollama (runtime alternativo): https://ollama.com
