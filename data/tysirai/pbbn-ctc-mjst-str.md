# tysirai/PBBN-CTC-MJST-STR

## Resumen

PBBN-CTC-MJST-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por TysirAI bajo el identificador `tysirai/PBBN-CTC-MJST-STR`. Se trata de un modelo de vision por computador que recibe una imagen y devuelve la cadena de texto que contiene, mediante una arquitectura basada en una red convolucional espacio-temporal (CNN) con bloques Pyramid Bottleneck (PBBN) y una cabeza CTC para la decodificacion de secuencias. El modelo es extremadamente compacto: 2.140.773 parametros en total, lo que lo situa en la categoria de modelos ligeros desplegables en hardware modesto.

El modelo se entrena desde cero sobre dos conjuntos de datos sinteticos de texto en escena: MJSynth-STR y SynthText-STR, ambos versionados por el propio autor. La relevancia actual del modelo es acotada: se trata de una publicacion de investigacion con cero descargas y cero likes en el momento de la consulta, orientada a validar una receta de entrenamiento concreta (300.000 pasos, batch 192, una unica NVIDIA L4) y a servir como referencia de fidelidad para futuras versiones de TysirAI.

La innovacion principal es el uso de la arquitectura PBBN, originalmente disenada para deteccion de parpadeo ocular (Bekhouche et al., 2022), aplicada por primera vez a reconocimiento de texto. El modelo se distribuye como un "hosted model" del ecosistema TysirAI, con pesos en formato safetensors y licencia Apache-2.0 para codigo y pesos, aunque los datos de entrenamiento incluyen SynthText, cuyos terminos restringen el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN espacio-temporal con Pyramid Bottleneck Blocks (PBBN) + cabeza CTC |
| Parametros totales | 2.140.773 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (reconocimiento de texto, sin idioma declarado) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento con restricciones (SynthText: solo investigacion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una red neuronal convolucional espacio-temporal (spatiotemporal CNN) con bloques Pyramid Bottleneck (PBBN), una arquitectura propuesta originalmente por Bekhouche et al. en 2022 para deteccion de parpadeo ocular. En esta publicacion, TysirAI reutiliza ese backbone para reconocimiento de texto en escena, un uso que el autor declara como nuevo. La salida de la CNN se decodifica mediante Connectionist Temporal Classification (CTC), lo que permite alinear secuencias de caracteres sin necesidad de segmentacion explicita por caracter.

El entrenamiento se realizo desde cero con la receta `src/tysirai/packs/str/recipes/pbbn-ctc-mjst-v1.yaml`, durante 300.000 pasos con batch de 192 sobre una unica GPU NVIDIA L4. Los datos de entrenamiento son MJSynth-STR (train) y SynthText-STR (train), ambos conjuntos sinteticos versionados por el autor. No se documenta en la informacion disponible el numero total de tokens ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO (no aplicables en un modelo de reconocimiento de texto).

## Capacidades

- Reconocimiento de texto en escena (STR): recibe una imagen y devuelve la cadena de texto contenida en ella, mediante decodificacion CTC.
- Entrada de tipo imagen, salida de tipo texto (`text:labels`), segun la interfaz declarada en la model card.
- Integracion con el ecosistema TysirAI mediante `tysirai.load("hf://tysirai/PBBN-CTC-MJST-STR@v1")`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues explicitas; el modelo no declara idiomas soportados.
- No se documentan capacidades especiales como vision general, audio o modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede extraer texto de imagenes de documentos con texto impreso, aprovechando su cabeza CTC para producir cadenas de caracteres directamente desde la imagen. Adecuado por su bajo coste computacional (2,1 M de parametros).
- Reconocimiento de matriculas o rotulos en imagenes: util para tareas de STR acotado donde el texto aparece en escena controlada, aunque la precision reportada en benchmarks dificiles (17,3 de media en Union14M-Benchmark) limita su uso en produccion critica.
- Preprocesado en pipelines de OCR: puede actuar como primer paso de reconocimiento sobre recortes de texto, integrado en un pipeline mayor que combine deteccion y reconocimiento.
- Prototipado e investigacion en STR: sirve como baseline ligero para comparar recetas de entrenamiento o arquitecturas en experimentos academicos, dado su tamano reducido y su receta reproducible.
- Validacion de fidelidad en el ecosistema TysirAI: el conjunto de fidelidad incluido (16 palabras renderizadas, 8 limpias y 8 endurecidas) permite verificar que futuras versiones de TysirAI cargan y ejecutan estos pesos sin cambios.
- Despliegue en dispositivos con recursos limitados: con 2,1 M de parametros, es candidato a inferencia en CPU o GPUs de gama baja para tareas de reconocimiento de texto acotadas.
- Extraccion de texto en imagenes sinteticas de investigacion: adecuado para experimentos sobre MJSynth o SynthText, los mismos dominios de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor en `str/benchmark@v1` (2,1 M de parametros):

| Benchmark | Resultado |
|---|---|
| Classic average | 51,6 |
| Harder average | 37,5 |
| Union14M-Benchmark average | 17,3 |

No se han publicado en la informacion disponible resultados desglosados por dataset ni comparaciones directas con otros modelos. Los valores corresponden a exactitud de palabra (word accuracy) segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB dada la carga de 2,1 M de parametros (los pesos en safetensors ocupan del orden de decenas de MB en fp32, menos en fp16).
- GPU recomendadas: cualquier GPU moderna; el autor entreno con una unica NVIDIA L4, lo que sugiere que GPUs de gama media como T4, L4 o RTX 3060 son suficientes.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: el modelo se carga mediante la libreria `tysirai` (`tysirai.load(...)`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de reconocimiento de texto en escena, y no se dispone de datos verificables de alternativas comparables en el mismo rango de parametros y misma tarea dentro de la informacion consultada.

## Limitaciones y advertencias

- Precision limitada en escenarios dificiles: la exactitud media en Union14M-Benchmark es de 17,3, lo que indica un rendimiento bajo en texto en escena complejo; no es adecuado para produccion critica sin validacion adicional.
- Restricciones de licencia en datos de entrenamiento: SynthText se distribuye bajo VGG Terms of Access, dataset group 2, que restringe el uso a investigacion y prohibe el uso comercial. Aunque los pesos se publican como Apache-2.0, el autor advierte de que se deben comprobar los terminos de los datos de entrenamiento antes de cualquier uso comercial.
- MJSynth tiene licencia desconocida ("unknown"), lo que anade incertidumbre juridica al uso comercial.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos de lenguaje, pero si existe riesgo de errores de reconocimiento (caracteres mal transcritos) en imagenes con ruido, baja resolucion o tipografias no vistas.
- Idiomas soportados no declarados: no se especifica que alfabetos o idiomas cubre el modelo, lo que limita su uso multilingue sin evaluacion previa.
- Modelo practicamente sin adopcion: cero descargas y cero likes en el momento de la consulta, sin validacion externa conocida.
- Sin datos de cuantizacion ni de despliegue en frameworks estandar de inferencia, lo que puede complicar su integracion en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/PBBN-CTC-MJST-STR
- Paper del backbone (Bekhouche et al., 2022): doi:10.1016/j.neunet.2022.04.010
- Codigo original: https://github.com/tysirai/tysirai
- Dataset MJSynth-STR: https://huggingbase.co/tysirai/MJSynth-STR (referencia en model card como `tysirai/MJSynth-STR@v1`)
- Dataset SynthText-STR: referencia en model card como `tysirai/SynthText-STR@v1`
