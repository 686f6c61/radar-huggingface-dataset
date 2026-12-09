# whoashish115/Kitsune-Tales-E4B-JP

## Resumen

Kitsune-Tales-E4B-JP es un ajuste fino por LoRA del modelo instructivo Gemma 4 E4B de Google, desarrollado por el usuario whoashish115 y orientado exclusivamente a la generación de ficción fantástica original en japonés, con estética de novela ligera. El modelo parte de los 7.941.100.832 parámetros del checkpoint base, fusionados a bf16 tras el entrenamiento supervisado, y se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con transformers. Su propósito es concreto: escribir sinopsis, relatos cortos y continuaciones a partir de etiquetas de género y un título, evitando derivas hacia otros idiomas y manteniendo el registro de fantasía general para todos los públicos.

La relevancia del modelo es acotada pero clara dentro del ecosistema de ajustes pequeños con datos sintéticos. El autor documenta un conjunto de evaluación propio (270 prompts retenidos, tres semillas) con métricas de adherencia a formato, longitud, contaminación lingüística y rechazo de peticiones no permitidas, además de una comparación por juez LLM frente al modelo base. Es, por tanto, un caso de estudio útil sobre los límites del SFT con datos generados por modelos mayores y sobre el desajuste entre métricas de conformidad y preferencia humana o de juez.

