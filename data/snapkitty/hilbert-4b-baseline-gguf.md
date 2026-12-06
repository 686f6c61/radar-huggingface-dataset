# Snapkitty/hilbert-4b-baseline-GGUF

## Resumen

Hilbert 4B Baseline GGUF es la cuantización en formato GGUF del modelo base Qwen/Qwen3.5-4B, publicada por Snapkitty Collective LLC (usuario Snapkitty en Hugging Face). Se trata de un modelo de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) orientado a la generación de texto y, de forma específica, al denominado "decision scoring": dado un estado, una pregunta y entre 2 y 16 opciones declaradas, el modelo devuelve una probabilidad para cada opción en un único forward pass. Esta es la propuesta metodológica del proyecto Hilbert, que trata las cargas de trabajo de IA como decisiones tipadas en lugar de generación libre de texto.

El modelo se distribuye como cuantización del checkpoint BF16 de Qwen3.5-4B, fijado en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, y se presenta explícitamente como la "baseline sin podar" (unpruned baseline) que servirá de referencia a una futura versión podada y destilada de Hilbert 4B. Esto es relevante porque la model card incluye evidencia de calidad de decisión medida fila a fila contra la referencia BF16, algo poco habitual en publicaciones de cuantizaciones GGUF.

La relevancia actual del modelo reside en su enfoque de evaluación: no se limita a comparar perplejidad, sino que mide "decision agreement" (acuerdo de decisión) con el modelo de referencia, reportando además el número de flips (cambios de decisión) y la balanced accuracy. El repositorio ocupa 7,4 GB e incluye dos cuantizaciones (Q8_0 y Q4_K_M), con licencia Apache 2.0 heredada del modelo base y soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8,51 bpw) y Q4_K_M (5,13 bpw) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su procedencia: es una cuantización del checkpoint Qwen/Qwen3.5-4B en su revisión fijada. No se especifican en la model card el número de capas, la dimensión oculta, el mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se documentan los datos de entrenamiento del modelo base (número de tokens, composición del dataset) ni si hubo fases de RLHF o DPO.

