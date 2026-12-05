# Shiftedx/Qwen3.5-4B-Qwensploit-CyberSecurity-Attention8-BF16Rec-MLX

## Resumen

Qwen3.5-4B-Qwensploit-CyberSecurity-Attention8-BF16Rec-MLX es una conversión de precisión mixta para MLX del modelo xtools-at/Qwen3.5-4B-Qwensploit-CyberSecurity, un ajuste fino de Qwen3.5-4B orientado a tareas de ciberseguridad. El autor de la conversión es Shiftedx y el modelo está pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX, no en GPUs NVIDIA. El problema que resuelve es doble: por un lado, ofrecer una variante de bajo consumo de memoria del modelo original de ciberseguridad; por otro, preservar en BF16 las partes sensibles a la cuantización (atención, embeddings, cabeza de salida, torre de visión y proyecciones recurrentes) mientras se comprime el tronco del lenguaje a 4 bits.

El modelo tiene 4.539.265.536 parámetros totales (aproximadamente 4,54 mil millones), una ventana de contexto de entrenamiento de 8.192 tokens según reporta el editor, y pipeline declarado image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto. La licencia declarada es Apache-2.0, aunque el propio editor advierte que los términos del modelo y datasets upstream deben revisarse por separado.

Es relevante ahora porque demuestra una estrategia de cuantización selectiva por capas (atención a 8 bits, últimas ocho MLPs a 8 bits, tronco a 4 bits, proyecciones recurrentes y torre de visión en BF16) que busca mantener el comportamiento del modelo padre en tareas de flujo de trabajo y salida estructurada, con un rendimiento medido de 99,5 tokens por segundo y 5,17 GB de memoria pico en un M4 Max de 64 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atención, proyecciones recurrentes y cabeza MTP nativa; torre de visión para entrada image-text-to-text |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 8.192 tokens de contexto de entrenamiento (según el editor); recuperación verificada a 2.040 tokens de prompt |
| Tipos de cuantizacion | Precisión mixta: tronco del lenguaje en 4 bits; atención, embedding/head y últimas 8 MLPs en 8 bits; 48 proyecciones recurrentes de entrada, torre de visión y cabeza MTP nativa en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el editor señala revisar términos upstream de modelo y datasets) |
| Formato de pesos | safetensors en formato MLX (librería mlx); repositorio de 4,7 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer Qwen3.5 con varios componentes diferenciados por precisión: un tronco de lenguaje cuantizado a 4 bits, bloques de atención y embedding/head a 8 bits, las últimas ocho MLPs a 8 bits, y 48 proyecciones recurrentes de entrada, la torre de visión y la cabeza MTP (multi-token prediction) nativa conservadas en BF16. Esta distribución sugiere que el modelo base incorpora mecanismos recurrentes en la entrada y una cabeza de predicción multi-token, además de un adaptador de visión para el pipeline image-text-to-text.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base xtools-at/Qwen3.5-4B-Qwensploit-CyberSecurity. La model card solo indica que se trata de una conversión de cuantización mixta del release BF16 original y que el editor reporta un contexto de entrenamiento de 8.192 tokens. La innovación técnica destacable es la cuantización selectiva por capas descrita, orientada a preservar el comportamiento del padre en flujos de trabajo y salida JSON, junto con la decodificación especulativa mediante MTP nativa, que logró una aceleración mediana de extremo a extremo de 1,27× con bloque de tamaño 3.

## Capacidades

- Generación de texto conversacional multi-turno, con modo thinking y modo no-thinking seleccionables mediante el runner incluido.
- Razonamiento y tareas de ciberseguridad, dado el ajuste fino Qwensploit-CyberSecurity del que deriva.
- Entrada multimodal image-text-to-text: descripción de imágenes mediante marcadores de imagen en el runner nativo.
- Salida estructurada en JSON, con runner específico que restringe la salida a un objeto o a un esquema JSON suministrado y rechaza salidas incompletas.
- Decodificación especulativa mediante MTP nativa, con reproducción de tokens de referencia en tres prompts de texto y dos repeticiones por tamaño de bloque.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponibles explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo se evalúa en "workflow checks", lo que sugiere uso en flujos de trabajo, pero no se detalla soporte de agentes.

## Casos de uso

