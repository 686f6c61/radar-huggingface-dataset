# votepurchase/d3-lite-GGUF

## Resumen

d3-lite-GGUF es una cuantización no oficial en formato GGUF del modelo vllm-sr/d3-lite, un modelo de decisión de 0,85B de parámetros (1.006.672.704 pesos según los metadatos del Hub) perteneciente a Decision 3.0 del proyecto vLLM Semantic Router. Lo publica el usuario votepurchase y su propósito es responder preguntas tipadas (elección múltiple, sí/no, puntuación) sobre un texto en un único forward pass, devolviendo una probabilidad para cada respuesta posible sin generar texto.

Este modelo resuelve un problema muy concreto en el enrutado semántico de peticiones: clasificar y puntuar entradas de forma rápida y determinista, en lugar de emplear un LLM generativo para tareas de decisión. Su relevancia radica en que permite integrar clasificación zero-shot dentro de pipelines de enrutado de vLLM con un coste computacional muy bajo, y la conversión a GGUF facilita su despliegue en llama.cpp, que da soporte a Decision 3.0 desde el PR #30383 mediante el endpoint `/v1/systemone` de llama-server.

La conversión solo incluye el modelo de texto (sin proyector de visión) y se distribuye con cuantización Q4_K_M de 678 MB, lo que la hace apta para entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión de texto; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.006.672.704 (metadatos del Hub); la model card indica 0,85B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base vllm-sr/d3-lite más allá de que se trata de un modelo de decisión de 0,85B que responde preguntas tipadas (choice, yes/no, score) en un único forward pass y devuelve una probabilidad por respuesta, sin generación de texto. Tampoco se detalla la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de RLHF o DPO.

La conversión a GGUF se realizó a partir de vllm-sr/d3-lite en la revisión `6c01fba14e74f63b70e1ef442b0b6d1b934339d5` (pesos BF16 y el módulo de lectura de decisión), usando `convert_hf_to_gguf.py` con `--outtype bf16` y cuantizando con `llama-quantize` de llama.cpp en el commit `0c93da0`, el mismo empleado para la conversión oficial vllm-sr/d3-nano-GGUF. Es una conversión no oficial y solo incluye el modelo de texto, sin proyector de visión.

## Capacidades

- Clasificación zero-shot mediante preguntas tipadas: elección múltiple (choice), sí/no y puntuación (score).
- Devuelve una probabilidad para cada respuesta posible en un único forward pass, sin generar texto.
- Integración con llama.cpp a través del endpoint `/v1/systemone` de llama-server (soporte de Decision 3.0 desde el PR #30383).
- Orientado a enrutado semántico de peticiones dentro del ecosistema vLLM Semantic Router.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- La conversión excluye el proyector de visión, por lo que no hay capacidad de visión en este artefacto.

## Casos de uso

- Enrutado semántico de peticiones: clasificar cada consulta entrante en categorías predefinidas (choice) para dirigirla al modelo o backend adecuado dentro de un router tipo vLLM Semantic Router, con coste mínimo gracias a su tamaño de 0,85B y a la ausencia de generación de texto.
- Filtrado binario de contenido: usar preguntas sí/no para decidir si una entrada cumple una política o si debe escalarse a un modelo mayor, aprovechando la salida probabilística para fijar umbrales.
- Puntuación de relevancia: emplear el modo score para asignar una puntuación probabilística a documentos o respuestas candidatas en tareas de ranking ligero.
- Clasificación de tickets y formularios: etiquetar automáticamente solicitudes de soporte o formularios en un servicio con llama-server, con un modelo de 678 MB desplegable en CPU o GPU modesta.
- Enrutado en entornos con recursos limitados: al ser GGUF Q4_K_M, puede ejecutarse en llama.cpp sobre hardware consumer o incluso CPU, sirviendo como primera capa de decisión antes de invocar modelos generativos mayores.
- Evaluación rápida de prompts de decisión: probar y calibrar preguntas tipadas (choice, yes/no, score) contra el modelo en local antes de integrarlas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 678 MB, por lo que la huella de pesos ronda los 0,7 GB; el consumo total dependerá del contexto y del backend, no disponible.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos ~1-2 GB de VRAM libre debería poder cargar los pesos, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU, dado el tamaño del archivo.
- Opciones de despliegue: llama.cpp (llama-server con el endpoint `/v1/systemone`, soporte de Decision 3.0 desde el PR #30383); no se documentan otras opciones como vLLM, Ollama o TGI para este artefacto GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| votepurchase/d3-lite-GGUF | 1.006.672.704 (0,85B según model card) | no disponible | GGUF (Q4_K_M) | Apache-2.0 | Conversión no oficial, solo texto |
| vllm-sr/d3-lite | 0,85B (según model card) | no disponible | BF16 (formato original) | Apache-2.0 | Modelo base original, incluye proyector de visión |
| vllm-sr/d3-nano-GGUF | no disponible | no disponible | GGUF | no disponible | Conversión oficial de la familia Decision 3.0 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: no la publica el equipo de vLLM Semantic Router y puede divergir de las conversiones oficiales.
- Solo incluye el modelo de texto; el proyector de visión del modelo base no está presente, por lo que no hay capacidades visuales.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento multilingüe o con entradas largas.
- El modelo no genera texto: solo produce probabilidades sobre preguntas tipadas, por lo que no sirve para tareas generativas.
- Riesgo de alucinación y sesgos: no hay información publicada sobre sesgos, calibración de probabilidades ni tasas de error; en un modelo de decisión, una mala calibración afecta directamente a los umbrales de enrutado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los archivos `LICENSE` y `NOTICE` del repositorio.
- Requiere una versión de llama.cpp que incluya el soporte de Decision 3.0 (PR #30383) para usar el endpoint `/v1/systemone`; versiones anteriores no funcionarán correctamente con este formato de decisión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/votepurchase/d3-lite-GGUF
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Conversión oficial de referencia: https://huggingface.co/vllm-sr/d3-nano-GGUF
- Repositorio vLLM Semantic Router: https://github.com/vllm-project/semantic-router
- PR de soporte de Decision 3.0 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30383
- Commit de llama.cpp usado para la cuantización: https://github.com/ggml-org/llama.cpp/commit/0c93da0d76cbbb62489684e048407cfeff73bd31
