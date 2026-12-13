# sinkect/PaddleOCR-VL-1.8-GGUF-Q4

## Resumen

PaddleOCR-VL-1.8-GGUF-Q4 es una cuantizacion GGUF del modelo PaddleOCR-VL-1.8, publicado por el usuario sinkect a partir del modelo oficial de PaddlePaddle. Se trata de un modelo especializado en reconocimiento optico de caracteres (OCR) con capacidad de vision, disenado para transcribir regiones de texto en imagenes. Su proposito no es la generacion de texto general, sino la conversion fiable de recortes (crops) de una unica region de texto a texto plano.

El modelo base PaddleOCR-VL-1.8 es un modelo multimodal pequeno, con aproximadamente 466 millones de parametros, que combina un decodificador de lenguaje con un proyector de vision. Esta version cuantizada reduce el peso de 1,69 GB (BF16 oficial) a 856 MB mediante cuantizacion Q4_K_M del decodificador y Q8_0 del proyector, lo que permite ejecutarlo en entornos con recursos muy limitados, incluido el navegador mediante wllama.

Su relevancia actual radica en que ofrece OCR de calidad cercana al modelo original en un paquete de menos de 1 GB, con licencia Apache-2.0 y compatibilidad con el ecosistema llama.cpp. Esto lo hace atractivo para aplicaciones de digitalizacion de documentos, pipelines de extraccion de texto y despliegues en el borde (edge) o en cliente, donde no es viable cargar modelos multimodales grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de vision-lenguaje (decodificador transformer + proyector de vision) |
| Parametros totales | 466.654.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (decodificador), Q8_0 (proyector de vision) |
| Idiomas soportados | no disponible (validado en japones, coreano y chino segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: decodificador y mmproj) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por un decodificador de lenguaje y un proyector de vision que transforma las representaciones visuales en tokens compatibles con el decodificador. El modelo base PaddleOCR-VL-1.8 esta disenado especificamente para tareas de OCR: recibe una imagen correspondiente a una unica region de texto y genera su transcripcion. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La cuantizacion se realizo con `llama-quantize` en Q4_K_M para el decodificador y con `requant_mmproj.py` para el proyector, partiendo del GGUF oficial en BF16. Segun el autor, no se alteraron los pesos mas alla de la cuantizacion, y la salida del proyector cuantizado se verifico como identica a la del BF16 en recortes de texto en japones, coreano y chino. Esta validacion es relevante porque el proyector es la parte mas sensible a la cuantizacion en modelos de vision-lenguaje.

## Capacidades

- Reconocimiento optico de caracteres sobre recortes de una unica region de texto.
- Transcripcion de texto en imagenes con soporte validado para japones, coreano y chino.
- Procesamiento multimodal imagen a texto mediante proyector de vision.
- Compatibilidad con el ecosistema llama.cpp a traves de `llama-mtmd-cli`.
- Ejecucion en navegador mediante wllama.
- Soporte de plantilla de chat con `--jinja` y decodificacion determinista con `--temp 0`.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo transcribe recortes de lineas o bloques de texto de facturas, formularios y contratos, integrándose en pipelines de preprocesado que segmentan la pagina en regiones antes de llamar al modelo.
- Extraccion de texto en aplicaciones de escritorio sin conexion: al pesar menos de 1 GB y funcionar con llama.cpp, puede empaquetarse en herramientas locales de captura de pantalla y OCR sin depender de servicios en la nube.
- OCR en el navegador: gracias a la integracion con wllama, permite transcribir imagenes directamente en el cliente, evitando enviar documentos sensibles a servidores externos.
- Procesamiento de documentos multilingues en Asia Oriental: la validacion en japones, coreano y chino lo hace adecuado para digitalizar material en esos idiomas, con la salvedad de que el resto de idiomas no esta documentado.
- Automatizacion de entrada de datos: en flujos de captura de tickets, albaranes o etiquetas, el modelo convierte cada region de texto en un campo estructurado que despues se valida con reglas o con un LLM mayor.
- Sistemas de accesibilidad: transcripcion de texto presente en imagenes para lectores de pantalla o herramientas de lectura asistida en dispositivos de bajos recursos.
- Moderacion y busqueda de contenido en imagenes: extraccion de texto de capturas para indexacion y busqueda posterior en bases de datos documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada por el autor es cualitativa: la salida del proyector cuantizado Q8_0 fue identica a la del BF16 en recortes de texto en japones, coreano y chino.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M con proyector Q8_0, dado que el total de ficheros es de 856 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1050 en adelante) e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli`, y wllama para ejecucion en navegador.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-GGUF-Q4 (este) | 466 M | no disponible | GGUF (Q4_K_M + Q8_0) | Apache-2.0 | Hugging Face |
| PaddleOCR-VL-1.8-GGUF oficial | 466 M | no disponible | GGUF BF16 (1,69 GB) | Apache-2.0 | Hugging Face |
| PaddleOCR-VL-1.8 (base) | 466 M | no disponible | safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento frente a alternativas de OCR en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo espera un recorte de una unica region de texto; no esta pensado para procesar paginas completas ni documentos con maquetacion compleja sin segmentacion previa.
- El prompt debe ser exactamente `OCR:`; otros prompts pueden degradar la salida.
- La validacion multilingue documentada se limita a japones, coreano y chino; el comportamiento en otros idiomas no esta verificado.
- Riesgo de alucinacion y de errores de transcripcion en imagenes de baja calidad, rotadas o con ruido, comun en modelos OCR pequenos.
- La cuantizacion Q4_K_M del decodificador puede introducir diferencias frente al BF16 en textos con caracteres poco frecuentes, aunque el autor solo verifico el proyector.
- Es una cuantizacion de terceros (sinkect), no una publicacion oficial de PaddlePaddle; conviene validar la calidad en el dominio de uso antes de produccion.
- Requiere ambos ficheros (decodificador y mmproj); usar solo uno de ellos no funciona.
- Licencia Apache-2.0, que permite uso comercial, pero se hereda del modelo base y debe respetarse la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinkect/PaddleOCR-VL-1.8-GGUF-Q4
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- GGUF oficial BF16: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8-GGUF
- wllama: https://github.com/ngxson/wllama
