# vbtronic/vaclav-ai

## Resumen

Václav AI es un ajuste fino (LoRA) de Qwen3.5-9B desarrollado por el usuario vbtronic, orientado a un caso de uso muy concreto: un navegador de terminal con un LLM local que indexa páginas web mediante RAG (SQLite FTS5) y responde preguntas en inglés o checo con citas a las fuentes. El modelo no busca conocimiento nuevo, sino un estilo de respuesta corto, uniforme y siempre citado, además de una frase fija para declarar cuándo la información no está en las páginas abiertas.

El proyecto incluye los pesos fusionados en formato MLX (mayoritariamente 4-bit, 5,9 GB), el adaptador LoRA, el código del navegador de terminal y el conjunto de datos de entrenamiento. Está pensado para ejecutarse íntegramente en un Mac con Apple Silicon y unos 8 GB de memoria libre, lo que lo convierte en un ejemplo práctico de RAG local con un modelo de 9B parámetros.

Su relevancia radica en mostrar cómo un ajuste fino pequeño (540 ejemplos, 55 minutos de entrenamiento en un M5 con 32 GB) puede modificar de forma medible el comportamiento de un modelo base en tareas de respuesta citada, sin alterar su conocimiento subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parametros del repo figura sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX, mayoritariamente 4-bit; 5,9 GB) |
| Idiomas soportados | Ingles (en) y checo (cs) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors (pesos fusionados) + adaptador LoRA en `adapters/` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3.5-9B, cargado con la librería MLX. El adaptador publicado corresponde al checkpoint del paso 320, con el parámetro `scale` reducido de 10 a 5 en `adapter_config.json`, ya que a fuerza completa producía más errores factuales. La fusión debe hacerse con `fuse.py` del propio repositorio y no con `mlx_lm fuse`, porque recuantizar a 4 bits borraba el efecto del entrenamiento.

El conjunto de entrenamiento consta de 540 ejemplos (462 de entrenamiento y 78 de validación), mitad en checo y mitad en inglés, construidos a partir de textos escritos a mano sobre 20 temas. Incluye preguntas con fuentes en el mismo idioma y en el otro, respuestas ausentes, ranking de pasajes, resúmenes y etiquetas. Los textos y respuestas fueron generados por Claude (Anthropic), no recopilados de la web. El entrenamiento completo llevó unos 55 minutos en un Apple M5 con 32 GB de memoria.

## Capacidades

- Generación de texto conversacional en inglés y checo.
- Respuestas cortas con citas numeradas a las fuentes abiertas en el navegador.
- Declaración explícita, con una frase fija, cuando la respuesta no está en las páginas indexadas.
- Ranking y selección de pasajes relevantes dentro de un pipeline RAG con SQLite FTS5.
- Búsqueda bilingüe: preguntas en un idioma sobre páginas en el otro.
- Resúmenes y generación de etiquetas (presentes en los datos de entrenamiento).
- Integración con un navegador de terminal que gestiona URLs, enlaces, historial, recarga y bloqueo de dominios.
- Lista corta de comprobación antifishing por frases (no es una protección real).
- No se documentan capacidades de tool calling, agentes multi-paso ni visión.

## Casos de uso

- Consulta de documentación técnica local: el usuario abre páginas de referencia y pregunta en inglés o checo; el modelo responde con citas a los pasajes concretos, útil para verificar APIs sin salir de la terminal.
- Investigación rápida sobre temas de Wikipedia: con dos o tres páginas abiertas, el modelo responde preguntas cruzadas entre idiomas (pregunta en checo sobre página en inglés y viceversa).
- Verificación de datos con trazabilidad: al mostrar siempre la fuente `[n]`, el usuario puede comprobar cada afirmación en el pasaje original, lo que reduce el riesgo de aceptar alucinaciones en contextos de estudio.
- Asistente de lectura de artículos largos: el pipeline de ranking de pasajes permite preguntar repetidamente sobre un documento extenso sin exceder el contexto del modelo.
- Detección de información ausente: la frase fija de "no está en las páginas" permite distinguir con claridad cuándo el modelo no tiene evidencia, algo útil en flujos automatizados que necesitan decidir si escalar a otra fuente.
- Prototipado de RAG en local: el repositorio incluye código, datos y scripts de entrenamiento y evaluación, por lo que sirve como plantilla para construir asistentes RAG bilingües sobre Apple Silicon.
- Navegación y extracción de enlaces: el navegador de terminal lista enlaces y permite abrirlos por número, combinable con preguntas sobre el contenido resultante.

