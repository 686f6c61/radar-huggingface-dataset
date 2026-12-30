# PollikLabs/PollikAI-1

## Resumen

PollikAI 1 es un modelo de lenguaje conversacional en inglés de 97.536.768 parámetros, entrenado desde inicialización aleatoria por Sylbobek en ProjectAfterday sobre una única GPU NVIDIA GeForce RTX 5060. Emplea una arquitectura Transformer decoder-only con 12 capas, 12 cabezas de atención, anchura oculta de 768, FFN de dos proyecciones con GELU, RMSNorm y RoPE, con un vocabulario BPE de 16.384 tokens y una longitud de contexto de 1.024 tokens.

El checkpoint publicado corresponde a "Chat V3 Full", resultado de 5.000 pares de preferencia en el paso 157 de DPO. El autor lo presenta como un experimento local para conversación en inglés, instrucciones cortas y completado de texto, con expectativas explícitamente limitadas: el propio modelo puede olvidar detalles previos, confundir personas, repetirse y dar respuestas seguras pero incorrectas en hechos o aritmética.

Es relevante ahora como ejemplo de entrenamiento completo de un LM pequeño con presupuesto de una GPU de consumo y como referencia para evaluar cuánto rendimiento se obtiene con ~7.500 millones de tokens de entrenamiento principal frente a alternativas como GPT-2 Small, Pythia-70M o SmolLM2-135M-Instruct.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 12 capas, 12 cabezas de atención; anchura oculta 768, intermedia 3.072; FFN de dos proyecciones lineales con GELU; RMSNorm y RoPE |
| Parámetros totales | 97.536.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (secuencia completa, incluida la respuesta) |
| Tipos de cuantización | FP32 en los pesos publicados; el demo web usa pesos INT8 (aproximadamente 98 MB) con GELU aproximada |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors FP32 con clase de modelo personalizada (`custom_code`, `modeling_pollik.py`) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 12 capas con 12 cabezas de atención, anchura oculta de 768 y capa feed-forward de 3.072 con dos proyecciones lineales y activación GELU. Usa RMSNorm y codificación posicional rotatoria (RoPE), con pesos de entrada y salida atados y un vocabulario de 16.384 tokens BPE. La plantilla de chat sigue el formato `<user>mensaje<assistant>respuesta<eos>` sin token BOS inicial y admite mensajes alternos de usuario y asistente. No existe un modo de razonamiento separado en estos pesos.

El pipeline de entrenamiento principal cubrió aproximadamente 7.500 millones de tokens en inglés repartidos entre preentrenamiento, razonamiento, conocimiento, diálogo y ajuste supervisado, excluyendo datos de replay y adaptaciones posteriores. Las etapas posteriores incluyeron un piloto de corrección con Qwen3-4B y claves de respuesta; el checkpoint V3 parte de ese modelo destilado y se entrenó con 15.000 ejemplos supervisados en inglés (el texto de la model card queda cortado en ese punto). El ajuste final con DPO utilizó 5.000 pares de preferencia, y el checkpoint publicado corresponde al paso 157.

## Capacidades

- Generación de texto en inglés y completado de texto.
- Conversación multi-turno corta mediante plantilla de chat con roles de usuario y asistente.
- Seguimiento de instrucciones breves y respuestas a preguntas simples de conocimiento general (por ejemplo, capitales de países).
- Capacidad limitada de sentido común y razonamiento cotidiano, medida en tareas de selección de respuesta (HellaSwag, PIQA, Social IQa).
- Resolución de preguntas de ciencias elementales (SciQ) y de razonamiento escolar (ARC-Easy, ARC-Challenge) con precisión moderada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- No dispone de visión, audio, acceso a web, memoria persistente ni herramientas externas.
- Soporte multilingüe: únicamente inglés.

## Casos de uso

- Prototipado de chatbots locales: el modelo cabe en una GPU de consumo y permite iterar sobre plantillas de chat y prompts sin coste de API, adecuado para pruebas de concepto en inglés.
- Evaluación comparativa de modelos pequeños: su conjunto de benchmarks públicos (38.388 preguntas de opción múltiple) sirve como línea base reproducible frente a GPT-2 Small, Pythia-70M y SmolLM2-135M-Instruct.
- Demos educativas en navegador: el espacio de Hugging Face descarga unos 98 MB de pesos INT8 y ejecuta la inferencia localmente con WebAssembly, útil para ilustrar el funcionamiento de un LM sin backend.
- Generación de texto corto y completado en aplicaciones de prueba: con 1.024 tokens de contexto es viable para sugerencias de una o dos frases, etiquetado breve o continuaciones de texto en entornos de desarrollo.
- Investigación sobre DPO en modelos diminutos: el checkpoint con 5.000 pares de preferencia y paso 157 documentado permite estudiar el efecto del ajuste por preferencias con recursos mínimos.
- Ejercicio de extremo a extremo de entrenamiento: sirve como referencia de pipeline completo (preentrenamiento, SFT, destilación con Qwen3-4B y DPO) ejecutado en una sola RTX 5060.
- Pruebas de cuantización y despliegue en cliente: la variante INT8 con GELU aproximada permite medir diferencias de calidad frente a FP32 en un entorno de inferencia ligero.