Lo que sí se documenta con precisión es el proceso de cuantización: ambas cuantizaciones se produjeron a partir de una única conversión a BF16, utilizando las fuentes de llama.cpp incluidas en `llama-cpp-python==0.3.35`, procesando únicamente el modelo de texto y sin matriz de importancia (importance matrix). Los pasos exactos se recogen en los ficheros `conversion-*.json` del repositorio. La innovación metodológica destacable no está en la arquitectura, sino en la evaluación: el proyecto Hilbert mide la calidad de la cuantización mediante acuerdo de decisión con la referencia BF16, fila a fila, sobre dos suites (`authored144` y `perturbations108`), con prompts idénticos entre ejecuciones.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` y el pipeline `text-generation`.
- Decision scoring nativo: dado un estado, una pregunta y entre 2 y 16 opciones declaradas, devuelve una probabilidad por opción en un solo forward pass.
- Evaluación de decisiones con métricas de balanced accuracy y acuerdo con la referencia BF16.
- Uso mediante llama.cpp, llama-cli y Ollama, con soporte de modo conversacional (`-cnv`).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en las etiquetas).
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Tool calling, function calling, agentes multi-paso, visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación de decisiones con opciones acotadas: enrutamiento de consultas de soporte hacia un conjunto predefinido de departamentos, usando el modo de decision scoring con las opciones declaradas y obteniendo una distribución de probabilidad por categoría.
- Evaluación de sistemas de decisión automatizados: el modelo sirve como referencia BF16 frente a la que medir variantes cuantizadas, gracias a las suites `authored144` y `perturbations108` y a la métrica de agreement documentada.
- Despliegue en CPU con llama.cpp: al ser GGUF y haberse evaluado en CPU, es adecuado para entornos sin GPU donde se requiera inferencia local de un modelo de 4,3 mil millones de parámetros.
- Prototipado rápido con Ollama: el comando `ollama run hf.co/Snapkitty/hilbert-4b-baseline-GGUF:Q4_K_M` permite probar el modelo en local con la cuantización compacta de 2,78 GB.
- Chat conversacional ligero en inglés: uso mediante `llama-cli -hf ... -cnv` para asistentes de texto de propósito general en entornos con recursos limitados.
- Comparación de cuantizaciones en pipelines de CI: verificar hashes con `sha256sum -c SHA256SUMS` y reproducir las métricas de decisión para validar que una cuantización concreta no degrada las decisiones respecto a BF16.
- Base de referencia para destilación o poda: al ser la baseline sin podar, sirve como punto de partida documentado para la futura versión podada y destilada de Hilbert 4B.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de calidad de decisión frente a la referencia BF16, medidas en CPU con el backend llama.cpp del repositorio.

| Cuantizacion | Suite | Acuerdo con BF16 | Flips | Balanced accuracy | Delta vs BF16 (IC 95%) |
|---|---|---:|---:|---:|---|
| Q8_0 | authored144 | 99,31% | 1 / 144 | 80,67% | −0,65 pp [−2,22, 0,00] |
| Q8_0 | perturbations108 | 98,15% | 2 / 108 | 76,58% | −1,41 pp [−3,67, 0,00] |
| Q4_K_M | authored144 | 92,36% | 11 / 144 | 84,42% | +3,10 pp [+0,04, +6,60] |
| Q4_K_M | perturbations108 | 91,67% | 9 / 108 | 76,08% | −1,90 pp [−6,30, +2,99] |

Referencia BF16: 81,32% en `authored144` y 77,99% en `perturbations108`. La model card concluye que Q8_0 es efectivamente sin pérdida para decisiones y que Q4_K_M mueve aproximadamente el 8% de las decisiones; la puntuación superior de Q4_K_M en `authored144` se atribuye a flips en filas límite, no a una mejora real. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,61 GB para Q8_0 y 2,78 GB para Q4_K_M, según los tamaños de fichero publicados.
- GPU recomendadas: no especificadas en la información disponible; la evaluación publicada se realizó en CPU.
- Cabe en GPU de consumo: sí, ambas cuantizaciones caben en GPUs de consumo con al menos 5 GB de VRAM para Q8_0 y 3 GB para Q4_K_M, aunque no se documentan pruebas en GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp-python 0.3.35), Ollama y endpoints compatibles.
- Latencia y throughput: no disponibles; la model card solicita a los usuarios compartir sus números de velocidad y hardware en las discusiones del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Hilbert 4B Baseline GGUF (este) | 4,3 mil millones | no disponible | GGUF (Q8_0, Q4_K_M) | Apache 2.0 | Decision scoring y generación de texto en inglés |
| Qwen/Qwen3.5-4B | 4,3 mil millones (aprox.) | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base de referencia; capacidades completas no detalladas en la información disponible |
| Alternativas de 4B en GGUF | no disponible | no disponible | GGUF | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación se limita al modelo base, ya que la información disponible no incluye datos de otros modelos comparables. No se dispone de cifras de rendimiento estándar del modelo base para contrastar.

## Limitaciones y advertencias

- El modelo está declarado únicamente para inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con ventanas largas.
- Es una baseline sin podar y sin destilar; la versión podada y destilada se anuncia como publicación futura separada, por lo que este checkpoint no representa el estado final del proyecto Hilbert.
- La cuantización Q4_K_M cambia aproximadamente el 8% de las decisiones respecto a BF16; para uso en producción sensible a decisiones se recomienda Q8_0.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinación en la información disponible.
- La evaluación de calidad se realizó en CPU con el backend llama.cpp del repositorio; el comportamiento en GPU u otros backends no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar también el modelo base Qwen3.5-4B y el método SemIf.
- El repositorio tiene 305 descargas y 0 likes en el momento de la consulta, con evidencia de validación externa aún limitada; el autor solicita feedback en las discusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/hilbert-4b-baseline-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto (código, benchmarks y evidencia): https://github.com/SNAPKITTYAGENT9NOVA/SemIf-OpenJev
- Colección de lanzamientos insignia: https://huggingface.co/collections/Snapkitty/flagship-releases-october-2026-6acd83199105403d2fc0a4f2
- Discusiones y feedback: https://huggingface.co/Snapkitty/hilbert-4b-baseline-GGUF/discussions/new
