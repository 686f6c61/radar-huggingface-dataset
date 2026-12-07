# Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image

## Resumen

MedGemma 2 26B-A4B con LexiSuite es una imagen de arranque USB que integra el modelo médico MedGemma 2 26B-A4B de Google, cuantizado a Q4_K_M, junto con el motor de inferencia LexiEngine y el panel de control LexiPanel, ambos escritos en Rust. El paquete lo publica el usuario Wa1k3r en Hugging Face y su objetivo es eliminar toda la fricción de despliegue: se escribe la imagen en un lápiz USB de 32 GB o más, se arranca el equipo desde él y el modelo queda operativo en local sobre una GPU Vulkan, sin descargas ni configuración de motores ni dependencia de la nube.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, según la nomenclatura A4B del nombre. Incluye una torre de visión (versión 2 de la conversión propia del autor) que le permite procesar imágenes, y se complementa con Kokoro para síntesis de voz y Moonshine para reconocimiento de voz dentro del chat del panel.

Es relevante porque demuestra un patrón de distribución de IA local para hardware de consumo: un modelo médico multimodal de gran tamaño, cuantizado a 16,9 GB, que cabe íntegramente en una Radeon RX 7900 XTX de 24 GB y se sirve mediante una pila completa de sistema operativo, motor y panel empaquetada en una sola imagen reproducible con sumas SHA-256 verificables. No obstante, es una compilación de desarrollo, no apta para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con torre de visión |
| Parametros totales | 26 000 millones (26B) |
| Parametros activos | 4 000 millones (A4B) |
| Longitud de contexto | no disponible (probado con prompts de hasta 48 372 tokens) |
| Tipos de cuantizacion | Q4_K_M (cuantizador propio de LexiSuite desde el checkpoint BF16 de Google) |
| Idiomas soportados | en |
| Licencia | health-ai-developer-foundations (modelo); LexiSuite: uso privado, investigación y educativo gratuito, comercial 100 USD por instancia y año |
| Formato de pesos | GGUF (16,9 GB); torre de visión en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base, google/medgemma-2-26B-A4B-it, es un transformer de mezcla de expertos de la familia Gemma 4 orientado al dominio médico, con 26B parámetros totales y 4B activos por token. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; la model card del autor se centra en el empaquetado y no en el entrenamiento del modelo base.

La innovación técnica destacable está en la pila de despliegue: LexiEngine es un motor de inferencia escrito en Rust que corre sobre Vulkan, con soporte de la torre de visión mediante la variable `LEXI_GEMMA4_VISION=1` y el flag `--mmproj`. La cuantización Q4_K_M se realizó directamente desde el checkpoint BF16 de Google con el cuantizador propio de LexiSuite, y los pesos se verifican por SHA-256 tras leerlos de la imagen construida. El sistema operativo (LexiOS sobre Linux 7.4 con LexiKernel) y el panel (LexiPanel) completan una pila íntegramente en Rust.

## Capacidades

- Generación de texto y razonamiento en dominio médico, orientado a investigación y desarrollo.
- Procesamiento de imágenes (image-text-to-text) mediante torre de visión integrada; el codificador se ejecuta en la GPU.
- Tool calling / function calling con respuestas estructuradas en las rutas de chat, responses y messages (6 de 6 pruebas superadas).
- Conversaciones multi-turno con prompts largos: se probaron entradas de hasta 48 372 tokens.
- Entrada y salida de voz en el chat del panel mediante Moonshine (reconocimiento) y Kokoro (síntesis).
- Capacidades multilingües limitadas al inglés (`en`).
- Despliegue local completo sin conexión a la nube.

## Casos de uso

