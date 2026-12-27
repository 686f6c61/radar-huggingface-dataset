# ultimate-1113/OkiAI-Sarashina-3B-MLX-4bit

## Resumen

OkiAI-Sarashina-3B-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo OkiAI-Sarashina-3B, un ajuste fino de sbintuitions/sarashina2.2-3b-instruct-v0.1 orientado a responder preguntas cortas en japones sobre el contenido de la Wplace Okinotorishima Wiki. El autor, ultimate-1113, lo distribuye bajo licencia MIT y en formato MLX safetensors con grupo de cuantizacion de 64 y esquema affine.

Se trata de un modelo de generacion de texto de tipo question-answering, disenado para preguntas de un solo turno: el usuario plantea una pregunta concreta (nombre de estacion, fecha de apertura, resultado de una carrera, etc.) y el modelo responde de forma concisa y factual con una respuesta que, en condiciones de evaluacion, coincide literalmente con un fragmento de la wiki. El modelo base tiene 3.355.609.600 parametros, pero esta variante esta cuantizada a 4 bits y el repositorio ocupa aproximadamente 1,9 GB.

Es relevante por su caracter especializado: no es un asistente generalista, sino un modelo afinado mediante QLoRA sobre el cuerpo de una wiki concreta (469 articulos divididos en 963 fragmentos), entrenado con 17.413 pares de pregunta-respuesta verificados. Ademas, incluye **contenido de ficcion**: la wiki describe un mundo imaginario (Wplace Okinotorishima), por lo que el modelo puede afirmar valores ficticios como si fueran reales. El contexto maximo evaluado en la version cuantizada es de 96 tokens, y esta preparado para Apple Silicon (aunque la validacion se hizo con MLX sobre Linux, sin probar Metal).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (base: sarashina2.2-3b-instruct-v0.1, familia Sarashina) |
| Parametros totales | 3.355.609.600 (modelo base) |
| Parametros activos | No aplica (dense) |
| Longitud de contexto | No especificada por el autor. Evaluacion realizada con 96 tokens en la variante cuantizada y 256 tokens en BF16 |
| Tipos de cuantizacion | 4-bit MLX affine, group size 64 (tambien hay variantes BF16, MLX 8bit y GGUF) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT (base MIT + adicional MIT) |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura base es de tipo Llama (transformer decoder-only) de 3B parametros, tomada de sbintuitions/sarashina2.2-3b-instruct-v0.1 (revision fijada 796f0837319e8a52dce4e1cf65cfc642de7697d3). El ajuste se realizo sobre 32 capas y 224 matrices de proyeccion, actualizando todas ellas mediante QLoRA con rango 32 y alfa 64, y fusionando los adaptadores en los pesos base. Posteriormente se convirtio el modelo integrado a MLX 4-bit (affine, group size 64) mediante la libreria mlx-lm.

El entrenamiento consta de dos fases: continuacion de preentrenamiento sobre 963 fragmentos textuales de la wiki (2 pasadas) y aprendizaje supervisado sobre pares pregunta-respuesta (15 pasadas). Los datos QA se generaron con Codex GPT-6 combinando generacion automatica, reglas derivadas de tablas y articulos, y revalidacion manual de respuestas anteriores; de 18.132 pares validados donde la respuesta era una subcadena literal del texto original, se usaron 17.413. No hubo revision humana del conjunto completo. El contenido fuente es la Wplace Okinotorishima Wiki, obtenida el 2026-12-27.

## Capacidades

- Generacion de texto en japones con respuestas cortas y factuales.
- Question answering de un solo turno sobre contenido especifico de la wiki (fechas, nombres, resultados).
- Generacion con decodificacion greedy (temperatura 0) para maximizar la coincidencia exacta con el original.
- No hay soporte documentado de tool calling, function calling ni agentes multi-paso.
- No hay modo de razonamiento extendido ni etiquetas think.
- No hay capacidades de vision, audio ni multimodalidad.
- Multilingue limitado practicamente a japones; el modelo solo esta evaluado y entrenado en japones.

## Casos de uso

- **Buscador conversacional sobre la Wplace Okinotorishima Wiki**: el modelo responde preguntas directas sobre estaciones, fechas y resultados citando valores exactos que coinciden con el contenido original, gracias al ajuste fino sobre la wiki completa.
- **Autocompletado de formularios internos**: al integrarse en un flujo donde el usuario introduce una consulta concreta (p. ej. "fecha de apertura de X estacion") y espera un unico dato, el modelo devuelve la respuesta en un solo turno sin requerir contexto de conversacion.
- **FAQ offline en dispositivos Apple Silicon**: con 1,9 GB de pesos y MLX se puede desplegar en un Mac o portatil con chip M sin GPU dedicada, sirviendo como asistente de consulta local sin conexion externa.
- **Generador de entradas estructuradas (pregunta → valor)**: como el formato de evaluacion exige coincidencia literal con la respuesta, encaja en pipelines de extraccion que necesiten un valor por campo por consulta.
- **Contexto de juego o simulacion**: dado que el contenido es ficticio, el modelo puede usarse como narrador fact-based de un mundo imaginario para jugadores o disenadores que consulten detalles concretos del lore.
- **Prototipo de fine-tuning sobre wikis pequenas**: sirve como referencia reproducible de pipeline QLoRA + MLX 4-bit sobre una fuente de ~963 fragmentos, util para equipos que quieran replicar el proceso con su propia documentacion.
- **Validacion de respuestas antes de un LLM de mayor tamano**: por su tamano reducido y baja latencia, puede actuar como pre-filtro rapido en japones para preguntas claramente cubiertas por la wiki.

