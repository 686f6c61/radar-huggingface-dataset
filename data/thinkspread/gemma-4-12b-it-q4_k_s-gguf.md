# thinkspread/gemma-4-12b-it-Q4_K_S-GGUF

## Resumen

Gemma 4 12B IT es un modelo de lenguaje conversacional desarrollado por Google, distribuido bajo licencia Apache 2.0. Esta ficha cubre la cuantización Q4_K_S en formato GGUF publicada por el usuario thinkspread, derivada directamente de los pesos safetensors oficiales de Google mediante `convert_hf_to_gguf.py` y cuantizada con `llama-quantize` sin imatrix. El resultado es un fichero de 7,17 GB que incluye además un proyector multimodal (`mmproj-f16.gguf`, 0,12 GB) que habilita entrada de imágenes.

El modelo cuenta con 11.907.350.576 parámetros totales (aproximadamente 11,9 mil millones) y está orientado a uso conversacional con soporte de visión. La relevancia de esta publicación concreta radica en que es el par de ficheros contra el que se ejecutaron las pruebas de la matriz de soporte de tempo9 1.2.2 y del port de Gemma 4, lo que la convierte en una referencia práctica para validar despliegues locales con entrada multimodal.

La cuantización Q4_K_S reduce el peso a un tamaño manejable para equipos de consumo, manteniendo el proyector de visión en F16 para no degradar la calidad de las imágenes. El repo acumula 265 descargas y fue creado el 24 de octubre de 2026, con última actualización el 3 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), con encoder de visión (mmproj) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (GGUF); proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gemma-4-12b-it-Q4_K_S.gguf`, `mmproj-f16.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia Gemma 4 de Google. Se trata de un transformer con 11,9 mil millones de parámetros, acompañado de un proyector multimodal independiente (`mmproj-f16.gguf`) que actúa como encoder de visión y permite procesar imágenes junto con texto. La conversión a GGUF se realizó con la herramienta oficial `convert_hf_to_gguf.py` de llama.cpp y la cuantización con `llama-quantize` en modo Q4_K_S sin imatrix.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas específicas más allá de lo que implica la familia Gemma 4. El tamaño del fichero cuantizado (7,17 GB) difiere del publicado por unsloth para el mismo esquema (6,76 GB), diferencia que el autor atribuye al proceso de cuantización sin imatrix.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal de imágenes a través del proyector `mmproj-f16.gguf`, servida como `image_url` en data URI al endpoint `/v1/chat/completions`.
- Transcripción de texto presente en imágenes: el autor reporta lectura exacta de tres líneas de texto de un cartel y del texto "PIER 37" en pruebas con tempo9 sobre un M5 Pro de 24 GB.
- Compatibilidad con endpoints estilo OpenAI (`endpoints_compatible` en los tags).
- Soporte de razonamiento y código: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.

## Casos de uso

- Validación de despliegues locales multimodales: el par de ficheros es el que se usó para las pruebas de la matriz de soporte de tempo9 1.2.2 y del port de Gemma 4, por lo que sirve como referencia para verificar que un entorno local procesa imágenes correctamente.
- Extracción de texto de imágenes (OCR ligero): enviando una imagen como data URI, el modelo transcribe texto de carteles, etiquetas o capturas, útil en tareas de digitalización de documentos sencillos.
- Asistente conversacional en local: con 7,17 GB en Q4_K_S, puede ejecutarse en equipos de consumo para atención al usuario sin depender de la nube.
- Prototipado de aplicaciones con visión: desarrolladores que necesiten integrar comprensión de imágenes en un pipeline compatible con la API de OpenAI pueden usar este GGUF con tempo9 u otros servidores compatibles.
- Análisis de capturas y figuras: descripción de contenido visual en herramientas de documentación o soporte técnico.
- Evaluación comparativa de cuantizaciones: al existir una versión de unsloth con distinto tamaño, permite comparar el impacto de la cuantización sin imatrix frente a otras variantes sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento cualitativo es la prueba del autor con tempo9 sobre un M5 Pro de 24 GB, en la que el modelo transcribió correctamente el texto de dos imágenes sintéticas de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5-8 GB para el modelo Q4_K_S, más unos 0,15 GB adicionales si se carga el proyector multimodal F16.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para uso solo texto; 10 GB o más si se usa visión con contexto amplio.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. El autor lo probó en un Apple M5 Pro de 24 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, tempo9 1.2.2 o superior (con descarga automática del `mmproj`), y otros servidores compatibles con GGUF y endpoints OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-12b-it Q4_K_S (thinkspread) | 11,9 B | no disponible | Q4_K_S, 7,17 GB | Apache 2.0 | Incluye mmproj F16; referencia de pruebas de tempo9 |
| gemma-4-12b-it Q4_K_S (unsloth) | 11,9 B | no disponible | Q4_K_S, 6,76 GB | Apache 2.0 | Mismo esquema, distinto proceso de cuantizacion |
| Modelos de ~12 B de otras familias | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- La cuantización Q4_K_S introduce pérdida de precisión respecto a los pesos originales en safetensors; no se han publicado evaluaciones del impacto en calidad.
- El proceso de cuantización se realizó sin imatrix, lo que puede afectar a la calidad en comparación con cuantizaciones guiadas por matriz de importancia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de tasas de error para esta variante.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Longitud de contexto: no disponible; planificar el despliegue sin asumir una ventana concreta.
- Aunque la licencia es Apache 2.0, conviene revisar los términos publicados por Google para el modelo base Gemma 4 antes de un uso comercial.
- El repo tiene pocas descargas (265) y ningún like; es una conversión de terceros, no una publicación oficial de Google.
- La calidad de la visión depende de cargar el `mmproj-f16.gguf` junto al modelo; sin él, el modelo funciona solo con texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thinkspread/gemma-4-12b-it-Q4_K_S-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
