# SLM-Records/StentorLabs__Stentor3-20M

## Resumen

Stentor3-20M es un modelo de lenguaje causal de tipo base (next-token predictor) con unos 20,3 millones de parámetros, desarrollado por StentorLabs y publicado en el Hub bajo el identificador SLM-Records/StentorLabs__Stentor3-20M. Forma parte de la familia Stentor3, junto al hermano mayor Stentor3-50M, y se entrenó desde cero sobre un currículo de web, código y matemáticas con una ventana de contexto de 4096 tokens y un vocabulario compacto de 4096 tokens generado con TokenMonster.

Su relevancia radica en ser un artefacto de investigación de código abierto con licencia Apache 2.0, entrenado íntegramente con cuota gratuita de Kaggle sobre un Google Cloud TPU v5e-8 (ocho chips) en aproximadamente 8,1 horas para la época 0 y 32.425 pasos, cubriendo unos 8.500 millones de tokens. Incorpora Grouped Query Attention (10 cabezas de consulta y 2 cabezas KV, ratio 5:1), lo que reduce la caché KV en torno a un 80 % en inferencia sin inestabilidad observada durante el entrenamiento.

No es un asistente conversacional: no tiene ajuste de instrucciones ni alineamiento de seguridad. Su valor está como base para fine-tuning, cuantización, destilación, LoRA, decodificación especulativa y experimentos de infraestructura en entornos de recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con Grouped Query Attention (10 cabezas de consulta, 2 cabezas KV, ratio 5:1), compatible con la arquitectura Llama |
| Parámetros totales | 20.324.160 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | No disponible (modelo publicado en safetensors; no se documentan formatos GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

Otros datos relevantes: vocabulario de 4096 tokens (TokenMonster), tamaño del repositorio de 0,1 GB, pipeline text-generation, entrenamiento en TPU v5e-8, 32.425 pasos y aproximadamente 8.500 millones de tokens vistos.

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con Grouped Query Attention: 10 cabezas de consulta agrupadas sobre 2 cabezas de clave-valor. Según el autor, esta configuración a escala de 20M parámetros no produjo inestabilidad durante el entrenamiento y aporta una reducción del 80 % en la caché KV en inferencia. El vocabulario es especialmente reducido (4096 tokens) y fue construido con TokenMonster, lo que reduce el tamaño de la matriz de embeddings y de la capa de salida, pero implica secuencias más largas en tokens para el mismo texto.

El entrenamiento se realizó desde cero en un Google Cloud TPU v5e-8 de ocho chips, con cuota gratuita de Kaggle, durante 32.425 pasos y aproximadamente 8.500 millones de tokens, completando la época 0 en unas 8,1 horas. Los datos provienen de tres conjuntos públicos: epfml/FineWeb-HQ (web de alta calidad), HuggingFaceTB/finemath (matemáticas) y Cyrile/dataset-the-stack-v2-dedup-sub (código deduplicado). La model card menciona además una receta de estabilidad de precisión y una inicialización de pesos específica, aunque los detalles numéricos de ambos apartados no están disponibles en la información proporcionada. No se documenta RLHF, DPO ni ningún ajuste de instrucciones.

## Capacidades

- Generación de texto autorregresiva en inglés con contexto de hasta 4096 tokens.
- Continuación de texto en dominios web, código y matemáticas, coherente con el currículo de entrenamiento.
- Continuación de fragmentos de código (por ejemplo, definiciones de funciones Python incompletas).
- Generación de texto científico y técnico por continuación, sin capacidad demostrada de razonamiento estructurado.
- Capacidad multilingüe: no disponible; solo se declara inglés.
- Tool calling y function calling: no soportado de forma nativa.
- Uso en agentes y razonamiento multi-paso: no soportado sin fine-tuning.
- Modo de razonamiento o etiquetas think: no disponible.
- Visión y audio: no soportados.
- Uso como modelo borrador en decodificación especulativa, gracias a su tamaño reducido.

## Casos de uso

- Fine-tuning de dominio para clasificación o generación de texto breve: con 20M parámetros y licencia Apache 2.0, se puede ajustar en una sola GPU de consumo sobre corpus propios (reseñas, soporte técnico, documentación interna) y desplegar en CPU.
- Decodificación especulativa: el modelo puede actuar como draft model junto a un modelo mayor de la misma familia de tokenizador o arquitectura, reduciendo la latencia de generación en producción al proponer tokens que el modelo grande verifica.
- Prototipado de pipelines de entrenamiento e infraestructura: su coste de entrenamiento de 8,1 horas en TPU v5e-8 lo convierte en banco de pruebas para recetas de precisión, inicialización o currículos de datos antes de escalar a modelos mayores.
- Experimentos académicos sobre eficiencia de vocabulario: con 4096 tokens y GQA, es un caso de estudio reproducible para medir el impacto del tamaño de vocabulario y del ratio de agrupación KV en perplejidad y memoria.
- Generación de texto en dispositivos edge: el peso del repositorio (0,1 GB) y los 20M de parámetros permiten ejecutarlo en microcontroladores con amplia memoria, Raspberry Pi o móviles para tareas de continuación de texto o autocompletado sin conexión.
- Destilación y LoRA: sirve como base o como alumno en experimentos de destilación y adaptación de bajo rango, publicables bajo la misma licencia permisiva.
- Educación y reproducción de investigación: un modelo entrenado con cuota gratuita y datasets públicos es útil para enseñar el ciclo completo de entrenamiento, evaluación y publicación sin presupuesto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| text-generation | FineWeb-HQ (validation split), epfml/FineWeb-HQ | Best Validation Loss | 2,6406 |
| text-generation | FineWeb-HQ (validation split), epfml/FineWeb-HQ | Best Perplexity | 14,02 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 (4 bytes por parámetro) unos 81 MB de pesos; en fp16/bf16 unos 41 MB; con cuantización de 8 bits en torno a 20 MB y de 4 bits en torno a 10 MB, más la caché KV (reducida un 80 % respecto a atención multi-cabeza gracias a GQA) y el overhead del runtime. Cifras calculadas a partir de los 20.324.160 parámetros; no publicadas por el autor.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual (e incluso en CPU) sin cuantización. El límite real es el tamaño del vocabulario y el contexto, no la memoria de pesos.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en el Hub). vLLM, llama.cpp, Ollama y TGI son compatibles en principio por arquitectura tipo Llama y safetensors, aunque el autor no documenta conversiones a GGUF en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Stentor3-20M | 20,3M | 4096 | Inglés | Apache 2.0 | Perplejidad 14,02 en FineWeb-HQ (validación) |
| Stentor3-50M | No disponible (hermano de familia, ~50M según el nombre) | No disponible | No disponible | No disponible | No disponible |
| Alternativas comparables de ~20M | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona una comparativa interna de la familia Stentor3 (sección "Head-to-Head: StentorLabs Model Family"), pero los valores concretos no están disponibles en la información proporcionada. Tampoco se dispone de datos de modelos de terceros de tamaño equivalente para comparar de forma rigurosa.

