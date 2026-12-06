# taobao-mnn/LFM3-VL-2B-MNN

## Resumen

LFM3-VL-2B-MNN es la version cuantizada para el runtime MNN del modelo vision-lenguaje LiquidAI/LFM3-VL-2B, desarrollado originalmente por Liquid AI y empaquetado por el equipo taobao-mnn (Alibaba) para su motor de inferencia MNN. El modelo base pertenece a la familia LFM3 de Liquid AI y acepta texto, imagenes y fotogramas de video como entrada, generando texto como salida. Esta distribucion concreta no es un modelo nuevo, sino un artefacto de despliegue optimizado para ejecucion en CPU y Metal en dispositivos de borde.

El interes de esta ficha radica en su empaquetado: los pesos del lenguaje, la cabeza de salida y los embeddings compartidos se cuantizan a HQQ INT4 con grupos de 64 y escalas FP16, mientras que el codificador visual se mantiene en INT8. Con un repositorio de 1,2 GB, el objetivo es permitir inferencia multimodal en hardware modesto, incluyendo Apple Silicon y CPUs de 4 hilos, sin necesidad de GPU dedicada.

La relevancia actual es la democratizacion de modelos vision-lenguaje de 2B parametros en entornos sin acelerador, algo que MNN persigue con su soporte de bajo consumo de memoria y fusion de transformadores. No obstante, la informacion publicada es escasa: no hay datos de benchmarks, idiomas ni composicion del dataset de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (modelo base LiquidAI/LFM3-VL-2B); empaquetado para MNN |
| Parametros totales | 2B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HQQ INT4 (grupo 64, escalas FP16) en pesos del lenguaje, cabeza de salida y embeddings compartidos; INT8 en el codificador visual |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), uso comercial sujeto a la seccion 5 |
| Formato de pesos | MNN (`llm.mnn`, `llm.mnn.weight`, `visual.mnn`, `visual.mnn.weight`, `tokenizer.mtok`, `config.json`, `llm_config.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer vision-lenguaje de la familia LFM3 de Liquid AI, con un codificador visual que procesa imagenes y fotogramas de video y un decodificador de lenguaje que genera texto. Esta version MNN no reentrena el modelo: aplica cuantizacion HQQ INT4 a los pesos del lenguaje, la cabeza de salida y los embeddings compartidos, y deja el codificador visual en INT8. La configuracion por defecto apunta a CPU con 4 hilos, `precision=low` y `memory=low`, lo que sugiere un diseno orientado a minimizar huella de memoria y latencia en dispositivos sin GPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo original. La model card solo documenta el proceso de conversion y validacion: el 17 de noviembre de 2026 se realizaron pruebas de humo de pregunta-respuesta sobre imagen en CPU y Metal en macOS Apple Silicon, y una prueba de entrada de video en Metal usando una imagen estatica repetida como fotogramas. Los detalles de version de origen, cuantizacion y pruebas se recogen en `conversion_manifest.json`.

## Capacidades

- Generacion de texto condicionada por imagen y por fotogramas de video (image-text-to-text y video frame input).
- Respuesta a preguntas visuales (VQA) y descripcion de imagenes.
- Procesamiento multimodal con prompts que combinan etiquetas de imagen y texto.
- Ejecucion en CPU y en GPU Metal (Apple Silicon), con backend configurable.
- Soporte de modo de baja memoria y baja precision para entornos restringidos.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Descripcion de imagenes en dispositivos de borde: el modelo puede ejecutarse en CPU de 4 hilos con MNN y generar descripciones de imagenes locales sin enviar datos a la nube, util para aplicaciones de privacidad.
- Asistencia visual en movil o escritorio: integracion en apps nativas mediante MNN para responder preguntas sobre capturas o fotos del usuario en tiempo real.
- Accesibilidad: generacion de texto alternativo para imagenes en catalogos o documentos, ejecutandose en el propio dispositivo.
- Analisis de fotogramas de video: inspeccion de frames clave en pipelines de videovigilancia o monitorizacion, aprovechando la entrada de video por `MultimodalPrompt`.
- Prototipado rapido de productos multimodales: al ser un artefacto MNN de 1,2 GB, permite validar flujos vision-lenguaje en portatiles Apple Silicon sin infraestructura GPU.
- Educacion e investigacion: entorno reproducible para estudiar cuantizacion HQQ INT4 en modelos multimodales y comparar CPU frente a Metal.
- Procesamiento por lotes en CPU: tareas de etiquetado o clasificacion asistida de imagenes donde el throughput no es critico pero si el coste por inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,2 GB y la configuracion por defecto es CPU con `memory=low`, lo que sugiere una huella de memoria moderada.
- GPU recomendadas: no se indican GPU dedicadas; la model card valida CPU y Metal en Apple Silicon.
- Cabe en GPU de consumo: no confirmado; el diseno apunta a CPU y Metal, no a CUDA.
- Opciones de despliegue: MNN (`llm_demo`), compilado con `-DMNN_BUILD_LLM=ON`, `-DMNN_LOW_MEMORY=ON`, `-DMNN_SUPPORT_TRANSFORMER_FUSE=ON`; para Apple Silicon con Metal, `-DMNN_METAL=ON` y `backend_type=metal` en `config.json`.
- Latencia y throughput: no disponibles; solo se documentan pruebas de humo correctas en CPU y Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-MNN (este) | 2B | no disponible | MNN (INT4/INT8) | LFM Open License v1.0 | Optimizado para CPU y Metal via MNN |
| LiquidAI/LFM3-VL-2B | 2B | no disponible | safetensors (presumiblemente) | LFM Open License v1.0 | Modelo base sin cuantizar |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez.
- No se especifican los idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas.
- La longitud de contexto no esta publicada; no se puede planificar el uso con documentos o videos largos.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial (seccion 5); es necesario revisarlas antes de produccion.
- La cuantizacion HQQ INT4 puede degradar la precision respecto al modelo base, especialmente en tareas de razonamiento fino o reconocimiento de texto en imagenes.
- El artefacto esta ligado a una version concreta del runtime MNN (commit `5085d56221b939b8fd5e52885d2a4f295c6bbcc6`); otras versiones pueden no ser compatibles.
- Las pruebas de video en Metal se realizaron con una imagen estatica repetida, no con video real, por lo que el rendimiento con video dinamico no esta validado.
- El numero de descargas (82) y la ausencia de likes indican poca adopcion y validacion comunitaria hasta la fecha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taobao-mnn/LFM3-VL-2B-MNN
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- ModelScope: https://modelscope.cn/models/MNN/LFM3-VL-2B-MNN
- Repositorio MNN: https://github.com/alibaba/MNN
- Documentacion MNN-LLM: https://mnn-docs.readthedocs.io/en/latest/transformers/llm.html
- Manifiesto de conversion: https://huggingface.co/taobao-mnn/LFM3-VL-2B-MNN/blob/main/conversion_manifest.json
- Licencia: https://huggingface.co/taobao-mnn/LFM3-VL-2B-MNN/blob/main/LICENSE
