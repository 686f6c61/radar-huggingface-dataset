# TaoLiveAIGC/TaoMate-FVSR

## Resumen

TaoMate-FVSR es un modelo de restauración de vídeo facial condicionado por audio, desarrollado por TaoLiveAIGC. Resuelve un problema específico del doblaje visual: restaurar la calidad de la región facial en vídeos de baja resolución o degradados mientras se sincroniza el movimiento de la boca con una pista de audio, ya sea la original o una voz de reemplazo. A diferencia de los modelos de restauración de imagen fija, opera sobre secuencias completas manteniendo coherencia temporal entre fotogramas.

El modelo combina referencias visuales dispersas (el primer recorte facial del vídeo) con un historial de fotogramas generados, lo que le permite propagar la identidad del sujeto a lo largo de la secuencia sin regenerar la referencia en cada corte de escena. La inferencia se ejecuta a 25 fps y preserva las dimensiones originales de la escena, integrando el resultado mediante mezcla de color y máscara sobre el vídeo fuente.

Es relevante para pipelines de postproducción y doblaje automatizado porque unifica dos tareas que normalmente requieren modelos separados: la mejora facial (vía GPEN como preparador de referencia) y la generación de movimiento labial guiada por audio. Se distribuye con licencia Apache 2.0, aunque depende de componentes de terceros con licencias propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de vídeo condicionado por audio (detalles internos no disponibles); usa VAE de Wan2.2, HuBERT Large para audio y GPEN para referencias |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (procesa secuencias de vídeo; ventana temporal no especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | en (el audio se procesa vía HuBERT, entrenado principalmente en inglés) |
| Licencia | apache-2.0 (componentes de terceros con sus propias licencias) |
| Formato de pesos | safetensors (TaoMate-FVSR.safetensors) + config.json |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo generativo (número de parámetros, tipo de bloque, mecanismo de atención). Lo que sí se documenta es el sistema completo: un VAE de Wan2.2 para la codificación/decodificación de vídeo, HuBERT Large (facebook/hubert-large-ll60k) para la extracción de características de audio, y GPEN-BFR (512 o 1024) como preparador de la referencia facial. El modelo principal consume audio, una referencia visual fija (el primer recorte del vídeo) y el historial de fotogramas ya generados para producir cada fotograma restaurado.

El entrenamiento se describe como condicionado por audio con referencias visuales dispersas e historial de fotogramas generados. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el uso de referencias dispersas más historial autoregresivo para mantener identidad y coherencia temporal, junto con un esquema de mezcla de color y máscara que integra el rostro restaurado en la escena original sin alterar el fondo.

## Capacidades

- Restauración de vídeo facial: mejora la región del rostro en vídeos degradados manteniendo las dimensiones originales de la escena.
- Doblaje visual: sincroniza el movimiento labial con una pista de audio de reemplazo, no solo con el audio original.
- Condicionamiento por audio: usa HuBERT Large para extraer representaciones del habla que guían la generación.
- Coherencia temporal: propaga la identidad mediante referencia fija e historial de fotogramas generados.
- Doble resolución de inferencia: `--scale 1` (512) y `--scale 2` (1024 con GPEN-BFR-1024 real, reducido a 512 antes de la mezcla).
- Detección y recorte automático de rostro: integra DWPose (YOLOX-L + RTMW-X), RetinaFace y ParseNet.
- Modo `--cropped` para entradas faciales ya preparadas a 512×512.
- Modo `--reference` para saltar GPEN usando una referencia ya procesada, y `--edited-reference` para aplicar GPEN a un primer recorte editado externamente.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Doblaje automatizado de películas y series: el modelo toma el vídeo original y una pista de voz en otro idioma y regenera el movimiento labial del actor sincronizado con la nueva locución, manteniendo la identidad facial gracias a la referencia del primer recorte.
- Restauración de archivo audiovisual: recuperar calidad facial en material histórico o de baja resolución a 25 fps, integrando el rostro restaurado sobre la escena original sin reescalar el fondo.
- Postproducción de vídeo corporativo y formatos: mejorar rostros de presentadores grabados con webcam o móvil antes de publicar, usando `--scale 2` cuando se necesita mayor detalle en primeros planos.
- Localización de contenido educativo: adaptar vídeos de formación a distintos idiomas sustituyendo el audio y regenerando el habla visual, con la referencia fija garantizando consistencia entre planos.
- Preprocesado para pipelines de reconocimiento facial o análisis: restaurar rostros degradados antes de pasarlos a modelos de identificación o verificación.
- Prototipado de efectos en producción virtual: generar versiones restauradas de tomas faciales para pruebas de concepto sin reescalar la escena completa.
- Investigación en sincronización labial: base para experimentos de audio-driven facial animation con referencias escasas e historial autoregresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas comparativas de métricas como PSNR, SSIM, LSE-D, LSE-C ni evaluaciones de calidad perceptual frente a otros modelos de restauración o doblaje visual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio de pesos ocupa 10,3 GB, lo que da una cota inferior orientativa del tamaño del checkpoint principal, pero el sistema completo carga además VAE de Wan2.2, HuBERT Large, GPEN, RetinaFace, ParseNet y DWPose, por lo que el consumo agregado es considerablemente mayor.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del sistema y el procesamiento a 25 fps, se requiere una GPU con memoria amplia; no se confirma compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: no confirmado. No hay datos publicados sobre ejecución en RTX 4090, 3090 u otras.
- Opciones de despliegue: runtime propio de TaoMate-FVSR (versión 0.3.2 o superior) disponible en el repositorio de GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la salida se genera a 25 fps, pero no se publican tiempos de inferencia por fotograma ni throughput en hardware concreto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales con otros modelos de restauración facial o doblaje visual en la información proporcionada. Las alternativas habituales de la categoría (restauradores faciales por fotograma como GPEN o CodeFormer, y modelos de talking-head como Wav2Lip o SadTalker) no se comparan en la model card, por lo que no es posible establecer una tabla rigurosa con parámetros, contexto y rendimiento. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al operar sobre rostros, puede heredar sesgos de los datasets de entrenamiento no especificados.
- Riesgo de alucinación visual: como modelo generativo, puede producir detalles faciales inexistentes o inconsistencias en la identidad, especialmente en secuencias largas o con cambios de iluminación.
- Limitaciones de idioma: la etiqueta de idioma es únicamente inglés; el condicionamiento por audio vía HuBERT puede degradarse con otros idiomas.
- La referencia facial es fija (primer recorte del vídeo) y no se regenera en cada corte de escena, lo que puede provocar deriva de identidad en vídeos con múltiples planos o sujetos.
- El modelo no amplía el fondo de la escena; solo restaura la región facial. Los resultados `--cropped` son siempre 512×512.
- Dependencia de componentes de terceros (Wan2.2 VAE, HuBERT, GPEN, RetinaFace, ParseNet, DWPose) que conservan sus propias licencias y condiciones; es necesario revisarlas para uso comercial.
- El repositorio solo contiene pesos y configuración de inferencia, no código, estados de entrenamiento ni datasets.
- No hay información sobre cuantizaciones, por lo que el despliegue en hardware limitado no está soportado de forma documentada.

## Enlaces

- Hugging Face: https://huggingface.co/TaoLiveAIGC/TaoMate-FVSR
- Pesos: https://huggingface.co/TaoLiveAIGC/TaoMate-FVSR/resolve/main/TaoMate-FVSR.safetensors
- Paper: https://huggingface.co/papers/2611.03393
- Página del proyecto: https://taoliveaigc.github.io/TaoMate-FVSR/
- Código e inferencia: https://github.com/TaoLiveAIGC/TaoMate-FVSR
- Wan2.2 VAE: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/resolve/main/Wan2.2_VAE.pth
- HuBERT Large: https://huggingface.co/facebook/hubert-large-ll60k
- GPEN-BFR-512: https://public-vigen-video.oss-cn-shanghai.aliyuncs.com/robin/models/GPEN-BFR-512.pth
- GPEN-BFR-1024 (ModelScope): https://www.modelscope.cn/models/damo/cv_gpen_image-portrait-enhancement-hires/resolve/master/pytorch_model.pt
- RetinaFace-R50: https://public-vigen-video.oss-cn-shanghai.aliyuncs.com/robin/models/RetinaFace-R50.pth
- ParseNet: https://public-vigen-video.oss-cn-shanghai.aliyuncs.com/robin/models/ParseNet-latest.pth
- YOLOX-L (OpenMMLab): https://download.openmmlab.com/mmdetection/v2.0/yolox/yolox_l_8x8_300e_coco/yolox_l_8x8_300e_coco_20211126_140236-d3bd2b23.pth
- RTMW-X (OpenMMLab): https://download.openmmlab.com/mmpose/v1/projects/rtmw/rtmw-x_simcc-cocktail14_pt-ucoco_270e-384x288-f840f204_20231122.pth
