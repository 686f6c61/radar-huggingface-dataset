# ProjectAfterday/PollikAI-1

## Resumen

PollikAI 1 es un modelo de lenguaje conversacional en inglés de 97.536.768 parámetros, desarrollado por Sylbobek en ProjectAfterday. Se trata de un transformer decoder-only de 12 capas y 12 cabezas de atención, con anchura oculta de 768 y anchura intermedia de 3.072, entrenado desde inicialización aleatoria en una única GPU NVIDIA GeForce RTX 5060. La versión publicada corresponde al checkpoint Chat V3 Full, tras 5.000 pares de preferencia y 157 pasos de DPO.

El modelo está pensado para experimentación local en conversación en inglés, instrucciones cortas y completado de texto. Su ventana de contexto es de 1.024 tokens y utiliza un vocabulario BPE de 16.384 tokens con pesos de entrada y salida atados. La relevancia de esta ficha reside en que documenta un modelo pequeño entrenado íntegramente en hardware de consumo, con benchmarks públicos y comparaciones frente a GPT-2 Small, Pythia-70M y SmolLM2-135M-Instruct.

La licencia es MIT, lo que permite uso comercial y modificación, aunque el modelo se distribuye con una clase de modelo personalizada de Transformers que requiere `trust_remote_code` o revisión previa del código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 12 capas, 12 cabezas de atención |
| Parámetros totales | 97.536.768 |
| Parámetros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | FP32 en safetensors; demo web con pesos INT8 (aproximadamente 98 MB) y GELU aproximado |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | Safetensors FP32, clase de modelo personalizada de Transformers (`modeling_pollik.py`) |

Otras especificaciones relevantes: anchura oculta 768, anchura intermedia 3.072, red feed-forward con dos proyecciones lineales y GELU, normalización RMSNorm, codificación posicional RoPE y vocabulario BPE de 16.384 tokens con pesos atados.

## Arquitectura y entrenamiento

PollikAI 1 es un transformer decoder-only denso de 12 capas y 12 cabezas de atención, con dimensión oculta de 768 y dimensión intermedia de 3.072. Emplea RMSNorm, RoPE y una red feed-forward de dos proyecciones lineales con activación GELU. El vocabulario tiene 16.384 tokens BPE y los pesos de entrada y salida están atados. La ventana de contexto máxima es de 1.024 tokens, y la plantilla de chat sigue el formato `<user>mensaje<assistant>respuesta<eos>` sin token BOS inicial, admitiendo mensajes alternos de usuario y asistente. No existe un modo de razonamiento separado en estos pesos.

El entrenamiento principal cubrió aproximadamente 7.500 millones de tokens en inglés, repartidos entre preentrenamiento, razonamiento, conocimiento, diálogo y ajuste supervisado, excluyendo datos de replay y adaptaciones posteriores. Las etapas posteriores usaron un piloto de corrección con Qwen3-4B y claves de respuesta. La versión V3 partió de ese checkpoint destilado y empleó 15.000 ejemplos supervisados en inglés (el texto de la model card se corta en ese punto). La adaptación final se realizó con DPO sobre 5.000 pares de preferencia, alcanzando el paso 157. Todo el proceso se ejecutó en una única NVIDIA GeForce RTX 5060.

## Capacidades

- Generación de texto en inglés y conversación multi-turno dentro de una ventana de 1.024 tokens.
- Instrucciones cortas y completado de texto.
- Ajuste conversacional mediante DPO sobre pares de preferencia.
- Plantilla de chat con mensajes alternos de usuario y asistente.
- Ejecución local sin conexión tras la instalación de dependencias.
- Demo en navegador con cuantización INT8 y WebAssembly.
- No dispone de acceso a web, memoria persistente ni herramientas externas.
- No dispone de modo de razonamiento separado (sin etiquetas think).
- No se documentan capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Experimentación educativa con transformers: el modelo permite estudiar el ciclo completo de preentrenamiento, SFT y DPO en un tamaño de 97,5 millones de parámetros, ejecutable en una GPU de consumo.
- Chat local de propósito general en inglés: puede mantener conversaciones breves de preguntas y respuestas dentro de 1.024 tokens, como demuestra el ejemplo de la capital de Polonia en la model card.
- Completado de texto en inglés: adecuado para generar continuaciones cortas en herramientas de escritura o prototipos, siempre con revisión humana.
- Evaluación comparativa de modelos pequeños: sirve como referencia reproducible en benchmarks de opción múltiple (HellaSwag, PIQA, ARC, SciQ, Social IQa, SWAG) frente a GPT-2 Small o Pythia-70M.
- Base para ajuste fino con DPO: al incluir un checkpoint ya adaptado con 5.000 pares de preferencia y licencia MIT, puede reutilizarse como punto de partida para experimentos de alineación.
- Despliegue en navegador: la demo en Hugging Face Spaces con pesos INT8 de aproximadamente 98 MB permite probar el modelo en WebAssembly sin infraestructura GPU.
- Docencia y talleres de IA: el repositorio incluye scripts de ejemplo (`example.py`, `start.bat`) y requisitos para reproducir la inferencia en Python 3.11.

## Benchmarks y rendimiento

Evaluación local zero-shot con 38.388 preguntas de opción múltiple en inglés. Las puntuaciones son porcentajes; la media macro pondera las siete tareas por igual.

