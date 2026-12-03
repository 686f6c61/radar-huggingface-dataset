# tiraisoft/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-Basalt

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-abliterated-Basalt es un empaquetado en formato `.basalt` del modelo Qwen3.8-Flash-Next, publicado por el usuario tiraisoft para el motor de inferencia Basalt. Se trata de una conversión comunitaria del nivel de cuantización Q2_0 de la versión abliterated de SC117, que a su vez deriva de la cuantización GSQ-RCO de ISTA-DASLab sobre el checkpoint original de Qwen. El paquete es autocontenido e incluye tokenizador, pesos densos, expertos enrutados, proyector de visión y una cabeza de predicción multi-token (MTP) para decodificación especulativa.

El modelo subyacente emplea una arquitectura híbrida de mezcla de expertos (MoE) con capas de atención y capas SSM, 48 capas y 512 expertos enrutados con 10 activos por token más un experto compartido. Soporta entrada de texto e imágenes y una longitud de contexto de 262.144 tokens. La relevancia de este paquete reside en que permite ejecutar un modelo multimodal de gran tamaño en GPUs Blackwell (sm_120) manteniendo los expertos que no caben en VRAM en memoria del sistema, gracias al motor Basalt.

El componente "abliterated" indica que se ha eliminado deliberadamente la dirección de rechazo del modelo, lo que elimina las negativas a responder. Es un artefacto de investigación y experimentación, no un modelo oficial, y no cuenta con benchmarks publicados de velocidad ni de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp: híbrida SSM + atención, MoE con 48 capas y 4-way hyper-connections |
| Parametros totales | no disponible |
| Parametros activos | 10 expertos enrutados por token de 512, más experto compartido (total de parámetros no disponible) |
| Longitud de contexto | 262.144 tokens (262k) |
| Tipos de cuantizacion | Q2_0 en expertos enrutados; tipos mixtos GSQ-RCO en tensores densos; BF16 en proyector de visión; int8 en tabla de hyper-connection; IQ4_NL en tabla de embeddings n-gram |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.basalt` versión 2 (paquete único de 70,8 GB) |
| Tamano del repo | 70,8 GB |
| Motor de inferencia | Basalt (requiere GPU NVIDIA Blackwell, sm_120) |
| Cabeza MTP | Incluida, con vocabulario restringido a 106.299 tokens |

## Arquitectura y entrenamiento

La arquitectura interna se denomina `qwen4exp` y combina capas de atención completa con capas SSM en un patrón híbrido, donde la atención completa aparece cada cuarta capa. El modelo es un MoE con 512 expertos enrutados por capa, de los cuales 10 se activan por token, además de un experto compartido. Incorpora hyper-connections de 4 vías y una tabla de embeddings n-gram por capa en formato IQ4_NL de 28,8 GB. El paquete incluye un proyector de visión en BF16 (907 MB) que habilita la entrada de imágenes.

El proceso de cuantización pasó por varias etapas: ISTA-DASLab produjo la cuantización GSQ-RCO, SC117 aplicó la abliteración (eliminación de la dirección de rechazo) y generó los GGUF Q2_0, y tiraisoft construyó el paquete Basalt con la herramienta `tools/convert/convert.py`. Los pesos principales no se recuantizaron: los tensores densos conservan los tipos GSQ-RCO mixtos del origen y los expertos enrutados de las 48 capas permanecen en Q2_0.

La cabeza MTP no venía incluida en los GGUF de origen y se obtuvo del checkpoint BF16 original de Qwen mediante `mtp_fetch.py`. Sus 31 tensores se almacenan con expertos en Q2_0 y una sección densa ajustada. Es importante señalar que la cabeza de borrador no está abliterated: proviene del checkpoint original, aunque esto solo afecta a la velocidad de generación y no a las salidas, ya que el modelo principal verifica cada token propuesto. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multimodal, con entrada conjunta de texto e imágenes.
- Procesamiento de imágenes mediante proyector de visión BF16 integrado en el paquete.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa mediante cabeza MTP, que acelera la generación al proponer varios tokens por paso.
- Comportamiento sin rechazo (abliterated): el modelo no aplica negativas por contenido, lo que amplía el rango de respuestas pero elimina las salvaguardas de alineación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin dirección de rechazo en entornos controlados, comparando sus respuestas con las del checkpoint original para analizar qué cambia tras la abliteración.
- Procesamiento de documentos largos con imágenes: gracias a su contexto de 262k tokens y a la entrada multimodal, puede analizar informes extensos con figuras, tablas escaneadas o capturas integradas en un único pase.
- Experimentación con decodificación especulativa: la inclusión de la cabeza MTP y del vocabulario de borrador permite medir la tasa de aceptación de tokens y evaluar el rendimiento de Basalt frente a otros motores.
- Despliegue en hardware Blackwell con offloading: el motor Basalt mantiene en RAM del sistema los expertos que no caben en VRAM, lo que permite servir un MoE de gran tamaño en una sola GPU Blackwell sin clúster.
- Evaluación de cuantización extrema: el nivel Q2_0 sobre expertos enrutados con tipos mixtos GSQ-RCO en densos sirve para estudiar la degradación de calidad frente a cuantizaciones mayores del mismo modelo.
- Prototipado de asistentes visuales sin restricciones de contenido: en entornos de investigación donde se requiere ausencia de filtros de rechazo, el modelo puede emplearse para generar descripciones de imágenes o respuestas abiertas, asumiendo los riesgos asociados.
- Reproducibilidad de pipelines de conversión: los comandos documentados y las huellas sha256 de los archivos de origen permiten reconstruir el paquete y verificar la integridad de la cadena de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han publicado benchmarks de velocidad ni de calidad para esta conversión comunitaria.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 70,8 GB; los expertos enrutados suman 34,0 GB y la sección GGUF 32,8 GB. Con offloading de expertos a RAM del sistema, la VRAM necesaria puede reducirse, pero no se especifica un mínimo en la información disponible.
- GPU recomendadas: NVIDIA Blackwell con compute capability sm_120, requisito explícito del motor Basalt. No se documentan otras arquitecturas compatibles.
- Cabe en GPU de consumo: no disponible; el requisito de sm_120 limita la compatibilidad a GPUs Blackwell, y el tamaño del paquete sugiere que se necesita offloading incluso en esas GPUs.
- Opciones de despliegue: exclusivamente Basalt (`bin/basalt serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este formato `.basalt`.
- Contexto de ejecución: `--max-context` por defecto es 8.192; debe ajustarse explícitamente (el ejemplo de la model card usa 131.072).
- Latencia y throughput: no disponibles. La decodificación especulativa con la cabeza MTP puede mejorar la velocidad, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Este paquete (Basalt Q2_0) | MoE 512 expertos, 10 activos (total no disponible) | 262.144 | Q2_0 + GSQ-RCO mixto | qwen-community-1.0 | `.basalt`, motor Basalt |
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | Mismo modelo base | 262.144 | Q2_0 GGUF | qwen-community-1.0 | GGUF, motores compatibles con GGUF |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | Mismo modelo base | 262.144 | GSQ-RCO | qwen-community-1.0 | GGUF |
| Qwen/Qwen3.8-Flash-Next (original) | Mismo modelo base | 262.144 | BF16 | qwen-community-1.0 | Safetensors |

