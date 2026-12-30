# nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF

## Resumen

LFM3-1.7B-DoomQuant-GGUF es una colección de cuantizaciones GGUF del modelo base LiquidAI/LFM3-1.7B, un transformer de 1.728.801.536 parámetros (aproximadamente 1,7B) con una ventana de contexto de 262.144 tokens y soporte para 16 idiomas. La publicación corre a cargo de nexus-syntegra, que aplica su método propietario DoomQuant para reducir el peso del modelo manteniendo la fidelidad respecto al original.

El problema que resuelve es doble: reducir el tamaño en disco y la memoria necesaria para ejecutar el modelo en equipos de consumo, y hacerlo sin degradar la distribución de salida más de lo que lo hacen las cuantizaciones GGUF estándar. El archivo recomendado, DQ-Q4_K_M, ocupa 1,10 GB frente a los 3,46 GB del original (un 68% menos) y conserva la misma predicción de siguiente token en el 95,5% de los casos medidos por el autor.

Su relevancia actual radica en que permite desplegar un modelo de 1,7B con contexto de 262.144 tokens en GPU de consumo, Macs y equipos sin GPU mediante llama.cpp, Ollama o LM Studio, sin instalar componentes adicionales, ya que los archivos son GGUF estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base LiquidAI/LFM3-1.7B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | DoomQuant propietaria en seis variantes: DQ-IQ3_XXS, DQ-Q3_K_M, DQ-IQ4_XS, DQ-Q4_K_M, DQ-Q5_K_M, DQ-Q6_K (media de 5,04 bits por parámetro en DQ-Q4_K_M) |
| Idiomas soportados | 16: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

Detalles adicionales por variante:

| Variante | Descarga | Memoria con 8K de contexto | Memoria con 32K de contexto | Palabras distintas de 100 | Drift | Tokens/s (1 chat, RTX 5090) |
|---|---:|---:|---:|---:|---:|---:|
| DQ-IQ3_XXS | 0,77 GB | 1,18 GB | no disponible | 10,5 | 80,5 | 508 |
| DQ-Q3_K_M | 0,91 GB | 1,32 GB | no disponible | 7,2 | 37,2 | 498 |
| DQ-IQ4_XS | 1,01 GB | 1,42 GB | no disponible | 5,6 | 21,9 | 488 |
| DQ-Q4_K_M | 1,10 GB | 1,51 GB | 1,83 GB | 4,5 | 13,6 | 480 |
| DQ-Q5_K_M | 1,26 GB | 1,66 GB | no disponible | 3,0 | 6,06 | 464 |
| DQ-Q6_K | 1,43 GB | 1,83 GB | no disponible | 2,0 | 2,39 | 443 |
| Original | 3,46 GB | no medido | no medido | 0 | 0 | no medido |

## Arquitectura y entrenamiento

Los archivos publicados son cuantizaciones GGUF derivadas de LiquidAI/LFM3-1.7B. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras fases de ajuste por preferencias. La model card confirma que el número de parámetros se mantiene intacto respecto al original tras la cuantización y que el contexto máximo es de 262.144 tokens.

La innovación técnica destacable de esta publicación es el método DoomQuant: en lugar de cuantizar todos los pesos con una receta general y aceptar la degradación resultante, el autor calibra cada versión para el modelo concreto y para el runtime que lo ejecuta, y la valida sobre 165.001 tokens de texto no visto para medir la deriva respecto al modelo original. Según la model card, DQ-Q4_K_M presenta un 69% menos de deriva que el Q4_K_M oficial al mismo tamaño, y DQ-Q3_K_M (0,91 GB) deriva menos que el Q4_K_M oficial (1,10 GB) en una descarga un 17% menor. El autor también afirma que la velocidad no se penaliza: la mediana de 23 pares comparados en una RTX 5090 es del 100,4% respecto a archivos GGUF equivalentes en tamaño.

## Capacidades

- Generación de texto conversacional y completado de contexto largo, hasta 262.144 tokens.
- Soporte de las etiquetas think para modo de razonamiento, únicamente en llama.cpp (Ollama solo admite chat simple según la model card).
- Tool calling y function calling: la model card indica que requieren llama.cpp y no están disponibles en Ollama.
- Multilingüismo en 16 idiomas, incluido español.
- Compatible con la API de estilo OpenAI de `llama-server` y con endpoints compatibles del Hub (`endpoints_compatible`).
- No se documentan capacidades de visión, audio ni de agente autónomo multi-paso en la información proporcionada.

## Casos de uso

- Asistente de chat local en equipos sin GPU: con DQ-Q3_K_M (0,91 GB) o DQ-Q4_K_M (1,10 GB) el modelo cabe en memoria RAM de un portátil convencional y se ejecuta en llama.cpp con API compatible con OpenAI, lo que facilita integrarlo en una aplicación de escritorio.
- Atención al cliente automatizada de varios turnos: la ventana de 262.144 tokens permite mantener historiales largos y documentos de referencia en el contexto sin truncar; DQ-Q4_K_M consume 1,83 GB con 32K de contexto, una cota manejable en hardware modesto.
- Procesamiento de documentos extensos en servidor: con llama.cpp y una GPU de gama alta se pueden analizar contratos, informes o expedientes largos en una sola pasada, evaluando varias variantes de cuantización según la memoria disponible (DQ-Q6_K reduce la deriva un 82% frente a DQ-Q4_K_M).
- Despliegue multilingüe en mercados europeos: el soporte de español, francés, alemán, italiano, portugués y polaco permite usar un único checkpoint para traducción, resumen y generación de contenido en esos idiomas sin cambiar de modelo.
- Integración en pipelines de agentes con tool calling: la ejecución mediante `llama-server` expone una API compatible con OpenAI, de modo que un orquestador puede invocar funciones y encadenar llamadas, siempre que no se use Ollama, que no soporta tool calling en este modelo.
- Experimentación académica con cuantización: los seis archivos del repositorio permiten reproducir el análisis de compromiso tamaño-deriva-velocidad con el mismo modelo base, útil para investigar técnicas de compresión de pesos o para seleccionar una variante concreta en función de una GPU objetivo.
- Generación de contenido en lotes en GPU de consumo: la model card reporta 1.405 tokens/s totales en 32 chats simultáneos con DQ-Q4_K_M en una RTX 5090, cifra adecuada para tareas de etiquetado o resumen por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento provienen de las mediciones propias del autor:

