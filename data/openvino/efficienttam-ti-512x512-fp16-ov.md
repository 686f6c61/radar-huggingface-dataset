# OpenVINO/efficienttam-ti-512x512-fp16-ov

## Resumen

EfficientTAM-Ti 512x512 FP16 OV es la conversión a formato OpenVINO IR (Intermediate Representation) del modelo EfficientTAM-Ti 512x512, desarrollado por los autores de EfficientTAM (repositorio yformer/EfficientTAM) y convertido por el equipo de OpenVINO. No es un modelo de lenguaje, sino un modelo de segmentación de objetos en vídeo con prompts (promptable video object segmentation), que sigue el diseño de SAM 2: un codificador de imagen ViT plano, atención de memoria eficiente y decodificadores de máscara.

El modelo resuelve el problema de segmentar y rastrear objetos a lo largo de secuencias de vídeo a partir de prompts (puntos o máscaras) en el primer fotograma, propagando la segmentación al resto de fotogramas. Su relevancia radica en que la conversión a OpenVINO IR con pesos comprimidos a FP16 permite desplegar el modelo en CPU, GPU y dispositivos Intel con el runtime de OpenVINO, sin necesidad de PyTorch para la inferencia de las cinco redes principales.

El paquete incluye cinco grafos IR separados (image_encoder, prompt_encoder, mask_decoder, memory_encoder y memory_attention), un archivo de constantes entrenadas (`efficienttam_constants.npz`), un script de integración (`ov_efficienttam.py`) y la configuración YAML del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT plano (image encoder) + prompt encoder + mask decoder + memory encoder + memory attention, diseno tipo SAM 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 512x512) |
| Tipos de cuantizacion | FP16 (pesos comprimidos en OpenVINO IR) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin por red), constantes en .npz |

## Arquitectura y entrenamiento

EfficientTAM-Ti 512x512 sigue la arquitectura de SAM 2 (Segment Anything Model 2) adaptada para eficiencia computacional. El modelo se compone de cinco redes independientes: un codificador de imagen basado en ViT plano que procesa fotogramas de 512x512, un codificador de prompts que transforma puntos o máscaras en embeddings, un decodificador de máscaras que genera las segmentaciones, un codificador de memoria y un módulo de atención de memoria que permite propagar información entre fotogramas. La conversión a OpenVINO IR se realizó con `ov.convert_model`, generando un grafo por red a partir del checkpoint oficial, usando el código upstream en el commit `abcd061`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que el modelo no es de lenguaje y la model card remite a la documentación del modelo original. La innovación técnica destacable es la eficiencia del diseño (EfficientTAM-Ti es la variante "tiny") combinada con la conversión a OpenVINO IR FP16, que permite ejecutar las cinco redes en CPU o GPU con el runtime de OpenVINO 2026.5.0 o superior. La lógica de memoria (banco de memoria, selección de fotogramas y postprocesado de máscaras) permanece en el código PyTorch upstream, no en los grafos IR.

## Capacidades

- Segmentación de objetos en vídeo con prompts de punto o máscara en el primer fotograma.
- Propagación de máscaras a lo largo de secuencias de vídeo mediante atención de memoria.
- Generación de máscaras (pipeline `mask-generation`) a partir de coordenadas de punto o máscaras de entrada.
- Procesamiento de fotogramas de 512x512 píxeles.
- Integración con el predictor upstream `EfficientTAMVideoPredictor` mediante el script `ov_efficienttam.py`.
- Ejecución en CPU y GPU con OpenVINO Runtime; NPU no soportado.
- No soporta prompts de caja (box prompts) en el script de integración incluido.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.

## Casos de uso