Las alternativas directas son las versiones anteriores de la misma cadena de conversión. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la dirección de rechazo se ha eliminado de forma deliberada, por lo que el modelo no aplica negativas de seguridad. No es adecuado para producción orientada al público sin filtros externos.
- La cabeza MTP no está abliterated y proviene del checkpoint original; puede aceptar menos tokens de borrador que una cabeza emparejada, lo que reduce la ventaja de la decodificación especulativa.
- Riesgo elevado de alucinación: la cuantización Q2_0 en los 512 expertos de las 48 capas es extremadamente agresiva y puede degradar la coherencia y la fidelidad factual frente al modelo original.
- Compatibilidad de hardware restringida: requiere GPU NVIDIA Blackwell (sm_120) y el motor Basalt; no hay soporte documentado para otras plataformas ni motores.
- Formato propietario: el paquete `.basalt` versión 2 solo se ejecuta con Basalt, lo que limita la portabilidad frente a GGUF.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe específico.
- Licencia qwen-community-1.0: es necesario revisar sus términos para uso comercial; la model card la etiqueta como "other" y enlaza al texto de licencia de Qwen.
- Conversión comunitaria sin benchmarks: no hay garantías de calidad ni de velocidad publicadas por el autor.
- El contexto por defecto es de 8.192 tokens; usar la ventana completa de 262k requiere configuración explícita y probablemente más memoria.
- Repositorio con 43 descargas y 0 likes: ecosistema de validación muy limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tiraisoft/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-Basalt
- Modelo base (GGUF abliterated): https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