## Benchmarks y rendimiento

Evaluación local zero-shot sobre 38.388 preguntas en inglés; las puntuaciones son porcentajes y la media macro pondera las siete tareas por igual.

| Benchmark | Métrica | Preguntas | PollikAI 1 | GPT-2 Small | Pythia-70M |
|:---|:---|---:|---:|---:|---:|
| HellaSwag | `acc_norm` | 10.042 | 32,20 | 31,14 | 27,38 |
| PIQA | `acc` | 1.838 | 62,84 | 62,89 | 59,85 |
| ARC-Easy | `acc` | 2.376 | 44,87 | 43,81 | 37,54 |
| ARC-Challenge | `acc_norm` | 1.172 | 25,60 | 22,70 | 21,84 |
| SciQ | `acc` | 1.000 | 74,70 | 75,20 | 64,00 |
| Social IQa | `acc` | 1.954 | 38,54 | 36,64 | 35,47 |
| SWAG | `acc_norm` | 20.006 | 49,77 | 53,78 | 43,02 |
| Media macro |  |  | 46,93 | 46,60 | 41,30 |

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

Según el autor, PollikAI 1 supera a GPT-2 Small en 4 de 7 tareas, con una diferencia de media macro de +0,33 puntos porcentuales (intervalo de confianza aproximado del 95 % por pares: -0,41 a +1,08, que incluye el cero) y supera a Pythia-70M en las siete tareas. El modelo tiene aproximadamente un 21,6 % menos de parámetros que GPT-2 Small. SmolLM2-135M-Instruct obtiene mejores resultados en seis tareas y en la media macro; PollikAI 1 solo gana en Social IQa. Estas puntuaciones miden selección de respuesta y no establecen qué modelo es mejor en conversación.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,4 GB en FP32 (97,5 M de parámetros); la inferencia en FP32 requiere aproximadamente 0,5-1 GB incluyendo caché KV para 1.024 tokens, y en INT8 alrededor de 0,1-0,2 GB para los pesos.
- GPU recomendadas: el autor entrenó el modelo en una NVIDIA GeForce RTX 5060; para inferencia basta cualquier GPU con 1 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3090, RTX 4090, RTX 5060 y modelos inferiores) e incluso en CPU; también se ejecuta en navegador mediante WebAssembly con pesos INT8.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y el directorio local con la clase personalizada `modeling_pollik.py` (requiere revisar el código antes de cargarlo); el repositorio incluye `example.py`, `start.bat` y `requirements.txt` para ejecución local sin conexión; despliegue en navegador vía espacio de Hugging Face con WebAssembly. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media macro (7 tareas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PollikAI 1 | 97,5 M | 1.024 | 46,93 | MIT | Hugging Face (custom_code) |
| GPT-2 Small | ~124 M | 1.024 | 46,60 | MIT | Hugging Face |
| Pythia-70M | 70 M | 2.048 | 41,30 | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135 M | no disponible en la información | 52,70 | Apache 2.0 | Hugging Face |

PollikAI 1 compite con GPT-2 Small en media macro con un 21,6 % menos de parámetros, supera a Pythia-70M en las siete tareas y queda por detrás de SmolLM2-135M-Instruct en seis de siete. La comparación se basa únicamente en selección de respuesta zero-shot; no hay datos comparativos de conversación.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede olvidar detalles anteriores, confundir personas, repetirse y ofrecer respuestas seguras pero incorrectas en hechos o aritmética; no debe usarse para decisiones importantes.
- Riesgo de alucinación alto dado el tamaño (97,5 M) y el volumen de entrenamiento (aproximadamente 7.500 millones de tokens).
- Contexto muy limitado de 1.024 tokens, que debe incluir la respuesta completa; las conversaciones se truncan pronto.
- Sin acceso a web, memoria persistente ni herramientas externas; no hay soporte de tool calling ni de agentes.
- Monolingüe en inglés: no hay soporte documentado de español ni de otros idiomas.
- Inexistencia de modo de razonamiento separado en estos pesos.
- La carga requiere `custom_code` y revisar `modeling_pollik.py` antes de ejecutarlo, lo que implica un análisis de seguridad adicional en producción.
- La cuantización INT8 del demo web y la GELU aproximada pueden alterar las salidas respecto a FP32.
- Licencia MIT: permite uso comercial sin restricciones de atribución especiales, pero no exime de las limitaciones de calidad anteriores.
- Entrenado en una sola RTX 5060, por lo que los datos y el proceso no siguen los estándares de modelos a gran escala; no se documenta filtrado de sesgos ni evaluación de seguridad.
- No se dispone de datos de benchmarks conversacionales ni de evaluación humana; las cifras publicadas miden solo selección de respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PollikLabs/PollikAI-1
- Ficheros del modelo (referencia citada en la model card): https://huggingface.co/ProjectAfterday/PollikAI-1/tree/main
- Demo de chat en el navegador: https://huggingface.co/spaces/ProjectAfterday/PollikAI-1-Chat
- Repositorio del autor en la model card: https://huggingface.co/ProjectAfterday/PollikAI-1
- No se han encontrado papers, blogs ni repositorios adicionales en la información proporcionada.