- Seguimiento de objetos en vídeo de vigilancia: el modelo permite iniciar el rastreo con un punto sobre el objeto en el primer fotograma y propagar la máscara al resto de la secuencia, aprovechando la atención de memoria para mantener la identidad del objeto entre fotogramas.
- Segmentación interactiva en herramientas de edición de vídeo: un usuario marca un punto o una máscara sobre un objeto y el modelo genera la segmentación en todos los fotogramas, facilitando tareas de rotoscopia y composición.
- Análisis de vídeo médico o científico: segmentación de estructuras en secuencias de imagen (por ejemplo, ecografías o vídeo de microscopía) a partir de un prompt inicial, con ejecución en CPU mediante OpenVINO para entornos sin GPU dedicada.
- Automatización de conteo y medición de objetos en vídeo industrial: el modelo propaga la máscara de una pieza o componente a lo largo de la línea de producción, permitiendo medir área y posición por fotograma (el ejemplo de la model card imprime el área de la máscara en píxeles por fotograma).
- Procesamiento en dispositivos Intel edge: al estar en formato OpenVINO IR FP16, el modelo puede desplegarse en AI PCs y dispositivos edge con CPU o GPU Intel, reduciendo la dependencia de PyTorch en producción.
- Investigación en segmentación de vídeo: el paquete proporciona los cinco grafos IR y la configuración YAML, lo que facilita reproducir experimentos y comparar el rendimiento de OpenVINO frente a la implementación PyTorch original.
- Integración en pipelines de visión por computador: el script `ov_efficienttam.py` permite sustituir las redes PyTorch del predictor upstream por los grafos OpenVINO sin reescribir la lógica de memoria y postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo es de visión y el tamaño del repo figura como 0.0 GB en la información de Hugging Face; los pesos están en FP16, pero no se detalla el número de parámetros).
- GPU recomendadas: no disponible; el ejemplo de la model card usa `device = "CPU"` o `"GPU"` con OpenVINO Runtime, sin especificar modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no disponible; al ser OpenVINO IR FP16 y un modelo "tiny", es plausible su ejecución en CPU y GPU Intel, pero no se proporcionan requisitos mínimos.
- Opciones de despliegue: OpenVINO Runtime 2026.5.0 o superior (CPU y GPU); NPU no soportado porque OpenVINO 2026.5 calcula incorrectamente la atención del codificador de imagen en NPU.
- Latencia y throughput estimados: no disponible.
- Dependencias del ejemplo: `openvino==2026.5.0`, `huggingface_hub`, `numpy`, `torch`, `torchvision` y el paquete `EfficientTAM` instalado desde el commit `abcd061` (con `Efficient_Track_Anything_BUILD_CUDA=0` para evitar compilar la extensión CUDA).

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientTAM-Ti 512x512 FP16 OV (este modelo) | Segmentacion de video con prompts (SAM 2) | 512x512 | OpenVINO IR FP16 | Apache 2.0 | Hugging Face (OpenVINO) |
| EfficientTAM-Ti 512x512 (original) | Segmentacion de video con prompts (SAM 2) | 512x512 | PyTorch (.pt) | Apache 2.0 | Hugging Face (yunyangx) |
| SAM 2 | Segmentacion de video con prompts | no disponible | PyTorch | no disponible en la informacion | no disponible en la informacion |

La comparativa se limita al modelo original y a SAM 2, que es el diseño en el que se basa EfficientTAM. No se dispone de datos de rendimiento ni de parámetros para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- NPU no soportado: OpenVINO 2026.5 calcula incorrectamente la atención del codificador de imagen en NPU.
- Los prompts de caja (box prompts) no están implementados en `ov_efficienttam.py`; solo se soportan prompts de punto y de máscara.
- La lógica de banco de memoria, selección de fotogramas y postprocesado de máscaras permanece en el código PyTorch upstream, por lo que la inferencia no es completamente independiente de PyTorch.
- El paquete pip de EfficientTAM no incluye las configuraciones del modelo; es necesario usar la copia YAML incluida en el repositorio.
- Requiere OpenVINO 2026.5.0 o superior; versiones anteriores no son compatibles.
- Las limitaciones del modelo original (sesgos, alucinaciones de segmentación, precisión en escenarios difíciles) se remiten a la model card de EfficientTAM-Ti 512x512, no detalladas aquí.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo original y del código upstream.
- El tamaño del repo figura como 0.0 GB en la información de Hugging Face, lo que puede indicar que los archivos no están completamente indexados o que el tamaño es muy reducido; conviene verificar los archivos reales antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/efficienttam-ti-512x512-fp16-ov
- Modelo original: https://huggingface.co/yunyangx/efficient-track-anything
- Repositorio EfficientTAM: https://github.com/yformer/EfficientTAM
- Commit upstream usado: https://github.com/yformer/EfficientTAM/tree/abcd061ebd3cc6e7527d152d75b890126aaa53f6
- Licencia Apache 2.0: https://github.com/yformer/EfficientTAM/blob/main/LICENSE
- Documentación de OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Documentación de OpenVINO Runtime: https://docs.openvino.ai/2026/index.html
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- Instalación de OpenVINO: https://docs.openvino.ai/install
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