- Investigación médica asistida en local: el modelo permite explorar casos, resumir literatura o generar hipótesis sobre un equipo con GPU de consumo, sin enviar datos de pacientes a servicios externos, gracias a que toda la pila corre en la máquina.
- Análisis de imágenes médicas en entorno de desarrollo: con la torre de visión activada y el codificador en la GPU (unos 9 segundos por imagen en una RX 7900 XTX), sirve para prototipar pipelines de image-text-to-text sobre radiografías o informes escaneados.
- Evaluación de modelos médicos en laboratorios con hardware AMD: la imagen Vulkan/RDNA3 permite probar un MoE de 26B en tarjetas Radeon sin depender de CUDA, útil para equipos que ya tienen estaciones con RX 7900 XTX.
- Docencia y formación: al arrancar desde USB en cualquier PC compatible, se puede montar un entorno de demostración reproducible con modelo, motor y panel en minutos, ideal para talleres sobre IA local.
- Prototipado de asistentes clínicos con tool calling: las rutas de chat devuelven llamadas estructuradas, lo que permite integrar el modelo en flujos que consulten bases de datos de protocolos o calculadoras médicas antes de responder.
- Desarrollo de interfaces de voz para entornos sanitarios: la combinación de Moonshine y Kokoro en el panel permite construir demos de dictado y respuesta hablada sin salir del equipo.
- Validación de despliegues reproducibles: las sumas SHA-256 de la imagen y de los pesos permiten auditar que el modelo servido es exactamente el esperado, útil en entornos regulados de I+D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta pruebas funcionales del empaquetado: 62 de 62 respuestas idénticas palabra por palabra a la ejecución de referencia, prompts de hasta 48 372 tokens respondidos, 6 de 6 tool calls estructuradas correctas y 4 imágenes procesadas con el codificador en la tarjeta a unos 9 segundos por imagen.

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa 16,9 GB; se necesita una GPU con al menos 24 GB para alojarlo completo junto con la torre de visión y los buffers de contexto.
- GPU recomendada: Radeon RX 7900 XTX (24 GB, RDNA3), que es la tarjeta de referencia probada; otras tarjetas Vulkan con memoria suficiente también son compatibles según la documentación de LexiSuite.
- No cabe en GPUs de consumo con 8, 12 o 16 GB; para ese perfil el autor remite a la imagen más pequeña MedGemma 2 E4B.
- Almacenamiento: lápiz USB de 32 GB o más (la imagen escrita ocupa 23,8 GB).
- Despliegue: arranque directo desde USB con LexiSuite (LexiOS, LexiKernel, LexiEngine y LexiPanel); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible salvo el dato de aproximadamente 9 segundos por imagen en la RX 7900 XTX para la parte de visión.
- Secure Boot: la imagen está firmada con el certificado de desarrollo de LexiSuite; requiere añadir el certificado a la lista permitida del firmware o arrancar con Secure Boot desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| MedGemma 2 26B-A4B (esta ficha, vía LexiSuite) | 26B totales, 4B activos (MoE) | no disponible | health-ai-developer-foundations + licencia LexiSuite | GGUF Q4_K_M, imagen USB con motor Vulkan en Rust |
| google/medgemma-2-26B-A4B-it (modelo base) | 26B totales, 4B activos (MoE) | no disponible | health-ai-developer-foundations | Pesos originales BF16; requiere motor propio |
| MedGemma 2 E4B (imagen LexiSuite del mismo autor) | no disponible (variante E4B) | no disponible | health-ai-developer-foundations + licencia LexiSuite | GGUF, imagen USB para tarjetas de menor memoria |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- No apto para uso clínico: el propio autor indica que MedGemma es un modelo de investigación y desarrollo, no un dispositivo médico, y que sus respuestas no deben usarse para diagnosticar ni tratar.
- Compilación de desarrollo: la imagen superó nueve comprobaciones de arranque en máquina virtual, pero ninguna máquina física ha arrancado esta versión concreta.
- Idiomas: solo inglés; no hay soporte documentado de castellano ni de otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en dominio médico; cualquier salida debe ser revisada por profesionales.
- Sesgos: la información disponible no documenta evaluaciones de sesgo del modelo base.
- Licencia del modelo restringida por los términos Health AI Developer Foundations de Google; la licencia de LexiSuite exige pago (100 USD por instancia y año) para uso comercial.
- Los archivos del modelo no se publican por separado: solo existen dentro de la imagen, lo que limita su reutilización con otros motores.
- Secure Boot requiere configuración manual del firmware salvo que ya se hubiera confiado en el certificado de desarrollo de LexiSuite.
- Dependencia de hardware AMD/Vulkan: no hay soporte documentado para CUDA ni para GPUs sin Vulkan adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Términos Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Guía de inicio de LexiSuite: https://lexipanel.com/docs/Getting-Started.html
- Documentación de hardware: https://lexipanel.com/docs/Hardware.html
- Documentación de Secure Boot: https://lexipanel.com/docs/Secure-Boot.html
- Licencia de LexiSuite: https://lexipanel.com/docs/License.html
- Notas de versión: https://github.com/W61k3r/LexiSuite-Releases/wiki/Release-Notes
- Imagen MedGemma 2 E4B del mismo autor: https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image
