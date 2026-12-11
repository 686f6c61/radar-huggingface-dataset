# qompass/gemma-4-26B-A4B-it-qat-q4_0

## Resumen

Gemma 4 26B A4B IT es un modelo multimodal de tipo imagen-texto desarrollado por Google, distribuido aquí como espejo de un artefacto GGUF cuantizado con QAT (Quantization-Aware Training) en formato Q4_0. Este repositorio concreto, publicado por el usuario qompass bajo la etiqueta "estate-mirror", no es un build propio: el fichero es byte a byte idéntico al GGUF oficial de Google alojado en `google/gemma-4-26B-A4B-it-qat-q4_0-gguf`, verificado por hash sha256. El modelo base es `google/gemma-4-26B-A4B-it`, la variante instruida de la familia Gemma 4.

La arquitectura es `gemma4` con mezcla de expertos (MoE): 128 expertos con 8 activos por token, 30 capas, dimensión de embedding 2.816 y una longitud de contexto declarada de 262.144 tokens. El dato de safetensors del modelo base indica 25.233.142.046 parámetros totales, coherente con la denominación "26B" del nombre comercial. El sufijo "A4B" hace referencia a los parámetros activos por token, si bien el valor exacto de parámetros activos no se detalla en la información disponible.

Su relevancia práctica radica en que combina una ventana de contexto muy grande, capacidades multimodales de entrada de imagen y texto, y un proceso de cuantización realizado por el propio Google mediante QAT, lo que típicamente preserva mejor la calidad que una cuantización post-entrenamiento. El fichero GGUF de 14,4 GB es directamente utilizable en runtimes de inferencia local como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer con mezcla de expertos, MoE) |
| Parametros totales | 25.233.142.046 (dato safetensors del modelo base) |
| Parametros activos | no disponible (8 de 128 expertos activos por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | QAT Q4_0 (file_type 2, quantization_version 2) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (segun metadatos GGUF y model cards) |
| Formato de pesos | GGUF v3 (658 tensores); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con mezcla de expertos: 30 capas, 128 expertos en total y 8 expertos activados por token, con una dimensión de embedding de 2.816. Esta configuración MoE permite que el coste computacional por token sea muy inferior al que implicaría activar los 25.233 millones de parámetros completos, manteniendo una capacidad de representación elevada. El contexto máximo declarado en la cabecera GGUF es de 262.144 tokens.

La variante IT está ajustada para instrucciones y conversación, y el pipeline declarado es `image-text-to-text`, lo que confirma que el modelo base acepta entradas de imagen además de texto. El artefacto aquí publicado es una cuantización Q4_0 obtenida mediante Quantization-Aware Training, es decir, el propio proceso de entrenamiento incorpora la simulación de cuantización, lo que suele reducir la degradación de calidad frente a cuantizaciones post-entrenamiento. No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

Conviene señalar que este repositorio no incluye el fichero `mmproj` de proyección visual que el repositorio upstream distribuye por separado. Por tanto, el espejo contiene únicamente los pesos del modelo de lenguaje cuantizados; para explotar la entrada de imagen sería necesario obtener el proyector multimodal desde el repositorio oficial de Google.

## Capacidades

- Generación de texto conversacional en modo instrucciones, orientado a diálogo multi-turno.
- Procesamiento de entrada multimodal imagen-texto a nivel de modelo base (pipeline `image-text-to-text`), aunque este espejo no incluye el proyector visual necesario para habilitarla por sí solo.
- Razonamiento de contexto largo gracias a una ventana de hasta 262.144 tokens.
- Capacidad de ejecución local eficiente gracias a la arquitectura MoE con 8 expertos activos por token.
- Cuantización QAT que preserva el comportamiento del modelo original con menor huella de memoria.
- Soporte de tool calling, function calling y flujos de agentes: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con 262.144 tokens de contexto, el modelo puede ingerir contratos, informes anuales o expedientes completos en una sola pasada y responder preguntas sobre su contenido sin necesidad de fragmentación ni recuperación externa.
- Asistentes conversacionales de larga duración: la ventana de contexto permite mantener historiales de conversación muy extensos, útil en atención al cliente o soporte técnico donde el usuario retoma temas tras muchas interacciones.
- Inferencia local en estaciones de trabajo: al ser un GGUF Q4_0 de 14,4 GB, puede desplegarse con llama.cpp u Ollama en equipos con GPU de consumo alta o incluso en configuraciones con memoria unificada, sin depender de servicios en la nube.
- Analítica de código sobre repositorios: el contexto largo facilita tareas de revisión, resumen y explicación de bases de código de tamaño medio dentro de una única ventana.
- Generación aumentada por recuperación (RAG) con contexto masivo: en lugar de seleccionar unos pocos fragmentos, se pueden inyectar decenas de documentos completos y dejar que el modelo razone sobre ellos, reduciendo la pérdida de información típica de los pipelines RAG clásicos.
- Despliegue en entornos con requisitos de soberanía del dato: al ejecutarse íntegramente en infraestructura propia y bajo licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la organización.
- Evaluación y experimentación en investigación: la combinación de MoE, contexto largo y cuantización QAT lo convierte en una plataforma útil para estudiar el impacto de la cuantización en tareas de razonamiento prolongado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,4 GB solo para los pesos en Q4_0; hay que añadir la memoria de la caché KV, que con 262.144 tokens de contexto puede ser muy elevada y crecer linealmente con la longitud de la secuencia.
- GPU recomendadas: para contexto corto y moderado, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para alojar los pesos. Para explotar contextos muy largos o servir múltiples peticiones concurrentes se recomiendan A100 (40/80 GB) o H100 (80 GB).
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más, siempre que se limite la longitud de contexto y el tamaño de la caché KV; en tarjetas de 24 GB hay margen adicional.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF v3. Para servir el modelo base sin cuantizar en producción, vLLM o TGI sobre los pesos safetensors.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-qat-q4_0 (este) | 25.233 M totales, MoE 8/128 | 262.144 | apache-2.0 | GGUF Q4_0 | Espejo del build oficial QAT de Google |
| google/gemma-4-26B-A4B-it | 25.233 M totales | 262.144 | apache-2.0 | safetensors | Modelo base sin cuantizar; requiere más VRAM |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 25.233 M totales | 262.144 | apache-2.0 | GGUF Q4_0 + mmproj | Repositorio upstream oficial, incluye proyector visual |

La comparativa se limita a las variantes de la misma familia porque la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- Este repositorio es un espejo de un artefacto ajeno; no se han realizado validaciones de calidad más allá de la comprobación de integridad por hash y el escaneo de intake declarado por el autor del espejo.
- El fichero `mmproj` de proyección visual no está incluido, por lo que las capacidades de entrada de imagen no son utilizables directamente con este holding; es necesario descargar el proyector desde el repositorio oficial de Google.
- Los idiomas soportados no están documentados en la información disponible; no debe asumirse cobertura multilingüe sin verificación previa.
- Riesgo de alucinación: inherente a los modelos de lenguaje generativos; no se han publicado evaluaciones específicas de fidelidad para esta variante cuantizada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0 según los metadatos GGUF y las model cards, con enlace a la licencia específica de Gemma 4 de Google; conviene revisar los términos de uso de Gemma antes de un despliegue comercial, ya que la licencia declarada remite a documentación adicional de Google.
- La caché KV con contextos cercanos a 262.144 tokens puede consumir más memoria que los propios pesos, lo que limita en la práctica el contexto utilizable en hardware de consumo.
- No se dispone de datos de benchmarks, latencia ni throughput que permitan estimar el rendimiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qompass/gemma-4-26B-A4B-it-qat-q4_0
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio upstream del GGUF QAT oficial: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
