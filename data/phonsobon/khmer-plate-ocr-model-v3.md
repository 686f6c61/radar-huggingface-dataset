# phonsobon/khmer-plate-ocr-model-v3

## Resumen

`phonsobon/khmer-plate-ocr-model-v3` es un modelo de OCR especializado en matrículas de vehículos camboyanas (escritura jemer, km) desarrollado por el usuario phonsobon y publicado en Hugging Face con acceso restringido (gated). Resuelve una tarea de visión muy concreta: la conversión imagen-a-texto de placas de matrícula reales captadas en condiciones de cámara no controladas, lo que lo aleja de un OCR genérico y lo orienta a despliegues de visión artificial en escenarios de tráfico, control de accesos y logística.

El artefacto se distribuye en formato ONNX (pipeline `image-to-text`) con un tamaño de repositorio de 1,3 GB, y declara soporte para los idiomas jemer e inglés. El modelo se ha ajustado sobre dos conjuntos de datos del propio autor (`phonsobon/khmer-plate-real-camera` y `phonsobon/khmer-plate-ocr`), lo que sugiere un enfoque de entrenamiento centrado en capturas con cámara real y placas anotadas.

Su relevancia actual es acotada pero clara: cubre un nicho que los modelos OCR multilenguaje genéricos suelen resolver mal (caracteres jemeres sobre placas, tipografías de matrícula y ruido de cámara), y lo hace con un formato ONNX listo para inferencia en producción. La falta de licencia declarada y el acceso gated obligan a revisar términos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de reconocimiento de texto sobre imagen; no especificada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizaciones concretas no declaradas) |
| Idiomas soportados | jemer (km) e ingles (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Tamano del repositorio | 1,3 GB |
| Pipeline | image-to-text |
| Acceso | restringido (gated, requiere aceptar condiciones en Hugging Face) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. Los metadatos indican unicamente que se trata de un modelo de OCR exportado a ONNX para la tarea de imagen-a-texto, orientado a matrículas camboyanas, con capacidad declarada para jemer e ingles. No se indican niveles de encoder/decoder, mecanismos de atención, resolucion de entrada ni si existe una etapa previa de deteccion de la placa o un recorte previo.

Respecto al entrenamiento, los metadatos enlazan dos conjuntos de datos del mismo autor: `phonsobon/khmer-plate-real-camera` y `phonsobon/khmer-plate-ocr`. El primero apunta a imagenes captadas con camaras reales, lo que sugiere entrenamiento sobre condiciones de iluminacion, angulos y ruido realistas; el segundo parece ser el corpus OCR base. No se especifican numero de tokens, composicion del dataset, fases de preentrenamiento, ni si hubo ajuste fino con RLHF o DPO (en una tarea de OCR supervisado esto ultimo es poco habitual). Tampoco se documenta si incluye deteccion de placa integrada o solo reconocimiento.

## Capacidades

- Reconocimiento óptico de caracteres sobre imágenes de matrículas de vehículos camboyanas, con soporte declarado de escritura jemer (km) e inglesa (en).
- Pipeline imagen-a-texto para extraer directamente la transcripción de la placa a partir de una imagen.
- Formato ONNX, lo que facilita la integración en infraestructuras de inferencia sin dependencias de framework Python específicas.
- No se ha documentado soporte de tool calling, function calling ni orquestación de agentes.
- No se ha documentado modo de razonamiento (thinking), capacidades de visión genérica, audio, ni generación de texto fuera del ámbito OCR.
- No se ha documentado capacidades multilingües más allá de jemer e ingles declarados.
- No se ha documentado deteccion de objetos, segmentacion de placa ni normalizacion/validacion del formato de matrícula.

## Casos de uso

- Control de accesos en aparcamientos y recintos privados en Camboya: el modelo transcribe la matrícula de la imagen captada por la cámara de entrada y el sistema la contrasta con listas de vehículos autorizados; el formato ONNX permite desplegarlo en edge junto a la cámara.
- Peaje y gestión de vías en entornos camboyanos: lectura automática de matrículas para facturación o registro de paso, con soporte nativo de caracteres jemeres que reduce errores frente a OCR genéricos.
- Reconocimiento de matrículas en flotas empresariales: registro automático de entrada/salida de vehículos con OCR local, sin necesidad de infraestructura en la nube, gracias a la exportación ONNX.
- Verificación documental en seguros y siniestros: extracción de la matrícula a partir de fotografías tomadas por el asegurado o el peritaje, reduciendo la captura manual en expedientes.
- Digitalización de inventarios de vehículos en concesionarios y depósitos: a partir de fotos de matrícula se genera el identificador del vehículo para base de datos, con soporte de idioma dual jemer/inglés en placas mixtas.
- Integración en aplicaciones móviles o soluciones de smart city: inferencia on-device o en pasarela edge con ONNX Runtime, útil en escenarios de bajo ancho de banda o requisitos de privacidad de datos.
- Auditoría y trazabilidad en estaciones de servicio o logística: registro fotográfico con transcripción automática de matrícula para conciliación de operaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con un repositorio ONNX de 1,3 GB, el modelo cabe razonablemente en GPUs de 4-8 GB en FP32/FP16, aunque la cifra real depende de la arquitectura y de la resolución de entrada, no especificadas.
- GPU recomendadas: no disponible; perfiles de despliegue típicos de OCR ONNX (RTX 3060/4060, RTX 4090, A100, H100) son compatibles a nivel de formato, pero no hay datos de rendimiento por GPU.
- Cabe en GPU de consumo: presumiblemente sí hasta 8 GB de VRAM si se usa ONNX Runtime en FP16, aunque no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integración vía Triton Inference Server, o cualquier runtime compatible con ONNX. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo OCR ONNX).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phonsobon/khmer-plate-ocr-model-v3 | OCR de matrículas, ONNX | km, en | imagen (resolución no disponible) | no disponible | Hugging Face, gated |
| Tesseract (LSTM) | OCR genérico | múltiple, jemer limitado | imagen | Apache 2.0 | open source, ampliamente disponible |
| PaddleOCR | OCR genérico | múltiple, jemer parcial | imagen | Apache 2.0 | open source |
| EasyOCR | OCR genérico | múltiple | imagen | Apache 2.0 | open source |

