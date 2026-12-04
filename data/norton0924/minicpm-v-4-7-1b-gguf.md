# Norton0924/MiniCPM-V-4.7-1B-GGUF

## Resumen

MiniCPM-V-4.7-1B-GGUF es una conversión al formato GGUF del modelo multimodal MiniCPM-V 4.7 1B desarrollado por OpenBMB, publicada por el usuario Norton0924 para su uso en la aplicación de inferencia en dispositivo PocketLM. Se trata de un modelo de visión-lenguaje (image-text-to-text) de aproximadamente 1.000 millones de parámetros que acepta imágenes y texto como entrada y genera respuestas en lenguaje natural, incluyendo descripción de imágenes, OCR y respuesta a preguntas visuales.

La relevancia de esta ficha concreta reside en el empaquetado: incluye una cuantización Q4_K_M del modelo principal (672 MB) y un proyector visual convertido a Q8_0 (728 MB), lo que reduce el peso del proyector aproximadamente un 35 % respecto al F16 original (1,11 GB) manteniendo, según el autor, salidas idénticas en pruebas de decodificación greedy. El conjunto cabe en 1,4 GB de repositorio, lo que lo hace viable en hardware de consumo y en escenarios de borde.

La licencia es Apache 2.0, heredada del modelo base de OpenBMB, lo que permite uso comercial sin restricciones adicionales conocidas. El modelo conserva el modo de razonamiento desactivado mediante la plantilla de chat embebida (etiquetas think desactivadas), orientándose a inferencia directa tipo instruct.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); detalles internos no disponibles |
| Parámetros totales | 1.006.209.856 (aprox. 1B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (modelo principal); Q8_0 (proyector visual mmproj) |
| Idiomas soportados | no disponible (la model card cita pruebas en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base es MiniCPM-V 4.7 1B de OpenBMB, un modelo multimodal que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. Esta publicación no aporta detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información correspondería a la model card oficial de openbmb/MiniCPM-V-4.7-1B, no incluida aquí.

La innovación técnica de este repositorio es de empaquetado e inferencia: el proyector visual se reconvirtió desde safetensors con `convert_hf_to_gguf.py --mmproj --outtype q8_0` usando llama.cpp b11998, generando un proyector de tipo `minicpmv4_7`. El autor reporta que la salida Q8_0 del proyector es idéntica a la F16 en pruebas de decodificación greedy (descripción de forma y color, OCR y preguntas y respuestas en chino). El modelo principal es una copia sin modificar del fichero raíz (no-thinking) del repositorio oficial openbmb/MiniCPM-V-4.7-1B-gguf.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text).
- Descripción de imágenes: formas, colores, escenas y objetos.
- OCR y lectura de texto presente en imágenes.
- Respuesta a preguntas visuales (VQA) en modo conversacional multi-turno.
- Conversación multimodal con plantilla de chat embebida (requiere `--jinja` en llama.cpp).
- Modo instruct con razonamiento desactivado por defecto (etiquetas think desactivadas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripción automática de imágenes en aplicaciones móviles: el modelo, con 672 MB en Q4_K_M, puede ejecutarse en el propio dispositivo para generar pies de foto o descripciones de accesibilidad sin enviar la imagen a un servidor.
- OCR en dispositivo: extracción de texto de fotografías, tickets o documentos escaneados en aplicaciones de campo donde no hay conectividad, usando el proyector Q8_0 para mantener el peso bajo.
- Asistencia a personas con discapacidad visual: descripción de escenas en tiempo real desde la cámara del teléfono, aprovechando el tamaño reducido y la licencia Apache 2.0 para distribución comercial.
- Respuesta a preguntas sobre documentos visuales: VQA sobre capturas de pantalla, gráficos o formularios en flujos de atención al cliente o back office.
- Moderación y etiquetado de contenido visual: clasificación y descripción de imágenes en pipelines de moderación que requieren inferencia local por privacidad.
- Prototipado e investigación en modelos multimodales pequeños: base para experimentos de destilación, evaluación de cuantizaciones o comparación de proyectores (F16 frente a Q8_0) en entornos con una sola GPU de consumo.
- Integración en aplicaciones de escritorio tipo PocketLM: el paquete está pensado explícitamente para descarga y uso en dispositivo dentro de esa aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pruebas cualitativas de equivalencia entre el proyector Q8_0 y F16 en decodificación greedy (descripción de forma y color, OCR y preguntas y respuestas en chino), sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada: el modelo principal Q4_K_M ocupa 672 MB y el proyector Q8_0 728 MB; en total, alrededor de 1,4 GB de pesos, más overhead de contexto y runtime de llama.cpp (estimación orientativa de 2-3 GB en total, no confirmada por el autor).
- GPU recomendadas: al tratarse de un modelo de 1B en Q4_K_M, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores; también es viable en CPU y en dispositivos móviles de gama alta.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (probado con b11998 mediante `llama-mtmd-cli` y `--jinja`); no se confirma compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-V 4.7 1B (este GGUF) | ~1B | no disponible | GGUF Q4_K_M + mmproj Q8_0 | Apache 2.0 | Empaquetado para PocketLM; proyector Q8_0 un 35 % menor que F16 |
| openbmb/MiniCPM-V-4.7-1B (original) | ~1B | no disponible | safetensors | Apache 2.0 | Modelo base oficial; proyector solo en F16 |
| openbmb/MiniCPM-V-4.7-1B-gguf (oficial) | ~1B | no disponible | GGUF | Apache 2.0 | Repositorio GGUF oficial de OpenBMB; fuente del fichero principal |
| Otros VLM pequeños (p. ej. Qwen2-VL-2B, SmolVLM) | no disponible en esta ficha | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un empaquetado de terceros, no oficial, por lo que conviene verificar los hashes SHA-256 publicados antes de usarlo en producción.
- El modelo principal es una copia sin modificar del fichero oficial, pero el proyector Q8_0 fue reconvertido por el autor; la equivalencia con F16 se basa en pruebas cualitativas propias, no en una evaluación exhaustiva publicada.
- Requiere una versión de llama.cpp con soporte para el tipo de proyector `minicpmv4_7` (probado con b11998); versiones anteriores pueden fallar al cargar el modelo.
- Es necesario usar la plantilla de chat embebida con `--jinja` para mantener el razonamiento desactivado; sin ella, el comportamiento puede diferir del modo instruct previsto.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación multilingüe más allá de las pruebas citadas en chino e inglés.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado conviene conservar los avisos de licencia y atribución a OpenBMB.
- Al ser un modelo de 1B, es esperable una capacidad de razonamiento y conocimiento factual inferior a la de modelos multimodales de mayor tamaño; no se han publicado métricas que lo cuantifiquen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Norton0924/MiniCPM-V-4.7-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- GGUF oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-gguf
