# zelusmeetai/granite-4.2-3b-Q4_0-GGUF

## Resumen

Esta ficha describe `zelusmeetai/granite-4.2-3b-Q4_0-GGUF`, una cuantización pura en Q4_0 del modelo `ibm-granite/granite-4.2-3b` de IBM, publicada por el usuario zelusmeetai. No se trata de un modelo nuevo, sino de una conversión de pesos diseñada específicamente para satisfacer los requisitos del backend Qualcomm Hexagon (NPU) de llama.cpp y de un autotest de GPU del propio autor, que exigen bloques de pesos exclusivamente Q4_0. Los GGUFs oficiales publicados por IBM mezclan K-quants y Q4_1, lo que los hace incompatibles con esos flujos de trabajo.

El modelo base es un transformer de 3.659.737.600 parámetros (aproximadamente 3,7 mil millones), con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 2,1 GB y contiene un único archivo GGUF de 2.062.886.432 bytes. La relevancia de esta publicación es práctica: permite ejecutar el modelo en hardware Qualcomm con aceleración NPU a través de llama.cpp, algo que las cuantizaciones oficiales no permiten directamente.

Conviene subrayar que la información disponible sobre el modelo base (contexto, idiomas, datos de entrenamiento, benchmarks) no se detalla en la model card de esta cuantización, por lo que varios campos de esta ficha se marcan como no disponibles. La model card se limita a documentar el proceso de cuantización, el hash SHA-256 del archivo y la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-3b); no se detalla en la model card |
| Parametros totales | 3.659.737.600 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (bloques exclusivamente Q4_0, sin mezcla de K-quants ni Q4_1) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `granite-4.2-3b-Q4_0.gguf`, 2.062.886.432 bytes) |
| SHA-256 del archivo | `ce5cc27c15b7b07ff872d0317c8bb818bd2fa4c6b6726f5ff71370d6f5018f33` |
| Herramienta de cuantizacion | llama-quantize de llama.cpp release b12774 |
| Modelo origen de la conversion | granite-4.2-3b-Q8_0.gguf de ibm-granite/granite-4.2-3b-GGUF @ c40945d71cd90f249a56985e8155551a9188dc30 |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `ibm-granite/granite-4.2-3b`, del que esta publicación es una mera conversión de pesos. La model card de la cuantización no aporta detalles sobre la arquitectura interna (tipo de atención, número de capas, dimensión oculta, composición del dataset de entrenamiento, uso de RLHF/DPO o innovaciones como decodificación especulativa). Lo único documentado es el proceso de cuantización: se partió del GGUF Q8_0 oficial de IBM y se aplicó `llama-quantize --allow-requantize --pure` para forzar que todos los bloques de pesos quedaran en Q4_0, evitando la mezcla de K-quants y Q4_1 presente en los GGUFs oficiales.

