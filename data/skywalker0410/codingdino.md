# Skywalker0410/CodingDINO

## Resumen

CodingDINO es un modelo vision-lenguaje de 27.781 millones de parametros desarrollado por Skywalker0410 (Qize Yu y colaboradores) que aprende a representar imagenes y videos como programas ejecutables. Parte del modelo base Qwen/Qwen3.8-27B y se entrena mediante aprendizaje por refuerzo agentico para generar codigo que, al renderizarse, reproduce el objetivo visual original. La innovacion central extiende el principio de consistencia de DINO a reconstruccion 2D y 3D: el modelo compara cada objetivo con lo que su propio codigo renderiza en el mismo punto de vista o marca temporal.

El checkpoint soporta dos modos de inferencia. CodingDINO-Single escribe un programa en una sola pasada sin retroalimentacion de renderizado, mientras que el modo interactivo permite inspeccionar vistas renderizadas y diagnosticos de ejecucion para revisar el codigo. Segun la model card, el modelo interactivo ocupa el primer puesto en 10 de las 12 metricas principales evaluadas en seis benchmarks, y el primer borrador conserva el 85,4% de la calidad multi-turno.

Es relevante porque convierte percepcion visual en codigo explicito y editable: la geometria, el layout y el movimiento quedan parametrizados en el programa resultante, lo que facilita su inspeccion, modificacion y reutilizacion en pipelines de generacion de interfaces, graficos y escenas 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder de anchura 1.152 + backbone de lenguaje de 64 capas y anchura 5.120 con capas gated delta-rule y atencion causal (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (con licencia del modelo base y atribuciones adjuntas) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

CodingDINO parte de Qwen3.8-27B. El encoder de vision tiene anchura 1.152 y alimenta un backbone de lenguaje de 64 capas con anchura 5.120 que combina capas gated delta-rule con atencion causal. El checkpoint liberado corresponde al paso 65 de RL y se carga con `Qwen3_5ForConditionalGeneration` en Transformers.

El ajuste supervisado utiliza trayectorias de DeepSeek-V4.1-Flash cuyos programas finales superan comprobaciones de ejecucion y renderizado. Durante el aprendizaje por refuerzo multi-turno se emplea Group Relative Policy Optimization (GRPO), comparando los intentos del propio modelo sobre la misma tarea. Las entregas invalidas reciben recompensa cero. Para programas validos, encoders congelados DINOv2-L y DINOv3-L/16 miden la similitud entre el render final y el objetivo. En Three.js y Blender la recompensa tambien compara mapas de profundidad relativa estimados por Depth Anything V2 Small. En video se toma la puntuacion media sobre las marcas temporales correspondientes.

## Capacidades

- Generacion de codigo a partir de imagenes: una captura puede convertirse en HTML, un diagrama en SVG y la imagen de un objeto en un script de Blender.
- Generacion de codigo a partir de video, con reproduccion de movimiento y geometria a lo largo del tiempo.
- Razonamiento visual multi-turno: inspeccion de vistas renderizadas y diagnosticos de ejecucion para revisar el codigo generado.
- Modo de una sola pasada (CodingDINO-Single) sin retroalimentacion de renderizado.
- Aprendizaje por refuerzo agentico aplicado a la generacion de programas.
- Capacidades conversacionales segun los tags del modelo.
- Soporte multilingue limitado a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Conversion de maquetas a HTML/CSS: a partir de una captura de interfaz, el modelo genera el marcado y los estilos correspondientes; el modo interactivo permite iterar comparando el render con la imagen original.
- Generacion de diagramas SVG: un esquema dibujado a mano o una captura de un grafico puede transformarse en SVG editable y escalable, util para documentacion tecnica.
- Reconstruccion de escenas 3D en Blender: una imagen de un objeto se convierte en un script de Blender con geometria y parametros explicitos, lo que permite ajustar propiedades como el numero de petalos de una rosa mediante un unico parametro.
- Reproduccion de animaciones desde video: el modelo genera programas que reproducen el movimiento observado, evaluando la similitud por marcas temporales, adecuado para prototipado de animaciones y graficos web.
- Prototipado rapido de interfaces: equipos de diseno pueden pasar de una referencia visual a codigo funcional en una sola peticion con CodingDINO-Single, reduciendo el trabajo manual de transliteracion.
- Automatizacion de pipelines de graficos Three.js: integracion en flujos que necesitan escenas web 3D generadas a partir de referencias visuales, con la recompensa de profundidad relativa como criterio de calidad.
- Evaluacion y correccion automatica de codigo visual: el bucle de inspeccion de renders y diagnosticos permite usar el modelo como agente que detecta y corrige errores de ejecucion en el codigo generado.

## Benchmarks y rendimiento

La model card indica que, en seis benchmarks, el modelo interactivo ocupa el primer puesto en 10 de las 12 metricas principales, y que el primer borrador conserva el 85,4% de la calidad multi-turno (media del cociente entre puntuacion de una pasada y multi-turno sobre las 12 metricas). No se han publicado los valores numericos por benchmark en la informacion disponible, por lo que no se presenta tabla comparativa de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27.781 millones de parametros, en FP16 se requiere aproximadamente 55,6 GB solo para pesos, coincidiendo con el tamano del repo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, se necesitarian GPU de clase A100/H100 para FP16 sin cuantizar.
- Cabe en GPU de consumo: no disponible; probablemente solo con cuantizacion agresiva, aunque el modelo no documenta formatos de cuantizacion.
- Opciones de despliegue: Transformers con `Qwen3_5ForConditionalGeneration`; otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodingDINO | 27,78 B | no disponible | Imagen/video a codigo con RL agentico | apache-2.0 | Hugging Face, ModelScope, demo |
| Qwen/Qwen3.8-27B (base) | 27 B (aprox.) | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash | no disponible | no disponible | Generacion de trayectorias usadas en SFT | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y chino; no se documenta soporte de castellano.
- Riesgo de alucinacion en la generacion de codigo: los programas pueden no ejecutarse o no renderizar correctamente; el modo interactivo mitiga parcialmente este problema mediante diagnostico y revision.
- La recompensa se basa en encoders DINO y Depth Anything V2 Small, lo que puede no capturar todos los aspectos de fidelidad visual.
- La licencia apache-2.0 convive con la licencia del modelo base y atribuciones adicionales que deben respetarse en uso comercial.
- No se documentan tipos de cuantizacion ni opciones de despliegue optimizadas, lo que dificulta el uso en hardware de consumo.
- El checkpoint corresponde al paso 65 de RL; no se detalla la estabilidad del entrenamiento ni el numero total de pasos previstos.
- No se especifica la longitud de contexto, lo que limita la planificacion de cargas con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Skywalker0410/CodingDINO
- ModelScope: https://www.modelscope.ai/models/Skywalker0410/CodingDINO
- Demo online: https://huggingface.co/spaces/hugging-apps/codingdino
- Project page: https://skywalker-yqz.github.io/CodingDINO/
- GitHub: https://github.com/Skywalker-yqz/CodingDINO
- Paper arXiv: https://arxiv.org/abs/2611.40817
- PDF: https://arxiv.org/pdf/2611.40817
- Hugging Face Papers: https://huggingface.co/papers/2611.40817
- Evaluation logs: https://huggingface.co/Skywalker0410/CodingDINO-evallog
- Evaluation logs en ModelScope: https://www.modelscope.ai/models/Skywalker0410/CodingDINO-evallog