## Benchmarks y rendimiento

Los datos publicados corresponden a coincidencia exacta de la respuesta (incluyendo numeros, unidades, nombres propios y puntuacion) con un fragmento extraido de la wiki. La evaluacion se realizo con MLX-LM, una pregunta a la vez, temperatura 0.

| Formato | Preguntas coloquiales | Otra formulacion | Parafrasis no vistas | Valores actualizados |
|---|---:|---:|---:|---:|
| MLX 4bit | 70 / 100 | 17 / 20 | 223 / 228 | 16 / 16 |

Adicionalmente, sobre un conjunto fijado previamente:

| Tarea | Resultado MLX 4bit |
|---|---:|
| Parafrasis de hechos aprendidos | 47 / 60 |
| Articulos solo vistos en texto, sin QA | 3 / 20 |
| Items no determinados respondidos como "desconocido" | 15 / 25 |
| Afirmaciones no verificables en la wiki rechazadas | 0 / 9 |

Notas: las 100 preguntas coloquiales se generaron una por cada una de las 100 paginas usadas en QA; las 228 parafrasis corresponden a hechos ya aprendidos; de las 16 actualizaciones de valores, 12 son de resultados de carreras y solapan con otros tests. Las metricas no representan la precision global sobre la wiki completa. En la segunda tabla, la evaluacion automatica con Codigo GPT-6 se uso cuando la respuesta no era determinable de forma trivial.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 4-bit: aproximadamente 1,9 GB de pesos, mas overhead de runtime MLX; el espacio en disco del repo es de 1,9 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con Metal. El autor valido con MLX sobre Linux (no Metal); el funcionamiento en Metal de Mac no esta verificado.
- Cabe en GPUs de consumo elevado: practicamente cualquier GPU con >=2 GB de memoria puede albergar los pesos, aunque la ejecucion MLX esta orientada a Apple Silicon; para GPUs NVIDIA/AMD convendra usar GGUF o la variante BF16 con otro runtime.
- Opciones de despliegue: MLX (mlx-lm), con dependencias fijadas mlx==0.33.0, mlx-lm==0.32.2, transformers==5.27.1, tokenizers==0.23.3, sentencepiece==0.2.3. Existe una variante GGUF para llama.cpp y otros runtimes compatibles.
- Latencia y throughput: no se han publicado datos concretos. El contexto evaluado es de 96 tokens en MLX 4bit, lo que sugiere un uso muy acotado por peticion.
- Tokenizer: se recomienda usar el tokenizer.json Sumi (Unigram) incluido, porque sustituirlo por un BPE para Llama produce entradas distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion / formato | Notas |
|---|---|---|---|---|---|
| OkiAI-Sarashina-3B-MLX-4bit | 3.355.609.600 (base) | Evaluado a 96 tokens en 4bit | MIT | 4-bit MLX safetensors (grupo 64 affine) | Ajuste sobre Wplace Okinotorishima Wiki |
| OkiAI-Sarashina-3B (BF16) | 3.355.609.600 | Evaluado a 256 tokens | MIT | safetensors BF16 | Version de referencia sin cuantizar |
| OkiAI-Sarashina-3B-MLX-8bit | 3.355.609.600 | No disponible | MIT | 8-bit MLX | Variante de mayor precision |
| sbintuitions/sarashina2.2-3b-instruct-v0.1 | No disponible (modelo base) | No disponible | MIT | safetensors | Base de la familia Sarashina, instruida en japones |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria (p. ej. Swallow, ELYZA, LLM-jp) en la informacion proporcionada.

## Limitaciones y advertencias

- El contenido de la wiki es ficticio. El modelo puede afirmar valores inventados con seguridad y no distingue la wiki de la realidad; no es apto para consultar hechos reales.
- Puede alucinar valores que no figuran en el articulo original; cuando se le pregunta por items no determinados, respondio "desconocido" solo en 15 de 25 preguntas.
- No reconoce afirmaciones no verificables frente a la wiki (0 de 9 en evaluacion): asume la wiki como fuente de verdad.
- El diseno es de una sola pregunta y un solo turno; no mantiene contexto conversacional ni multi-paso.
- El modelo puede reproducir expresiones literales del contenido de entrenamiento (el autor no distribuye la wiki original, pero el modelo puede regenerarla).
- Solo japones; cualquier consulta en otro idioma no esta soportada ni evaluada.
- Las actualizaciones de la wiki no se reflejan automaticamente: requeririan un nuevo ajuste o reentrenamiento.
- Evaluacion realizada con 96 tokens (o 256 en BF16); el rendimiento en contextos mas largos no esta documentado.
- Rendimiento en Metal de Apple Silicon no verificado (solo probado con MLX sobre Linux).
- Licencia MIT; no se han identificado restricciones adicionales a la vista.
- No dispone de soporte de tool calling, function calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-4bit
- Version BF16: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B
- Version MLX 8bit: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-MLX-8bit
- Version GGUF: https://huggingface.co/ultimate-1113/OkiAI-Sarashina-3B-GGUF
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1/tree/796f0837319e8a52dce4e1cf65cfc642de7697d3
- Fuente de conocimiento (Wplace Okinotorishima Wiki): https://tech.wplaceoki.com/product/database/okidev/wiki/okinotorist/overview.md
- Licencia del modelo base: ./LICENSE-Sarashina.txt (en el repositorio)
- Licencia del ajuste adicional: ./LICENSE (en el repositorio)
- Sumas de verificacion: ./SHA256SUMS (en el repositorio)
