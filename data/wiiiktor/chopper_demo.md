# wiiiktor/chopper_demo

## Resumen

Chopper es un sistema de compresión de contexto para pipelines de generación aumentada por recuperación (RAG), desarrollado por el usuario wiiiktor. Su función no es responder preguntas, sino reducir el contexto recuperado antes de pasárselo al modelo generador, de modo que se recorten los tokens irrelevantes y se mantenga la información útil. Se distribuye en dos variantes: un "chopper universal" independiente basado en los encoders multilingües mmBERT-base (0,31B) y mmBERT-small (0,14B) de jhu-clsp, y un "chopper integrado" que consiste en una porción del 20 % del modelo MiniCPM3-4B con atención latente, entrenada mediante LoRA.

El repositorio `wiiiktor/chopper_demo` no contiene pesos: según la model card, los pesos se han movido a repositorios separados (`wiiiktor/chopper_mmbert` y `wiiiktor/chopper_minicpm3`). Este repositorio actúa como punto de entrada y aloja el dataset y material divulgativo. El modelo base declarado incluye Qwen/Qwen3-1.7B además de los dos mmBERT, aunque la relación exacta de Qwen3 con el pipeline no se detalla en la información disponible.

La relevancia del proyecto reside en el problema que aborda: en RAG, el contexto recuperado suele consumir una fracción grande de la ventana del modelo generador, lo que encarece la inferencia y degrada la calidad cuando hay ruido. Chopper propone un modelo pequeño y especializado que filtra ese contexto antes de la generación, y puede usarse con cualquier modelo de respuesta (variante universal) o integrado dentro del propio modelo (variante MiniCPM3).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT) en la variante universal; porción del 20 % de MiniCPM3-4B con atención latente en la variante integrada |
| Parámetros totales | 0,31B (mmBERT-base) / 0,14B (mmBERT-small) en la variante universal; no disponible con precisión en la variante integrada (20 % de MiniCPM3-4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés y polaco (variantes `base` y `base-pl`); el resto, no disponible |
| Licencia | MIT para la variante mmBERT; MiniCPM Model License para la variante integrada (uso comercial sujeto a registro con OpenBMB); el repo contenedor declara licencia mixta ("other") |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La variante universal parte de mmBERT, un encoder multilingüe de propósito general de jhu-clsp, y se ha ajustado fino específicamente para la tarea de "chopping": recibir texto y devolver texto comprimido. La variante integrada es una porción del 20 % de MiniCPM3-4B, un modelo preentrenado para chat con atención latente, ajustada con LoRA para leer directamente la caché KV de toda la sesión conversacional y comprimirla sin un segundo modelo auxiliar.

La model card es explícita sobre una limitación de diseño: ambos choppers son solo ajustes finos, ninguno fue entrenado desde cero para esta tarea. El autor señala que un entrenamiento desde cero debería dar mejores resultados y que la variante integrada tiene el mayor potencial, porque accede a la conversación completa desde la caché del propio modelo, algo que un encoder separado nunca ve. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Compresión de contexto para RAG: recibe texto recuperado y devuelve una versión reducida.
- Funciona como modelo independiente con cualquier modelo de respuesta (variante universal, texto entra y texto sale).
- Integración dentro del propio modelo generador leyendo su caché KV de sesión (variante integrada).
- Soporte multilingüe limitado a inglés y polaco según las variantes publicadas.
- Distribución como paquete Python (`chopper-rag`) con carga vía `Chopper.from_pretrained(variant="base")` o `variant="base-pl"`.
- Demos interactivas en navegador para inglés y polaco en Hugging Face Spaces.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Reducción de contexto en pipelines RAG de producción: insertar el chopper entre el recuperador y el generador para recortar documentos antes de la inferencia, reduciendo el coste por token y la latencia del modelo grande.
- Atención al cliente con base documental: comprimir los fragmentos recuperados de manuales o FAQs antes de pasarlos a un LLM de respuesta, lo que permite mantener más documentos en la ventana efectiva.
- Sistemas con presupuesto de contexto ajustado: cuando el modelo generador tiene una ventana limitada, el chopper permite introducir más fuentes sin superar el límite.
- Pipelines multilingües inglés-polaco: usar `variant="base-pl"` para corpus en polaco y `variant="base"` para inglés dentro del mismo sistema de recuperación.
- Sustitución del modelo generador sin reentrenar el filtro: al ser un modelo independiente, la variante universal puede acompañar a cualquier LLM de respuesta y sobrevivir a cambios de modelo.
- Experimentación e investigación en compresión de contexto: el dataset y el código están publicados, lo que permite reproducir el ajuste fino y comparar estrategias de filtrado.
- Prototipado rápido en navegador: las demos de Hugging Face Spaces permiten evaluar el comportamiento del chopper sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño de los encoders (0,14B y 0,31B), la variante universal es apta para GPU de consumo, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí para la variante mmBERT-small y mmBERT-base, dado su tamaño; sin confirmación oficial en la información disponible.
- Opciones de despliegue: paquete `chopper-rag` (instalación vía pip) como vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, se comparan únicamente los datos declarados:

| Modelo | Parámetros | Contexto | Función | Licencia |
|---|---|---|---|---|
| Chopper universal (mmBERT-base) | 0,31B | no disponible | Compresión de contexto RAG | MIT |
| Chopper universal (mmBERT-small) | 0,14B | no disponible | Compresión de contexto RAG | MIT |
| Chopper integrado (slice MiniCPM3-4B) | 20 % de 4B | no disponible | Compresión integrada en el modelo | MiniCPM Model License |
| Modelos comparables de compresión de contexto | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ambos choppers son solo ajustes finos, no entrenados desde cero para la tarea; el autor reconoce que el rendimiento es mejorable.
- El repositorio `chopper_demo` no contiene pesos; quien busque el modelo debe acudir a `wiiiktor/chopper_mmbert` o `wiiiktor/chopper_minicpm3`.
- Idiomas soportados limitados a inglés y polaco según las variantes publicadas; no hay información sobre otros idiomas.
- La licencia es mixta: MIT para la variante mmBERT, pero la variante MiniCPM3 requiere registro con OpenBMB para uso comercial.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad de la compresión.
- No hay datos de benchmarks, latencia ni throughput, lo que dificulta estimar su impacto real en producción.
- El proyecto tiene 0 descargas y 0 likes en el repositorio contenedor, lo que sugiere una adopción todavía muy limitada.
- La fecha de creación del repositorio (2026) y la ausencia de métricas publicadas aconsejan tratarlo como experimental.

## Enlaces

- Repositorio contenedor en Hugging Face: https://huggingface.co/wiiiktor/chopper_demo
- Pesos de la variante universal: https://huggingface.co/wiiiktor/chopper_mmbert
- Pesos de la variante integrada: https://huggingface.co/wiiiktor/chopper_minicpm3
- Repositorio de dataset: https://huggingface.co/datasets/wiiiktor/chopper_demo
- Código en GitHub: https://github.com/wiiiktor/chopper_demo
- Demo en inglés: https://huggingface.co/spaces/wiiiktor/chopper
- Demo en polaco: https://huggingface.co/spaces/wiiiktor/chopper-pl
- Vídeo de presentación: https://youtu.be/KMvmdXCEOJU
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo base MiniCPM3-4B y su licencia: https://github.com/OpenBMB/MiniCPM/blob/main/MiniCPM%20Model%20License.md
