# snow884/forbidden-peach-the-poet

## Resumen

`forbidden-peach-the-poet` es un adaptador LoRA de personaje ("Character LoRA") para el modelo de generacion de video texto-a-video Wan 2.2 T2V A14B, desarrollado por Wan-AI (Alibaba). Lo publica el usuario `snow884` y esta entrenado sobre el personaje "The Poet" del universo narrativo Forbidden Peach, un proyecto de ficcion interactiva alojado en forbiddenpeach.adamland.net.

El adaptador no es un modelo independiente: se aplica sobre el modelo base Wan2.2-T2V-A14B y permite generar clips de video con la apariencia del personaje cuando se incluye la palabra activadora `fpchr1thepoet` en el prompt. El repositorio incluye los ficheros de los dos expertos de Wan 2.2 (low-noise y high-noise), un retrato del personaje y el video fuente utilizado para el entrenamiento.

Su relevancia es acotada: se trata de un LoRA de nicho para un personaje concreto, con 0 descargas y 0 likes en el momento de la consulta, y sin documentacion tecnica sobre hiperparametros de entrenamiento, dataset o resultados de evaluacion. Resulta util unicamente para quien quiera reproducir ese personaje concreto en flujos de generacion de video con Wan 2.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan2.2-T2V-A14B, un modelo de difusion texto-a-video con arquitectura Mixture-of-Experts (dos expertos: high-noise y low-noise) |
| Parametros totales | No disponible (el LoRA ocupa 0,3 GB en disco; el modelo base Wan2.2-T2V-A14B tiene 14B por experto segun su denominacion, no confirmado en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica en el sentido de LLM; es un modelo de difusion de video) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible (ficheros de adaptador LoRA para Wan 2.2; el formato exacto no se especifica) |

## Arquitectura y entrenamiento

El modelo es un LoRA de personaje entrenado sobre Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de Wan-AI con dos expertos de ruido (low-noise y high-noise). El repositorio contiene los ficheros correspondientes a ambos expertos, lo que indica que el adaptador se aplica por separado en cada etapa del proceso de difusion.

No se dispone de informacion sobre el numero de pasos de entrenamiento, el tamano del dataset, la resolucion o duracion de los clips de entrenamiento, el rango del LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas como regularizacion o data augmentation. La model card unicamente indica que el personaje pertenece a Forbidden Peach y enlaza a la pagina del LoRA en esa plataforma, ademas de incluir un retrato y el video fuente en el repositorio.

## Capacidades

- Generacion de video texto-a-video con el personaje "The Poet" cuando se incluye la palabra activadora `fpchr1thepoet` en el prompt.
- Compatibilidad con el flujo de inferencia de Wan 2.2 T2V A14B, incluyendo sus dos expertos de ruido.
- Aplicacion como adaptador LoRA, lo que permite combinarlo con el modelo base sin modificar sus pesos originales.
- No se documentan capacidades de generacion de texto, codigo, razonamiento, tool calling, agentes, vision, audio ni multilingueismo, ya que el modelo base es un generador de video y no un LLM.

## Casos de uso

- Generacion de clips de personaje para ficcion interactiva: el LoRA permite producir videos del personaje "The Poet" dentro del universo Forbidden Peach, manteniendo coherencia visual entre escenas mediante la palabra activadora `fpchr1thepoet`.
- Prototipado de narrativa visual: creadores que trabajen en la plataforma Forbidden Peach pueden generar escenas de video del personaje para integrarlas en historias ramificadas o contenido transmedia.
- Pruebas de consistencia de personaje: al ser un LoRA de personaje, sirve para evaluar hasta que punto Wan 2.2 retiene la identidad visual del personaje en distintos prompts y condiciones de iluminacion o encuadre.
- Investigacion sobre LoRA en modelos de difusion de video: el repositorio incluye el video fuente y un retrato, lo que lo convierte en un caso de estudio para analizar como se transfiere un personaje de un video de referencia a un adaptador de bajo rango en un modelo MoE de dos expertos.
- Reproduccion de resultados: al publicar los ficheros de ambos expertos, otros usuarios pueden reproducir la generacion del personaje sin reentrenar, siempre que dispongan de Wan2.2-T2V-A14B y del entorno de inferencia adecuado.
- Base para adaptadores derivados: el LoRA puede servir como punto de partida para entrenar variantes del personaje (distintas expresiones, vestuario o escenarios) mediante fine-tuning adicional sobre el adaptador existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Wan2.2-T2V-A14B, no del LoRA (que ocupa 0,3 GB en disco).
- GPU recomendadas: no disponible. La generacion de video con un modelo de 14B por experto requiere habitualmente GPU de datacenter (A100, H100) o GPUs de gama alta con suficiente VRAM, pero no se confirma en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El LoRA esta disenado para el flujo de inferencia de Wan 2.2; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no aplicables directamente a un modelo de difusion de video).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| snow884/forbidden-peach-the-poet | LoRA de personaje sobre Wan2.2-T2V-A14B | No disponible (0,3 GB en disco) | No aplica | No disponible | other | Hugging Face, 0 descargas, 0 likes |
| Wan2.2-T2V-A14B (modelo base) | Modelo de difusion texto-a-video MoE | 14B por experto (segun denominacion) | No aplica | No disponible | No disponible en la informacion | Hugging Face (Wan-AI) |
| Otros LoRA de personaje para Wan 2.2 | Adaptadores LoRA | No disponible | No aplica | No disponible | Variable | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas. La unica comparacion posible es con el modelo base Wan2.2-T2V-A14B, del que este repositorio es un adaptador complementario, no un sustituto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documenta nada sobre sesgos del adaptador ni del modelo base.
- Riesgo de alucinacion: no aplica en el sentido habitual de LLM, pero al ser un modelo generativo de video puede producir artefactos visuales, incoherencias temporales o derivas de identidad del personaje fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no disponible. La palabra activadora `fpchr1thepoet` es el unico mecanismo documentado para invocar al personaje.
- Restricciones de licencia: la licencia figura como "other", lo que implica que las condiciones de uso comercial no estan claramente definidas en la informacion proporcionada y deben consultarse en el repositorio o en la plataforma Forbidden Peach antes de cualquier uso en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no incluye documentacion de hiperparametros de entrenamiento ni evaluacion de calidad, y depende completamente de Wan2.2-T2V-A14B. No es apto para produccion sin una validacion previa exhaustiva de la calidad y coherencia del personaje generado.
- El contenido esta vinculado al universo Forbidden Peach, por lo que su uso fuera de ese contexto puede no ser relevante ni estar permitido por los terminos de la plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snow884/forbidden-peach-the-poet
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/10250ba4-b131-4376-bbc7-d93a1ee59b84
- Pagina del personaje "Lady of the Tombstone": https://forbiddenpeach.adamland.net/browse/v/557c2154-3ab8-4d3b-88b7-12877659e64a
