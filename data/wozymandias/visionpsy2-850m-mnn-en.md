# wozymandias/VisionPsy2-850M-MNN-en

## Resumen

VisionPsy2-850M-MNN-en es la conversión al formato MNN del modelo visión-lenguaje VisionPsy2-850M, desarrollado originalmente por Tether AI Research (repositorio `qvac/VisionPsy2-850M`) y empaquetado por el usuario `wozymandias` para su uso en dispositivos Android. El modelo forma parte de VIdim, una aplicación Android de código abierto y gratuita que describe el entorno en voz alta para personas ciegas o con discapacidad visual, ejecutándose íntegramente en el teléfono sin conexión a la nube ni cuentas de usuario.

Se trata de un modelo de aproximadamente 850 millones de parámetros que procesa imagen y texto para generar descripciones en inglés. La conversión aplica cuantización de 4 bits (HQQ con bloques de 64 en el modelo de lenguaje y de 128 en el codificador visual), además de un recorte del cabezal de salida de 248 000 a 115 000 tokens siguiendo la técnica VocabTrim, lo que reduce el consumo de memoria y el tiempo de inferencia sin alterar la salida en inglés.

Su relevancia radica en demostrar que un modelo visión-lenguaje de este tamaño puede ejecutarse en un teléfono de gama media-baja de 2017 (Samsung Galaxy Note 8) con latencias de pocos segundos, habilitando aplicaciones de accesibilidad totalmente locales y privadas. La licencia Apache-2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (codificador visual + modelo de lenguaje); detalles internos no disponibles |
| Parametros totales | 850M (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits HQQ (bloque 64 en LM, bloque 128 en codificador visual), escalas fp16 |
| Idiomas soportados | inglés (salida); entrada de texto no especificada |
| Licencia | Apache-2.0 |
| Formato de pesos | MNN (`llm.mnn`, `llm.mnn.weight`, `visual.mnn`, `visual.mnn.weight`, `tokenizer.mtok`, `vocab_map.bin`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base VisionPsy2-850M (número de capas, dimensión oculta, tipo de atención o composición del dataset de entrenamiento). Se sabe que es un modelo de pipeline `image-text-to-text`, es decir, un sistema multimodal que combina un codificador visual con un modelo de lenguaje generativo. El repositorio incluye un fichero `ATTRIBUTIONS.md` heredado del modelo original que documenta linaje, datasets y licencias, pero su contenido no se reproduce en la información disponible.

La conversión realizada por `wozymandias` no modifica los valores de los pesos más allá de la cuantización: no hay fine-tuning. Las transformaciones aplicadas son tres: (1) conversión a MNN mediante `llmexport` con cuantización HQQ de 4 bits; (2) recorte del cabezal de salida de 248k a 115k tokens siguiendo VocabTrim (arXiv 2506.22694), con un fichero `vocab_map.bin` que mapea las filas conservadas a los ids originales; y (3) conversión del tokenizador al formato `tokenizer.mtok` de MNN. El embedding de entrada no se modifica. El cabezal recortado requiere la opción de sampler `vocab_map` de la rama MNN de VIdim (basada en MNN 3.6.2); el MNN estándar no la soporta.

## Capacidades

- Descripción de imágenes y escenas en inglés a partir de entrada visual y texto.
- Generación de texto descriptivo orientado a accesibilidad (lectura en voz alta del entorno).
- Respuesta a preguntas sobre el contenido de una imagen (pipeline image-text-to-text).
- Ejecución totalmente local en Android sobre GPU o CPU del dispositivo.
- Salida en inglés; la traducción a otros idiomas (serbio en VIdim) se delega a un modelo de traducción separado.
- No se documentan capacidades de tool calling, agentes, matemáticas avanzadas ni modo de razonamiento explícito.
- Capacidades multilingües: limitadas al inglés en la salida según la información disponible.

## Casos de uso

- Accesibilidad para personas ciegas o con discapacidad visual: la aplicación VIdim usa el modelo para describir escenas cotidianas en voz alta directamente en el teléfono, sin enviar imágenes a ningún servidor, lo que preserva la privacidad del usuario.
- Asistencia en movilidad: el usuario apunta la cámara y recibe una descripción en pocos segundos, adecuada para identificar obstáculos, objetos o texto del entorno en tiempo real en un dispositivo de gama media.
- Aplicaciones de lectura de entorno sin conectividad: al ejecutarse íntegramente en el dispositivo, funciona en zonas sin cobertura o en contextos donde no se permite el envío de datos a la nube.
- Prototipado de asistentes visuales embebidos: desarrolladores Android pueden integrar el modelo MNN en apps de asistencia visual, catalogación de imágenes o verificación de contenido sin depender de APIs externas.
- Investigación en modelos multimodales de borde: sirve como referencia para estudiar técnicas de compresión (cuantización HQQ 4 bits, VocabTrim) y su impacto en la latencia y la memoria en hardware móvil.
- Base para fine-tuning o adaptación a otros idiomas: al conservar el embedding de entrada intacto y publicar el mapeo de vocabulario, permite experimentar con cabezales de salida en otras lenguas o dominios sobre la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que, en pruebas sobre un Samsung Galaxy Note 8 (2017), el modelo describe escenas cotidianas con claridad, responde en pocos segundos y es aproximadamente el doble de rápido que el modelo mayor que VIdim usaba anteriormente. No se proporcionan métricas cuantitativas de latencia, throughput ni precisión.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 0,6 GB; los pesos cuantizados a 4 bits suman aproximadamente 490 MB (modelo de lenguaje) más 63 MB (codificador visual), por lo que se requiere del orden de 0,6-1 GB de memoria libre en el dispositivo.
- GPU recomendadas: no aplica GPU de escritorio; el objetivo es la GPU o CPU integrada de un teléfono Android. Se ha validado en un Samsung Galaxy Note 8 (2017).
- Cabe en GPU de consumo: no es el caso de uso; está diseñado para hardware móvil, no para RTX 4090, A100 o H100.
- Opciones de despliegue: MNN (versión 3.6.2 con la rama de VIdim que soporta el sampler `vocab_map`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: respuestas en "pocos segundos" en Galaxy Note 8 según la model card; sin cifras concretas disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| VisionPsy2-850M-MNN-en | ~850M | no disponible | MNN (Android) | Apache-2.0 | Versión empaquetada para móvil, salida en inglés |
| VisionPsy2-850M (base) | ~850M | no disponible | Pesos originales (no especificado) | Apache-2.0 | Modelo original de Tether AI Research, sin cuantizar |
| Modelo previo de VIdim | no disponible | no disponible | MNN (Android) | no disponible | Mayor que el actual; el nuevo es ~2x más rápido según la model card |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (por ejemplo, otros VLM de ~1B para móvil) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al ser un modelo entrenado con datos no especificados, puede heredar sesgos de esos datasets.
- Riesgo de alucinación: inherente a los modelos generativos; las descripciones de escenas pueden contener errores, algo crítico en una aplicación de accesibilidad.
- Limitaciones de idioma: la salida está recortada al vocabulario inglés (115k tokens de 248k); no genera texto en otros idiomas sin un modelo de traducción adicional.
- Compatibilidad restringida: el cabezal recortado exige la opción `vocab_map` de la rama MNN de VIdim (basada en MNN 3.6.2); el MNN estándar no lo lee, lo que limita su uso fuera de esa app.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse además las licencias de los datasets listados en `ATTRIBUTIONS.md` del repositorio original.
- Verificación de integridad: la app comprueba los hashes SHA-256 de cada fichero antes de usarlo; cualquier modificación de los pesos invalida ese control.
- Contexto y arquitectura interna no documentados: dificulta evaluar su idoneidad para tareas fuera de la descripción de imágenes.
- Rendimiento validado en un único dispositivo antiguo (Galaxy Note 8); el comportamiento en otros hardware no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wozymandias/VisionPsy2-850M-MNN-en
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Paper VocabTrim: arXiv 2506.22694
- Repositorio MNN (Alibaba): https://github.com/alibaba/MNN
