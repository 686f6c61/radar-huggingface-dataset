# RobotoDS/gemma-4-E4B-it-book-agent-5bit-mlx

## Resumen

`RobotoDS/gemma-4-E4B-it-book-agent-5bit-mlx` es una variante cuantizada a 5 bits en formato MLX del modelo `google/gemma-4-E4B-it`, publicada por el usuario RobotoDS. Se trata de un ajuste fino orientado a un caso de uso muy concreto: la llamada nativa a herramientas (tool calling) en modo "Think OFF" mediante el formato `gemma4Native`, junto con razonamiento multi-salto sobre documentos tipo libro en aplicaciones de lectura asistida (PDFAssistan / Eureka Buddy).

El modelo está optimizado para ejecutarse en Apple Silicon, incluyendo iPads de 8 GB de RAM o más (el autor cita el iPad Air M3) y Macs con chip de Apple. La cuantización emplea `q-bits=5` y `q-group-size=64`, con un tamaño en disco de 4,8 GB y un pico de RAM activa de aproximadamente 5,13 GB, lo que lo sitúa dentro del margen seguro de 5,5 GB que el autor indica para iPads de 8 GB.

Su relevancia radica en que demuestra que una cuantización agresiva a 5 bits puede mantener (y en su evaluación incluso mejorar) el rendimiento de tool calling frente al modelo base en BF16 de 15 GB, reduciendo la latencia media de 10,45 s a unos 2,5 s en el conjunto de pruebas del autor. La información disponible sobre arquitectura, número de parámetros o contexto no está detallada en la ficha del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `google/gemma-4-E4B-it`) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits MLX (`q-bits=5`, `q-group-size=64`) |
| Idiomas soportados | bilingüe según etiquetas del autor (inglés y español); no se detalla lista oficial |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (formato MLX) |
| Tamaño en disco | 4,8 GB (repo: 5,2 GB) |
| RAM activa estimada | ~5,13 GB |
| Librería | mlx |
| Modelo base | google/gemma-4-E4B-it |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `google/gemma-4-E4B-it` en la información proporcionada (tipo de transformer, número de capas, cabezas de atención, mecanismo de atención, etc.). Tampoco se especifican el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí se documenta es el proceso de ajuste y cuantización realizado por el autor: se parte del modelo instruct `gemma-4-E4B-it` y se aplica un ajuste fino orientado a un agente de libros con llamada a herramientas nativa (`gemma4Native`) y modo "Think OFF", seguido de una cuantización MLX a 5 bits con grupo de 64. El autor afirma que esta cuantización no introduce pérdida apreciable frente al modelo en BF16 (15 GB) ni frente a una versión MLX de 6 bits en su evaluación de 32 casos, y que reduce la latencia media de inferencia de 10,45 s (base con formato `.xml` y Think ON) a aproximadamente 2,5 s.

## Capacidades

- Llamada nativa a herramientas (tool calling) en formato `gemma4Native`, con modo "Think OFF" para respuestas rápidas.
- Razonamiento multi-salto sobre documentos de tipo libro, orientado a flujos de recuperación aumentada (RAG) y búsqueda en PDF.
- Ejecución de un conjunto de 10 acciones distintas definidas por el agente (según la evaluación del autor, 10/10 en la categoría "All 10 Actions").
- Capacidad de abstenerse cuando no hay información suficiente (categoría "Multi-Hop & Abstain", 7/8 en la evaluación).
- Comportamiento correcto en ausencia de herramientas (categoría "No-Tool", 6/6).
- Soporte bilingüe inglés/español según las etiquetas del autor (categoría "Search (EN+ES)", 8/8).
- Generación de texto general heredada del modelo base instruct (no se detallan capacidades adicionales como visión, audio o matemáticas avanzadas).

## Casos de uso

