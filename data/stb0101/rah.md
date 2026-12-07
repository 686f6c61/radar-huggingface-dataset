# Stb0101/RAH

## Resumen

RAH es un framework de decodificacion cerebro-ordenador (fMRI-to-vision-language) presentado en el articulo "RAH: A Functional Neuroanatomy-Guided Framework for fMRI-to-Vision-Language Decoding" (AAAI 2027). El repositorio de Hugging Face `Stb0101/RAH` contiene unicamente los checkpoints de inferencia del modelo, no un modelo generativo de lenguaje al uso. Su proposito es traducir senales de resonancia magnetica funcional (fMRI) del cerebro humano a representaciones compatibles con el espacio visual-lenguaje de CLIP ViT-L/14 y de Shikra-7B.

El framework resuelve dos tareas: recuperacion de imagenes (image retrieval) a partir de la actividad cerebral y generacion de descripciones (captioning) de la imagen que el sujeto esta viendo. Para ello combina un codificador guiado por neuroanatomia funcional con cabezas especificas de retrieval y de captioning, mas un proyector lineal que conecta el espacio del codificador con el modelo de lenguaje visual Shikra-7B.

Es relevante para investigadores en neurociencia computacional y decodificacion cerebral, no para casos de uso generales de IA generativa. El repo pesa 1,5 GB y distribuye tres ficheros safetensors: `retrieval.safetensors`, `caption.safetensors` y `projector.safetensors`, acompanados de un fichero `SHA256SUMS`. No se proporcionan datos de arquitectura detallados, parametros totales ni longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador fMRI guiado por neuroanatomia funcional + cabeza de retrieval (CLIP ViT-L/14) + proyector lineal a Shikra-7B; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`retrieval.safetensors`, `caption.safetensors`, `projector.safetensors`) |

## Arquitectura y entrenamiento

El modelo se presenta como un framework guiado por neuroanatomia funcional ("functional neuroanatomy-guided") para decodificar fMRI hacia el espacio visual-lenguaje. La informacion disponible indica que el codificador RAH se usa junto con una cabeza de retrieval alineada con CLIP ViT-L/14 y, para captioning, con un proyector lineal que adapta la salida del codificador a Shikra-7B, un modelo multimodal de 7 mil millones de parametros. No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Los checkpoints se entrenaron sobre el Natural Scenes Dataset (NSD), que el autor indica que debe obtenerse por separado. CLIP y Shikra tambien se descargan de forma independiente segun las instrucciones del repositorio de codigo. No se especifican innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

## Capacidades

- Decodificacion de senales fMRI para recuperacion de imagenes (image retrieval) en el espacio de CLIP ViT-L/14.
- Generacion de descripciones (captioning) de imagenes percibidas a partir de la actividad cerebral, mediante el proyector hacia Shikra-7B.
- Alineacion multimodal cerebro-imagen-texto.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en decodificacion cerebral: usar `retrieval.safetensors` para evaluar hasta que punto la actividad fMRI de un sujeto permite recuperar la imagen original entre un banco de imagenes codificadas con CLIP ViT-L/14.
- Estudios de neuroanatomia funcional: analizar que regiones cerebrales contribuyen a la representacion visual-lenguaje comparando el rendimiento del codificador guiado por neuroanatomia frente a lineas base.
- Generacion de descripciones de estimulos visuales: emplear `caption.safetensors` y `projector.safetensors` junto con Shikra-7B para producir texto descriptivo de la imagen vista por el sujeto.
- Reproduccion de resultados de AAAI 2027: descargar los checkpoints y ejecutar los comandos de inferencia del repositorio de codigo para validar las cifras publicadas.
- Benchmarking de modelos de decodificacion cerebral: usar RAH como referencia en comparativas de fMRI-to-image retrieval y fMRI-to-caption.
- Docencia y divulgacion: demostrar en entornos academicos el pipeline completo fMRI -> representacion CLIP -> recuperacion o caption, siempre con datos NSD y dependencias instaladas por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo pesa 1,5 GB en safetensors, pero el pipeline completo requiere ademas CLIP ViT-L/14 y Shikra-7B, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; Shikra-7B sugiere que se necesitaria al menos una GPU con VRAM suficiente para un modelo de 7B, pero no se confirma.
- Opciones de despliegue: el autor indica usar el repositorio de codigo (https://github.com/Stb0101/RAH) y los comandos de inferencia alli descritos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAH (Stb0101) | no disponible | no disponible | fMRI-to-image retrieval y captioning | no disponible | Hugging Face (checkpoints) |
| Alternativas de decodificacion fMRI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: solo sirve para decodificacion fMRI en las tareas de retrieval y captioning para las que fue entrenado.
- Requiere el Natural Scenes Dataset (NSD), CLIP y Shikra obtenidos por separado; los checkpoints por si solos no son ejecutables.
- No se especifica licencia, lo que impide determinar si el uso comercial esta permitido.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma.
- El rendimiento depende de la calidad y el preprocesado de las senales fMRI y de la correspondencia con el sujeto o conjunto de sujetos del entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa conocida.
- La fecha de creacion indicada (2026-12-07) es futura respecto a la informacion habitual; conviene verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Stb0101/RAH
- Codigo y setup: https://github.com/Stb0101/RAH
- Comandos de inferencia: https://github.com/Stb0101/RAH#inference
- Citacion: https://github.com/Stb0101/RAH#citation
- Datos y checkpoints: https://github.com/Stb0101/RAH#data-and-checkpoints