## Limitaciones y advertencias

- Es un predictor de siguiente token, no un asistente: no sigue instrucciones de forma fiable, no tiene alineamiento ni ajuste de seguridad y no debe desplegarse en aplicaciones de cara al usuario sin fine-tuning previo.
- Riesgo de alucinación: al ser un modelo base de 20M parámetros, generará continuaciones plausibles pero no verificadas factualmente; el autor lo indica explícitamente.
- Limitación de idioma: solo entrenado y declarado para inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente.
- Contexto limitado a 4096 tokens: insuficiente para documentos largos o conversaciones extensas sin estrategias de recuperación.
- Vocabulario de 4096 tokens: reduce el tamaño del modelo pero aumenta la longitud en tokens de los textos, lo que encarece el contexto efectivo y puede penalizar tareas de código y matemáticas.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución; no hay restricciones específicas documentadas más allá de las condiciones estándar de la licencia.
- Autoría y mantenimiento: proyecto de un único desarrollador sin respaldo institucional; no hay garantía de soporte, actualizaciones ni correcciones.
- Métricas no verificadas: la perplejidad y la pérdida declaradas tienen el campo "verified: false" en el model-index; conviene replicar la evaluación antes de usarlas como referencia.
- En el repositorio se indican 0 descargas y 0 likes en el momento de la consulta, lo que refleja una adopción nula y ausencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/StentorLabs__Stentor3-20M
- Perfil del autor en Hugging Face: https://huggingface.co/StentorLabs
- Dataset FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset The Stack v2 dedup sub: https://huggingface.co/datasets/Cyrile/dataset-the-stack-v2-dedup-sub
- Artículos referenciados en las etiquetas (arXiv): 2001.08361, 2203.15556, 2305.13245, 2104.09864, 2302.13971, 2304.01373, 2211.17192 (disponibles en https://arxiv.org/abs/ seguido del identificador)
