# ngqtrung/M3OPD-Warmup-SFT-ImagePerception-9B

## Resumen

M3OPD-Warmup-SFT-ImagePerception-9B es un checkpoint intermedio del recetario M3OPD-Reasoner, un trabajo de investigacion publicado en arXiv que propone una receta abierta para el post-entrenamiento de modelos multimodales con razonamiento. Lo desarrolla Nguyen Quang Trung (junto con Hoang Phan, Shuo Sun, Longyin Zhang y AiTi Aw) y parte de Qwen3.5-9B, sobre el que aplica un ajuste fino supervisado (SFT) de parametros completos centrado en la percepcion de imagenes.

El modelo no es un producto final, sino una pieza de un pipeline: el SFT se realiza sobre la carpeta `image_perception` del dataset M3OPD-SFT-1.35M y sirve como punto de partida para un posterior GSPO (variante de RL) que genera el profesor de calentamiento de ese dominio. La receta principal del paper, segun el autor, prescinde de SFT; este checkpoint existe como comparativa y como base del profesor destilado.

Con 9.409.813.744 parametros, licencia Apache 2.0 y la misma arquitectura, tokenizer, processor y plantilla de chat que Qwen3.5-9B, se ejecuta donde lo hace el modelo base (Transformers, vLLM, SGLang). Su relevancia es fundamentalmente metodologica: documenta con transparencia un paso intermedio reproducible de un pipeline de destilacion on-policy multi-profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Qwen3.5-9B); pipeline image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 40960` (40.960 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; al ser compatible con Qwen3.5-9B se puede cuantizar con las herramientas habituales, aunque el autor no lo documenta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la de Qwen3.5-9B) |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5-9B, un transformer multimodal con capacidad image-text-to-text. El autor no detalla en la model card la composicion interna (numero de capas, dimension oculta, mecanismo de atencion ni encoder visual), por lo que esos datos deben consultarse en la model card del modelo base. El checkpoint conserva el tokenizer, el processor y la plantilla de chat nativos de Qwen3.5-9B.

El entrenamiento consiste en un SFT de parametros completos (full-parameter) sobre la particion `image_perception` del dataset M3OPD-SFT-1.35M, orientado especificamente a la percepcion de imagenes. Segun el autor, a partir de este checkpoint se aplica GSPO para obtener el profesor de calentamiento del dominio (M3OPD-Warmup-Teacher-*-9B). El entrenamiento y la evaluacion se realizan con la plantilla de chat nativa de Qwen3.5, modo thinking activado, sin system prompt y con una linea de formato de respuesta tras la pregunta (por ejemplo, `Put your final answer within \boxed{}.`). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO en este checkpoint concreto.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto y produce respuestas razonadas en modo thinking.
- Percepcion de imagenes: es la especialidad declarada del checkpoint, al haber sido entrenado sobre la particion `image_perception`.
- Razonamiento multi-paso: hereda del modelo base y del pipeline M3OPD-Reasoner la capacidad de generar cadenas de razonamiento antes de la respuesta final.
- Formato de respuesta controlado: admite instrucciones de formato como el encapsulado de la respuesta final en `\boxed{}`.
- Compatibilidad de ecosistema: funciona con Transformers, vLLM y SGLang sin adaptaciones, al compartir arquitectura y plantilla con Qwen3.5-9B.
- Tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente autonomo: no documentadas en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Vision, audio u otras modalidades: vision confirmada por el pipeline image-text-to-text; audio no disponible.

## Casos de uso

- Investigacion en post-entrenamiento multimodal: sirve como punto de partida reproducible para aplicar GSPO y generar el profesor de calentamiento del dominio de percepcion, tal como describe el recetario del paper.
- Reproduccion de experimentos: al estar publicados el dataset (M3OPD-SFT-1.35M), los datos de RL (M3OPD-RL-193K) y el codigo, permite replicar la comparativa SFT frente a la receta sin SFT.
- Descripcion y analisis de imagenes en pipelines de investigacion: el checkpoint esta especializado en percepcion visual, por lo que es adecuado para tareas de captioning detallado y respuesta a preguntas sobre imagenes en entornos de laboratorio.
- Destilacion on-policy: puede actuar como alumno o como base del profesor en experimentos de destilacion multi-profesor, que es el eje del paper.
- Evaluacion comparativa de recetas: util para medir el impacto del calentamiento SFT frente al entrenamiento directo con RL en tareas de razonamiento visual.
- Prototipado con vLLM: el autor documenta el despliegue con `vllm serve ... --max-model-len 40960`, lo que permite montar un endpoint compatible con la API de OpenAI para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 9.400 millones de parametros en safetensors ocupa unos 18,8 GB en precision de 16 bits, por lo que la inferencia en bf16/fp16 requiere del orden de 20 GB o mas, sin contar el cache KV para contextos largos (el ejemplo del autor usa hasta 40.960 tokens).
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en A100 (40/80 GB), H100, L40S y GPUs consumer de gama alta con 24 GB o mas en cuantizacion, aunque la cuantizacion no esta documentada.
- Cabe en GPU consumer: previsiblemente si en tarjetas de 24 GB (RTX 3090, RTX 4090) con cuantizacion, y ajustado en bf16; no confirmado por el autor.
- Opciones de despliegue: Transformers, vLLM (comando documentado) y SGLang. llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| M3OPD-Warmup-SFT-ImagePerception-9B | 9.409.813.744 | no disponible (ejemplo a 40.960) | Apache 2.0 | Checkpoint intermedio de investigacion, SFT de percepcion visual |
| Qwen3.5-9B (modelo base) | no disponible en la informacion | no disponible | Apache 2.0 | Modelo generalista multimodal del que hereda arquitectura y plantilla |
| Otros checkpoints M3OPD-Reasoner (profesores de calentamiento) | no disponible | no disponible | Apache 2.0 (segun recetario) | Derivados de este checkpoint via GSPO |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion, no un modelo final afinado para produccion; el autor lo presenta como comparativa dentro de una receta.
- La especializacion en percepcion de imagenes puede degradar el rendimiento en tareas generales de texto respecto al modelo base.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- Los idiomas soportados no estan declarados; el comportamiento multilingue es incierto.
- La longitud de contexto no esta declarada formalmente; el valor de 40.960 tokens proviene solo del ejemplo de despliegue con vLLM.
- No hay informacion sobre tool calling ni uso como agente, lo que limita su adopcion en pipelines de automatizacion.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-9B conviene revisar las condiciones del modelo base.
- Con 64 descargas y 0 likes en el momento de la consulta, la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Warmup-SFT-ImagePerception-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Coleccion M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
