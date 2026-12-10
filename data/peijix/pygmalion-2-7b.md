# peijix/pygmalion-2.7b

## Resumen

pygmalion-2.7b (republicado por el usuario peijix) es un modelo de lenguaje conversacional en ingles construido sobre la arquitectura GPT-Neo de EleutherAI, con 2.651.307.520 parametros. Se trata de un reempaquetado del fine-tune original de PygmalionAI de 2023, orientado a roleplay y dialogo multi-turno con personajes. El autor no ha reentrenado nada: los pesos son identicos bit a bit al original, y los cambios se limitan a la infraestructura de carga (formato safetensors, configuracion corregida, plantilla de chat y ajustes de generacion).

El modelo resuelve el problema de disponer de un checkpoint conversacional ligero y facil de cargar con la libreria transformers moderna, sin dependencias del formato pickle ni de configuraciones que degradaban el rendimiento (como `use_cache` desactivado o `task_specific_params` que forzaban salidas de 50 tokens). Es relevante para quienes quieran experimentar con personajes conversacionales en hardware modesto, ya que en fp16 ocupa unos 6 GB de VRAM.

La ventana de contexto es de 2048 tokens y solo soporta ingles. La licencia es CreativeML Open RAIL-M, con las restricciones de uso del parrafo 5 y el anexo A. El modelo incluye datos NSFW en su fine-tune original y no es apto para menores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only) |
| Parametros totales | 2.651.307.520 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | fp16 (pesos originales); bf16 en CPU; el autor no publica variantes GGUF ni cuantizaciones de 4/8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-Neo: 32 capas, tamano oculto de 2560 y 20 cabezas de atencion, con una ventana de contexto de 2048 tokens. Es un transformer decoder-only clasico, sin mecanismos de atencion lineal ni mezclas de expertos.

Segun la model card original, los pesos parten del modelo ConvoGPT `uft-2.7b` y se afinaron durante aproximadamente 48,5 millones de tokens (unas 5000 iteraciones) sobre 4 GPU A40 con DeepSpeed. El conjunto de datos consistia en 56 MB de dialogo, parte real y parte generado parcialmente por maquina. No se documentan fases de RLHF ni DPO. El reempaquetado de peijix no modifica los pesos: solo convierte el checkpoint a safetensors, reactiva `use_cache`, elimina `task_specific_params`, fija los tokens de fin y relleno a `<|endoftext|>`, anade una plantilla de chat y establece valores de muestreo por defecto.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de personaje mediante la plantilla `[CHARACTER]'s Persona: ... <START> You: ... [CHARACTER]: ...`.
- Roleplay e interpretacion de personajes con persona definida en el mensaje de sistema.
- Plantilla de chat integrada (`apply_chat_template`) con parametro `char_name` para nombrar al personaje.
- Parada controlada mediante `stop_strings=["\nYou:"]` para evitar que el modelo escriba el turno del usuario.
- Generacion de texto general en ingles (hereda las capacidades del GPT-Neo base y del fine-tune ConvoGPT).
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No soporta vision, audio ni otras modalidades.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado de chatbots de personaje: el modelo permite definir una persona en el mensaje de sistema y mantener una conversacion multi-turno dentro de los 2048 tokens de contexto, suficiente para sesiones de roleplay de extension moderada.
- Experimentacion academica con modelos conversacionales pequenos: su tamano de 2,7 mil millones de parametros y su licencia abierta lo hacen util para estudiar el comportamiento de fine-tunes de dialogo en entornos con recursos limitados.
- Generacion de dialogos para videojuegos o narrativa interactiva: la plantilla de chat y la parada en `\nYou:` facilitan la integracion en motores que alternan turnos entre jugador y personaje.
- Pruebas de alineacion y seguridad: al incluir datos NSFW, sirve como caso de estudio para evaluar filtros de contenido y estrategias de mitigacion en pipelines de produccion.
- Despliegue en hardware de consumo: con unos 6 GB de VRAM en fp16 cabe en GPU de gama media y permite ejecutar inferencia local sin infraestructura dedicada.
- Evaluacion comparativa de tecnicas de empaquetado: al ser un reempaquetado con correcciones de configuracion, es util para medir el impacto de `use_cache`, la plantilla de chat y los valores de muestreo sobre la calidad percibida.
- Educacion y divulgacion: sirve para demostrar el flujo completo de carga con transformers, aplicacion de plantilla de chat y generacion con parada por cadena en un modelo pequeno y facil de inspeccionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB en fp16 para inferencia.
- En CPU: funciona con `dtype=torch.bfloat16` sin `device_map`, requiriendo unos 6 GB de RAM.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el autor menciona A40 para el entrenamiento original (4 unidades), pero para inferencia basta una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM en fp16; en 6 GB justos puede requerir ajustes.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| peijix/pygmalion-2.7b | 2.651.307.520 | 2048 | creativeml-openrail-m | en | safetensors |
| PygmalionAI/pygmalion-2.7b (original) | 2.651.307.520 | 2048 | creativeml-openrail-m | en | pytorch_model.bin (pickle) |
| peijix/pygmalion-1.3b | no disponible | no disponible | no disponible | en | no disponible |
| peijix/pygmalion-350m | no disponible | no disponible | no disponible | en | no disponible |

El modelo original y este reempaquetado comparten pesos identicos; la diferencia esta en el formato (safetensors frente a pickle), la configuracion corregida y la plantilla de chat. Las variantes de 350M y 1.3B del mismo autor son alternativas de menor tamano, pero no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de GPT-Neo y de un dataset de dialogo parcialmente generado por maquina, puede reproducir sesgos de genero, raciales y culturales presentes en los datos.
- Riesgo de alucinacion: el modelo tiende a repetirse y a salirse del personaje en conversaciones largas, segun reconoce el propio autor.
- Limitaciones de contexto: la ventana de 2048 tokens limita la duracion de las conversaciones y la cantidad de ejemplos few-shot que se pueden incluir.
- Limitaciones de idioma: solo ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Contenido NSFW: el fine-tune original incluyo datos explicitos y el modelo puede generar contenido para adultos en determinadas situaciones; no es apto para menores.
- Restricciones de licencia: CreativeML Open RAIL-M impone las restricciones de uso del parrafo 5 y el anexo A; es responsabilidad del usuario revisarlas antes de un uso comercial.
- Caveat de produccion: es un modelo de 2023 con 2,7 mil millones de parametros; su calidad conversacional esta por debajo de modelos actuales del mismo orden de magnitud, por lo que no se recomienda como base para productos en produccion sin una evaluacion exhaustiva.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peijix/pygmalion-2.7b
- Modelo original: https://huggingface.co/PygmalionAI/pygmalion-2.7b
- Modelo base GPT-Neo 2.7B: https://huggingface.co/EleutherAI/gpt-neo-2.7B
- Variante 350M del mismo autor: https://huggingface.co/peijix/pygmalion-350m
- Variante 1.3B del mismo autor: https://huggingface.co/peijix/pygmalion-1.3b
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
