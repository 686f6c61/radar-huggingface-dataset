# russellbal/ANDREA-120M-ft

## Resumen

ANDREA-120M-ft es un modelo de lenguaje decoder-only de 145.098.240 parámetros desarrollado por russellbal dentro del proyecto permacomputer, una iniciativa de modelos pequeños entrenados con GPUs de consumo, datos abiertos y pesos abiertos. El modelo parte de la base ANDREA-120M y se ha afinado sobre el corpus megachat-v8 mediante un currículo controlado por un bandido UCB1 que repondera las fuentes según la pérdida por fuente del modelo.

La relevancia de este modelo es doble: por un lado, demuestra que es posible entrenar y afinar un modelo de lenguaje en una única RTX 4090 con 852.106 pasos de entrenamiento; por otro, emplea una arquitectura propia (ni GPT-2 ni LLaMA) con RMSNorm sin ganancia aprendible, embeddings posicionales absolutos aprendidos, MLP ReLU a 4x y un tokenizador basado en segmentación por variedad de sucesores de Harris (1955). El contexto es de 1024 tokens y el modelo está pensado como artefacto de investigación, no como producto.

La model card advierte explícitamente de que el modelo no tiene ajuste de alineamiento ni filtrado de seguridad más allá de la limpieza del corpus, y de que no debe usarse para consejos, moderación ni decisiones que afecten a personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only tipo transformer con RMSNorm sin ganancia, embeddings posicionales absolutos aprendidos, MLP ReLU 4x, sin sesgos, LM head no atado |
| Parametros totales | 145.098.240 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

Datos adicionales de arquitectura: dimensión de embedding 768, 12 cabezas de atención, 15 capas, vocabulario de 24.833 tokens, tokenizador Harris successor-variety con 24.576 segmentos de morfemas, precisión float32, 852.106 pasos de entrenamiento.

## Arquitectura y entrenamiento

ANDREA es una arquitectura propia, deliberadamente distinta de GPT-2 y LLaMA. El flujo de cómputo es: suma de embedding de token y embedding posicional, RMSNorm, y por cada capa una subcapa de atención residual seguida de una subcapa MLP residual con ReLU a 4x. La RMSNorm se define como `x * (mean(x^2) + 1e-05) ** -0.5` y no tiene ganancia aprendible; tampoco hay sesgos en ninguna proyección. El LM head no está atado a los embeddings (`lm_head.weight` es un tensor independiente). La model card subraya que la RMSNorm final sin ganancia sobre el stream residual es parte de la arquitectura: servir sin ella lleva la escala residual cruda al softmax y la entropía cruzada a centenares.

El entrenamiento se realizó sobre el corpus megachat-v8 con un currículo basado en un bandido UCB1 por fases que repondera las fuentes a medida que la pérdida por fuente del modelo evoluciona. Los datos se filtraron para eliminar texto sucio, contenido no inglés y rechazos del asistente. Los pesos publicados son bit-idénticos al checkpoint de entrenamiento CUDA `step_852106.bin`, verificados tensor por tensor. No se documenta en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés con formato conversacional específico (`> pregunta / < respuesta`, turnos unidos por ` / `).
- Razonamiento básico y conocimiento factual absorbido del corpus, con alucinación reconocida por el autor.
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no se documentan vision, audio ni modo de razonamiento extendido.
- El tokenizador Harris permite codificar y decodificar cualquier secuencia de bytes (fallback a bytes crudos), de modo que texto fuera del vocabulario no produce tokens desconocidos.

## Casos de uso

