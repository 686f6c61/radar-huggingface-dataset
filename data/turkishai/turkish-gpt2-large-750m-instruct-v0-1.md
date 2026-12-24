# turkishai/turkish-gpt2-large-750m-instruct-v0.1

## Resumen

`turkish-gpt2-large-750m-instruct-v0.1` es un modelo de generacion de texto en turco desarrollado originalmente por el grupo YTU CE COSMOS y redistribuido en el repositorio `turkishai` como espejo de la comunidad. Parte del modelo base `ytu-ce-cosmos/turkish-gpt2-large` (familia GPT-2, ~774 millones de parametros) y se ha ajustado con instrucciones en turco para comportarse como asistente conversacional.

El problema que aborda es la escasez de modelos de instrucciones de calidad en turco: la mayoria de los LLM abiertos estan dominados por ingles y tienen un rendimiento pobre en turco. Este modelo ofrece una alternativa ligera (menos de 1.000 millones de parametros) y con licencia MIT, lo que permite ejecutarlo en hardware modesto y adaptarlo a aplicaciones locales.

Es relevante porque documenta un flujo de fine-tuning con LoRA sobre un GPT-2 entrenado especificamente para turco, con un paper asociado (arXiv:2404.17336) que describe la metodologia. No obstante, al tratarse de un modelo de ~750M de parametros con arquitectura GPT-2 clasica, sus capacidades de razonamiento, contexto y seguimiento de instrucciones son limitadas frente a modelos actuales de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 774.031.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (GPT-2 estandar: 1.024 tokens) |
| Tipos de cuantizacion | no disponible explicitamente; pesos en safetensors, cuantizable con herramientas estandar (GGUF/llama.cpp, bitsandbytes) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura GPT-2 decoder-only de ~774M de parametros, heredada de `ytu-ce-cosmos/turkish-gpt2-large`, un modelo preentrenado especificamente para turco. El ajuste de instrucciones se realizo con un dataset de 35.000 instrucciones en turco, de estructura tipo Alpaca, y mediante LoRA (Low-Rank Adaptation) con rango 256, `lora_alpha` 512 y `lora_dropout` 0,05, con `bias="none"` y `task_type="CAUSAL_LM"`.

El proceso de fine-tuning monitorizo la perdida e integro calculos de ROUGE como metrica de evaluacion. Se menciona tambien el uso de un modelo auxiliar para limpiar el dataset de entrenamiento, una tecnica para reducir ruido en los datos de instrucciones. El prompt de formato de conversacion empleado es `### Kullanıcı:\n{instruccion}\n### Asistan:\n`. No se especifica el numero de tokens de entrenamiento del preentrenamiento base ni si se empleo RLHF o DPO (no disponible).

## Capacidades

- Generacion de texto en turco en formato conversacional (instrucciones y respuestas).
- Seguimiento de instrucciones sencillas: explicaciones, listas, generacion de titulos y palabras clave, role-play basico.
- Capacidad de responder preguntas factuales y de opinion sobre temas generales en turco.
- Generacion de respuestas multi-frase en tareas de escritura creativa y tecnica basica.
- No dispone de modo de razonamiento explicito, tool calling, function calling ni capacidades de agentes multi-paso.
- No tiene vision, audio ni otras modalidades.
- Capacidad multilingue limitada: entrenado principalmente en turco, con probable degradacion en otros idiomas.

## Casos de uso

- Asistentes conversacionales en turco para aplicaciones locales: el modelo puede gestionar turnos de conversacion simples en turco con el chat template incluido, adecuado para chatbots de bajo coste en entornos sin GPU potente.
- Generacion de borradores y resumenes en turco: redaccion de parrafos descriptivos, explicaciones de conceptos o textos de apoyo para contenidos en turco.
- Generacion de titulos, palabras clave y listas: tareas auxiliares de SEO o catalogacion de contenidos en turco, donde el modelo ha sido expuesto en los ejemplos del widget.
- Prototipado educativo y experimentacion con fine-tuning: por su tamano reducido y licencia MIT, sirve como base para pruebas academicas de instruccion en turco o para aplicar tecnicas de ajuste adicional.
- Evaluacion comparativa de modelos turcos: referencia ligera para medir el efecto de distintos datasets o metodologias de alineacion en modelos de menos de 1.000 millones de parametros.
- Generacion de texto offline en dispositivos modestos: al caber en GPUs de consumo o incluso en CPU con cuantizacion, permite despliegues sin conexion para demos o aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el uso de calculos de ROUGE durante el entrenamiento, pero no reporta cifras concretas de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas. Existe un paper asociado (arXiv:2404.17336) que podria contener resultados, pero no se han incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-3 GB en FP16 (774M parametros), y por debajo de 1 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM; RTX 3060, RTX 4060 o superiores son suficientes con holgura. A100/H100 no son necesarias, pero pueden usarse para servir en lote.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 4 GB o mas; tambien puede ejecutarse en CPU con cuantizacion, con latencias mayores.
- Opciones de despliegue: transformers (Hugging Face), llama.cpp/GGUF tras conversion, Ollama tras conversion, y TGI con soporte de GPT-2. vLLM no soporta oficialmente GPT-2 clasico de forma nativa (no disponible confirmacion).
- Latencia y throughput estimados: no se han publicado datos concretos en la informacion disponible. Por el tamano del modelo, cabe esperar decenas de tokens por segundo en GPUs de consumo (estimacion no verificada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkish-gpt2-large-750m-instruct-v0.1 | 774M | no disponible (GPT-2: 1.024) | Turco | MIT | Hugging Face |
| ytu-ce-cosmos/turkish-gpt2-large (base, sin instrucciones) | ~774M | no disponible (GPT-2: 1.024) | Turco | no disponible en la informacion | Hugging Face |
| ytu-ce-cosmos/turkish-gpt2-large-750m-instruct-v0.1 (original) | 774M | no disponible | Turco | MIT | Hugging Face |
| Modelos de instrucciones multilingues de 1-3B (p. ej. Qwen, Llama variantes) | 1-3B | 4K-32K | Multilingue | varia | Hugging Face |

El modelo es esencialmente identico a la version original de `ytu-ce-cosmos`; el repositorio `turkishai` actua como espejo sin cambios de licencia. No se dispone de comparativas de rendimiento publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la model card advierte explicitamente de que los datos de entrenamiento (webs, libros y otras fuentes) pueden introducir sesgos; los usuarios deben usar el modelo de forma responsable.
- Riesgo de alucinacion: alto para un modelo de 774M de parametros; puede generar respuestas incorrectas con apariencia de veracidad, especialmente en preguntas factuales.
- Limitaciones de contexto: la ventana de contexto de GPT-2 clasico es corta (1.024 tokens; dato no explicitado en la model card), lo que limita conversaciones multi-turno largas y documentos extensos.
- Limitaciones de idioma: entrenado solo en turco; el rendimiento en otros idiomas sera pobre o inexistente.
- Restriccion de licencia: MIT permite uso comercial sin restricciones significativas, pero debe citarse el trabajo original de `ytu-ce-cosmos`.
- Caveat de produccion: al ser un modelo pequeno, no soporta tool calling, agentes ni razonamiento multi-paso; no es adecuado para tareas criticas sin validacion humana.
- El repositorio es un espejo de la comunidad; el mantenimiento y las actualizaciones dependen del repositorio original.

## Enlaces

- Repositorio del espejo: https://huggingface.co/turkishai/turkish-gpt2-large-750m-instruct-v0.1
- Repositorio original: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2-large-750m-instruct-v0.1
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2-large
- Paper asociado: https://arxiv.org/abs/2404.17336