## Benchmarks y rendimiento

Evaluación sobre 78 ejemplos de tres temas no presentes en los datos de entrenamiento (`evaluate.py`):

| Metrica | Qwen3.5-9B 4-bit | Václav AI |
|---|---|---|
| Afirma el dato correcto | 35/36 | 36/36 |
| Cita exactamente la fuente correcta | 36/36 | 36/36 |
| Selecciona exactamente los pasajes correctos | 18/18 | 18/18 |
| Declara en una frase fija que falta la respuesta | 0/12 | 12/12 |
| Longitud media de respuesta | 18 palabras | 10 palabras |

El propio autor advierte que el conjunto es pequeño y se usó para elegir el checkpoint, por lo que los números deben leerse como una comprobación de cordura y no como un benchmark. El ajuste cambió el estilo (respuestas más cortas y uniformes), no el conocimiento.

## Requisitos de hardware

- Memoria: unos 8 GB libres en un Mac con Apple Silicon; el repositorio ocupa 5,9 GB.
- Entorno: macOS con Apple Silicon, Python 3.11 o superior y la librería MLX.
- GPU recomendadas: Apple Silicon (M5 con 32 GB usado para el entrenamiento). No se documentan requisitos para GPU NVIDIA.
- No se indica compatibilidad con GPU de consumo NVIDIA ni con CUDA; el formato MLX es específico de Apple.
- Despliegue: `mlx_lm` (carga y generación), script `vaclav` para el navegador de terminal y `fuse.py` para fusionar adaptador y base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Václav AI | No disponible (base 9B) | No disponible | RAG citado bilingue en/checo, MLX 4-bit | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-MLX-4bit (mlx-community) | 9B | No disponible | Version cuantizada 4-bit para MLX | Apache 2.0 | Hugging Face |

La comparación directa con el modelo base muestra que Václav AI no supera al base en conocimiento, sino en formato de respuesta: respuestas más cortas, citas consistentes y una frase fija para información ausente. Frente a la versión cuantizada de mlx-community, añade el adaptador LoRA entrenado y el pipeline RAG completo.

## Limitaciones y advertencias

- Puede equivocarse incluso con cita: en las pruebas describió el test de Turing por su forma inversa (CAPTCHA) porque ese pasaje apareció primero. Hay que verificar la fuente en temas importantes.
- Las frases en checo son ocasionalmente torpes.
- Las páginas que requieren JavaScript o inicio de sesión no se cargan correctamente.
- La comprobación antifishing es solo una lista corta de frases y no constituye una protección real.
- El conjunto de evaluación es pequeño (78 ejemplos) y se usó para seleccionar el checkpoint, por lo que los resultados no son un benchmark fiable.
- El ajuste está orientado a un estilo muy concreto (respuestas cortas y citadas); fuera de ese formato el comportamiento puede degradarse.
- Solo soporta inglés y checo.
- Requiere Apple Silicon y MLX; no hay soporte documentado para CUDA ni para otros runtimes.
- La licencia Apache 2.0 permite uso comercial, pero se debe consultar el archivo NOTICE para la atribución.

## Enlaces

- Hugging Face: https://huggingface.co/vbtronic/vaclav-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión MLX 4-bit del base: https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit
- Licencia Apache 2.0: https://huggingface.co/vbtronic/vaclav-ai/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/vbtronic/vaclav-ai/blob/main/NOTICE