- Investigación en arquitecturas alternativas: el modelo sirve como banco de pruebas reproducible para estudiar RMSNorm sin ganancia, embeddings posicionales absolutos y MLP ReLU 4x en modelos pequeños, con el código de referencia (`*_andrea.py`) incluido en el repositorio.
- Estudio de currículos de entrenamiento: al haberse entrenado con un bandido UCB1 sobre fuentes, permite analizar cómo la reponderación dinámica afecta a la pérdida por dominio en un modelo de 145M.
- Experimentos de tokenización: el tokenizador Harris de 24.576 segmentos con fallback a bytes es un caso de estudio para comparar segmentación por variedad de sucesores frente a BPE o SentencePiece en tareas de generación corta.
- Generación de diálogo sintético en inglés: con el chat template correcto y temperatura 0.7, el modelo produce turnos conversacionales coherentes que pueden usarse como datos de aumento en pipelines de destilación o evaluación de modelos pequeños.
- Análisis de interpretabilidad: la familia ANDREA incluye el repositorio ANDREA-PROBES con 15 sondas de interpretabilidad, y este checkpoint es un candidato para reproducir dichos análisis.
- Docencia y divulgación: el modelo cabe en una GPU de consumo y se entrena desde cero, lo que lo hace adecuado para demostrar el ciclo completo de entrenamiento, exportación y despliegue de un LLM en un curso o taller.
- Evaluación de robustez a prompts fuera de distribución: la sensibilidad del modelo al formato de prompt (`> pregunta / < respuesta` frente a prosa libre) lo convierte en un caso práctico para estudiar el impacto del formato en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 145.098.240 parámetros en float32, los pesos ocupan aproximadamente 580 MB; en float16 o bfloat16, unos 290 MB; con cuantización de 8 bits, unos 145 MB, y con 4 bits, unos 73 MB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para float32; el entrenamiento original se hizo en una única RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, así como en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura propia); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.
- Nota de despliegue: es imprescindible usar el chat template del repositorio y `temperature=0.7`; la decodificación greedy degenera en repetición a esta escala, y un prompt en prosa libre queda fuera de distribución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ANDREA-120M-ft | 145,1M | 1024 | AGPL-3.0 | Hugging Face | Arquitectura propia, solo inglés, sin benchmarks publicados |
| ANDREA-120M | 98,7M | 1024 | AGPL-3.0 | Hugging Face | Base densa de la misma familia, 768d / 12h / 12L |
| ANDREA-460M | 467,3M | No disponible | AGPL-3.0 | Hugging Face | Flagship de la familia, GQA, SwiGLU, RoPE+YaRN, QK-Norm |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face | Referencia clásica de tamaño similar, tokenizador BPE, inglés |

La comparativa con modelos de otras familias (por ejemplo, GPT-2 small) es aproximada: no hay benchmarks comunes publicados para ANDREA-120M-ft, por lo que no se puede establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el corpus se filtró para eliminar texto no inglés y rechazos del asistente, pero no se describe ningún control de sesgo.
- Riesgo de alucinación: el autor lo reconoce explícitamente; el modelo absorbe material factual real pero inventa datos.
- Limitaciones de contexto: 1024 tokens con embeddings posicionales absolutos aprendidos; el modelo no extrapola más allá de 1024 tokens y lanza un error en lugar de adivinar.
- Limitaciones de idioma: solo inglés; el tokenizador tiene fallback a bytes, pero no hay garantía de calidad en otros idiomas.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que obliga a liberar el código derivado si se distribuye el modelo o un servicio basado en él; conviene revisar la compatibilidad con el uso comercial previsto.
- Sensibilidad al formato: un prompt en prosa libre produce salida incoherente; es obligatorio usar el chat template del repositorio y `trust_remote_code=True`.
- Sin alineamiento ni filtrado de seguridad: el autor indica que no debe usarse para consejos, moderación ni decisiones que afecten a personas.
- Decodificación greedy degenera en repetición; se recomienda muestreo con temperatura 0.7.
- Artefacto de investigación: el autor lo describe como tal, sin garantías de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/russellbal/ANDREA-120M-ft
- Hub de la familia ANDREA: https://huggingface.co/russellbal/ANDREA
- Modelo base ANDREA-120M: https://huggingface.co/russellbal/ANDREA-120M
- ANDREA-460M: https://huggingface.co/russellbal/ANDREA-460M
- ANDREA-120M-jlens: https://huggingface.co/russellbal/ANDREA-120M-jlens
- Repositorio de código y procedencia: https://git.unturf.com
- Documentación citada en la model card: ANDREA-WHITEPAPER (entrenamiento) y ANDREA-PROBES (15 sondas de interpretabilidad), disponibles en el repositorio de procedencia.
