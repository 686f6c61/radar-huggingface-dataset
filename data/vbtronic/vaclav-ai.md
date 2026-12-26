# vbtronic/vaclav-ai

## Resumen

Václav AI es un ajuste fino (LoRA fusionado) de Qwen3.5-9B orientado a ser un asistente de terminal con RAG integrado, desarrollado por Viktor Brunclík (vbtronic). Resuelve el problema de obtener respuestas cortas y con fuentes citadas a partir de páginas web indexadas localmente o de búsquedas web, ejecutándose íntegramente en un Mac con Apple Silicon. El repositorio incluye los pesos en formato MLX (mayoritariamente 4 bits, 5,9 GB), el adaptador LoRA original, el código del asistente y el conjunto de datos de entrenamiento.

El modelo está afinado específicamente para seleccionar pasajes relevantes de un índice SQLite FTS5 bilingüe (inglés y checo), responder con citas numeradas [1], [2], etc., y admitir explícitamente cuando la respuesta no está disponible en lugar de inventarla. El ajuste se centró en el estilo de respuesta (más breve y uniforme), no en añadir conocimiento. Requiere Python 3.11+, Apple Silicon y unos 8 GB de memoria libre.

Su relevancia radica en ser un ejemplo práctico y reproducible de pipeline RAG local completo (descarga, indexado, recuperación, generación con citas) sobre un modelo de 9B cuantizado a 4 bits, con licencia Apache 2.0 y datos de entrenamiento y scripts incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B ajustado con LoRA y fusionado) |
| Parametros totales | 9B (heredados de Qwen3.5-9B; el repositorio indica que el recuento sin verificar no debe usarse para inferir tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (mayoritariamente); capas entrenadas almacenadas en 8 bits tras la fusion |
| Idiomas soportados | Ingles (en) y checo (cs) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors (5,9 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B (transformer denso de 9.000 millones de parámetros) cuantizado a 4 bits en MLX. Sobre esa base se aplicó un ajuste LoRA con `mlx_lm lora`, entrenado durante unos 55 minutos en un M5 con 32 GB de RAM. El adaptador publicado corresponde al checkpoint del paso 320, con el parámetro `scale` reducido de 10 a 5 en `adapter_config.json`, lo que según el autor eliminó un error factual observado con la fuerza completa.

El conjunto de entrenamiento consta de 540 ejemplos (462 de entrenamiento y 78 de validación), mitad en checo y mitad en inglés, construidos a partir de textos escritos a mano sobre 20 temas: preguntas con fuentes en el mismo idioma y en el otro, respuestas ausentes, ranking de pasajes, resúmenes y etiquetas. Los textos y respuestas fueron redactados por Claude (Anthropic), no recogidos de la web.

La fusión debe realizarse con `fuse.py`, no con `mlx_lm fuse`: este último redondea a 4 bits, lo que hace desaparecer los cambios del LoRA y devuelve un modelo que responde como el Qwen original. `fuse.py` guarda las capas entrenadas en 8 bits para preservar el ajuste. El pipeline RAG asociado usa búsqueda SQLite FTS5 bilingüe, selección de pasajes por parte del modelo y generación con citas.

## Capacidades

- Generación de texto conversacional con respuestas breves (media de 10 palabras en la evaluación) y citas numeradas de fuentes.
- Búsqueda web autónoma (consultas a Yahoo y Wikipedia) cuando no hay página abierta en contexto.
- Indexado y consulta de páginas web abiertas localmente mediante RAG con SQLite FTS5.
- Selección de los pasajes más relevantes del índice antes de generar la respuesta.
- Respuesta multilingüe: pregunta en inglés sobre página en checo y viceversa.
- Reconocimiento explícito de respuestas ausentes con una frase fija ("no lo sé"), sin alucinar.
- Comprensión de preguntas de seguimiento a partir de la anterior (por ejemplo, "¿y cuántos tokens ahorra?").
- Ordenación de fuentes por fecha de publicación para preguntas sobre lo más reciente.
- Navegación por enlaces de una página (lectura de páginas relacionadas enlazadas).
- Comandos de terminal integrados: `search`, `links`, `back`, `reload`, `history`, `block <domain>`, `quit`.
- Modo sin razonamiento explícito (`enable_thinking=False` en el ejemplo de Python).

## Casos de uso

- Asistente de terminal para búsquedas web con fuentes: el usuario formula una pregunta y el modelo busca en la web, indexa los resultados y responde con citas [1], [2], [3], lo que permite verificar la respuesta.
- Consulta de documentación técnica local: abrir una URL de documentación y preguntar sobre ella; el modelo indexa la página con SQLite FTS5 y responde desde los pasajes relevantes sin salir del Mac.
- Verificación de datos con trazabilidad: en contextos donde cada afirmación debe poder rastrearse a una fuente, el modelo asocia cada respuesta a citas y admite cuando no encuentra la información en lugar de inventarla.
- Búsqueda bilingüe inglés-checo: un usuario checo puede preguntar en checo sobre una página en inglés (y al revés), útil para consulta de documentación técnica o artículos científicos.
- Seguimiento de preguntas recientes: al ordenar las fuentes por fecha de publicación, sirve para preguntas sobre lo más reciente (por ejemplo, "¿cuál es el último modelo X?"), como se muestra en el ejemplo del repositorio.
- Integración en scripts y pipelines de desarrollo: mediante la API de Python (`mlx_lm.load` y `mlx_lm.generate`) se puede invocar el modelo para resumir o responder sobre páginas descargadas en un flujo de trabajo de terminal.
- Filtrado de dominios y navegación controlada: los comandos `block <domain>`, `links` y `back` permiten restringir las fuentes y navegar por enlaces de una página concreta.
- Evaluación de pipelines RAG: el código y los 78 ejemplos de validación publicados permiten reproducir y comparar el efecto del ajuste sobre un modelo base, útil para experimentar con RAG y LoRA en MLX.

## Benchmarks y rendimiento

Evaluación del autor sobre 78 ejemplos de tres temas no incluidos en el entrenamiento (`evaluate.py`):

| Metrica | Qwen3.5-9B 4-bit | Václav AI |
|---|---|---|
| Afirma el hecho correcto | 35/36 | 36/36 |
| Cita exactamente la fuente correcta | 36/36 | 36/36 |
| Selecciona exactamente los pasajes correctos | 18/18 | 18/18 |
| Dice en una frase fija que falta la respuesta | 0/12 | 12/12 |
| Longitud media de la respuesta | 18 palabras | 10 palabras |

El modelo base también reconocía las 12 respuestas ausentes, pero con una redacción más larga y variable. El autor indica que el conjunto es pequeño y se usó para elegir el checkpoint, por lo que los números deben leerse como una comprobación de cordura y no como un benchmark. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio indica unos 8 GB de memoria libre para ejecutar el asistente con el modelo en 4 bits (5,9 GB de pesos).
- Plataforma: requiere un Mac con Apple Silicon (MLX) y Python 3.11+; no es compatible con CUDA en esta distribución.
- Cabe en equipos de consumo: el autor lo probó en un M5 con 32 GB durante el entrenamiento (55 minutos); la inferencia funciona con 8 GB libres.
- Opciones de despliegue: `mlx_lm` (`load` y `generate`) y la interfaz de terminal incluida (`./vaclav`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste de dominio | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Václav AI | 9B | No disponible | RAG con citas, EN/CS | Apache 2.0 | MLX, 4 bits |
| Qwen3.5-9B | 9B | No disponible | Base general | Apache 2.0 | Original (no MLX) |
| Qwen3.5-9B-MLX-4bit (mlx-community) | 9B | No disponible | General, cuantizado MLX 4 bits | Apache 2.0 | MLX, 4 bits |

Václav AI se distingue de Qwen3.5-9B y de la versión MLX-4bit de la comunidad por el ajuste LoRA específico para respuestas cortas con citas, la renuencia a inventar y el soporte bilingüe inglés-checo; la arquitectura base y la cuantización son las mismas que las del modelo original en MLX. No hay datos en la información proporcionada para comparar rendimiento con otros modelos de estilo similar.

## Limitaciones y advertencias

- Alucinación con citas: el autor documenta un caso en el que, preguntado por el test de Turing, respondió que determina "si un usuario es humano o un ordenador", describiendo en realidad un CAPTCHA (un test de Turing invertido), apoyándose en un pasaje sobre CAPTCHA. Conviene verificar la fuente para cualquier uso importante.
- Redacción irregular en checo: las frases en checo son ocasionalmente torpes.
- Búsqueda web dependiente de servicios gratuitos sin clave de API: a veces encuentra poco o nada; en ese caso hay que pegar un enlace manualmente.
- Páginas con JavaScript o que requieren inicio de sesión no cargan correctamente.
- La comprobación de phishing se limita a una lista corta de frases y no constituye una protección real.
- La evaluación del autor usa 78 ejemplos y el mismo conjunto sirvió para elegir el checkpoint: los resultados no son un benchmark independiente.
- Licencia Apache 2.0, igual que Qwen3.5-9B, con atribución indicada en el archivo NOTICE.
- El recuento de parámetros del repositorio está sin verificar; el tamaño real de pesos y la VRAM no deben inferirse a partir de él.
- Solo funciona sobre Apple Silicon con MLX; no hay soporte documentado para GPU NVIDIA ni para otros motores de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vbtronic/vaclav-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base cuantizado (MLX 4 bits): https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit
- Licencia: https://huggingface.co/vbtronic/vaclav-ai/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/vbtronic/vaclav-ai/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/vbtronic
- Ejemplo de página del asistente: https://en.wikipedia.org/wiki/Alan_Turing