- Análisis de incidentes de ciberseguridad: el ajuste Qwensploit-CyberSecurity permite generar explicaciones y procedimientos sobre preservación de evidencia forense, como muestra el ejemplo del runner nativo ("Explain how to preserve incident evidence"). Es adecuado por su especialización temática y su contexto de 8.192 tokens.
- Generación de salida estructurada para pipelines de seguridad: el runner JSON con esquema permite producir objetos validados (por ejemplo, informes de hallazgos con campos status y count) que se integran en sistemas automatizados de ticketing o SIEM. Requiere validación de valores por parte de la aplicación.
- Descripción y triaje de capturas o imágenes en entornos de análisis: la torre de visión en BF16 y el adaptador de marcadores de imagen permiten procesar imágenes y devolver descripciones, útil para clasificar evidencias visuales.
- Asistente local en estaciones de trabajo Apple Silicon: con 5,17 GB de memoria pico y 99,5 tokens por segundo en un M4 Max, es viable como asistente de escritorio sin conexión para consultas de seguridad.
- Generación de documentación técnica y runbooks: el modo no-thinking y la decodificación voraz corta permiten producir texto operativo de forma rápida y reproducible.
- Evaluación y comparación de cuantizaciones: investigadores pueden usar esta variante para medir la degradación frente al padre BF16 en pruebas de flujo de trabajo y JSON, dado que el editor publica resúmenes de validación y ajustes de ejecución.
- Prototipado de razonamiento con decodificación especulativa: el modo thinking con MTP permite experimentar con aceleración de inferencia en texto, aunque imagen y JSON restringido con MTP no están cualificados.

## Benchmarks y rendimiento

Datos locales publicados por el editor en M4 Max con 64 GiB, con generación no-thinking para las comprobaciones de flujo de trabajo:

| Medición | Este modelo (cuantizado) | Padre BF16 |
|---|---|---|
| Comprobaciones de flujo de trabajo sin restricciones | 18/24 | 16/24 |
| Comprobaciones con JSON restringido | 18/24 | 16/24 |
| Visión sintética con adaptador de marcadores de imagen | 3/3 | no disponible |
| Decodificación voraz corta / memoria pico MLX | 99,5 tok/s · 5,17 GB | no disponible |
| Recuperación | Superada a 2.040 tokens de prompt | no disponible |

Aceleración con MTP nativa: mejor mediana de extremo a extremo de 1,27× con bloque de tamaño 3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,17 GB de memoria pico MLX medida en decodificación voraz corta; el repositorio ocupa 4,7 GB.
- Hardware recomendado: Apple Silicon con MLX; la medición de referencia se realizó en un M4 Max con 64 GiB de memoria unificada.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por el formato MLX de este repositorio; requerirían conversión a otro formato.
- Cabe en hardware de consumo Apple: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada, aunque 16 GB o más es recomendable para contexto largo y visión.
- Opciones de despliegue: librería MLX con los runners incluidos generate_native.py y generate_json.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: 99,5 tokens por segundo en decodificación voraz corta; aceleración de 1,27× con MTP en bloque 3 para texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Shiftedx, MLX) | 4,54 mil millones | 8.192 tokens | Mixta 4/8 bits + BF16 | Apache-2.0 | Hugging Face, 193 descargas |
| xtools-at/Qwen3.5-4B-Qwensploit-CyberSecurity (padre BF16) | 4,54 mil millones (según derivación) | 8.192 tokens | BF16 | no disponible en la información | Hugging Face |
| Qwen3.5-4B base | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo padre, ya que no se dispone de datos verificados de otras alternativas en la información proporcionada. Frente al padre BF16, este modelo obtiene 18/24 frente a 16/24 en ambas pruebas de flujo de trabajo, lo que indica que la cuantización mixta no degradó el rendimiento en esos perfiles y retuvo todos los casos que el padre superaba.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un ajuste de ciberseguridad, puede heredar sesgos del dataset Qwensploit.
- Riesgo de alucinación: no cuantificado; el editor exige validar los valores de los campos JSON en las aplicaciones, lo que implica que la salida estructurada no es fiable sin comprobación.
- Contexto limitado a 8.192 tokens de entrenamiento, aunque la recuperación se verificó a 2.040 tokens de prompt; no se garantiza comportamiento más allá del contexto reportado.
- Idiomas soportados no declarados; no se puede asumir calidad multilingüe.
- La licencia Apache-2.0 es declarada por el editor, pero este señala que los términos del modelo y datasets upstream deben revisarse; el uso comercial requiere esa verificación adicional.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 con CUDA.
- El runner JSON rechaza salidas incompletas, pero la aplicación debe validar los valores de los campos; no hay garantía de corrección semántica.
- La decodificación especulativa MTP solo está cualificada para texto; imagen y JSON restringido con MTP no están cualificados.
- La plantilla del editor descarta contenido en forma de lista y abre siempre un bloque de razonamiento; es necesario usar el runner nativo y la bandera --no-thinking para evitarlo.
- El modelo tiene 0 likes y 193 descargas, lo que indica validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwen3.5-4B-Qwensploit-CyberSecurity-Attention8-BF16Rec-MLX
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-4B-Qwensploit-CyberSecurity
- Resumen de validación: validation-summary.json (en el repositorio del modelo)
- Ajustes de ejecución: runtime-settings.json (en el repositorio del modelo)
- Procedencia fijada: provenance.json (en el repositorio del modelo)
- Manifiesto de integridad: integrity-manifest.json (en el repositorio del modelo)
