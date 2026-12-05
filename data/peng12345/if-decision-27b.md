# peng12345/IF-decision-27b

## Resumen

IF-decision-27b es un modelo de decisión estructurada de 27.356.728.560 parámetros (27,36 B) publicado por el usuario peng12345 en Hugging Face. Se construye mediante un ajuste LoRA sobre una base verificada de Qwen/Qwen3.8-27B (revisión `37561816e66b5b9153b1b64c10968c18c1e6f4a0`), entrenado durante una época sobre aproximadamente 1,7 millones de ejemplos de decisión recopilados, reconstruidos y generados, usando 8 GPU A800. El artefacto publicado contiene los pesos ya fusionados (merged weights).

Su propósito no es la generación de chat conversacional al uso, sino la selección entre opciones: el modelo recibe una pregunta con un conjunto de alternativas (de 2 a 26 en una sola pasada) y devuelve una distribución de probabilidad normalizada sobre cada clave de opción original. Las probabilidades se leen directamente de los logits correspondientes a las letras A-Z, a las que se mapean de forma reversible las claves originales.

Es relevante porque aborda una tarea concreta —la decisión estructurada evaluada por el benchmark Decision Index— con un protocolo de inferencia propio (`/v1/systemone`) y una estrategia de múltiples pasadas para conjuntos de opciones grandes. El autor publica resultados de la suite pública Text Public 0.3 (Public Index 70,92; Raw Index 77,51; cobertura 100%), junto con una revisión inmutable, el código de inferencia exacto y un test de reproducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-27B, con capas de atención completa cada cuarta capa (índices 3, 7, ..., 63); atención bidireccional de prompt solo en esas capas |
| Parámetros totales | 27.356.728.560 (27,36 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la inferencia documentada usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); repo de 54,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y conserva su estructura transformer, pero introduce una modificación clave en el patrón de atención: las capas de atención completa aparecen cada cuatro capas (posiciones 3, 7, ..., 63 en indexación desde cero), y la atención bidireccional de prompt se aplica únicamente a esas capas, no a todas. Esto implica que la generación causal de chat ordinaria no es equivalente a la ruta de decisión: el modelo está pensado para ejecutarse a través del endpoint personalizado `/v1/systemone`, que activa el plugin de prompt bidireccional necesario.

El entrenamiento consistió en un ajuste LoRA de una época sobre aproximadamente 1,7 millones de ejemplos de decisión (recopilados, reconstruidos y generados) para post-entrenamiento en decisión estructurada, ejecutado en 8 GPU A800. Los pesos publicados son los fusionados. La estrategia de inferencia para conjuntos grandes (más de 26 opciones) es multipasada: cada opción se puntúa en grupos de tamaño casi igual de como máximo 25, avanzan las 3 mejores de cada grupo (hasta 26 en total) y una pasada final asigna 0,999 de masa de probabilidad a los finalistas, mientras los no finalistas comparten 0,001 en proporción a su probabilidad de primera ronda. Todas las claves originales se restauran en la distribución final. El diseño de la cabeza de decisión y la estrategia multipasada se inspiran en las ideas de StartLux-Decision.

## Capacidades

- Decisión estructurada entre opciones: una pasada admite de 2 a 26 alternativas; conjuntos mayores usan la estrategia de grupos descrita.
- Salida de distribución de probabilidad normalizada y finita sobre cada clave de opción original, con preservación reversible de claves.
- Lectura de probabilidades desde los logits de las letras A-Z (mapeo reversible de las claves originales).
- Integración con el motor HTTP de Decision Index sin modificaciones (`POST /v1/systemone`).
- Soporte de peticiones de opción única y de tipo "noul" (según el test de protocolo incluido).
- Capacidad multimodal declarada por el pipeline `image-text-to-text` (entrada imagen-texto), si bien la model card no detalla su uso en la ruta de decisión.
- No se documentan tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de benchmarks de decisión: ejecutar la suite Decision Index apuntando el motor HTTP sin modificar al endpoint `/v1/systemone`, obteniendo probabilidades por opción y métricas de cobertura e índice público.
- Selección entre alternativas en pipelines de clasificación controlada: dado un conjunto cerrado de opciones (hasta 26), obtener una distribución de probabilidad en lugar de una etiqueta única, útil para umbrales y análisis de incertidumbre.
- Investigación sobre post-entrenamiento para decisión: servir como referencia reproducible (revisión inmutable, código de inferencia y test de reproducción) para estudiar ajustes LoRA orientados a tareas de elección.
- Sistemas de enrutamiento o desambiguación: elegir entre un número acotado de rutas o interpretaciones con probabilidades normalizadas y claves originales restauradas.
- Conjuntos de opciones grandes: aplicar la estrategia de grupos para preguntas con decenas de alternativas, manteniendo masa de probabilidad controlada (0,999 para finalistas, 0,001 repartido).
- Verificación de protocolo e integración: usar el test `reproduce_request.py` para validar el despliegue (salud del servicio, petición de 29 opciones, normalización y preservación de claves) antes de conectar sistemas aguas abajo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la suite pública Text Public 0.3 (no son resultados de la suite privada Full):

