# openmirlab/larger_clap_music

## Resumen

`openmirlab/larger_clap_music` es una reconversion del checkpoint musical de CLAP (Contrastive Language-Audio Pretraining) de LAION al formato `ClapModel` de la libreria Transformers. CLAP es un modelo de representacion conjunta audio-texto que proyecta clips de audio y descripciones textuales en un espacio latente compartido, lo que permite tareas de recuperacion cruzada, clasificacion zero-shot y extraccion de embeddings. El modelo original fue publicado por LAION y descrito en el paper de Wu, Chen et al. presentado en ICASSP 2023.

La relevancia de esta ficha no esta en el modelo en si, sino en el problema que corrige: los pesos publicados en `laion/larger_clap_music` no coinciden con el checkpoint original de LAION. Solo 20 de sus 555 tensores (buffers no aprendidos) equivalen a una conversion fiel del original; ambas cabezas de proyeccion tienen sesgos a cero y pesos de escala inicial, y los parametros `logit_scale_a/t` valen aproximadamente 0.03 y -0.01. El resultado es que cualquier entrada se mapea practicamente al mismo vector, lo que explica las puntuaciones zero-shot de en torno a 0.5 para cualquier etiqueta reportadas en la discusion #2 del repositorio original.

Este repositorio ofrece un reemplazo directo: `config.json`, el preprocesador y los ficheros del tokenizer se copian sin cambios de `laion/larger_clap_music`, y solo difiere `model.safetensors`. El modelo tiene 193.988.764 parametros y un tamano de repositorio de 0,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP (Contrastive Language-Audio Pretraining), dos torres: encoder de audio y encoder de texto con proyeccion a espacio comun |
| Parametros totales | 193.988.764 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de audio y del tokenizer de texto; no se especifica en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el encoder de texto es multilingue por herencia del backbone, pero no se documenta cobertura) |
| Licencia | apache-2.0 (checkpoint original de LAION bajo CC0-1.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CLAP sigue una arquitectura de dos torres: un encoder de audio y un encoder de texto que se proyectan mediante cabezas MLP a un espacio latente compartido, entrenado con un objetivo contrastivo tipo CLIP sobre pares audio-texto. El checkpoint de origen es `music_audioset_epoch_15_esc_90.14.pt` de LAION (SHA-256 `fae3e9c087f2909c28a09dc31c8dfcdacbc42ba44c70e972b58c1bd1caf6dedd`), especializado en dominio musical y entrenado con datos de AudioSet y ESC.

La conversion a `ClapModel` renombra modulos, divide el `qkv` de la atencion de audio en query, key y value, y mapea los MLP de proyeccion. El frontend STFT/mel original, las mascaras de atencion, `tscam_conv`, `head` y los pesos `*_transform` no tienen contrapartida en `ClapModel` y no se usan en inferencia; el buffer `text_model.embeddings.token_type_ids` (ceros) se toma del fichero HF original. El conversor se valido sobre el checkpoint general de LAION: convertir `music_speech_audioset_epoch_15_esc_89.98.pt` reproduce exactamente los 555 tensores de `laion/larger_clap_general`. No se documentan detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset ni etapas de RLHF/DPO en la informacion disponible.

## Capacidades

- Extraccion de embeddings de audio y de texto en un espacio latente compartido (pipeline `feature-extraction`).
- Recuperacion cruzada audio-texto y texto-audio (audio-to-text retrieval y text-to-audio retrieval).
- Clasificacion zero-shot de clips de audio frente a etiquetas o descripciones textuales.
- Calculo de similitud audio-audio y texto-texto mediante coseno sobre embeddings normalizados.
- Especializacion en dominio musical (generos, instrumentos, texturas sonoras) por el checkpoint de origen.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documenta soporte de vision, audio generativo ni salida de texto libre: el modelo produce embeddings, no texto.

## Casos de uso

- Busqueda semantica de catalogo musical: indexar embeddings de audio de una discoteca y permitir consultas en lenguaje natural ("piano electrico con ruido de vinilo") recuperando los clips mas cercanos en el espacio latente.
- Etiquetado automatico de bibliotecas de samples: comparar cada clip contra un vocabulario de descripciones (instrumento, genero, textura) y asignar la etiqueta de mayor similitud coseno, util para productores y plataformas de samples.
- Deduplicacion y deteccion de similitud audio-audio: calcular similitud coseno entre embeddings de pistas para detectar duplicados, versiones o samples reutilizados en catalogos grandes.
- Moderacion y clasificacion de contenido sonoro: clasificar clips subidos por usuarios contra categorias predefinidas mediante zero-shot, sin reentrenar el modelo.
- Sistemas de recomendacion musical: usar los embeddings como features de entrada en un modelo de ranking, combinando senal de audio con metadatos.
- Investigacion en recuperacion multimodal: linea base reproducible para experimentos de audio-texto, ahora que los pesos discriminan correctamente (a diferencia del checkpoint original de HF).
- Generacion de descripciones asistida: dado un clip, recuperar las descripciones de un corpus indexado con mayor similitud y usarlas como candidatas para anotacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card incluye unicamente una comprobacion de sanidad con seis clips (sine, ruido blanco, silencio, loop de piano electrico, crujido de vinilo, bombo) contra seis descripciones, con embeddings normalizados:

| Pesos | Coseno medio audio-audio (clips distintos) | Coseno texto emparejado / no emparejado | Top-1 | Coseno medio texto-texto |
|---|---|---|---|---|
| `laion/larger_clap_general` | 0,253 | 0,314 / 0,110 | 4/6 | 0,330 |
| `laion/larger_clap_music` | 0,953 | 0,009 / 0,009 | 1/6 | 0,999 |
| Este repositorio | 0,179 | 0,287 / 0,081 | 4/6 | 0,346 |

El autor advierte explicitamente que se trata de una comprobacion de que el modelo discrimina, no de un benchmark de precision.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,8-1,5 GB en fp32 para los 194 M de parametros; menos de 1 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre el modelo con holgura. Para lotes grandes, A100 o H100 aportan throughput, no necesidad de memoria.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (clase `ClapModel` con su preprocesador y tokenizer), y servidores compatibles con la API de Transformers. No se documentan variantes GGUF, por lo que llama.cpp u Ollama no son aplicables sin conversion adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Estado |
|---|---|---|---|---|---|
| `openmirlab/larger_clap_music` (esta ficha) | 193.988.764 | no disponible | Musica | apache-2.0 | Conversion corregida, pesos funcionales |
| `laion/larger_clap_music` | 193.988.764 (misma arquitectura) | no disponible | Musica | apache-2.0 | Pesos defectuosos segun la model card: solo 20 de 555 tensores coinciden con el original |
| `laion/larger_clap_general` | no disponible en la informacion | no disponible | General (audio y habla) | apache-2.0 | Conversion validada; sirve de referencia de sanidad |

No se dispone de datos de benchmarks comparativos entre estos modelos mas alla de la comprobacion de sanidad de seis clips recogida arriba.

## Limitaciones y advertencias

- El checkpoint original de HF (`laion/larger_clap_music`) esta defectuoso: cualquier entrada colapsa a un vector casi identico. Cualquier pipeline que lo use debe migrar a esta conversion.
- La validacion del conversor se hizo sobre el checkpoint general; para el musical solo se aporta la comprobacion de seis clips, no una evaluacion exhaustiva.
- Riesgo de alucinacion no aplica en el sentido generativo (el modelo no produce texto libre), pero la similitud coseno puede dar puntuaciones altas para pares semanticamente dispares en dominios alejados del entrenamiento.
- Sesgos: no documentados; al estar entrenado sobre AudioSet y ESC, puede infrarrepresentar generos no occidentales o grabaciones de baja calidad.
- Cobertura idiomatica del encoder de texto no documentada; el rendimiento en espanol u otros idiomas distintos del ingles no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el checkpoint original de LAION es CC0-1.0; conviene conservar la atribucion a LAION y citar el paper.
- En produccion, fijar la revision del repositorio y verificar el SHA-256 del checkpoint de origen para evitar mezclar pesos defectuosos con los corregidos.
- No se documentan cuantizaciones ni formatos alternativos; el despliegue en entornos sin `transformers` requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openmirlab/larger_clap_music
- Checkpoint original de LAION: https://huggingface.co/lukewys/laion_clap
- Repositorio base en HF: https://huggingface.co/laion/larger_clap_music
- Discusion sobre los pesos defectuosos: https://huggingface.co/laion/larger_clap_music/discussions/2
- Checkpoint general de referencia: https://huggingface.co/laion/larger_clap_general
- Paper: Wu, Chen, et al., *Large-scale Contrastive Language-Audio Pretraining with Feature Fusion and Keyword-to-Caption Augmentation*, ICASSP 2023.
