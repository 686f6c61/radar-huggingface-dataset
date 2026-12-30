# SrDarkX/Fenix-226M-Chat

## Resumen

Fénix-226M-Chat es un modelo de lenguaje conversacional en español desarrollado por SrDarkX, construido íntegramente desde cero (pesos inicializados aleatoriamente) sobre arquitectura Llama (`LlamaForCausalLM`). Cuenta con 226,2 millones de parámetros, un tokenizador BPE byte-level propio de 32 768 tokens y una ventana de contexto de 2048 tokens. Su preentrenamiento se realizó sobre 3,77 mil millones de tokens de datos en español y código abierto, seguido de un ajuste conversacional (SFT) con un dataset propio en español de Latinoamérica y con `oasst1`/`oasst2`.

Es el primer modelo de la familia Fénix, una línea de modelos abiertos entrenados desde cero en español, y se distribuye con licencia Apache 2.0 tanto en Safetensors como en GGUF (`Q8_0`), de modo que puede ejecutarse en CPU a más de 100 tokens por segundo en hardware de escritorio. Es relevante como prueba de concepto reproducible de entrenamiento completo en español y como base ligera para *fine-tuning* en tareas acotadas.

El autor recomienda como sucesor `Fenix-500M-Instruct` (489,29 M de parámetros, 8,68 B de tokens de preentrenamiento), que mejora los resultados de Fénix-226M-Chat en todos los benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (RoPE, SwiGLU, RMSNorm, GQA) |
| Parametros totales | 226.201.472 (226,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF `Q8_0` (incluida en el repo); Safetensors en fp16 |
| Idiomas soportados | es (espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Dimensiones adicionales: `hidden_size=896`, 20 capas, 14 cabezas de atención (2 KV), `intermediate_size=2432`, `tie_word_embeddings=False`. Tokenizador BPE byte-level propio de 32 768 tokens, con una tasa aproximada de 4,05 caracteres por token en español.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con normalización RMSNorm, activación SwiGLU, codificación posicional RoPE y atención con GQA (14 cabezas de consulta y 2 de clave-valor). Los pesos se inicializaron de forma aleatoria y se preentrenaron sobre 3,77 B de tokens procedentes de `FineWeb-2 (spa_Latn)`, `Wikipedia (es)` y código abierto (`codeparrot-clean`).

El post-entrenamiento consistió en un ajuste conversacional supervisado (SFT) en español combinando el dataset propio `SrDarkX/dataset-es-latam-v1` con conversaciones en español de `OpenAssistant/oasst1` y `OpenAssistant/oasst2` (Apache 2.0). El formato de chat es ChatML, con una plantilla que incluye un mensaje de sistema por defecto si el usuario no aporta uno. No se documenta el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en español con fluidez gramatical y baja latencia en interacciones cortas (saludos y turnos breves).
- Conversación multi-turno mediante plantilla ChatML, aunque la estabilidad decae tras varios turnos.
- Punto de partida para *fine-tuning* en tareas acotadas: clasificación, extracción simple y pruebas locales.
- Ejecución en CPU mediante GGUF (`Q8_0`) con `llama.cpp`/`llama-server`.
- No destaca en razonamiento, matemáticas ni generación de código; el autor indica que falla en aritmética, lógica y programación real.
- Soporte de tool calling y de agentes: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Idioma distinto del español: no soportado (etiqueta `language: es`).

## Casos de uso

- Prototipado e investigación sobre entrenamiento desde cero en español: sirve para reproducir el pipeline completo (tokenizador propio, preentrenamiento y SFT) en un modelo de 226 M de parámetros con licencia permisiva.
- Base para *fine-tuning* de tareas acotadas: clasificación de textos, extracción de campos simples o normalización de entidades en español, aprovechando su bajo coste de entrenamiento y despliegue.
- Despliegue local en CPU en entornos sin GPU: el GGUF `Q8_0` (~230 MB) permite servir respuestas en tiempo real en portátiles y equipos de sobremesa mediante `llama-server`.
- Pruebas de integración de pipelines de inferencia: verificar plantillas ChatML, integración con `transformers` o Text Generation Inference y flujos de evaluación antes de migrar a modelos mayores de la misma familia.
- Generación de respuestas de cortesía y saludos en aplicaciones ligeras: cada respuesta puede ser breve y el modelo produce español fluido en interacciones cortas, con latencia muy reducida.
- Docencia y demostraciones técnicas: explicar de forma práctica cómo funciona un LM pequeño entrenado desde cero y qué limitaciones aparecen con 3,77 B de tokens de preentrenamiento.
- Comparación de tokenizadores en español: su BPE de 32 768 tokens (≈4,05 caracteres/token) permite medir la eficiencia de compresión frente a tokenizadores de modelos mayores.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks completos para Fénix-226M-Chat; el autor únicamente indica que el sucesor `Fenix-500M-Instruct` lo supera en todas las métricas evaluadas.

| Modelo | `es_core` | `IFEval_es` | `Fénix-Eval 40` |
|---|---|---|---|
| `Fenix-226M-Chat` | no disponible | no disponible | no disponible |
| `Fenix-500M-Instruct` | 35,68 | 22,55 % | 70,0 % (100 % RAG fiel) |

Datos citados por el autor en la model card para el sucesor, no para este modelo. No se han publicado resultados de benchmarks adicionales para Fénix-226M-Chat en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~0,45 GB en fp16 (226 M de parámetros) y ~230 MB en GGUF `Q8_0`.
- RAM estimada en CPU: ~230 MB con `Q8_0`.
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100); no requiere GPU de centro de datos.
- Cabe con holgura en GPU de consumo, incluso en iGPU modernas y en CPU.
- Opciones de despliegue: `transformers` (fp16), `llama.cpp`/`llama-server` con GGUF, y compatibilidad con el endpoint de Text Generation Inference (etiqueta `text-generation-inference` y `endpoints_compatible`).
- Rendimiento: el autor reporta más de 100 tokens/s en CPU en hardware de escritorio convencional con `Q8_0`. No hay datos de latencia o throughput en GPU en la información disponible.
- Parámetros de generación recomendados: `temperature=0.4`, `top_p=0.9`, `repetition_penalty=1.18`, `max_new_tokens=160`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `SrDarkX/Fenix-226M-Chat` | 226,2 M | 2048 | es | Apache 2.0 | safetensors, GGUF | Preentrenamiento desde cero en español (3,77 B tokens) |
| `SrDarkX/Fenix-500M-Instruct` | 489,29 M | no disponible | es | Apache 2.0 | safetensors, GGUF | Sucesor recomendado; 8,68 B tokens; métricas publicadas |
| Otros modelos de ~200-500 M entrenados desde cero en español | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros modelos comparables de la misma categoría que permitan una comparativa cuantitativa más amplia.

## Limitaciones y advertencias

- Conocimiento del mundo muy limitado y alucinación frecuente en preguntas abiertas o técnicas, dado el tamaño (226 M) y el volumen de preentrenamiento (3,77 B tokens).
- Razonamiento, matemáticas y código: el autor advierte que falla en aritmética, lógica y programación real; no conviene confiar en sus respuestas factuales ni en el código generado.
- Estabilidad conversacional: tras varios turnos puede entrar en bucles de repetición o perder el hilo; se recomienda temperatura baja (0,3–0,4) y `repeat-penalty >= 1,15`.
- Contexto máximo de 2048 tokens, insuficiente para documentos largos o flujos de agente con múltiples herramientas.
- Monolingüe en español; no está entrenado para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y sin garantía; aun así, el autor desaconseja explícitamente el uso en producción y en ámbitos médicos, legales o financieros.
- Sesgos conocidos: no documentados en la información disponible.
- No soporta tool calling ni capacidades multimodales, por lo que no es adecuado para arquitecturas de agentes ni pipelines multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SrDarkX/Fenix-226M-Chat
- Sucesor: https://huggingface.co/SrDarkX/Fenix-500M-Instruct
- Dataset propio: https://huggingface.co/datasets/SrDarkX/dataset-es-latam-v1
- OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Paper, blog o repositorio adicional: no disponible
