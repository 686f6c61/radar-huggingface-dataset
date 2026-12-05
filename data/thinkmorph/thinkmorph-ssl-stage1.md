# ThinkMorph/ThinkMorph-SSL-Stage1

## Resumen

ThinkMorph-SSL-Stage1 es un ajuste fino (finetune) del modelo multimodal BAGEL-7B-MoT de ByteDance-Seed, desarrollado por el equipo ThinkMorph. Se trata de un checkpoint intermedio de la familia ThinkMorph-SSL, obtenido tras aplicar razonamiento autosupervisado (self-supervised) sobre el dataset Pretext-270K. Dado un par imagen-texto, el modelo genera una descripcion, produce una imagen restaurada y vuelve a describir el resultado, sin que haya preguntas ni respuestas supervisadas de por medio.

El modelo hereda la arquitectura Mixture-of-Transformers (MoT) de BAGEL-7B-MoT, con aproximadamente 7.000 millones de parametros totales y capacidad any-to-any (texto e imagen de entrada y salida). Este Stage1 es el punto de partida del modelo posterior ThinkMorph-SSL-Instruct, que anade la fase de instrucciones. Su interes radica en que demuestra una estrategia de escalado del razonamiento multimodal intercalado mediante tareas pretexto, sin necesidad de anotaciones manuales.

La relevancia actual del modelo es principalmente de investigacion: es un artefacto intermedio que documenta el proceso de entrenamiento autosupervisado de la familia ThinkMorph-SSL, publicado bajo licencia Apache 2.0 y con el mismo formato de pesos y codigo que BAGEL. No esta pensado como modelo de produccion, sino como base reproducible para estudiar el razonamiento multimodal intercalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), heredada de BAGEL-7B-MoT |
| Parametros totales | aproximadamente 7.000 millones (heredados de BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | mismo layout que BAGEL-7B-MoT (safetensors, segun el repositorio base); tamano del repo 29,5 GB |

## Arquitectura y entrenamiento

El modelo parte de BAGEL-7B-MoT, un transformer multimodal con arquitectura Mixture-of-Transformers que combina expertos para el procesamiento de texto y de imagen dentro de un mismo modelo any-to-any. ThinkMorph-SSL-Stage1 conserva exactamente el mismo layout de pesos y se carga con el codigo oficial de BAGEL, por lo que la arquitectura subyacente no se modifica respecto al modelo base.

El entrenamiento consiste en una fase de razonamiento autosupervisado sobre el dataset Pretext-270K: ante una imagen corrupta, el modelo aprende a describirla, generar la version restaurada y describir el resultado. No se utilizaron preguntas ni respuestas etiquetadas. La salida sigue el formato de etiquetas think, una imagen generada y de nuevo etiquetas think. Se empleo el mismo system prompt que el modelo posterior ThinkMorph-SSL-Instruct. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto descriptivo a partir de imagenes, incluyendo imagenes corruptas o degradadas.
- Generacion de imagenes (restauracion de la imagen de entrada).
- Razonamiento multimodal intercalado: texto, imagen y texto en una misma secuencia de salida.
- Descripcion de imagenes restauradas tras la generacion.
- Capacidad any-to-any heredada de BAGEL-7B-MoT (entrada y salida de texto e imagen).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del bucle describir-generar-describir.
- Capacidades multilingues: no disponibles.
- Modo thinking mediante etiquetas think en la salida.

## Casos de uso

- Investigacion sobre razonamiento multimodal autosupervisado: el checkpoint sirve para reproducir y estudiar la fase pretext del entrenamiento de ThinkMorph-SSL, comparando el comportamiento antes y despues de la fase de instrucciones.
- Restauracion de imagenes degradadas: dado un par imagen-texto con una imagen corrupta, el modelo genera una version restaurada y la describe, lo que permite evaluar pipelines de restauracion guiados por lenguaje.
- Generacion de datos sinteticos de entrenamiento: las descripciones y restauraciones producidas pueden emplearse como material para construir datasets de razonamiento multimodal intercalado.
- Punto de partida para ajuste fino: al compartir layout con BAGEL-7B-MoT, se puede continuar el entrenamiento con el codigo oficial de BAGEL para tareas especificas de vision-lenguaje.
- Analisis de robustez ante ruido visual: el modelo esta entrenado explicitamente con imagenes corruptas, por lo que es util para estudiar como un modelo multimodal describe y corrige entradas degradadas.
- Base para el desarrollo de ThinkMorph-SSL-Instruct: sirve como referencia para medir la ganancia que aporta la fase de instrucciones sobre la fase autosupervisada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 29,5 GB, lo que sugiere pesos en precision completa o media y requisitos de memoria en el rango de una GPU de 40-80 GB para inferencia sin cuantizar.
- GPU recomendadas: no disponible; por tamano del modelo base (7B) y del repositorio, serian necesarias GPUs de clase A100 o H100 para inferencia sin cuantizar.
- Cabe en GPU de consumo: no disponible; con cuantizacion a 8 o 4 bits podria ser viable en GPUs de 24 GB, pero no se confirma en la informacion disponible.
- Opciones de despliegue: el modelo se carga con el codigo oficial de BAGEL (github.com/ByteDance-Seed/Bagel); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThinkMorph-SSL-Stage1 | aproximadamente 7B | no disponible | Apache 2.0 | Hugging Face (124 descargas) | Checkpoint intermedio autosupervisado |
| BAGEL-7B-MoT (ByteDance-Seed) | aproximadamente 7B | no disponible | no disponible en la informacion | Hugging Face | Modelo base any-to-any |
| ThinkMorph-SSL-Instruct | aproximadamente 7B | no disponible | no disponible en la informacion | Hugging Face | Version posterior con fase de instrucciones |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion: fue entrenado sin preguntas ni respuestas, por lo que no esta optimizado para seguir instrucciones del usuario.
- Riesgo de alucinacion en las descripciones generadas, especialmente ante imagenes muy degradadas o ambiguas.
- No se documentan sesgos conocidos, pero al derivar de BAGEL-7B-MoT puede heredar los sesgos de su dataset de entrenamiento original.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo no esta disenado ni validado para produccion.
- El formato de salida esperado (etiquetas think, imagen generada, etiquetas think) requiere respetar el system prompt de entrenamiento; desviarse de el puede degradar los resultados.
- Dependencia del codigo oficial de BAGEL para la carga e inferencia; no hay soporte documentado en frameworks de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThinkMorph/ThinkMorph-SSL-Stage1
- Modelo base BAGEL-7B-MoT: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Dataset Pretext-270K: https://huggingface.co/datasets/ThinkMorph/Pretext-270K
- Modelo ThinkMorph-SSL-Instruct: https://huggingface.co/ThinkMorph/ThinkMorph-SSL-Instruct
- Paper (arXiv 2611.32183): https://arxiv.org/abs/2611.32183
- Codigo en GitHub: https://github.com/ThinkMorph/ThinkMorph-SSL
- Pagina del proyecto: https://thinkmorph.github.io/ssl/
- Codigo de BAGEL: https://github.com/ByteDance-Seed/Bagel