La decisión técnica de mantener una cuantización "pura" Q4_0 responde a dos requisitos concretos: el backend Qualcomm Hexagon (NPU) de llama.cpp y el autotest de GPU del autor exigen ese formato de bloque. El resultado es un archivo de 2,06 GB que, a diferencia de las cuantizaciones mixtas, puede cargarse en esos entornos sin conversiones adicionales. No se documentan datos de entrenamiento ni ajuste fino específicos de esta versión.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica uso previsto para diálogo multi-turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el archivo puede servirse a través de infraestructura de inferencia estándar (por ejemplo, TGI o endpoints compatibles con llama.cpp).
- Ejecución on-device: diseñado para correr en dispositivos con NPU Qualcomm Hexagon mediante llama.cpp.
- Razonamiento, código, matemáticas, tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada; dependen del modelo base y no se detallan en esta model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Inferencia en dispositivos Qualcomm con NPU: el caso de uso principal y documentado. Al ser Q4_0 puro, el archivo se carga directamente en el backend Hexagon de llama.cpp sin necesidad de reconvertir pesos, lo que permite ejecutar el modelo de 3,7 mil millones de parámetros en hardware móvil o embebido con aceleración NPU.
- Autotest de GPU: el autor indica que su autotest de GPU requiere Q4_0 puro, por lo que este archivo sirve para validar el correcto funcionamiento de kernels y drivers en pipelines de desarrollo.
- Prototipado de asistentes conversacionales locales: la etiqueta `conversational` y el tamaño reducido (2,06 GB) permiten desplegar un chatbot en un portátil o mini-PC sin GPU dedicada, usando llama.cpp como runtime.
- Pruebas de compatibilidad de runtimes: útil para verificar que versiones concretas de llama.cpp (release b12774 o posteriores) manejan correctamente cuantizaciones puras Q4_0 frente a las mixtas.
- Evaluación comparativa de cuantizaciones: al existir el Q8_0 oficial y esta versión Q4_0 pura, se puede medir la degradación de calidad y el ahorro de memoria entre ambas en tareas de generación de texto.
- Despliegue en entornos con restricciones de memoria: con 2,06 GB de pesos, cabe en dispositivos con 4 GB de RAM o VRAM, lo que facilita integraciones en sistemas embebidos o contenedores ligeros.
- Integración en pipelines de CI para verificación de modelos: el hash SHA-256 documentado permite fijar la versión exacta del artefacto en pruebas automatizadas de regresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,06 GB solo para los pesos en Q4_0; hay que añadir el espacio para el contexto KV, que depende de la longitud de contexto configurada (no documentada). En la práctica, se recomienda un mínimo de 3-4 GB de memoria disponible.
- GPU recomendadas: no se especifican en la model card. El caso de uso documentado es la NPU Qualcomm Hexagon; para GPU convencional se puede usar cualquier tarjeta con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060). También en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (runtime de referencia, release b12774 o superior), backend Qualcomm Hexagon (NPU), y cualquier herramienta que consuma GGUF (Ollama, llama-cpp-python, servidores compatibles con endpoints). No se confirma soporte de vLLM o TGI para este archivo concreto.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto, que no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zelusmeetai/granite-4.2-3b-Q4_0-GGUF | 3,66 B | no disponible | Q4_0 puro | Apache-2.0 | Hugging Face |
| ibm-granite/granite-4.2-3b-GGUF (oficial) | 3,66 B | no disponible | Mixta (K-quants/Q4_1) y Q8_0 | Apache-2.0 | Hugging Face |
| ibm-granite/granite-4.2-3b (base) | 3,66 B | no disponible | safetensors (FP/BF16) | Apache-2.0 | Hugging Face |

La diferencia clave frente al GGUF oficial de IBM es el formato de cuantización: el oficial mezcla K-quants y Q4_1, mientras que esta versión mantiene Q4_0 puro para compatibilidad con Hexagon. Frente al modelo base en safetensors, esta versión reduce el tamaño de 2,1 GB y permite ejecución en hardware limitado. No se dispone de datos de benchmarks para comparar rendimiento entre las tres variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser una cuantización del modelo base, hereda los sesgos de `ibm-granite/granite-4.2-3b`, que no se detallan.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se cuantifica en la información disponible.
- Limitaciones de contexto e idioma: no disponibles. La longitud de contexto y los idiomas soportados no se especifican.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución. La model card aclara que los repositorios de origen declaran Apache-2.0 pero no incluyen archivo LICENSE, y que el archivo LICENSE de este repo es el texto canónico de apache.org.
- Calidad de cuantización: Q4_0 es una cuantización agresiva (4 bits por peso sin escalado por grupos tan fino como K-quants), por lo que puede degradar la calidad respecto al Q8_0 o al modelo base. No se aportan métricas de esa degradación.
- Compatibilidad: el archivo está pensado para llama.cpp release b12774 o superior; versiones anteriores pueden no manejar correctamente la cuantización pura Q4_0.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.
- Verificación de integridad: se debe comprobar el SHA-256 (`ce5cc27c15b7b07ff872d0317c8bb818bd2fa4c6b6726f5ff71370d6f5018f33`) antes de usar el archivo en producción.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/zelusmeetai/granite-4.2-3b-Q4_0-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- GGUF oficial de IBM: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
- Commit de origen del Q8_0: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF/tree/c40945d71cd90f249a56985e8155551a9188dc30
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