La comparativa detallada de rendimiento no es posible porque no hay benchmarks publicados en la información disponible para este modelo; los modelos generalistas son alternativas por disponibilidad y licencia, pero no están especializados en placas camboyanas y su cobertura real de jemer puede ser inferior.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o revisar la model card tras aceptar el acceso gated.
- Acceso restringido: el repositorio requiere aceptar condiciones en Hugging Face, lo que puede impedir su uso automatizado en CI/CD o despliegues sin gestión previa de credenciales.
- Sesgo desconocido: al estar entrenado con datasets del propio autor centrados en matrículas camboyanas, el rendimiento puede degradarse con placas de otras regiones, tipografías o formatos.
- Riesgo de alucinación en OCR: sin validación posterior (checksum, formato, longitud), el modelo puede generar transcripciones incorrectas con alta confianza; se recomienda combinar con reglas de validación de matrícula.
- Cobertura lingüística limitada a km/en: otras lenguas de placas regionales o mixtas no están contempladas.
- Sin detalles de arquitectura ni benchmarks: la evaluación objetiva requiere pruebas propias con el dataset de validación del propio caso de uso.
- Restricciones de producción: no se documentan tolerancias a baja luz, movimiento, ángulos oblicuos ni oclusiones; deben validarse empíricamente antes de ponerlo en servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phonsobon/khmer-plate-ocr-model-v3
- Dataset de imágenes reales de cámara: https://huggingface.co/datasets/phonsobon/khmer-plate-real-camera
- Dataset OCR de placas: https://huggingface.co/datasets/phonsobon/khmer-plate-ocr
