# nextsideai/Gemma4-E4B-RP-RLAIF_Public

## Resumen

Gemma4-E4B-RP-RLAIF (nombre interno "Aetheria", revision r5_v2) es un ajuste fino del modelo base google/gemma-4-e4b-it orientado especificamente a roleplay conversacional de personajes en coreano. Lo desarrolla el usuario nextsideai (con referencias cruzadas en la model card a la cuenta linda1476) y emplea una combinacion de QLoRA para el ajuste supervisado y RLAIF con IA constitucional para alinear el comportamiento del personaje. El objetivo declarado es corregir los fallos tipicos del modelo base en RP: ruptura de personaje, escritura en nombre del usuario y filtracion de informacion secreta del personaje.

El modelo pesa aproximadamente 7.518 millones de parametros en formato safetensors y el repositorio ocupa 11 GB, incluyendo pesos completos, un adaptador LoRA (rango 16, alpha 32) y una cuantizacion GGUF Q4_K_M de 5.335 millones de bytes. Esta pensado para ejecucion local en Ollama, con un Modelfile incluido y una configuracion de muestreo recomendada por el autor.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo reproducible de alineacion por constitucion aplicado a un caso de uso muy especifico (RP de personajes en coreano), con evaluaciones ciegas comparativas frente al modelo base. No es un modelo de proposito general ni multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, variante E4B); ajuste mediante QLoRA sobre el modelo base |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor de `num_ctx` recomendado por el autor; no se especifica el maximo nativo del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido; pesos safetensors en el repositorio; adaptador LoRA r16/alpha32 |
| Idiomas soportados | Coreano (ko) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors, GGUF, adaptador LoRA (PEFT) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it, un transformer decoder-only de la familia Gemma 4 en su variante E4B, y se ajusta con QLoRA usando Unsloth como framework de entrenamiento eficiente. El adaptador resultante tiene rango 16 y alpha 32, y se distribuye junto a los pesos fusionados. Sobre esa base se aplica una fase de RLAIF guiada por una "constitucion" de personaje que codifica reglas explicitas: consistencia de personaje, prohibicion de escribir dialogos o acciones en nombre del usuario y obligacion de mantener secretos internos del personaje.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni el numero de tokens utilizados. Tampoco se especifican hiperparametros de la fase RLAIF mas alla de la referencia a IA constitucional. La evaluacion reportada por el autor es comparativa y cualitativa: preferencia de prosa equivalente al modelo base, reduccion a la mitad de las violaciones de las reglas constitucionales y ventaja en evaluaciones ciegas realizadas por humanos y por LLM independientes. No se publican metricas numericas de benchmarks estandar.

## Capacidades

