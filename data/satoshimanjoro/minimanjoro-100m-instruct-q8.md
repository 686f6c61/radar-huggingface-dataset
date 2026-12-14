# SatoshiManjoro/MiniManjoro-100M-Instruct-Q8

## Resumen

MiniManjoro-100M-Instruct-Q8 es un modelo de lenguaje pequeno (SLM) de aproximadamente 100 millones de parametros desarrollado por SatoshiManjoro, construido sobre la arquitectura recurrente de nueva generacion RWKV-7 (nombre en clave "Goose", variante x070). El modelo esta disenado para la generacion de texto coherente en ruso, con especial atencion al argot de internet contemporaneo, dialogos coloquiales, humor y contexto tecnico. Esta ficha corresponde a la variante cuantizada a Q8 del modelo Instruct, derivada del modelo base MiniManjoro-100M-Instruct.

El modelo emplea una arquitectura de red neuronal recurrente lineal con estado dinamico, lo que le permite un coste de inferencia O(1) en memoria de estado y, teoricamente, una longitud de contexto ilimitada en inferencia, aunque el entrenamiento se realizo con ventanas de 512 tokens. Con 12 capas, dimension oculta de 768 y un vocabulario propio de 16 384 tokens (Byte-Level BPE), el modelo prioriza la eficiencia computacional: fue entrenado desde cero en 2x NVIDIA Tesla T4.

Su relevancia reside en dos factores: por un lado, demuestra que es posible entrenar modelos RWKV-7 utiles en hardware de consumo y en ruso; por otro, su tokenizador esta optimizado para el argot ruso actual. No obstante, al tratarse de un modelo de ~100M de parametros, sus capacidades de razonamiento, matematicas y precision factologica son limitadas, y esta orientado a experimentacion y tareas ligeras de generacion de texto en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (variante x070), red recurrente lineal con gestion dinamica de estado |
| Parametros totales | ~98-102M (con weight tying) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; teoricamente ilimitada en inferencia por estado recurrente O(1) |
| Tipos de cuantizacion | Q8 (esta variante); el modelo base admite FP16 y conversion a GGUF |
| Idiomas soportados | Ruso (con soporte basico de latin/terminologia IT) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible para esta variante Q8 (el modelo base usa .pt/PyTorch; se menciona conversion a GGUF) |

## Arquitectura y entrenamiento

MiniManjoro-100M utiliza la arquitectura RWKV-7 (x070), una red recurrente lineal que combina bloques RWKV_Tmix_x070 y RWKV_CMix_x070. La configuracion concreta es: dimension oculta C = 768, 12 capas, head_size = 64 (12 cabezas), vocabulario de 16 384 tokens y weight tying entre embeddings de entrada y la capa de salida. El modelo usa un kernel CUDA modificado (rwkv7_clampw) adaptado a FP16 para GPUs Turing (sm_75). El desarrollo se realizo con un tokenizador ByteLevelBPETokenizer propio, con tokens especiales eos y pad, que logra una compresion de 2,5-3,5 bytes por token en ruso.

El preentrenamiento se realizo desde cero sobre el corpus OWLv1Set (aproximadamente 1,57 mil millones de tokens efectivos en 24 000 pasos), con un batch efectivo de 65 536 tokens por paso, optimizador AdamW, warmup lineal de 500 pasos hasta 6e-4 y decaimiento coseno hasta 1e-5, gradient clipping de 1.0 y mixed precision FP16 con DDP sobre 2x Tesla T4. El corpus combina articulos tecnicos (Habr, Pikabu), lenguaje coloquial y argot, dialogos, Wikipedia en ruso, noticias y literatura. La model card del modelo base indica que este es un modelo preentrenado (foundation) que requiere SFT/instruction tuning para uso conversacional; la variante Instruct sobre la que se basa esta ficha Q8 anade ese ajuste, aunque no se detallan en la informacion disponible los datos ni el procedimiento exacto de dicho ajuste.

## Capacidades

