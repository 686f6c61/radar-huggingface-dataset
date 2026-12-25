# Pangxielaoban/scanfree-qwen2b-v3-gguf

## Resumen
scanfree-qwen2b-v3-gguf es un modelo de generación de texto derivado de Qwen/Qwen3.5-2B (una destilación o fusión de pesos que el autor denomina "Qwen2B Merged v3"), publicado por el usuario Pangxielaoban como archivo GGUF único cuantizado en Q4_K_M. Está pensado para la aplicación Android 净扫 ScanFree y su modo "LLM en el dispositivo": procesar texto procedente de OCR sobre documentos, resumirlo, extraer campos y tareas pendientes, y traducir entre chino, inglés y japonés sin salir del teléfono.

La relevancia práctica está en su perfil de despliegue: 1,88 mil millones de parámetros completos (etiqueta de tamaño de 1.9B), arquitectura denominada `qwen35` de 25 capas con dimensión oculta 2048, contexto declarado de 262.144 tokens y un único archivo de 1.274.396.416 bytes (unos 1,2 GB). Eso permite ejecutarlo en la CPU de un móvil con llama.cpp a 6 hilos y contexto 2048, con latencias medidas de entre 16,6 y 40,0 segundos por tarea en un Pixel 7a.

Es, además, un buen ejemplo de modelo muy especializado: no es un modelo generalista de razonamiento, sino un ajuste orientado a flujos de trabajo documentales en chino e inglés, con licencia Apache-2.0 heredada del modelo base y un aviso explícito del autor de que no se trata de pesos oficiales de Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer `qwen35`, 25 capas, dimensión oculta 2048, vocabulario `qwen35` (BPE tipo gpt2), EOS 248046 |
| Parámetros totales | 1.881.825.088 (~1,88 mil millones, etiqueta de tamaño 1.9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens según la model card; en el uso móvil se emplea con contexto 2048 |
| Tipos de cuantización | Q4_K_M (GGUF file_type 15); publicado como único archivo `qwen2b-v3-Q4_K_M.gguf` |
| Idiomas soportados | chino y en (declarados); la model card menciona además japonés funcional y soporte parcial de coreano, francés, alemán, español y ruso en pruebas internas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamaño del repositorio 1,3 GB |

## Arquitectura y entrenamiento
El modelo tiene como base Qwen/Qwen3.5-2B y, según el autor, se ha obtenido mediante destilación y fusión de pesos orientadas a documentación médica y a tareas de documentos escaneados ("Qwen2B Merged v3", `general.version = v3`). La arquitectura declarada es `qwen35`, de 25 capas y dimensión oculta 2048, con vocabulario BPE tipo gpt2. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

La inferencia se plantea con llama.cpp y la plantilla de chat ChatML de Qwen; el autor recomienda prellenar un bloque de pensamiento vacío tras el rol `assistant` para desactivar el modo de razonamiento, porque algunos modelos Qwen3.5 emiten primero un razonamiento interno (etiquetas think). Los parámetros de generación sugeridos son temperature=0.3, top_k=40 y max_tokens=180. El contexto de 262.144 tokens es el dato declarado en la model card, pero el uso real medido se ha hecho con contexto 2048.

## Capacidades
- Generación de texto en chino e inglés para instrucciones generales breves.
- Resumen de texto OCR de documentos y extracción de puntos clave.
- Extracción de campos (por ejemplo, datos de recibos o facturas) y de tareas pendientes con posibles fechas límite.
- Traducción chino-inglés-japonés, con mejor calidad en el par chino-inglés; el autor reporta resultados aceptables en francés y alemán, y calidad inferior en coreano y ruso.
- Conversación de preguntas y respuestas sobre documentos locales, invocada desde la app ScanFree mediante la función "enviar al LLM en el dispositivo".
- No dispone de capacidades multimodales ni de visión: solo procesa texto, por lo que el OCR debe hacerse antes con otro componente.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico en varios pasos.

## Casos de uso
- Digitalización de actas y notas de reunión: tras aplicar OCR, el modelo genera un resumen de 4-5 puntos y extrae las acciones pendientes; el contexto declarado de 262.144 tokens permite alimentar documentos largos, aunque en móvil se trabaja con ventanas pequeñas.
- Extracción de campos en recibos y facturas dentro de una aplicación de escaneo: el modelo devuelve pares campo-valor y, cuando el documento no contiene el campo solicitado, indica que no aparece en lugar de inventarlo.
- Traducción offline de documentos en contexto de viaje o trabajo de campo: al ejecutarse íntegramente en el dispositivo con GGUF y llama.cpp, funciona sin conexión y sin enviar datos a la nube.
- Asistente documental privado en Android: la app ScanFree integra la descarga automática desde Hugging Face o hf-mirror.com, verifica tamaño y SHA-256 y carga el modelo en `Android/data/com.scanfree.nativeapp/files/model.gguf`.
- Clasificación y resumen previo de volúmenes de texto OCR en un pipeline local: con 16-40 segundos por tarea en un Pixel 7a, es adecuado para lotes pequeños que prioricen la privacidad sobre el rendimiento.
- Prototipado de aplicaciones de documentos en llama.cpp: al ser un GGUF único de 1,2 GB con licencia Apache-2.0, sirve para validar flujos de resumen y traducción antes de escalar a un modelo mayor.
- Interfaz conversacional de bajo coste para consultas en chino o inglés sobre un documento concreto cargado por el usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye mediciones propias de latencia y longitud de salida en un Pixel 7a (ScanFree v0.9.1, CPU 6 hilos, contexto 2048) sobre una nota de reunión de 189 caracteres:

| Tarea | Tiempo de generación | Longitud de salida | Observación del autor |
|---|---|---|---|
| Carga en frío | ≈1,7 s | — | PSS tras cargar ≈1,52 GB |
| Resumen con LLM | 28,5 s | 161 caracteres | 4 puntos |
| Traducción al inglés | 35,1 s | 635 caracteres | Cubre los puntos, alguna elección léxica mejorable |
| Traducción al chino | 34,5 s | 189 caracteres | Coincide con el original |
| Traducción al japonés | 40,0 s | 284 caracteres | Japonés genuino, con algún resto de inglés |
| Extracción de tareas | 24,0 s | 120 caracteres | 3 tareas, fechas sobregeneralizadas |
| Extracción de campos | 16,6 s | 35 caracteres | Avisa cuando el campo no está en el documento |

Media de las 6 tareas: ≈29,8 s. Idiomas adicionales (coreano, francés, alemán, español, ruso): entre 54 y 56 s por elemento en pruebas con el campo de preguntas libres.

## Requisitos de hardware
- VRAM/RAM: el archivo Q4_K_M ocupa 1.274.396.416 bytes; en móvil el consumo PSS tras cargar es de ≈1,52 GB, por lo que conviene disponer de al menos 2 GB libres.
- GPU recomendadas: no hay datos específicos; con 1,9B parámetros y Q4_K_M cabe holgadamente en cualquier GPU de consumo actual (por ejemplo, RTX 3060, 4060, 4090), aunque el autor no aporta cifras.
- Cabe en GPU de consumo y en CPU móvil; el caso documentado es un Pixel 7a con 6 hilos de CPU.
- Opciones de despliegue: llama.cpp es el motor de referencia (licencia MIT); también puede usarse en cualquiera de las herramientas compatibles con GGUF (Ollama, llama-cpp-python, servidores GGUF compatibles con la API de OpenAI, ya que el repo está marcado como `endpoints_compatible`). No se menciona vLLM ni TGI.
- Latencia y throughput: 16,6-40,0 s por tarea de 35-635 caracteres en Pixel 7a a 6 hilos y contexto 2048; el throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fortaleza principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scanfree-qwen2b-v3-gguf (este) | ≈1,88 B (Q4_K_M, 1,27 GB) | 262.144 declarados (2048 en uso móvil documentado) | Resumen y extracción sobre OCR, traducción zh/en/ja en dispositivo | Apache-2.0 | Hugging Face (repo GGUF) |
| Qwen/Qwen3.5-2B | ≈2 B | no disponible en la información proporcionada | Modelo base generalista | Apache-2.0 | Hugging Face |
| Otros ajustes GGUF de 2B para documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de mediciones de otros modelos en el mismo entorno, por lo que no es posible comparar rendimiento numéricamente.

## Limitaciones y advertencias
- Es un modelo destilado y fusionado, no los pesos oficiales de Qwen; el autor lo advierte explícitamente y recomienda revisión humana de las salidas.
- Razonamiento complejo, documentos largos, código y matemáticas: capacidades limitadas según el propio autor.
- Riesgo de alucinación y de omisiones en traducción y resumen, especialmente cuando se fija un límite bajo de tokens de salida (por ejemplo max_tokens=180 trunca traducciones largas).
- Reproduce fielmente los errores del OCR de entrada (el autor cita el ejemplo de "端侧 OCR" reconocido como "端贝则 OCR"); la calidad final depende de la corrección previa del texto.
- Calidad desigual por idioma: chino e inglés son los mejores casos; japonés, coreano y ruso son más débiles y requieren revisión manual.
- No incluye visión ni multimodalidad: cualquier tarea de imagen debe resolverse en una etapa previa.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar avisos de copyright y la nota de licencia; el autor pide mantener la explicación del modelo.
- Licencia del modelo base Apache-2.0, sin restricciones adicionales conocidas por encima de esa.
- El repositorio figura con 0 descargas y 0 likes, y con fecha de creación 25-12-2026; no hay evidencia pública de validación externa.
- El contexto de 262.144 tokens está declarado en la model card, pero no se han publicado pruebas que lo respalden; las mediciones reales se han hecho con 2048 tokens.

## Enlaces
- Hugging Face: https://huggingface.co/Pangxielaoban/scanfree-qwen2b-v3-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Motor de inferencia llama.cpp: https://github.com/ggml-org/llama.cpp
- Espejo para descarga en China mencionado por el autor: https://hf-mirror.com