| Metrica | DQ-Q4_K_M | DQ-Q6_K | Original |
|---|---|---|---|
| Mismo siguiente token (de 100) | 95,5 | 98,0 | 100 |
| Drift | 13,6 | 2,39 | 0 |
| Tokens/s, 1 chat (RTX 5090) | 480 | 443 | no medido |
| Tokens/s, 32 chats simultaneos (RTX 5090) | 1.405 | no disponible | no medido |

El autor indica además que, entre 23 archivos GGUF publicados con los que se comparó, su versión queda más cerca del original que 8, empata con 11 y 4 quedan por delante.

## Requisitos de hardware

- Memoria con 8K de contexto: 1,18 GB (DQ-IQ3_XXS), 1,32 GB (DQ-Q3_K_M), 1,42 GB (DQ-IQ4_XS), 1,51 GB (DQ-Q4_K_M), 1,66 GB (DQ-Q5_K_M), 1,83 GB (DQ-Q6_K).
- Memoria con 32K de contexto: 1,83 GB solo documentada para DQ-Q4_K_M; el resto de variantes no tiene dato.
- GPU recomendadas: el autor solo reporta mediciones en NVIDIA GeForce RTX 5090. No se proporcionan cifras para A100, H100, RTX 4090 ni otras; por el tamaño del modelo, cualquier GPU con más de 2 GB de VRAM libre cabe.
- GPU de consumo: sí, cabe en cualquier GPU de consumo actual y también en Macs con Apple Silicon o en CPU sin GPU, según la model card (NVIDIA, AMD, Intel, Mac o sin gráfica).
- Opciones de despliegue: llama.cpp (probado con la build b12800), Ollama, LM Studio y, por extensión, `llama-server` con API compatible con OpenAI. vLLM y TGI no se mencionan como soportados.
- Latencia y throughput: 480 tokens/s con un chat y 1.405 tokens/s agregados con 32 chats simultáneos para DQ-Q4_K_M en una RTX 5090; variantes menores llegan a 508 tokens/s (DQ-IQ3_XXS) y las mayores bajan a 443 (DQ-Q6_K).
- Requisito de versión: builds de llama.cpp anteriores a b12800 pueden no reconocer el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-DoomQuant DQ-Q4_K_M | 1,73B | 262.144 | DoomQuant (5,04 bits/parámetro, GGUF) | 95,5% mismo siguiente token, drift 13,6 (datos del autor) | lfm1.0 | Hugging Face, GGUF |
| LFM3-1.7B Q4_K_M oficial | 1,73B | 262.144 | Q4_K_M estándar (GGUF) | 69% más de deriva que DQ-Q4_K_M según el autor; rendimiento en benchmarks no disponible | lfm1.0 | Hugging Face |
| LFM3-1.7B original (LiquidAI) | 1,73B | 262.144 | BF16/FP16 (3,46 GB) | Referencia (drift 0); benchmarks no disponibles en la información proporcionada | lfm1.0 | Hugging Face |
| Otros GGUF de terceros del mismo modelo | 1,73B | 262.144 | GGUF estándar | De los 23 comparados, 8 peores y 11 empatados con DQ-Q4_K_M | según el autor de cada cuantización | Hugging Face |

No se dispone de datos de benchmarks ni de cuantizaciones de otros modelos de 1,7B en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero al derivar de un modelo base sin información de su dataset de entrenamiento, los sesgos de este no pueden evaluarse a partir de la ficha.
- Alucinación: no hay evaluación publicada de tasa de alucinación; la única métrica disponible mide la deriva respecto al original en la predicción del siguiente token, no la corrección factual.
- La model card advierte de que las métricas de fidelidad y velocidad son del propio autor, medidas sobre 165.001 tokens y comparadas con 23 archivos GGUF, sin especificar el conjunto de evaluación.
- Ollama no soporta tool calling ni etiquetas think en este modelo; solo llama.cpp ofrece esas capacidades.
- Las builds de llama.cpp anteriores a b12800 pueden no funcionar con estos archivos.
- Licencia lfm1.0: el uso comercial está sujeto a los términos de esa licencia, que no se reproducen en la información disponible; debe revisarse antes de desplegar en producción.
- El repositorio ocupa 6,5 GB en total, pero cada usuario debe descargar solo la variante que necesite; no es necesario bajar el conjunto completo.
- No se garantiza la compatibilidad con runtimes distintos de llama.cpp, Ollama y LM Studio; vLLM o TGI no se mencionan.
- El contexto de 262.144 tokens no está verificado con datos de memoria para todas las variantes ni para todas las longitudes; solo se reporta 8K y 32K en algunas.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de llama.cpp (mencionado): https://github.com/ggml-org/llama.cpp
- Ollama (mencionado): https://ollama.com
- LM Studio (mencionado): https://lmstudio.ai

No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
