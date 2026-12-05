# Wasserstoff-AI/odin-sword

## Resumen

Wstf-Odin-Sword v1.0 es un modelo multimodal de visión-lenguaje ultracompacto de 0,8 mil millones de parámetros desarrollado por Wasserstoff Innovation. Forma parte de la suite Odin On-Device Intelligence, junto a Wstf-Odin-Spear (extracción de documentos) y Wstf-Odin-Forge (razonamiento agéntico). El modelo está afinado a partir de Qwen/Qwen3.5-0.8B y está diseñado para ejecutarse íntegramente en local, sin llamadas a la nube, en teléfonos móviles y equipos de escritorio.

Su propósito principal es la curación y organización de fototecas: inspecciona cualquier foto de cámara, captura de pantalla, documento o gráfico reenviado y, en una sola pasada, genera una descripción rica con OCR, localiza objetos y personas mediante cajas delimitadoras normalizadas en escala 0-1000, asigna etiquetas canónicas aprendidas (person:*, place:*, thing:*) y puntúa cada imagen con un keep_score de 0 a 100 para decidir si conservarla, revisarla o limpiarla.

El modelo resulta relevante porque demuestra que tareas de estructuración JSON estricta, grounding visual y deduplicación perceptual pueden resolverse en el dispositivo con un paquete cuantizado de apenas 739,7 MB (Q4_K_M más proyector visual), lo que lo hace viable en móviles con 6-8 GB de RAM. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) derivado de Qwen3.5-0.8B con proyector visual F16 |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q4_K_M (4-bit K-Quant), Q8_0 (8-bit), proyector visual F16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un vision-language model construido sobre el transformer Qwen3.5-0.8B, al que se añade un proyector visual en F16 (mmproj) que actúa como codificador de visión. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO; esa información figura como no disponible. El pipeline declarado es image-text-to-text y la librería de referencia es transformers.

La innovación principal no reside en la arquitectura sino en el ajuste fino orientado a salidas estructuradas: el modelo emite un único registro JSON compacto y estricto cuando el prompt de indexación contiene METADATA_CONTEXT, con campos como summary, category, items (nombre y canonical_tag), cajas delimitadoras normalizadas [x1, y1, x2, y2] en rango 0-1000 y una puntuación keep_score. El sistema completo se apoya en extracción local de metadatos EXIF GPS, geofences offline y bancos de nombres aprendidos por el usuario, además de hashing perceptual (SHA-256, dHash, pHash y vector espacial de color) para la deduplicación entre carpetas y discos. La model card menciona etiquetas think como parte del formato conversacional heredado, aunque el foco del ajuste es la salida JSON determinista.

## Capacidades

- Generación de descripciones ricas de escenas con OCR integrado (identificaciones, recibos, códigos OTP, carteles).
- Localización de objetos y personas mediante cajas delimitadoras normalizadas en escala 0-1000.
- Etiquetado canónico consistente con nombres aprendidos (person:*, place:*, thing:*) para búsqueda multi-etiqueta fiable.
- Puntuación de curación explicable (keep_score 0-100) con veredicto keep/review/clean y frontera de protección estricta para personas reconocidas, documentos oficiales y recibos financieros.
- Detección de spam y ruido visual: capturas de OTP caducadas, pantallas de bloqueo accidentales, reenvíos promocionales, memes de bajo valor, fotogramas negros de bolsillo y desenfoque severo.
- Respuesta visual a preguntas en lenguaje natural sin forzar JSON cuando no se solicita.
- Soporte de salida JSON estructurada estricta para pipelines de indexación.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Curación automática de fototecas en móvil: el modelo puntúa cada imagen con keep_score y clasifica en keep/review/clean, lo que permite limpiar capturas de OTP caducadas, memes y reenvíos promocionales sin intervención manual, respetando la frontera de protección sobre documentos y personas reconocidas.
- Organización de fotos entre carpetas y discos: combinado con EXIF GPS, geofences offline y hashing perceptual, agrupa imágenes por persona, lugar y objeto, habilitando búsquedas del tipo person:rohan + place:goa + thing:bruno_dog.
- Deduplicación entre resoluciones: detecta copias reescaladas por WhatsApp o recodificadas de PNG a JPEG y conserva el máster de mayor resolución; la suite companion reporta F1 de 100 % en agrupación de duplicados a 3,8 ms por imagen en CPU.
- Extracción de texto de documentos e identificaciones: el OCR integrado permite digitalizar recibos, carnés y carteles directamente en el dispositivo, sin enviar datos sensibles a la nube.
- Indexación local de archivos multimedia en escritorio: con la variante Q8_0 (811,8 MB) y el proyector F16, se puede construir un índice estructurado en JSON de una biblioteca completa manteniendo la privacidad.
- Asistente visual conversacional offline: responde preguntas directas sobre una imagen en inglés sin forzar el esquema JSON, útil para aplicaciones de accesibilidad o consulta rápida en movilidad.
- Moderación de contenido reenviado en mensajería: el detector de spam y ruido visual (F1 de 100 % en el conjunto de prueba) puede filtrar forwards y promociones antes de almacenarlos.