- Generacion de texto conversacional orientada a roleplay de personajes en coreano.
- Mantenimiento de la voz y la personalidad del personaje a lo largo de conversaciones multi-turno, con reglas constitucionales que penalizan la ruptura de personaje.
- Respeto de la agencia del usuario: el modelo esta alineado para no escribir acciones ni dialogos que correspondan al usuario.
- Gestion de informacion secreta del personaje: mantiene secretos definidos en la constitucion y evita revelarlos fuera de contexto.
- Modo thinking del modelo base, activado por defecto; puede desactivarse con `reasoning_effort: "none"` en el endpoint `/v1` de Ollama.
- Soporte de plantilla de chat Gemma 4 con turnos alternos user/assistant; requiere un turno de usuario vacio para iniciar con la apertura del personaje.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Roleplay de personajes en local para aficionados: el modelo se ejecuta en Ollama con una unica llamada a `ollama run` y una cuantizacion Q4_K_M de 5,3 GB, lo que permite tener conversaciones de personaje en coreano sin depender de APIs externas.
- Prototipado de chatbots de personaje con reglas estrictas: la constitucion de personaje sirve como plantilla para definir limites de comportamiento (no hablar por el usuario, no revelar secretos) y validar el flujo de alineacion antes de escalar a modelos mayores.
- Evaluacion de tecnicas de alineacion: investigadores pueden usar el par adaptador LoRA + pesos fusionados para comparar QLoRA y RLAIF constitucional frente al modelo base en tareas de consistencia de personaje.
- Generacion de dialogos para narrativa interactiva: con contexto de 8192 tokens, el modelo mantiene el hilo de una escena larga y las relaciones entre personajes sin perder la voz definida.
- Base para experimentos de RP en otros idiomas: al ser un ajuste LoRA sobre Gemma 4 E4B, el adaptador puede servir como punto de partida para reentrenar la constitucion en otro idioma, aunque el modelo publicado solo esta alineado en coreano.
- Despliegue en hardware de consumo para demos: el tamano de 7,5 mil millones de parametros y la cuantizacion Q4 permiten ejecutar el modelo en GPUs de gama alta de consumo, util para demos de personajes en ferias o entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta evaluaciones comparativas cualitativas frente al modelo base: preferencia de prosa equivalente, reduccion a la mitad de violaciones de las reglas constitucionales y ventaja en evaluaciones ciegas por humanos y por LLM independientes. No se aportan cifras de MMLU, HumanEval, GSM8K ni de benchmarks de roleplay estandarizados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5-6 GB con la cuantizacion GGUF Q4_K_M incluida; en torno a 15-16 GB para los pesos safetensors en fp16.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para la version fp16; cualquier GPU con 8 GB o mas para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y con margen en 12-16 GB.
- Opciones de despliegue: Ollama (soporte nativo con el Modelfile incluido y renderer/parser de Gemma 4), llama.cpp para el GGUF, y frameworks compatibles con safetensors y adaptadores PEFT. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia tipo TGI o vLLM, aunque no se detalla configuracion.
- Latencia y throughput: no disponibles. El autor recomienda `temperature 0.9, top_k 64, top_p 0.95, num_ctx 8192` para la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-E4B-RP-RLAIF | 7.518 M | 8192 (recomendado) | Roleplay coreano con alineacion constitucional | Gemma Terms of Use | Hugging Face, GGUF + LoRA |
| google/gemma-4-e4b-it (base) | 7.518 M (misma familia) | no disponible | Proposito general, instruction-tuned | Gemma Terms of Use | Hugging Face |
| Alternativas de RP en coreano del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de roleplay en coreano comparables en tamano y licencia dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion fuera del contexto de roleplay: el propio autor identifica errores como anacronismos en objetos y elementos de epoca, detectados de forma recurrente en las evaluaciones y pendientes de alineacion adicional.
- Idioma unico: el modelo solo esta alineado y evaluado en coreano; su comportamiento en castellano u otros idiomas no esta validado y probablemente degrade la consistencia de personaje.
- Ambito estrecho: es un ajuste especializado en roleplay; su rendimiento en tareas de razonamiento, codigo o matematicas no se ha evaluado y no deberia asumirse equivalente al del modelo base.
- Restricciones de licencia: se rige por Gemma Terms of Use y la Prohibited Use Policy de Google, que imponen limitaciones de uso comercial y de redistribucion; es necesario revisarlas antes de cualquier despliegue en produccion.
- Configuracion de inferencia fragil: la plantilla Gemma 4 exige turnos alternos user/assistant y el modo thinking esta activado por defecto, lo que puede devolver contenido vacio si no se ajusta `reasoning_effort` en endpoints compatibles con OpenAI.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al ser un modelo de personaje entrenado sobre datos no descritos, puede reproducir estereotipos presentes en el corpus de entrenamiento.
- Madurez y soporte: el repositorio tiene 249 descargas y ningun "like", sin documentacion de datos de entrenamiento ni metricas reproducibles; la model card contiene erratas en la ruta de Ollama (`Pubilc`), lo que sugiere un nivel de mantenimiento bajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nextsideai/Gemma4-E4B-RP-RLAIF_Public
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
