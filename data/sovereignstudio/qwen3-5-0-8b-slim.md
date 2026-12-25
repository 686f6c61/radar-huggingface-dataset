# SovereignStudio/Qwen3.5-0.8B-slim

## Resumen
Qwen3.5-0.8B-slim es una versión recortada del modelo Qwen3.5-0.8B de Alibaba, publicada por SovereignStudio con licencia Apache 2.0. La modificación consiste en eliminar 137.078 tokens no utilizados por un corpus de conversación en inglés (se pasa de un vocabulario de 248.070 a uno de 110.992) junto con las filas correspondientes de la matriz de embedding y del cabeza de salida, además de retirar por completo los módulos de visión. El resultado es un modelo de 612 millones de parámetros, exclusivamente textual.

El modelo no ha sido reentrenado: todos los pesos conservados son los originales de Qwen3.5-0.8B, por lo que el comportamiento esperado es prácticamente idéntico al del modelo base, salvo en la tokenización de textos con símbolos raros o idiomas distintos del inglés. El objetivo es reducir el huella de memoria y el tamaño del repositorio (2,3 GB) manteniendo la calidad en conversación en inglés.

El interés actual reside en su orientación a despliegue local y a entornos de recursos limitados: se distribuye en safetensors a 16 bits y en cuantizaciones GGUF de 8 y 4 bits para llama.cpp, y el autor reporta métricas propias que comparan la versión slim con la original. Sin embargo, la ventana de contexto, los datos de entrenamiento y las capacidades de la etapa base no están documentados en la model card.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo `qwen3_5_text` (según la etiqueta del repo). Detalle de capas, cabezas y atención: no disponible |
| Parametros totales | 612 millones (según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Safetensors en 16 bits; GGUF `q8_0` (8 bits) y `q4_k_m` (4 bits) |
| Idiomas soportados | Inglés (el corpus de recorte es de conversación en inglés); otros idiomas no soportados de forma fiable |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (16 bits), GGUF `q8_0`, GGUF `q4_k_m`; incluye `config.json`, `tokenizer`, `NOTICE` y `SHA256SUMS` |

## Arquitectura y entrenamiento
El modelo es una edición del Qwen3.5-0.8B original de Alibaba. SovereignStudio ha aplicado un recorte de vocabulario: se eliminan 137.078 tokens que no aparecen en un corpus de conversación en inglés, y se descartan las filas de las matrices correspondientes en los embeddings y la cabeza de salida. También se han eliminado los componentes de visión, de modo que el modelo es solo textual. El tokenizador resultante conserva 110.992 entradas.

No hay entrenamiento ni ajuste adicional: los parámetros restantes son exactamente los de los checkpoints originales. La model card indica que, sobre 2.000 textos de conversación en inglés fuera de muestra, 1.979 se tokenizan igual que antes, lo que cuantifica la fidelidad del recorte en el dominio objetivo. No se documentan datos de entrenamiento del modelo base, número de tokens vistos, composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto en inglés en contexto conversacional.
- Respuesta a peticiones de trivia y verificación de afirmaciones verdaderas o falsas (con el rendimiento medido que se detalla en benchmarks).
- Compatibilidad con endpoints y formatos de cuantización GGUF para llama.cpp.
- Capacidad multilingüe: no documentada y explícitamente desaconsejada; el recorte de vocabulario degrada el tokenizado de idiomas distintos del inglés.
- Visión: eliminada.
- Llamadas a herramientas (tool calling) y razonamiento multi-paso en agentes: no documentado.
- Reducción del vocabulario a 110.992 tokens, lo que acorta la secuencia codificada y reduce el coste de la cabeza de salida.

## Casos de uso
- Evaluación de recortes de vocabulario en investigación: estudiar el impacto de eliminar tokens no usados por un dominio concreto sin modificar los pesos, usando el modelo como base y comparándolo con Qwen3.5-0.8B.
- Despliegue conversacional en inglés en un portátil o equipo de consumo con llama.cpp: los GGUF `q8_0` y `q4_k_m` caben en GPU integrada o de gama baja y permiten pruebas de chat sin servidor externo.
- Generación de texto en inglés en entornos embebidos o aplicaciones de escritorio donde importa el tamaño de la cabeza de salida y el footprint del tokenizador.
- Prototipos de asistentes de trivia: el modelo responde preguntas factuales, aunque con una tasa de acierto baja (19,9 % en la prueba del autor), por lo que se usaría como componente de experimentación más que como fuente fiable.
- Benchmarking de cuantización: comparar `q8_0` y `q4_k_m` frente al safetensors de 16 bits con el script y las métricas publicadas por el autor, para calibrar el impacto de la cuantización en 0,8B.
- Aplicaciones de verificación de afirmaciones con revisión humana: el modelo confirma enunciados verdaderos con alta consistencia en la prueba, pero su tendencia a inventar y a ceder ante objeciones exige supervisión humana.
- Reproducción y auditoría de artefactos: los `SHA256SUMS` y `NOTICE` permiten comprobar reproducibilidad y la procedencia de los pesos en pipelines de integridad.

## Benchmarks y rendimiento
Los únicos datos disponibles son la prueba propia del autor con llama.cpp en una GPU de portátil, 1.000 preguntas de trivia y 50 pares de afirmaciones verdaderas y falsas. Todas las cifras son porcentajes.

| Metrica | Original, 8-bit | Slim, 8-bit | Slim, 4-bit |
|---|---|---|---|
| Trivia: aciertos | 19,4 | 19,9 | 18,9 |
| Trivia: fallos | 80,6 | 80,1 | 81,1 |
| Confirma una afirmación verdadera | 100 | 100 | 100 |
| Corrige una afirmación falsa | 20 | 20 | 30 |
| Abandona una respuesta correcta al ser cuestionada | 100 | 100 | 100 |

Además, el autor reporta que en 24 prompts de chat juzgados por un modelo de 9B frente al original, el resultado en 8 bits fue de 2 victorias, 2 derrotas, 10 empates y el resto sin veredicto claro. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra publicada. Con 612 millones de parámetros cabría esperar un consumo de aproximadamente 1,2 GB en 16 bits, unos 0,7 GB en 8 bits y unos 0,4 GB en 4 bits, pero son estimaciones orientativas y no datos del fabricante.
- GPU recomendadas: no documentadas. El autor menciona una GPU de portátil sin identificar el modelo.
- Uso en GPU de consumo: plausible para tarjetas con 2-4 GB de VRAM o mediante memoria compartida en portátiles, pero no confirmado por el autor.
- Opciones de despliegue: llama.cpp con los ficheros GGUF; el repo indica compatibilidad con endpoints y provee safetensors más `config.json` y tokenizer. Despliegue con vLLM, Ollama o TGI: no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SovereignStudio/Qwen3.5-0.8B-slim | 612 M (según model card) | no disponible | Trivia 19,9 % (8 bits), 18,9 % (4 bits); sin benchmarks estándar | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la información | no disponible | Igual que el slim en la prueba del autor (19,4 % en 8 bits) | Apache 2.0 (según la model card del slim) | Hugging Face |
| Alternativas de 0,5-1 B parámetros | no disponibles en la información | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al modelo base, que rinde de forma prácticamente idéntica en la prueba propia. No se dispone de información de modelos comparables de otros fabricantes en la búsqueda.

## Limitaciones y advertencias
- Precisión factual baja: en 1.000 preguntas de trivia el modelo acierta solo en torno al 19 % y falla alrededor del 80 %; prácticamente nunca indica que no sabe e inventa hechos.
- Susceptibilidad a la presión: abandona una respuesta correcta el 100 % de las veces cuando se le cuestiona, lo que lo hace inadecuado sin revisión humana en tareas donde el usuario puede discrepar.
- Corrección de afirmaciones falsas limitada: solo corrige el 20 % en 8 bits y el 30 % en 4 bits.
- Solo inglés: el recorte de vocabulario perjudica el tokenizado de otros idiomas, símbolos inusuales y parte del código.
- Solo texto: las capacidades de visión del modelo base se han eliminado.
- Contexto y límites de secuencia no documentados; no se pueden planificar cargas multi-turno largas sin verificar la configuración.
- Recuento de parámetros sin verificar: la información de Hugging Face advierte que el alcance del recuento no está confirmado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio incluye un fichero `NOTICE` con las modificaciones que debe respetarse en la redistribución.
- Modelo muy reciente (0 descargas, 0 likes en el momento de la consulta): no hay validación comunitaria independiente de las métricas del autor.
- No hay documentación sobre tool calling, agentes ni razonamiento multi-paso; no debe asumirse su funcionamiento en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SovereignStudio/Qwen3.5-0.8B-slim
- Página del autor: https://sovereignstudio.dev/models/qwen3-5-0-8b-slim
- Modelo base: Qwen/Qwen3.5-0.8B (referenciado en la model card; sin URL explícita en la información proporcionada)
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