- Generacion de texto autoregresiva en ruso con comprension de argot de internet contemporaneo (terminos como "vibe", "cringe", "skuf", "baza" tokenizados como unidades completas).
- Dialogo coloquial multi-turno, con tono informal, humor e ironia propios de foros y redes.
- Generacion de texto tecnico basico y continuacion de contenido de estilo articulo o blog.
- Capacidad de continuacion de texto (el modelo base esta disenado para ello).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; las capacidades del modelo a este respecto son muy limitadas por su tamano.
- Capacidades multilingues: practicamente limitadas al ruso, con soporte basico de latin y terminos IT.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido de chatbots en ruso: el modelo puede gestionar conversaciones coloquiales de varios turnos con un coste computacional minimo, adecuado para demos y pruebas de concepto en entornos con GPU de gama baja.
- Generacion de respuestas en foros y comunidades: su entrenamiento en Habr, Pikabu y dialogos lo hace util para sugerir respuestas con tono informal y argot actual en plataformas rusas.
- Clasificacion y etiquetado ligero de texto ruso: al ser un modelo pequeno, puede adaptarse mediante fine-tuning a tareas de clasificacion de sentimiento o deteccion de toxicidad en corpus coloquiales.
- Generacion aumentada de datos sinteticos: util para crear ejemplos de dialogo o texto coloquial en ruso que alimenten pipelines de entrenamiento de modelos mayores.
- Educacion e investigacion: excelente banco de pruebas para estudiar la arquitectura RWKV-7, el entrenamiento en hardware de consumo (T4) y el efecto de tokenizadores especificos de dominio.
- Asistentes embebidos o de borde: con ~100M de parametros y cuantizacion Q8, puede desplegarse en dispositivos con recursos limitados para tareas de autocompletado o generacion corta en ruso.
- Filtrado y moderacion de contenido en ruso: su conocimiento del argot y del lenguaje coloquial permite detectar terminos y expresiones informales en moderacion de comunidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q8, aproximadamente 100-150 MB para los pesos, mas overhead de estado recurrente y activaciones; en FP16, en torno a 200-250 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo fue entrenado en Tesla T4 (16 GB) y el kernel esta adaptado a Turing (sm_75).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 16xx, RTX 20xx/30xx/40xx) e incluso en CPU, dado su reducido tamano.
- Opciones de despliegue: kernel CUDA rwkv7_clampw con PyTorch; RWKV-Runner; llama.cpp tras conversion a GGUF; otros motores compatibles con RWKV-7 x070.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, aunque no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniManjoro-100M-Instruct-Q8 | ~100M | 512 (entrenamiento); ilimitado teorico en inferencia | RWKV-7 (x070) | Apache 2.0 | Hugging Face |
| Modelos RWKV-7 oficiales (p. ej. variantes pequenas de BlinkDL) | variable (desde ~0,1B) | variable | RWKV-7 | variable | Hugging Face / GitHub |
| SLM rusos de ~100M (p. ej. variantes de la familia ruGPT/TinyLlama adaptadas) | ~100M-1B | 512-2048 | Transformer | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo base esta descrito como foundation model preentrenado; la variante Instruct anade ajuste, pero el autor advierte que se requiere SFT para uso conversacional pleno, por lo que la calidad de dialogo puede ser irregular.
- Alta propension a alucinaciones en fechas, hechos poco frecuentes y calculos matematicos, debido a su reducido tamano (~100M de parametros).
- Puede reproducir lenguaje coloquial, ironia, sarcasmo o formulaciones bruscas heredadas de fuentes como Pikabu y dialogos informales; riesgo de toxicidad en salidas.
- Contexto de entrenamiento corto (512 tokens); aunque el estado recurrente permita tecnicamente contextos largos en inferencia, la calidad mas alla de esa ventana no esta garantizada.
- Soporte multilingue muy limitado: practicamente solo ruso; el uso en castellano u otros idiomas producira resultados pobres.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la procedencia de los datos del corpus OWLv1Set si se usa en produccion.
- Al ser un modelo de nicho con 0 descargas y 0 likes en el momento de la ficha, carece de validacion comunitaria y de ecosistema de herramientas probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SatoshiManjoro/MiniManjoro-100M-Instruct-Q8
- Modelo base: https://huggingface.co/SatoshiManjoro/MiniManjoro-100M-Instruct
- Dataset OWLv1Set: https://huggingface.co/datasets/SatoshiManjoro/OWLv1Set
- Repositorio de la arquitectura RWKV: https://github.com/BlinkDL/RWKV-LM