| Benchmark | Métrica | Preguntas | PollikAI 1 | GPT-2 Small | Pythia-70M |
|:---|:---|---:|---:|---:|---:|
| HellaSwag | acc_norm | 10.042 | 32,20 | 31,14 | 27,38 |
| PIQA | acc | 1.838 | 62,84 | 62,89 | 59,85 |
| ARC-Easy | acc | 2.376 | 44,87 | 43,81 | 37,54 |
| ARC-Challenge | acc_norm | 1.172 | 25,60 | 22,70 | 21,84 |
| SciQ | acc | 1.000 | 74,70 | 75,20 | 64,00 |
| Social IQa | acc | 1.954 | 38,54 | 36,64 | 35,47 |
| SWAG | acc_norm | 20.006 | 49,77 | 53,78 | 43,02 |
| Media macro | | | 46,93 | 46,60 | 41,30 |

PollikAI 1 supera a GPT-2 Small en 4 de 7 benchmarks, con una diferencia macro de +0,33 puntos porcentuales (intervalo de confianza aproximado del 95 %: -0,41 a +1,08; incluye cero). Tiene aproximadamente un 21,6 % menos de parámetros que GPT-2 Small y supera a Pythia-70M en las siete tareas.

Comparación adicional con SmolLM2-135M-Instruct:

| Benchmark | PollikAI 1 | SmolLM2-135M-Instruct |
|:---|---:|---:|
| HellaSwag | 32,20 | 42,90 |
| PIQA | 62,84 | 66,59 |
| ARC-Easy | 44,87 | 54,00 |
| ARC-Challenge | 25,60 | 27,73 |
| SciQ | 74,70 | 81,80 |
| Social IQa | 38,54 | 37,77 |
| SWAG | 49,77 | 58,10 |
| Media macro | 46,93 | 52,70 |

SmolLM2-135M-Instruct obtiene puntuaciones superiores en seis tareas y una media macro mayor; PollikAI 1 solo supera en Social IQa. La model card advierte de que estas métricas miden selección de respuestas y no establecen qué modelo es mejor en conversación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB de pesos (97,5 millones de parámetros × 4 bytes), más memoria para el contexto de 1.024 tokens.
- VRAM estimada en INT8: aproximadamente 98 MB de pesos, según la demo en navegador.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para FP32; el autor lo entrenó en una NVIDIA GeForce RTX 5060 y la demo usa WebAssembly en navegador.
- Caber en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia en FP32.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y clase personalizada (`modeling_pollik.py`), scripts incluidos `example.py` y `start.bat`, y demo en Hugging Face Spaces con WebAssembly e INT8. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado el formato safetensors y la clase personalizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media macro (7 tareas) | Licencia | Disponibilidad |
|:---|---:|---:|---:|:---|:---|
| PollikAI 1 | 97,5 M | 1.024 | 46,93 | MIT | Hugging Face, demo en navegador |
| GPT-2 Small | 124 M | 1.024 | 46,60 | MIT (según el repositorio original) | Hugging Face |
| Pythia-70M | 70 M | 2.048 (por defecto en la familia) | 41,30 | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135 M | no disponible en esta ficha | 52,70 | Apache 2.0 | Hugging Face |

PollikAI 1 se sitúa entre Pythia-70M y GPT-2 Small en media macro, con menos parámetros que GPT-2 Small y más que Pythia-70M. SmolLM2-135M-Instruct obtiene la mejor media macro del grupo. La comparativa se basa únicamente en las puntuaciones publicadas en la model card de PollikAI 1.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede olvidar detalles anteriores, confundir personas, repetirse y dar respuestas factuales o aritméticas incorrectas con seguridad.
- No tiene acceso a web, memoria persistente ni herramientas externas; no debe usarse para decisiones importantes.
- Ventana de contexto limitada a 1.024 tokens, que debe incluir toda la secuencia, incluidas las respuestas previas.
- Solo está entrenado y evaluado en inglés; no se documentan capacidades multilingües.
- La cuantización INT8 y el GELU aproximado de la demo web pueden alterar las salidas respecto a FP32.
- El repositorio requiere una clase de modelo personalizada (`modeling_pollik.py`); el autor recomienda revisar el código antes de cargarlo con `trust_remote_code`.
- Licencia MIT para pesos, pero el código personalizado debe revisarse y cumplir sus propios términos si los tuviera.
- Los resultados de benchmarks miden selección de respuestas en opción múltiple y la diferencia frente a GPT-2 Small no es estadísticamente significativa según el intervalo citado por el autor.
- Sin modo de razonamiento separado ni soporte documentado de tool calling o funciones.
- Uso en producción: no recomendado como sistema único de decisión sin supervisión humana, según las propias advertencias del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProjectAfterday/PollikAI-1
- Archivos del modelo: https://huggingface.co/ProjectAfterday/PollikAI-1/tree/main
- Demo en navegador (Space): https://huggingface.co/spaces/ProjectAfterday/PollikAI-1-Chat
- Sección de benchmarks: https://huggingface.co/ProjectAfterday/PollikAI-1#benchmarks
- Inicio rápido: https://huggingface.co/ProjectAfterday/PollikAI-1#quick-start
