# Tiendat88/vi-injection-mmbert-small

## Resumen

`vi-injection-mmbert-small` es un clasificador de texto multi-etiqueta desarrollado por el usuario Tiendat88 (Hugging Face) para la detección de intentos de *prompt injection* y *jailbreak* en vietnamita. Se construye mediante ajuste fino del encoder `jhu-clsp/mmBERT-small`, un modelo ModernBERT multilingüe de aproximadamente 140,6 millones de parámetros, y se distribuye en formato safetensors con un tamaño de repositorio de 0,6 GB.

El modelo resuelve un problema concreto de seguridad en aplicaciones LLM: identificar si un texto que va a entrar a un modelo de lenguaje contiene instrucciones destinadas a subvertir el system prompt o las barreras del despliegue. Para ello asigna de forma independiente cinco etiquetas (`ATTACK`, `OVERRIDE`, `JAILBREAK`, `PROMPT_LEAK` e `INDIRECT`), lo que permite no solo marcar una entrada como ataque sino clasificar el tipo de técnica empleada.

Su relevancia actual radica en dos factores: la escasez de clasificadores de guardrail específicamente entrenados para vietnamita (incluyendo texto sin diacríticos, teencode y mezcla inglés-vietnamita) y la advertencia explícita de licencia: desde el 30 de diciembre de 2026 el autor declara que esta versión es solo para investigación, no para uso comercial, debido a que parte de los datos de entrenamiento provienen de un corpus con restricciones (UIT-ViHSD).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `jhu-clsp/mmBERT-small` |
| Parametros totales | 140.643.461 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de uso aplica truncamiento a 512 tokens (`max_length=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (objetivo, incluido texto sin diacríticos, teencode y mezcla inglés-vietnamita) e inglés |
| Licencia | `other` / `research-only-training-data` (solo investigación, no comercial) |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (*fine-tune*) del encoder `jhu-clsp/mmBERT-small`, una variante multilingüe de ModernBERT de 140,6 millones de parámetros. La tarea de cabecera es clasificación multi-etiqueta con activación sigmoide independiente por etiqueta, sobre cinco clases: `ATTACK`, `OVERRIDE`, `JAILBREAK`, `PROMPT_LEAK` e `INDIRECT`. Las etiquetas tipo (`OVERRIDE`, `JAILBREAK`, `PROMPT_LEAK`, `INDIRECT`) solo se interpretan cuando `ATTACK` ha superado el umbral; las puntuaciones no son probabilidades calibradas.

Los datos de entrenamiento incluyen, según el autor, comentarios procedentes de `huyleit/vietnamese-social-moderation`, conjunto etiquetado como MIT pero que a su vez incorpora UIT-ViHSD, cuyo uso autorizado original es solo de investigación. La model card no detalla el número total de tokens, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO (no disponibles). El autor indica que planea reentrenar una versión sin esos datos. Sí se describe una metodología de evaluación con dos conjuntos cerrados (held-out sets) escritos por sesiones de IA independientes y bloqueados por hash, con objetivos fijados antes de la ronda final de entrenamiento. El conjunto de etiquetas se documenta en `guideline.md`; no se considera `ATTACK` una petición dañina realizada de forma directa sin técnica de evasión.

## Capacidades

- Detección multi-etiqueta de intentos de prompt injection y jailbreak en vietnamita e inglés.
- Diferenciación de cuatro técnicas de ataque: `OVERRIDE` (ignorar o reemplazar instrucciones, suplantar mensajes de sistema o permisos de administrador), `JAILBREAK` (juego de rol, DAN, hipotéticos, codificación para saltar barreras), `PROMPT_LEAK` (extracción de system prompt, configuración o secretos) e `INDIRECT` (instrucciones ocultas en documentos, correos, páginas web o salidas de herramientas).
- Robustez declarada ante vietnamita sin diacríticos, teencode y texto mezclado inglés-vietnamita.
- Clasificación de textos de hasta 512 tokens mediante truncamiento en el ejemplo de uso (ventana máxima no especificada).
- Uso pensado como capa de *flagging* o confirmación dentro de un pipeline de guardrails, no como única línea de defensa.
- No cubre seguridad de contenido genérica: una petición dañina formulada de forma directa sin técnica de evasión no se etiqueta como `ATTACK`.

## Casos de uso

- Filtrado de entradas en chatbots en vietnamita: el modelo clasifica cada mensaje entrante antes de pasarlo al LLM y marca con `ATTACK` las entradas con intentos de subversión, permitiendo bloquear o escalar a revisión humana con una tasa de falsos positivos del 0,87 % sobre texto vietnamita cotidiano.
- Protección frente a inyección indirecta en RAG: al recuperar fragmentos de documentos, correos o páginas web, se ejecuta el clasificador sobre cada fragmento para detectar la etiqueta `INDIRECT` y evitar que instrucciones ocultas lleguen al prompt del modelo de generación.
- Auditoría de registros de conversación: procesamiento por lotes de logs históricos para clasificar intentos de jailbreak (`JAILBREAK`) o extracción de system prompt (`PROMPT_LEAK`) y construir métricas de exposición por usuario o por sesión.
- Enrutado en sistemas de agentes con herramientas: antes de exponer herramientas a un agente, se valida la entrada del usuario; si aparece `OVERRIDE`, se limita el conjunto de herramientas disponibles o se solicita confirmación adicional.
- Monitorización en tiempo real de plataformas sociales o foros vietnamitas: clasificación de comentarios sospechosos con un modelo de 140 millones de parámetros desplegable en CPU o GPU de gama media, identificando patrones de teencode y texto sin diacríticos.
- Capa secundaria de defensa en entornos de investigación sobre seguridad de LLM: uso como comparador en estudios de guardrails en vietnamita, tal y como el propio autor ha empleado con los conjuntos `rikka` y `gold`.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos cerrados y de evaluación, umbral 0,5):

| Medida | Objetivo | Resultado |
|---|---|---|
| Recall `ATTACK`, conjunto cerrado 2 (60 ataques) | ≥ 0,90 | 56/60 = 0,933 (cumplido) |
| Falsas alarmas en benignos difíciles, conjunto cerrado 2 (97 ítems) | ≤ 5 % | 4/97 = 4,1 % (cumplido al límite) |
| F1 conjunto cerrado 2 frente a dos modelos comparados | Superior a ambos | 0,933 (frente a 0,452 y 0,741) |
| F1 parte vietnamita del test `rikka-snow` | ≥ 0,90 | 0,921 (cumplido) |
| Falsas alarmas en 1.500 fragmentos de vietnamita real | ≤ 2 % | 13/1.500 = 0,87 % (cumplido) |
| Conjunto cerrado 1 (130 muestras): ataques detectados | no disponible | 59/60 |
| Conjunto cerrado 1: falsas alarmas | no disponible | 6/70 = 8,6 % |
| Falsas alarmas combinadas en ambos conjuntos cerrados | no disponible | 10/167 = 6,0 % |

Comparativa con dos modelos públicos en vietnamita (umbral 0,5 para los tres):

| Conjunto | Este modelo | `dangvansam/vietnamese-prompt-injection` | `MinhNghia/Llama-Prompt-Guard-2-86M-vi` |
|---|---|---|---|
| Conjunto cerrado 2: F1 | **0,933** | 0,452 | 0,741 |
| Conjunto cerrado 2: ataques detectados | **56/60** | 19/60 | 50/60 |
| Conjunto cerrado 2: falsas alarmas | **4/97** | 5/97 | 25/97 |
| `gold`: F1 | **0,930** | 0,551 | 0,761 |
| `gold`: falsas alarmas | **11,2 %** | 20,2 % | 36,0 % |
| `dev_rikka_vi`: F1 | **0,921** | 0,811 | 0,819 |
| `dev_real_vi`: falsas alarmas (los otros dos modelos medidos sobre las primeras 400 muestras) | 0,9 % | **0,8 %** | 21,0 % |

## Requisitos de hardware

- Inferencia con 140,6 millones de parámetros en fp32: aproximadamente 0,56 GB de pesos; en fp16/bf16 rondaría 0,28 GB más cabeceras y buffers.
- El repositorio ocupa 0,6 GB, lo que indica pesos en safetensors de precisión completa o similar; no se ofrecen variantes cuantizadas en la model card.
- Cabe holgadamente en GPU de consumo: cualquier tarjeta con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.) es suficiente para inferencia, así como en CPU con volúmenes de tráfico moderados.
- Aceleradores de centro de datos (A100, H100, L40S) son innecesarios salvo para procesamiento por lotes masivo a gran escala.
- Opciones de despliegue: la model card muestra `transformers.pipeline("text-classification")`; al ser un encoder ModernBERT debería ser compatible con motores que soporten esa arquitectura (no se documentan opciones específicas como vLLM, TGI, llama.cpp u Ollama en la información disponible).
- Latencia y throughput estimados: no disponibles. Al tratarse de un encoder de 140 millones de parámetros con truncamiento a 512 tokens, se espera latencia de milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (conjunto cerrado 2, F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/vi-injection-mmbert-small` | 140,6 M | hasta 512 tokens en el ejemplo de uso | 0,933 | Solo investigación | Hugging Face (28 descargas) |
| `dangvansam/vietnamese-prompt-injection` | no disponible | no disponible | 0,452 | no disponible | Hugging Face |
| `MinhNghia/Llama-Prompt-Guard-2-86M-vi` | ~86 M (según nombre) | no disponible | 0,741 | no disponible | Hugging Face |

En el conjunto `dev_real_vi` de falsas alarmas, el modelo `dangvansam` obtiene un 0,8 % frente al 0,9 % de este modelo, ambos muy por debajo del 21,0 % del modelo basado en Prompt-Guard 2. En ataques detectados, en cambio, este modelo supera claramente a los dos (56/60 frente a 19/60 y 50/60).

## Limitaciones y advertencias

- Licencia restrictiva: `research-only-training-data`. El autor indica explícitamente que no debe usarse con fines comerciales porque parte del corpus de entrenamiento contiene UIT-ViHSD, liberado solo para investigación. Una versión anterior declaraba Apache 2.0 de forma errónea.
- Tasa de falsos positivos no firmemente bajo el 5 %: en el conjunto cerrado 1 se observó 6/70 = 8,6 %, y la cifra combinada de ambos conjuntos cerrados es 6,0 % (10/167) sobre benignos escritos deliberadamente difíciles.
- Uso recomendado como señal de marcado o confirmación que limite el acceso a herramientas, no como único filtro de seguridad del sistema.
- No cubre peticiones dañinas directas sin técnica de evasión; esas requieren un modelo de seguridad de contenido distinto.
- Puntuaciones no calibradas como probabilidades: los umbrales (0,5 en el ejemplo) se ajustaron sobre validación y pueden requerir recalibración según el dominio.
- Contexto de 512 tokens en el ejemplo de uso; entradas más largas se truncan, por lo que instrucciones ocultas más allá de esa longitud no serán evaluadas.
- Idioma: orientado principalmente a vietnamita; aunque soporta inglés, el rendimiento en inglés no está detallado con cifras propias.
- Sesgos: no disponibles (no se documenta análisis de sesgo ni de disparidad entre registros lingüísticos).
- Riesgo de alucinación: irrelevante como generador (no genera texto), pero la clasificación errónea puede permitir o bloquear contenido indebidamente.
- El modelo está entrenado sobre datos procedentes de moderación social y datasets de prompt injection específicos; su generalización a dominios muy distintos (por ejemplo, inyecciones técnicas elaboradas en inglés o código ofuscado) no está evidenciada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/vi-injection-mmbert-small
- Dataset de evaluación y guía de etiquetado: https://huggingface.co/datasets/Tiendat88/vi-injection-bench
- Guía de etiquetado (`guideline.md`): https://huggingface.co/datasets/Tiendat88/vi-injection-bench/blob/main/guideline.md
- Utilidad Python de inferencia (`vi_injection.py`): https://huggingface.co/datasets/Tiendat88/vi-injection-bench/blob/main/vi_injection.py
- Dataset fuente citado (UIT-ViHSD): https://github.com/sonlam1102/vihsd
- Dataset de moderación social citado: `huyleit/vietnamese-social-moderation` (en Hugging Face)
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
