# ViorikaAI-org/microllama-re-3m-1t

## Resumen

microllama-re-3m-1t es un checkpoint de ajuste supervisado (SFT) de un solo turno construido sobre el modelo base microllama-re-3m-base, desarrollado por ViorikaAI-org. Se trata de un modelo de lenguaje extremadamente pequeno, con 3.148.224 parametros totales (aproximadamente 3,1 millones), entrenado desde cero y no derivado de un modelo mayor. Su proposito es demostrar un pipeline completo de preentrenamiento y ajuste sobre un corpus minimo, en este caso TinyStories, y servir como banco de pruebas educativo para entender el comportamiento de un transformer a muy baja escala.

El modelo base se preentreno con unos 63 millones de tokens de TinyStories, un dataset de relatos cortos en ingles. Sobre esa base se aplico un SFT con pares sinteticos usuario-respuesta generados localmente con qwen3.5-0.8b, filtrados para descartar respuestas largas y rechazos, y complementados con saludos. El resultado es un modelo de un solo turno, sin prompt de sistema, que responde en ingles con formatos de plantilla propios.

Es relevante ahora como ejemplo reproducible de entrenamiento from-scratch a escala de juguete: permite validar tokenizadores, plantillas de chat, enmascarado de perdida y esquemas de generacion en un entorno de coste practicamente nulo. No esta pensado para uso en produccion ni para tareas reales de razonamiento, codigo o conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (según tags del repositorio) |
| Parametros totales | 3.148.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con cabecera de modelado causal de lenguaje, etiquetado como Llama en los tags del repositorio, aunque por su tamano (3,1 M de parametros) se trata de una configuracion miniatura con muy pocas capas y dimensiones reducidas. El modelo base microllama-re-3m-base se preentreno desde cero con aproximadamente 63 millones de tokens del dataset roneneldan/TinyStories, un corpus de relatos infantiles cortos en ingles.

El ajuste SFT se realizo sobre pares sinteticos usuario-respuesta generados con qwen3.5-0.8b local, usando un escritor de prompts y un escritor de respuestas, con filtrado de respuestas cortas y de rechazos, mas un conjunto de saludos. La perdida se enmascaro con -100 en los segmentos de la plantilla correspondientes a usuario y delimitadores, de modo que solo se optimiza la respuesta del asistente. Se entrenaron 2 epocas con batch_size=32, AdamW (lr=4e-4, weight_decay=0.05) y scheduler coseno. La perdida registrada paso de 3.720 en el paso 50 a 2.687 en el paso 250. El tokenizador se ajusto sobre TinyStories, lo que provoca una segmentacion mas agresiva de jerga y terminos tecnicos.

## Capacidades

- Generacion de texto corto en ingles, orientada a respuestas de un unico turno.
- Dialogo simple con plantilla propia sin prompt de sistema: `<|u|>{user}<|a|>{assistant}<|end|>`.
- Respuestas de estilo conversacional breve, con saludos y frases de apertura.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue practicamente nula: solo ingles.
- No mantiene contexto conversacional: el historial de chat degrada la salida.

## Casos de uso

- Docencia y talleres de NLP: sirve para ilustrar de principio a fin el pipeline de preentrenamiento, tokenizacion, SFT y generacion con un coste de computo insignificante, ejecutable en CPU.
- Validacion de plantillas de chat: permite probar rapidamente el formato `<|u|>...<|a|>...<|end|>` y el enmascarado de perdida antes de escalar a modelos mayores.
- Pruebas de integracion en transformers: util para verificar que un pipeline de `AutoModelForCausalLM` y `AutoTokenizer` carga pesos, genera y decodifica correctamente en entornos de CI.
- Experimentos de tokenizacion: al estar el tokenizador ajustado sobre TinyStories, sirve para estudiar como se fragmentan terminos tecnicos y de jerga en un vocabulario limitado.
- Demos educativas de generacion muestreada: con temperature=0.65, top_p=0.9 y repetition_penalty=1.12 se obtienen salidas controladas para mostrar el efecto de los hiperparametros de decodificacion.
- Reproduccion de experimentos de bajo coste: permite replicar el entrenamiento completo en una sola GPU consumer o incluso en CPU, comparando curvas de perdida y configuraciones de optimizacion.
- Prototipado de evaluaciones automatizadas: su comportamiento predecible y sus limitaciones documentadas lo hacen util como caso de prueba para metricas de calidad y deteccion de alucinaciones en modelos diminutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de entrenamiento documentada es la perdida registrada: 3.720 en el paso 50 y 2.687 en el paso 250. La model card incluye ademas salidas cualitativas en crudo a temperature=0.65, top_p=0.9 y repetition_penalty=1.12:

| Prompt | Salida |
|---|---|
| `Hey` | `Hello! What's your name? 😊` |
| `Hey, rough morning.` | `Yes, it's like a glitch.` |
| `Tea or coffee?` | `Yes, it's a weird thing you're asking for. You can't buy a new one.` |
| `My code broke and I changed nothing.` | `Yes, that's a very bad job.` |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Con 3,1 M de parametros, los pesos en fp32 ocupan aproximadamente 12,6 MB; en fp16, unos 6,3 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; tambien funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en dispositivos de borde.
- Opciones de despliegue: transformers (referencia), text-generation-inference segun tags del repositorio; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo, la generacion de decenas de tokens es practicamente instantanea en CPU y GPU modernas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| microllama-re-3m-1t | 3,1 M | no disponible | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2048 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | 32 768 tokens | Apache 2.0 | Hugging Face |

La comparacion es orientativa: microllama-re-3m-1t esta dos o tres ordenes de magnitud por debajo en parametros y no compite en calidad de generacion con TinyLlama, SmolLM o Qwen2.5. Su interes es pedagogico y de reproducibilidad, no de rendimiento. No se dispone de datos de benchmarks del modelo para una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo admite un turno: pasar historial de conversacion degrada la salida de forma notable.
- Sobreexplota `Yes,` como apertura segura, lo que produce respuestas repetitivas y poco informativas.
- Falla en prompts de eleccion forzada del tipo `A or B?`, respondiendo con evasivas.
- El tokenizador se ajusto sobre TinyStories, por lo que la jerga y los terminos tecnicos se fragmentan en mas tokens de lo necesario.
- Riesgo elevado de alucinacion y de respuestas sin sentido factual; no debe usarse para informacion verificable.
- Entrenado solo en ingles; no soporta castellano ni otros idiomas.
- No dispone de tool calling, agentes ni razonamiento multi-paso.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para produccion por su calidad y sus limitaciones funcionales.
- El SFT se genero con datos sinteticos de un modelo local (qwen3.5-0.8b), lo que puede introducir sesgos y artefactos del generador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViorikaAI-org/microllama-re-3m-1t
- Modelo base: https://huggingface.co/ViorikaAI-org/microllama-re-3m-base
- Dataset de preentrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
- Organizacion en Hugging Face: https://huggingface.co/ViorikaAI-org