- Asistente de lectura en iPad: el modelo cabe en ~5,13 GB de RAM activa, por lo que puede ejecutarse en iPads de 8 GB (como el iPad Air M3 citado por el autor) para responder preguntas sobre un libro abierto sin conexión a la nube.
- Búsqueda multi-salto dentro de un PDF: dado un conjunto de fragmentos recuperados, el modelo encadena varias consultas y decide cuándo abstenerse si la información no está en el documento, gracias a su entrenamiento específico en "Multi-Hop & Abstain".
- Agente de herramientas en aplicaciones de lectura: con tool calling nativo `gemma4Native` y modo Think OFF, puede invocar acciones como buscar, resumir, navegar por capítulos o extraer citas con una latencia media de ~2,5 s en el hardware del autor.
- RAG local en Mac con Apple Silicon: al estar en formato MLX y pesar 4,8 GB en disco, se integra en pipelines de recuperación aumentada ejecutados íntegramente en local mediante la librería `mlx`.
- Asistente bilingüe inglés/español para documentos: las etiquetas del autor indican soporte bilingüe y la evaluación cubre búsqueda en ambos idiomas, lo que lo hace adecuado para usuarios hispanohablantes que consultan libros en inglés.
- Prototipado de agentes de bajo consumo: sirve como banco de pruebas para desarrolladores que quieran validar flujos de tool calling y abstención en hardware de consumo antes de escalar a modelos mayores.
- Despliegue en entornos sin GPU dedicada: al no requerir CUDA, puede ejecutarse en cualquier Mac con Apple Silicon o iPad compatible, útil para demos y aplicaciones educativas.

## Benchmarks y rendimiento

El autor publica una evaluación propia de 32 casos ("Held-Out 32-Case Book-Agent Evaluation") comparando el modelo con el base en dos configuraciones. Los datos son los siguientes:

| Modelo / Modo | Global | A: Búsqueda (EN+ES) | B: Multi-Hop y abstención | C: 10 acciones | D: Sin herramienta | Disco / RAM activa | Latencia media |
|---|---|---|---|---|---|---|---|
| Base `gemma-4-E4B-it` (`.xml` + Think ON) | 29/32 (90,6 %) | 8/8 | 7/8 | 9/10 | 5/6 | ~5,0 GB / ~5,3 GB | 10,45 s |
| Base `gemma-4-E4B-it` (`gemma4Native` + Think OFF) | 26/32 (81,3 %) | 6/8 | 5/8 | 9/10 | 6/6 | 15 GB / 14,9 GB | 3,86 s |
| `RobotoDS/gemma-4-E4B-it-book-agent-5bit-mlx` (Think OFF) | 31/32 (96,9 %) | 8/8 | 7/8 | 10/10 | 6/6 | 4,8 GB / 5,13 GB | ~2,5 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los resultados anteriores proceden exclusivamente de la evaluación interna del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~5,13 GB de RAM activa según el autor; 4,8 GB en disco.
- GPU recomendadas: Apple Silicon (Mac con chip M-series) y iPads con 8 GB de RAM o más (el autor cita el iPad Air M3). No se indica compatibilidad con GPU NVIDIA, ya que el formato es MLX.
- Cabe en hardware de consumo: sí, en iPads de 8 GB y en cualquier Mac con Apple Silicon; el autor indica que queda dentro del margen seguro de 5,5 GB para iPads de 8 GB.
- Opciones de despliegue: librería `mlx` (formato nativo del repo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia media de ~2,5 s en la evaluación del autor (frente a 10,45 s del base con Think ON y 3,86 s del base con Think OFF en BF16). No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (eval. del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| `RobotoDS/gemma-4-E4B-it-book-agent-5bit-mlx` | no disponible | no disponible | 31/32 (96,9 %) | Gemma Terms of Use | MLX 5 bits |
| `google/gemma-4-E4B-it` (base, `.xml` + Think ON) | no disponible | no disponible | 29/32 (90,6 %) | Gemma Terms of Use | BF16 |
| `google/gemma-4-E4B-it` (base, `gemma4Native` + Think OFF) | no disponible | no disponible | 26/32 (81,3 %) | Gemma Terms of Use | BF16 |

No se dispone de datos sobre otros modelos comparables de la misma categoría (por ejemplo, otras variantes cuantizadas de Gemma 4 u otros modelos de tool calling en MLX) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados proceden de una evaluación interna del autor con 32 casos; no hay validación independiente y el conjunto es pequeño.
- El ajuste fino está orientado a un dominio muy concreto (agente de libros, RAG sobre PDF y tool calling en formato `gemma4Native`), por lo que su rendimiento fuera de ese dominio no está documentado.
- El formato MLX limita el despliegue a hardware Apple (Mac con Apple Silicon e iPads compatibles); no es directamente utilizable en GPU NVIDIA ni en servidores x86 estándar.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de integrar el modelo en productos.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma más allá de la etiqueta "bilingual".
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño del modelo a partir de él.
- Al ser un modelo cuantizado a 5 bits, puede presentar degradaciones en tareas fuera de las evaluadas por el autor, aunque este afirme que no hay pérdida apreciable en su conjunto de pruebas.
- La fecha de creación del repositorio (2026-12-22) y el hecho de que tenga 0 descargas y 0 likes sugieren que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RobotoDS/gemma-4-E4B-it-book-agent-5bit-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