## Benchmarks y rendimiento

Evaluación apples-to-apples contra el modelo base Qwen/Qwen3.5-0.8B sobre n = 116 muestras held-out no vistas (104 fotos reales, capturas, spam, documentos protegidos con nombres zero-shot no vistos, más 12 comprobaciones de Q&A visual) y una suite de 60 archivos para duplicados entre resoluciones. Ambos modelos evaluados con max_new_tokens = 360 en Apple Silicon MPS y lado máximo de imagen de 320 px.

| Benchmark de capacidad | Base Qwen3.5-0.8B | Wstf-Odin-Sword v1.0 | Mejora |
|---|---|---|---|
| Cumplimiento estricto del esquema Odin-Sword (n=104) | 0,0 % | 95,2 % | +95,2 pp |
| Salida JSON estructurada válida (n=104) | 43,3 % | 95,2 % | +51,9 pp |
| Precisión de categoría en 12 buckets (n=104) | 0,0 % | 79,8 % | +79,8 pp |
| Precisión de veredicto de curación (keep/review/clean) | 0,0 % | 92,3 % | +92,3 pp |
| F1 de etiquetas canónicas de búsqueda (person/place/thing/cat/year) | 0,0 % | 86,6 % | +86,6 pp |
| Adherencia zero-shot a nombres aprendidos no vistos | 0,0 % | 87,8 % | +87,8 pp |
| IoU medio de cajas delimitadoras de objetos y personas (0-1000) | 10,8 % | 70,5 % | +59,7 pp |
| F1 de detección de spam/OTP/anuncios/desenfoque/bolsillo | 37,0 % | 100,0 % (100 % P / 100 % R) | +63,0 pp |
| Seguridad de personas y documentos protegidos (cero falsos clean) | 22,6 % | 90,6 % (100 % con guardrail) | +68,0 pp |
| Q&A visual directo en chat natural (zero-regression, n=12) | 66,7 % | 100,0 % | +33,3 pp |
| F1 de agrupación de duplicados entre tamaños (60 archivos) | — | 100,0 % (3,8 ms/img CPU) | — |
| Retención del máster original en duplicados (15 clústeres) | — | 100,0 % | — |

Nota de la model card: las 5 salidas no cerradas (4,8 %) se produjeron en fotos grupales densas que excedían 360 tokens; con max_new_tokens = 512 (recomendado en producción y configurado en el Modelfile incluido) se resuelve la truncación manteniendo 0,0 % de falsos clean.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 necesita aproximadamente 1,6 GB para los pesos más el proyector visual F16 (205 MB); Q8_0 requiere unos 812 MB más proyector; Q4_K_M requiere unos 535 MB más proyector (paquete total 739,7 MB).
- GPU recomendadas: cualquier GPU con soporte MPS (Apple Silicon) o CUDA; los benchmarks se ejecutaron en Apple Silicon MPS.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2-3 GB de memoria libre; también en móviles con 6-8 GB de RAM usando Q4_K_M.
- Opciones de despliegue: transformers (PyTorch), llama.cpp, Ollama (Modelfile incluido), endpoints compatibles.
- Latencia y throughput: la suite de duplicados companion reporta 3,8 ms por imagen en CPU; no se han publicado cifras de latencia de inferencia del modelo visual en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Wstf-Odin-Sword v1.0 | 0,85 B | no disponible | Apache 2.0 | VLM on-device para curación de fotos y JSON estructurado | Hugging Face, GGUF, Ollama |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | no disponible en la información | VLM generalista | Hugging Face |
| Wstf-Odin-Spear (misma suite) | no disponible | no disponible | no disponible en la información | Extracción de documentos | Hugging Face |
| Wstf-Odin-Forge (misma suite) | no disponible | no disponible | no disponible en la información | Razonamiento agéntico | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo puede generar descripciones o etiquetas plausibles pero incorrectas; la model card no reporta métricas específicas de fidelidad descriptiva.
- Limitación de idioma: solo se declara inglés; el OCR y las respuestas en otros idiomas no están garantizados.
- Limitación de contexto: no se especifica la longitud de contexto; en fotos grupales densas las salidas pueden truncarse con max_new_tokens = 360, por lo que se recomienda 512 en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-0.8B, que no se detalla en la información disponible.
- Caveat de producción: la frontera de protección (personas reconocidas, documentos, recibos) alcanza 100 % de cero falsos clean solo con el guardrail adicional; sin él, la cifra reportada es 90,6 %.
- Dependencia de componentes externos: el rendimiento completo en deduplicación y organización requiere EXIF GPS, geofences offline y hashing perceptual implementados fuera del modelo.
- La model card menciona etiquetas think heredadas del formato conversacional; los pipelines que las procesen deben contemplarlas.

## Enlaces

- Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-sword
- Sitio del autor: https://thewasserstoff.com