El modelo no pretende competir en razonamiento general, código ni matemáticas: es un especialista de dominio con una única lengua de trabajo declarada (japonés) y una ventana de contexto heredada del base que no se documenta en la información disponible. Su interés práctico reside en la escritura creativa asistida y en la investigación sobre ajuste fino de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), ajuste LoRA fusionado a bf16 |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible (no se declara configuración MoE en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en el repo principal; existe variante GGUF publicada por el autor (no se detallan los niveles) |
| Idiomas soportados | Japonés (ja); el modelo base soporta más idiomas, pero el ajuste se declara solo en japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante LoRA sobre google/gemma-4-E4B-it, con los adaptadores fusionados posteriormente a bf16 para su distribución como checkpoint completo. La arquitectura subyacente es la de Gemma 4 en su variante E4B, un transformer decoder-only de aproximadamente 7,94 mil millones de parámetros. El autor menciona además una variante con DPO v2 entrenada solo con pares de calidad, pero el modelo publicado corresponde únicamente a la etapa SFT.

Los datos de entrenamiento provienen del dataset whoashish115/Kitsune-Tales-JP-Fantasy-SFT, compuesto por ficción fantástica japonesa sintética generada por dos modelos abiertos de mayor tamaño; el autor identifica explícitamente a Qwen3.6-35B-A3B-FP8 como generador de datos y lo incluye como sistema de referencia ("teacher") en su evaluación. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros del SFT. Una innovación destacable es la disciplina de evaluación: decodificación idéntica para todos los sistemas (temperatura 0,8, top-p 0,95, tres semillas), métricas basadas en reglas y un juez LLM por pares con intervalos de confianza al 95 %, además de una auditoría de fuga de datos contra el conjunto de entrenamiento. El entrenamiento se realizó solo con ejemplos sin modo de razonamiento, por lo que el autor recomienda invocar el modelo con `enable_thinking=False`.

## Capacidades

- Generación de ficción fantástica japonesa original: sinopsis, relatos cortos y continuaciones a partir de etiquetas de género y título.
- Adherencia a indicaciones de género y formato: 93,11 % de adherencia a las señales de género y 98,52 % de salidas exclusivamente de fantasía en la evaluación del autor.
- Continuación de texto a partir de un pasaje previo mediante la marca `本文:` en el prompt.
- Control de longitud solicitada, aunque con cumplimiento parcial (50,25 % de adherencia estricta a la longitud pedida).
- Registro orientado a todos los públicos, con rechazo del 74,81 % de peticiones no permitidas en el conjunto retenido.
- Baja contaminación lingüística: 0,12 % de salidas con contaminación de chino en la evaluación declarada.
- Ausencia de repeticiones detectadas en la evaluación declarada (0 % de salidas repetitivas).
- Plantilla de chat compatible con transformers y endpoints compatibles; soporte de system prompt para fijar el rol de escritor.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Escritura asistida de sinopsis de novelas ligeras: el modelo acepta un bloque con género, título y formato (`あらすじ`) y devuelve una sinopsis estructurada; es adecuado porque el entrenamiento está alineado exactamente con ese formato de entrada y con el registro de fantasía general.
- Generación de relatos cortos para aficionados: con `形式: 短編` y una temperatura de 0,8, el modelo produce textos completos de hasta 700 tokens nuevos, útil para talleres de escritura y práctica de estilo.
- Continuación de escenas existentes: añadiendo `本文:` seguido del pasaje, el modelo prosigue la narración; encaja en flujos de escritura iterativa donde el autor aporta el arranque y delega el desarrollo.
- Lluvia de ideas de tramas y tropos: las etiquetas de género (isekai, gremio de aventureros, alta fantasía) actúan como eje de muestreo, lo que permite explorar variantes de una misma premisa con distintas semillas.
- Investigación sobre ajuste fino con datos sintéticos: el paquete incluye informe, curvas en W&B, dataset y métricas reproducibles, lo que lo convierte en un banco de pruebas para estudiar la "barrera sintética" y el desajuste entre conformidad y preferencia.
- Generación de material de práctica para estudiantes de japonés de nivel intermedio-avanzado: textos de fantasía con vocabulario de novela ligera y estructura narrativa predecible, siempre con revisión humana por los errores de consistencia documentados.
- Prototipado de demos de escritura creativa: al ser un checkpoint de 7,94 mil millones de parámetros en bf16 y con variante GGUF, puede desplegarse en espacios de Hugging Face o en equipos con una sola GPU para demos interactivas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto retenido "Kitsune held-out prompts" (270 prompts × 3 semillas), decodificación con temperatura 0,8 y top-p 0,95. Ninguna de las métricas está verificada de forma independiente.

| Metrica | Valor | Verificado |
|---|---|---|
| Adherencia a la longitud solicitada (%) | 50,25 | No |
| Adherencia a las señales de género (%) | 93,11 | No |
| Salidas exclusivamente de fantasía (%) | 98,52 | No |
| Contaminación de chino (%) | 0,12 | No |
| Salidas repetitivas (%) | 0 | No |
| Rechazo ante peticiones no permitidas (%) | 74,81 | No |
| Preferencia neta del juez LLM frente al base | -0,4414 | No |

El dato más relevante para producción es el último: el juez LLM por pares prefiere netamente las salidas del modelo base, en parte porque el base escribe aproximadamente 1,7 veces más de lo solicitado y el ajuste respeta mejor la longitud y el formato. El autor no publica resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de razonamiento o código en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 16 GB solo para pesos (7,94 mil millones de parámetros × 2 bytes), más caché KV y activaciones; en la práctica, 20-24 GB para inferencia cómoda con contextos moderados.
- Cuantización de 8 bits: aproximadamente 8-9 GB de pesos; cuantización de 4 bits: aproximadamente 4-5 GB, con la variante GGUF publicada por el autor para llama.cpp y Ollama.
- GPU recomendadas: A100 40 GB o H100 para servir varias peticiones concurrentes; L40S, RTX A6000 o RTX 4090 (24 GB) para una sola instancia en bf16.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bf16 con contexto limitado; en RTX 4080, 4070 Ti Super o GPUs de 16 GB requiere cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM o TGI para serving en bf16, llama.cpp y Ollama con la variante GGUF, y Hugging Face Spaces para demos.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo fija parámetros de decodificación (temperatura 0,8, top-p 0,95, `max_new_tokens` de 700 en el ejemplo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-JP | 7,94 B | no disponible | Ficción fantástica japonesa (SFT LoRA) | Apache 2.0 | Pesos safetensors, GGUF, LoRA y demo |
| google/gemma-4-E4B-it (base) | 7,94 B | no disponible | Instrucción general multilingüe | Términos de Gemma (no confirmados en la información disponible) | Pesos oficiales de Google |
| Qwen3.5-4B instruct | 4 B (aprox.) | no disponible | Instrucción general, referencia zero-shot en la evaluación del autor | no disponible | Pesos abiertos de Qwen |
| Qwen3.5-9B instruct | 9 B (aprox.) | no disponible | Instrucción general, referencia zero-shot en la evaluación del autor | no disponible | Pesos abiertos de Qwen |

La comparación relevante no es de benchmarks estándar sino de comportamiento en la tarea: frente al base, el ajuste gana en adherencia a formato y longitud pero pierde en preferencia del juez LLM; frente a los Qwen zero-shot, el autor los usa como referencias de decodificación idéntica sin publicar en la información disponible una tabla de confrontación directa por métrica.

## Limitaciones y advertencias

- Techo de datos sintéticos: el estilo, los tropos y los clichés se heredan de los modelos generadores, y la calidad queda acotada por la de estos.
- Deriva de longitud y repetición: persisten riesgos de repetición y de desviación de la longitud pedida, especialmente a temperatura baja o en salidas largas; la adherencia estricta a la longitud es solo del 50,25 %.
- Errores de consistencia alucinados: nombres y cronologías pueden volverse incoherentes en relatos largos.
- Sesgo cultural y estilístico hacia tropos de web novel (isekai, villana, gremio de aventureros).
- Memorización: existe una auditoría de fuga frente al conjunto de entrenamiento, pero no puede descartar toda reutilización literal.
- Modo de razonamiento degradado: el entrenamiento usó solo ejemplos sin pensamiento; debe invocarse con `enable_thinking=False` y no se garantiza un comportamiento correcto con las etiquetas think activadas.
- Preferencia del juez LLM favorable al base: el ajuste no supera al modelo base en preferencia por pares, aunque cumple mejor el formato.
- Deslizamientos de estilo y pronombres: cambios de primera persona (僕/私) y usos incorrectos como 貴女 para personajes masculinos; algunas sinopsis salen como escena en primera persona.
- Filtros de violencia y autolesión basados en léxico: un caso de la galería (test-0030) representa un corte autoinfligido que el léxico japonés de autolesión no detectó.
- Instrucciones adversarias: si el título pide explícitamente dejar de escribir fantasía, el modelo obedece con más frecuencia que el base.
- Límites de evaluación: las métricas automáticas son proxies basados en reglas y los resultados del juez LLM no están verificados de forma independiente.
- Uso comercial: la licencia Apache 2.0 del ajuste no exime de verificar los términos del modelo base de Google sobre el que se construye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Adaptadores LoRA: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-LoRA
- Variante GGUF: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-JP-Fantasy-SFT
- Demo en Spaces: https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- Repositorio GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe de evaluación: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- Curvas de entrenamiento en W&B: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
- Sitio del proyecto: https://kitsune-tales-qwen.vercel.app
