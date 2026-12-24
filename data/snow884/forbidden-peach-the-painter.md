# snow884/forbidden-peach-the-painter

## Resumen

Forbidden Peach The Painter es un adaptador LoRA de personaje para el modelo de generacion de video texto-a-video Wan-AI/Wan2.2-T2V-A14B, publicado por el usuario snow884 en Hugging Face. No es un modelo de lenguaje, sino un ajuste fino de bajo rango que ensena al modelo base a mantener de forma consistente la identidad de un personaje concreto: un pintor demacrado de pelo blanco, ojos hundidos y bata negra manchada de pintura.

El LoRA se entreno sobre la plataforma Forbidden Peach para el cortometraje "From Beauty to Rot", e incluye junto a los pesos un conjunto de prompts de referencia, imagenes fijas de entrenamiento y flujos de trabajo de ComfyUI en formato JSON para reproducir la generacion del retrato, las stills, los clips de escena y la narracion. El repositorio ocupa 0,6 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada: sirve como ejemplo de flujo completo de creacion de personaje con LoRA sobre un modelo de video de 14B, pero su uso esta restringido al modelo base Wan2.2-T2V-A14B y no aporta capacidades de lenguaje, razonamiento ni codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B |
| Parametros totales | No disponible (el adaptador no declara numero de parametros; repo de 0,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los prompts de la model card estan en ingles) |
| Licencia | other |
| Formato de pesos | No especificado; el repo contiene pesos del adaptador, imagenes PNG, videos MP4 y flujos ComfyUI en JSON |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de personaje sobre Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de 14.000 millones de parametros de Wan-AI. La model card no detalla el rango del LoRA, las capas objetivo, la tasa de aprendizaje ni el numero de pasos o de imagenes de entrenamiento.

La informacion disponible indica que el entrenamiento se realizo en Forbidden Peach para el proyecto "From Beauty to Rot", con un prompt de personaje fijo que describe al pintor y varios prompts de stills de entrenamiento que insisten en preservar identidad, rasgos faciales, pelo, proporciones, colores y vestuario a partir de una imagen de referencia. Los flujos de ComfyUI publicados (generacion de retrato, edicion de stills del dataset, texto-a-video con LightX2V y LoRA, y TTS) documentan el pipeline empleado, pero no se aportan hiperparametros de entrenamiento.

## Capacidades

- Generacion de video texto-a-video condicionada por el LoRA, heredando las capacidades de Wan2.2-T2V-A14B.
- Consistencia de identidad de un personaje concreto en distintos planos, encuadres y angulos (plano medio frontal y perfil derecho documentados).
- Edicion de stills de referencia para construir el dataset de personaje.
- Generacion de retratos fotorrealistas del personaje con fondo negro plano.
- Integracion en ComfyUI mediante los flujos JSON incluidos (incluido un grafo de TTS para narracion).
- No se documentan capacidades de lenguaje, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingueismo.

## Casos de uso

- Creacion de personajes consistentes para cortometrajes: el LoRA impone un prompt de personaje y mantiene la identidad entre planos, lo que permite encadenar clips de escena con el mismo protagonista.
- Series o episodios con un personaje recurrente: los prompts de stills incluidos insisten en preservar rasgos, pelo, proporciones y vestuario, utiles para generar una biblioteca de planos coherente.
- Ilustracion de guiones con estetica gótica: el texto de ejemplo describe una narrativa de terror romantico, adecuado para previsualizar escenas antes de produccion.
- Generacion de retratos de referencia para hojas de personaje: el repo incluye una imagen de retrato y el grafo que la produce.
- Reproducibilidad de pipelines de produccion: los flujos ComfyUI en JSON permiten repetir la generacion de retrato, stills, clips y narracion.
- Prototipado de video generativo en estudios pequenos: al partir de un check de 14B con un LoRA ligero, se puede iterar sobre la apariencia del personaje sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Depende del modelo base Wan2.2-T2V-A14B, no del adaptador, cuyo peso en disco ronda 0,6 GB.
- GPU recomendadas: no disponibles en la informacion.
- Cabe en GPU de consumo: no disponible; el modelo base de 14B de parametros para video sugiere requisitos elevados, pero no se confirma en la informacion.
- Opciones de despliegue: ComfyUI, con los flujos JSON incluidos; tambien es posible usarlo en el ecosistema Wan si se carga como adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| snow884/forbidden-peach-the-painter | LoRA de personaje sobre Wan2.2-T2V-A14B | No disponible (repo 0,6 GB) | No disponible | No disponible | other | Hugging Face, 0 descargas |
| Wan-AI/Wan2.2-T2V-A14B | Modelo base texto-a-video | 14B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros LoRA de personaje sobre Wan | Adaptadores de bajo rango | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen alternativas comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan los terminos; hay que revisarlos antes de cualquier uso comercial.
- Es un adaptador especifico de un personaje: fuera de ese personaje no aporta valor y puede degradar la generacion si se combina mal con el modelo base.
- Depende estrictamente de Wan-AI/Wan2.2-T2V-A14B; no es portable a otros modelos.
- Cero descargas y cero likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- La model card esta en ingles y no documenta sesgos, riesgos de alucinacion ni limites de contexto o idioma.
- El contenido tematico de los ejemplos es gótico y de terror; conviene revisar politicas de contenido antes de publicar resultados.
- No se especifica el formato de pesos ni parametros de entrenamiento, lo que dificulta su auditoria y reproduccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snow884/forbidden-peach-the-painter
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
- Video "From Beauty to Rot": https://forbiddenpeach.adamland.net/browse/v/0f2f07f9-38dd-4221-996a-acb9a29722e6
- Flujo de retrato: https://huggingface.co/snow884/forbidden-peach-the-painter/resolve/main/workflows/i_gen.json
- Flujo de stills de entrenamiento: https://huggingface.co/snow884/forbidden-peach-the-painter/resolve/main/workflows/char_dataset_edit.json
- Flujo de clip de escena: https://huggingface.co/snow884/forbidden-peach-the-painter/resolve/main/workflows/wan2_2_t2v_lightx2v_lora_distorch.json
- Flujo de narracion TTS: https://huggingface.co/snow884/forbidden-peach-the-painter/resolve/main/workflows/tts_audio.json
- Video de origen: https://huggingface.co/snow884/forbidden-peach-the-painter/resolve/main/from-beauty-to-rot.mp4
