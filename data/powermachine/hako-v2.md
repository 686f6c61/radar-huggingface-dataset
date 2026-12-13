# PowerMachine/HAKO-v2

## Resumen

HAKO-v2 (Hybrid Attention Kohonen Orchestrator, v2) es un artefacto publicado en Hugging Face por el usuario PowerMachine como evolución de un HAKO-v1 previo. Según la model card, no se trata de un modelo de lenguaje entrenado de forma convencional, sino de un paquete que orquesta fuentes congeladas (GPT-2 Alpaca-GPT4, GPT-2 GQA y DINOv2-small) junto con un mapa autoorganizado de Kohonen (SOM) del que se extraen métricas como error de cuantización, error topográfico, U-matrix, frecuencia de activación y convergencia de pesos. La entrada documentada es un comando de ejecución (`python3 -m hako_v2.run_v2 --start 0`) y la salida se describe como telemetría en formato JSONL con cinco flujos.

La relevancia del artefacto es difícil de establecer con la información disponible: no hay pipeline declarado, ni licencia, ni idiomas, ni resultados de evaluación publicados. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un proyecto experimental de autor individual más que un modelo listo para producción.

Esta ficha se limita a reflejar lo que la model card declara explícitamente. Cualquier dato no presente en esa información se marca como no disponible, y no se infieren capacidades generativas a partir de la mención de GPT-2 o DINOv2 como fuentes congeladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida según el autor: fuentes congeladas (GPT-2 Alpaca-GPT4, GPT-2 GQA, DINOv2-small) combinadas con un mapa autoorganizado de Kohonen (SOM); no se detalla el mecanismo de atención ni la composición exacta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (mencionada como "P-DEC", sin más detalle) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio se describe como paquete ejecutable, no se listan safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card describe HAKO-v2 como una evolución del HAKO-v1 "sin modificar el paquete V1", añadiendo nuevas fuentes congeladas: GPT-2 ajustado sobre Alpaca-GPT4, GPT-2 con atención GQA y DINOv2-small. Sobre esas fuentes se calculan métricas completas de un SOM: error de cuantización (QE), error topográfico, U-matrix, frecuencia de activación y convergencia de pesos. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; tampoco se describe con precisión cómo se combinan las representaciones de las fuentes congeladas con el SOM.

El aspecto técnico más distintivo declarado son las "verificaciones matemáticas en runtime": comprobación T-ATTVAR con norma de Minkowski, condición de Dirichlet sobre eta (eta <= 2) y lambda_max, cota de Rademacher y el Lemma 1 relativo a BPE. Se mantiene la cuantización int4 del paquete anterior. La ejecución se realiza mediante el módulo `hako_v2.run_v2` con el argumento `--start 0`, y la salida es telemetría en JSONL estructurada en cinco flujos. No hay información sobre innovaciones de decodificación, atención lineal ni esquemas de inferencia especulativa.

## Capacidades

- Ejecución de un pipeline de orquestación con fuentes congeladas mediante el comando `python3 -m hako_v2.run_v2 --start 0`.
- Cálculo de métricas SOM: error de cuantización, error topográfico, U-matrix, frecuencia de activación y convergencia de pesos.
- Verificaciones matemáticas en tiempo de ejecución: T-ATTVAR/Minkowski, condición de Dirichlet (eta <= 2, lambda_max), cota de Rademacher y Lemma 1 de BPE.
- Emisión de telemetría en JSONL con cinco flujos.
- Cuantización int4 aplicada al paquete (P-DEC).
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o capacidades multilingües: no disponible; la model card no las declara para HAKO-v2 como tal.

## Casos de uso

- Reproducción de experimentos de agrupamiento topológico: ejecutar el paquete con `--start 0` y analizar las métricas SOM (QE, error topográfico, U-matrix) para estudiar cómo se organizan las representaciones de las fuentes congeladas.
- Auditoría de estabilidad numérica: las verificaciones en runtime (Minkowski, Dirichlet, Rademacher) permiten comprobar condiciones matemáticas durante la ejecución y detectar configuraciones que las incumplan.
- Investigación sobre cuantización int4: el paquete mantiene una ruta de cuantización declarada, útil para comparar comportamiento antes y después de cuantizar en un entorno controlado.
- Docencia y divulgación de SOM: las métricas de frecuencia de activación y convergencia de pesos sirven como material didáctico para explicar mapas autoorganizados con datos reales de modelos congelados.
- Instrumentación y observabilidad: la telemetría JSONL de cinco flujos puede ingerirse en herramientas de análisis de logs para construir paneles de seguimiento de experimentos.
- Comparación de fuentes congeladas: al incluir GPT-2 Alpaca-GPT4, GPT-2 GQA y DINOv2-small, el pipeline permite contrastar el comportamiento del SOM frente a representaciones de distinta naturaleza (texto instruccional, texto con GQA y visión).
- Prototipado de orquestadores híbridos: sirve como base para quienes quieran experimentar con la combinación de modelos congelados y componentes no neuronales, siempre que asuman la ausencia de licencia y documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (0,1 GB) no permite inferir la VRAM necesaria, ya que el paquete referencia fuentes congeladas cuyo peso no se declara.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el único modo de ejecución descrito es el módulo Python `hako_v2.run_v2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HAKO-v2 (PowerMachine) | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| HAKO-v1 (PowerMachine) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card de v2 |
| GPT-2 (OpenAI) | 124M–1.5B según variante | 1024 tokens | benchmarks públicos de la familia GPT-2 | MIT (variante original) | pesos públicos |
| DINOv2-small (Meta) | ~22M | no aplica (visión) | benchmarks públicos de DINOv2 | Apache 2.0 (según versión) | pesos públicos |

La comparación es solo orientativa: HAKO-v2 no es un modelo generativo entrenado de forma independiente, sino un orquestador sobre fuentes congeladas, por lo que las métricas de unos y otros no son directamente equiparables.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir permiso de uso comercial, modificación ni redistribución.
- No hay pipeline, idiomas ni formato de pesos documentados, lo que impide evaluar su idoneidad para tareas de generación estándar.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validación por terceros.
- La model card está redactada en portugués y con un estilo muy compacto; varias afirmaciones (P-DEC, T-ATTVAR, Lemma 1 BPE) no se explican ni se referencian a publicaciones.
- El paquete referencia pesos de terceros (GPT-2 Alpaca-GPT4, GPT-2 GQA, DINOv2-small) cuyas licencias propias deben verificarse por separado antes de cualquier uso.
- El repositorio es pequeño (0,1 GB), lo que sugiere que no contiene pesos completos de los modelos citados; el funcionamiento puede depender de descargas externas no documentadas.
- No hay información sobre sesgos, tasas de alucinación ni robustez multilingüe.
- Riesgo de sobreinterpretación: la mención de GPT-2 y DINOv2 no implica que HAKO-v2 herede sus capacidades generativas o de visión.
- No se documentan requisitos de hardware ni tiempos de ejecución, por lo que la reproducibilidad no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PowerMachine/HAKO-v2
- Perfil del autor: https://huggingface.co/PowerMachine
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
