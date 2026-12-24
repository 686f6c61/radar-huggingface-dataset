# Titlehhhh/captchaocr-ppocrv6-small_onnx

## Resumen

CaptchaOCR PP-OCRv6 small - ONNX es una exportación ONNX del checkpoint PP-OCRv6 small ajustado por Titlehhhh sobre el conjunto de datos CaptchaOCR, orientada a demostraciones en navegador con ONNX Runtime Web. El modelo resuelve el reconocimiento óptico de caracteres de captchas, en particular estilos de captcha asociados a Minecraft (según las etiquetas del repositorio), y se publica como un artefacto ligero (`model_fp16.onnx` más `character_list.txt`) pensado para ejecutarse íntegramente en el cliente.

Se trata de la conversión a ONNX del checkpoint `small_kd_all_v2` (época 1, paso 1788), un entrenamiento independiente del modelo medium publicado por el autor (`all24_v1`). El modelo small se entrenó con 22 tipos de entrenamiento, incluidos los estilos sonar, y no es un sustituto directo del medium: falla en cyrillic y en fuentes estilizadas. En su propia evaluación de una etapa sobre 22 estilos reservados obtiene exactitud exacta de mediana 0,6925, exactitud exacta micro 0,5300 y CER 0,0754.

Su relevancia radica en que permite desplegar OCR de captchas sin backend: la entrada es un tensor float32 `[batch, 3, 48, 320]` en orden de canales BGR normalizado a [-1, 1] y la salida son logits float32 `[batch, 40, 18762]` sobre un vocabulario de 18.762 clases. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento de texto tipo PP-OCRv6 small (sin detalle de capas en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no aplica; entrada de imagen fija 3 x 48 x 320 y salida de 40 pasos |
| Tipos de cuantizacion | fp16 (archivo `model_fp16.onnx`); no se documentan otras variantes |
| Idiomas soportados | no disponibles (el autor indica que falla en cyrillic y fuentes estilizadas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp16) |

## Arquitectura y entrenamiento

El modelo sigue la familia PP-OCRv6 en su variante small, exportada a ONNX. La entrada es `pixel_values` en float32 con forma `[batch, 3, 48, 320]`, normalizada a [-1, 1] y con canales en orden BGR "como en el procesador original". La salida es `logits` en float32 con forma `[batch, 40, 18762]`, es decir, 40 pasos de decodificación sobre 18.762 clases, donde el índice 0 corresponde al token en blanco. El vocabulario se distribuye aparte en `character_list.txt`, con un carácter por línea.

El checkpoint corresponde a la época 1, paso 1788 (`small_kd_all_v2`), entrenado en ejecuciones propias distintas de las del modelo medium (`all24_v1`). Se entrenó con 22 tipos de entrenamiento, incluidos los estilos sonar. No se documentan en la información disponible el número total de tokens, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Los pesos pueden regenerarse desde el checkpoint de Transformers con el script incluido en el repositorio (`python tools/export_demo_onnx.py --repo-id Titlehhhh/captchaocr-ppocrv6-small --out build/model_fp16.onnx`).

## Capacidades

- Reconocimiento OCR de captchas en 40 pasos sobre un vocabulario de 18.762 clases, con 22 estilos de evaluación reservados.
- Ejecución en navegador mediante ONNX Runtime Web, según indica la model card.
- Estilos sonar incluidos explícitamente en el entrenamiento (22 tipos).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe generalizada; el propio autor advierte de fallos en cyrillic.
- No se documenta visión general ni audio; la tarea es específicamente OCR de captcha.

## Casos de uso

- Demostración interactiva en navegador: el artefacto está exportado a ONNX fp16 y pensado para ONNX Runtime Web, por lo que se puede cargar directamente en el cliente y ejecutar inferencia sobre el canvas sin servidor de inferencia.
- Pruebas de accesibilidad automatizadas sobre formularios propios: aplicar el modelo a captchas generados por el propio servicio para verificar que la tasa de reconocimiento es la esperada antes de desplegarlos.
- Evaluación comparativa de OCR ligero: usar los 22 estilos reservados y las métricas del autor (exactitud exacta de mediana 0,6925, exactitud exacta micro 0,5300, CER 0,0754) como línea base frente a alternativas.
- Integración en navegador o extensión para entornos de desarrollo: reconocer captchas de demonios de Minecraft y aplicaciones similares donde el autor indica que se entrenó con estilos representativos.
- Referencia para pipelines de exportación ONNX: el script del repositorio permite reproducir la conversión y adaptarla a otros checkpoints de la familia PP-OCRv6 small.
- Filtrado en canal de entrada de corpus: reducción de carga de revisión manual marcando automáticamente imágenes que el modelo resuelve con alta confianza, reservando el resto para revisión humana.

## Benchmarks y rendimiento

Resultados publicados por el autor en la evaluación de una etapa sobre 22 estilos reservados:

| Metrica | Valor |
|---|---|
| Exactitud exacta (mediana) | 0,6925 |
| Exactitud exacta (micro) | 0,5300 |
| CER | 0,0754 |

El autor advierte de que las cifras no son directamente comparables con las del modelo medium, que se evaluó sobre un split y un protocolo distintos. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0.0 GB según Hugging Face, compatible con ejecución en CPU y en navegador.
- VRAM estimada: no disponible de forma explícita; los pesos publicados están en fp16 y el artefacto está destinado a ONNX Runtime Web.
- GPU recomendadas: no se especifican; por el formato de entrada (3 x 48 x 320) y el tamaño del repositorio no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: esperable por el formato fp16 y el tamaño reducido, aunque el autor no documenta pruebas en GPU concretas.
- Opciones de despliegue: ONNX Runtime Web (opción prevista por el autor); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / E/S | Evaluacion | Licencia |
|---|---|---|---|---|
| CaptchaOCR PP-OCRv6 small (ONNX) | no disponible | entrada 3 x 48 x 320, salida 40 x 18762 | exacta mediana 0,6925, exacta micro 0,5300, CER 0,0754 (22 estilos) | Apache-2.0 |
| Titlehhhh/captchaocr-ppocrv6-medium | no disponible | no disponible | no comparable (split y protocolo distintos) | Apache-2.0 (según repositorio enlazado) |
| Titlehhhh/captchaocr-ppocrv6-small (safetensors) | no disponible | mismo checkpoint base que este ONNX | mismas cifras que la variante ONNX | Apache-2.0 (según repositorio enlazado) |
| PP-OCRv6 small original | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explícitamente que el checkpoint falla en cyrillic y en fuentes estilizadas.
- No es un sustituto directo del modelo medium; se entrenaron en ejecuciones separadas con configuraciones distintas.
- Las métricas del modelo small no son comparables con las del medium porque la evaluación se hizo sobre un split y un protocolo distintos.
- El checkpoint corresponde a la época 1 (paso 1788), por lo que puede no estar convergido.
- Riesgo de alucinación de caracteres en estilos fuera del entrenamiento: la exactitud exacta micro de 0,5300 implica que cerca de la mitad de las cadenas evaluadas no coincide completamente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo está orientado a captchas; conviene revisar el marco legal y los términos de servicio de los sitios cuyos captchas se pretendan procesar.
- No se documentan listas de sesgos ni composición del dataset de entrenamiento más allá de los 22 tipos mencionados.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-small_onnx)
- [Demo en navegador](https://titlehhhh.github.io/CaptchaOCR/demo/)
- [Modelo medium](https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium)
- [Checkpoint safetensors small](https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-small)
