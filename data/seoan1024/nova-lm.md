# seoan1024/NOVA-LM

## Resumen

NOVA-LM es un prototipo de investigación de un modelo de lenguaje causal en coreano, desarrollado por el usuario seoan1024 y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo de aproximadamente 50,27 millones de parámetros con una arquitectura híbrida que intercala cuatro capas de atención causal con cuatro capas de estado NOVA, una propuesta que busca comprimir información contextual en un estado recurrente y combinarla con la referencia directa a tokens previos.

El modelo se enmarca como un experimento académico para explorar el equilibrio entre expresividad, estabilidad de entrenamiento y eficiencia de inferencia en modelos pequeños. El autor es explícito al señalar que no existen benchmarks que respalden superioridad frente a alternativas, por lo que debe tratarse como una prueba de concepto reproducible y no como un modelo listo para producción.

Su relevancia actual es limitada pero instructiva: sirve para estudiar arquitecturas híbridas estado-atención en un régimen de recursos muy reducidos, con un contexto de 512 tokens y un vocabulario BPE de 12.288 tokens, todo ello en un único idioma (coreano).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 4 capas NOVA (state layers) + 4 capas de atención causal, intercaladas 1:1 |
| Parámetros totales | ~50,27 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | no disponible (el proyecto menciona exportación a Hugging Face, sin detallar safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo consta de 8 bloques organizados con `ATTN_EVERY=2`, de modo que una capa NOVA y una capa de atención se alternan. Cada bloque sigue el patrón RMSNorm → mezcla de información (NOVA o atención) → conexión residual → RMSNorm → FFN SwiGLU (dimensión intermedia 2.048) → conexión residual. La dimensión del modelo es 640, con 20 cabezas de atención de 32 dimensiones cada una. La ruta NOVA emplea una dimensión de estado de 256 con 16 cabezas de estado y un parámetro `CAVITY_BOUNCES=3` para actualizaciones internas múltiples; dispone de implementaciones de scan paralelo y actualización secuencial, verificadas por tests para producir el mismo resultado. La atención usa SDPA de PyTorch con RoPE y QK-Norm.

El vocabulario BPE tiene 12.288 tokens, construido a partir de un máximo de 50.000 textos representativos y 4.096 caracteres por texto. Los datasets declarados son eliceai/korean-webtext-edu, BCCard/gemma-4-31B-korean-on-policy-150k, beomi/KoAlpaca-v1.1a y mkd-chanwoo/aihub_conversation, e incluyen una fase de SFT sobre datos de conversación e instrucciones. No se especifican el número total de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron RLHF o DPO. El autor indica que la exportación a Hugging Face está soportada pero no detalla el formato de pesos resultante.

## Capacidades

- Generación de texto causal en coreano, con decodificación autoregresiva que arrastra estado NOVA y caché de atención entre pasos.
- Modelado de lenguaje y continuación de texto dentro de una ventana de 512 tokens.
- Ajuste por instrucciones y conversación gracias a la fase SFT sobre KoAlpaca y datos de diálogo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al coreano; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Checkpointing y reanudación de entrenamiento como parte del proyecto de investigación.

## Casos de uso

- Investigación de arquitecturas híbridas estado-atención: el modelo permite reproducir experimentos comparando la ruta NOVA con la atención causal bajo el mismo presupuesto de parámetros y datos, midiendo loss y perplexity en un corpus coreano fijo.
- Prototipado docente de modelos de lenguaje: con ~50 M de parámetros y contexto de 512 tokens, es viable entrenarlo y ejecutarlo en una sola GPU consumer para ilustrar el ciclo completo de tokenización, preentrenamiento y SFT.
- Generación de texto coreano de dominio acotado: continuación de frases y párrafos cortos en tareas de bajo riesgo donde la ventana de 512 tokens sea suficiente, como borradores o completado de plantillas.
- Ajuste fino sobre dominios específicos en coreano: al ser un modelo pequeño con licencia MIT, puede reentrenarse con datos propios para estudiar el efecto del SFT en un régimen de recursos mínimos.
- Evaluación de eficiencia de inferencia: sirve para medir el coste real de mantener estado NOVA frente a caché de atención en distintas longitudes de contexto y tamaños de batch.
- Base para experimentos de decodificación y caché: útil para comparar estrategias de generación (por ejemplo, gestión de estado recurrente) en un entorno controlado y de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor señala explícitamente que no existen mediciones de calidad en coreano, expresividad, rendimiento en contexto largo, latencia, ahorro de memoria ni ventaja de coste frente a otras arquitecturas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~50 M de parámetros en fp32 el peso ocupa aproximadamente 200 MB, y en fp16 unos 100 MB, aunque el consumo real depende de la implementación y del estado/caché.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamaño; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, por el reducido número de parámetros; no se detallan modelos concretos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el proyecto se describe como implementación en PyTorch (2.2+) con Python 3.10+.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de tamaño o tarea similares, ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El propio autor califica el modelo como prototipo de investigación y advierte que no hay evidencia de superioridad en calidad, velocidad o coste frente a alternativas.
- Riesgo de alucinación y baja calidad esperable en generación abierta dado el tamaño (~50 M) y el contexto de 512 tokens.
- Cobertura lingüística restringida al coreano; no se declaran capacidades en castellano ni en otros idiomas.
- Ventana de contexto muy corta (512 tokens), insuficiente para conversaciones largas o documentos extensos.
- No se documentan sesgos conocidos, pero al entrenar sobre corpus web coreano y datos de conversación es previsible que herede sesgos de esas fuentes.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías de calidad ni soporte; conviene verificar la procedencia y licencias de los datasets de entrenamiento antes de un uso comercial.
- No apto para producción sin una evaluación previa exhaustiva en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seoan1024/NOVA-LM
- Repositorio del proyecto (referenciado en la model card): https://github.com/seoan1024/NOVA-LM
- Licencia del repositorio: https://github.com/seoan1024/NOVA-LM/blob/main/LICENSE