| Métrica | Valor |
|---|---|
| Filas intentadas con estado `ok` | 140.620 |
| Peticiones puntuables | 140.178 |
| `complete` | true |
| Public Index | 70,92 |
| Raw Index | 77,51 |
| Cobertura | 100% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: al menos 80 GB en una única GPU NVIDIA para la inferencia documentada en bfloat16.
- GPU recomendadas: A100 80 GB, H100 80 GB u otras con 80 GB o más; el entrenamiento se realizó en 8 GPU A800.
- GPU de consumo: no cabe en GPU de consumo según los requisitos declarados (80 GB mínimo).
- Entorno: Linux, Python 3.12, Git y Hugging Face CLI; entorno CUDA compatible con vLLM 0.31.0.
- Despliegue: paquete de inferencia incluido en el repo (`inference[vllm]`), script `serve_if_decision.sh` que activa el plugin de prompt bidireccional, desactiva prefix caching y chunked prefill, y expone SystemOne en el puerto local 18080 (vLLM en 18081). No se documenta soporte para llama.cpp u Ollama.
- Disco: aproximadamente 60 GB libres para la descarga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IF-decision-27b | 27,36 B | no disponible | Decisión estructurada (2-26 opciones por pasada) | apache-2.0 | Hugging Face, revisión inmutable |
| Qwen/Qwen3.8-27B (base) | 27 B (aprox.) | no disponible | Generación de texto multimodal | no disponible en la información | Hugging Face |
| Alternativas de decisión estructurada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de otros modelos de decisión estructurada en la información proporcionada.

## Limitaciones y advertencias

- La generación causal de chat ordinaria no es equivalente a la ruta de decisión; usar el modelo fuera de `/v1/systemone` produce resultados no válidos para la tarea prevista.
- Requiere el plugin de prompt bidireccional y desactivar prefix caching y chunked prefill; configuraciones distintas pueden alterar los resultados.
- Una pasada solo cubre de 2 a 26 opciones; por encima se aplica la estrategia de grupos, con asignación fija de masa (0,999 a finalistas, 0,001 a no finalistas) que puede infravalorar opciones descartadas en primera ronda.
- Los resultados publicados corresponden a la suite pública Text Public 0.3, no a la suite privada Full; no deben interpretarse como una puntuación completa.
- El modelo está orientado a decisión estructurada; no se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; los datos de entrenamiento son recopilados, reconstruidos y generados, con licencias de origen aplicables.
- Licencia apache-2.0 para el artefacto, pero las licencias de los datos de origen siguen siendo controlantes; revisar `LICENSE` y `NOTICE` del paquete de inferencia para la atribución a StartLux-Decision.
- El modelo tiene 132 descargas y 0 likes en el momento de la consulta; se recomienda fijar la revisión inmutable `eea6f72d588183d53fdf6cd312cf356e72e7f9eb` para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peng12345/IF-decision-27b
- Revisión inmutable probada: https://huggingface.co/peng12345/IF-decision-27b/tree/eea6f72d588183d53fdf6cd312cf356e72e7f9eb
- Resultados públicos (dataset): https://huggingface.co/datasets/peng12345/decision-index-results/tree/81cb8444d7480f47b4ec7e6a9f71b9e1da419d3c/runs/IF-decision-27b-v1-text-public-0.3-28ef925de8
- Código de inferencia exacto: https://github.com/wuyu112/IF-decision-inference/tree/e5598568c8aace2c59088a29c5a8318743820ccf
- Test de reproducción: https://github.com/wuyu112/IF-decision-inference/blob/e5598568c8aace2c59088a29c5a8318743820ccf/tests/reproduce_request.py
- Inspiración del diseño (StartLux-Decision): https://github.com/StartLuxLabs/StartLux-Decision
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B
