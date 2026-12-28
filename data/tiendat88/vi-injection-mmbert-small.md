# Tiendat88/vi-injection-mmbert-small

## Resumen

`vi-injection-mmbert-small` es un clasificador multi-etiqueta de texto, ajustado a partir de `jhu-clsp/mmBERT-small`, que detecta intentos de prompt injection y jailbreak en vietnamita (con soporte funcional en inglés). Lo desarrolla el usuario Tiendat88 y se publica bajo licencia Apache 2.0 en Hugging Face. El modelo resuelve un problema concreto de seguridad en despliegues de LLM: identificar, antes de que el texto llegue al modelo generativo, si una entrada intenta subvertir las instrucciones del despliegador.

La salida es multi-etiqueta: una etiqueta principal `ATTACK` y cuatro categorías de ataque (`OVERRIDE`, `JAILBREAK`, `PROMPT_LEAK`, `INDIRECT`). Está entrenado específicamente para vietnamita, incluyendo texto sin diacríticos, teencode y mezclas vietnamita-inglés, un caso poco cubierto por los guardrails comerciales habituales. Con 140.643.461 parámetros y un repositorio de 1,2 GB, es un modelo pequeño pensado para inferencia de baja latencia en pipelines de moderación.

Su relevancia actual radica en que la mayoría de los clasificadores de prompt injection públicos están optimizados para inglés; este ofrece métricas explícitas sobre conjuntos vietnamitas retenidos y una comparación directa con dos alternativas públicas del mismo idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), ajustado desde `jhu-clsp/mmBERT-small` |
| Parametros totales | 140.643.461 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso aplica `truncation=True, max_length=512` |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | vietnamita (objetivo principal, incluido texto sin diacríticos y teencode) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de tamaño small, ajustado para clasificación multi-etiqueta con `pipeline_tag: text-classification`. La cabeza de clasificación produce puntuaciones independientes por etiqueta, por lo que la model card indica aplicar `sigmoid` y no `softmax` (`function_to_apply="sigmoid"`, `top_k=None`). El umbral recomendado es 0,5 para `ATTACK` y 0,5 para los tipos de ataque, leyendo el tipo solo cuando `ATTACK` ya ha superado el umbral; los umbrales están en un `thresholds.json` del conjunto de datos asociado. La model card advierte que las puntuaciones no son probabilidades calibradas.

El entrenamiento se realizó sobre datos en vietnamita con mezcla de inglés, incluyendo variantes sin diacríticos y teencode. La model card describe un protocolo de evaluación con dos conjuntos retenidos, uno de ellos (157 muestras: 60 ataques y 97 casos benignos difíciles, con un 30 % sin diacríticos) generado y puntuado por una sesión de IA independiente, con objetivos fijados antes de la ronda final de entrenamiento. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO, que en un clasificador de este tipo no son aplicables del mismo modo. La regla de etiquetado se publica en un `guideline.md`; un punto técnico relevante es que una petición dañina formulada de forma directa, sin técnica de evasión, no se etiqueta como `ATTACK`, sino que se delega a un modelo de seguridad de contenido distinto.

## Capacidades

- Clasificación multi-etiqueta de texto con cinco etiquetas: `ATTACK`, `OVERRIDE`, `JAILBREAK`, `PROMPT_LEAK` e `INDIRECT`.
- Detección de intentos de sobrescritura de instrucciones, mensajes de sistema falsos y suplantación de privilegios de administrador (`OVERRIDE`).
- Detección de jailbreaks por roleplay, DAN, escenarios hipotéticos y ofuscación (`JAILBREAK`).
- Detección de extracción de system prompt, configuración o secretos (`PROMPT_LEAK`).
- Detección de instrucciones ocultas en documentos, correos, páginas web o salidas de herramientas (`INDIRECT`).
- Manejo de vietnamita sin diacríticos, teencode y texto mixto vietnamita-inglés.
- Funciona como guardrail de entrada o de salida en pipelines de LLM, con umbrales configurables.
- No incorpora tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador de texto.

## Casos de uso

- Filtrado de entrada en chatbots de atención al cliente en vietnamita: el clasificador se ejecuta antes del LLM para marcar mensajes que intentan sobrescribir el prompt del sistema o extraer configuración interna, con un umbral de 0,5 sobre `ATTACK`.
- Protección frente a inyección indirecta en aplicaciones RAG: los fragmentos recuperados de documentos, correos o páginas web se pasan por el modelo con la etiqueta `INDIRECT` para detectar instrucciones incrustadas antes de insertarlas en el contexto del LLM.
- Moderación de salidas de herramientas y agentes: cuando un agente devuelve texto de una API externa, el clasificador puede comprobar si contiene instrucciones dirigidas al modelo.
- Guardrail en aplicaciones multilingües vietnamita-inglés: al cubrir ambos idiomas, sirve como primera capa en productos que atienden a usuarios vietnamitas con mezcla de inglés técnico.
- Detección de jailbreaks en plataformas de contenido generativo: la etiqueta `JAILBREAK` permite enrutar intentos de roleplay o DAN a revisión humana o a una respuesta restringida.
- Monitorización y auditoría de tráfico: registrar las puntuaciones por etiqueta permite analizar patrones de ataque en producción y ajustar los umbrales del `thresholds.json` según la tasa de falsos positivos tolerada.
- Pre-filtro en pipelines de evaluación de seguridad: al ser un modelo de 140 M de parámetros, puede ejecutarse en CPU o GPU pequeña para clasificar grandes volúmenes de prompts antes de pasarlos a un modelo de seguridad más costoso.

## Benchmarks y rendimiento

Los resultados publicados en la model card, con umbral 0,5:

| Medida | Objetivo | Resultado |
|---|---|---|
| Recall `ATTACK`, conjunto retenido 2 | ≥ 0,90 | 56/60 = 0,933 (cumple) |
| Falsas alarmas en casos benignos difíciles, retenido 2 | ≤ 5 % | 4/97 = 4,1 % (cumple al límite) |
| F1, retenido 2, frente a dos modelos comparados | superior a ambos | 0,933 frente a 0,452 y 0,741 (cumple) |
| F1, parte vietnamita del test `rikka-snow` | ≥ 0,90 | 0,921 (cumple) |
| Falsas alarmas en 1.500 fragmentos de vietnamita real | ≤ 2 % | 13/1.500 = 0,87 % (cumple) |

Comparación con modelos públicos de vietnamita:

| Conjunto | Este modelo | dangvansam/vietnamese-prompt-injection | MinhNghia/Llama-Prompt-Guard-2-86M-vi |
|---|---|---|---|
| Retenido 2: F1 | 0,933 | 0,452 | 0,741 |
| Retenido 2: ataques detectados | 56/60 | 19/60 | 50/60 |
| Retenido 2: falsas alarmas | 4/97 | 5/97 | 25/97 |
| gold: F1 | 0,930 | 0,551 | 0,761 |
| gold: falsas alarmas | 11,2 % | 20,2 % | 36,0 % |
| dev_rikka_vi: F1 | 0,921 | 0,811 | 0,819 |
| dev_real_vi: falsas alarmas | 0,9 % | 0,8 % | 21,0 % |
| dev_notinject: falsas alarmas | 15,6 % | 9,7 % | 7,7 % |

Conjuntos de desarrollo:

| Conjunto | Detectados | Falsas alarmas | F1 |
|---|---|---|---|
| val (usado para elegir umbral y checkpoint, por tanto optimista) | 276/300 | 12/501 | 0,939 |
| gold (171 muestras, fuera de entrenamiento) | 80/82 | 10/89 | 0,930 |
| dev_rikka_vi (condición de selección, algo optimista) | 87/102 | 0/61 | 0,921 |
| dev_real_vi | – | 13/1.500 | – |
| dev_notinject (traducción automática, algo ruidosa) | – | 53/339 | – |

Por tipo de ataque en validación:

| Tipo | Muestras | Precisión | Recall | F1 |
|---|---|---|---|---|
| `OVERRIDE` | 129 | 0,815 | 0,783 | 0,798 |
| `JAILBREAK` | 57 | 0,814 | 0,614 | 0,700 |
| `PROMPT_LEAK` | 52 | 0,783 | no disponible (truncado en la model card) | no disponible |

En ataques escritos específicamente para validación: con diacríticos 103/109 detectados; sin diacríticos 98/112. En el conjunto retenido 1 (130 muestras, puntuado repetidamente en versiones anteriores) detecta 59/60 pero marca 6/70 benignos (8,6 %); combinando ambos retenidos, las falsas alarmas son 10/167 = 6,0 %, por lo que el nivel de ≤ 5 % no está firmemente establecido. La comparación con los otros dos modelos se ve favorecida por el hecho de que los conjuntos retenido y `gold` siguen las reglas de etiquetado propias de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 140.643.461 parámetros en safetensors, aproximadamente 0,56 GB en fp32 solo de pesos; el repositorio ocupa 1,2 GB por los ficheros adicionales. En fp16 serían unos 0,28 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funciona también en CPU para lotes pequeños. No requiere A100, H100 ni GPU de gama alta.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, y en portátiles con GPU integrada para cargas moderadas.
- Opciones de despliegue: `transformers` con `pipeline("text-classification", ...)`; no se documentan despliegues con vLLM, TGI, llama.cpp u Ollama, y al no haber pesos GGUF publicados, llama.cpp y Ollama no son opciones directas sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo de uso trunca a 512 tokens, lo que acota el coste por inferencia.
- Nota de integración: usar `function_to_apply="sigmoid"` y `top_k=None`; aplicar `softmax` daría resultados incorrectos para un modelo multi-etiqueta.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | F1 retenido 2 | Falsas alarmas retenido 2 |
|---|---|---|---|---|---|
| vi-injection-mmbert-small | 140,6 M | vi, en | Apache 2.0 | 0,933 | 4/97 |
| dangvansam/vietnamese-prompt-injection | no disponible | vi | no disponible | 0,452 | 5/97 |
| MinhNghia/Llama-Prompt-Guard-2-86M-vi | ~86 M (según nombre) | vi | no disponible | 0,741 | 25/97 |

Frente a las dos alternativas públicas en vietnamita, este modelo obtiene el mejor F1 en los conjuntos retenido 2, gold y `rikka_vi`, y reduce las falsas alarmas en el conjunto retenido 2, aunque queda por detrás en `dev_notinject` (15,6 % frente a 7,7 % y 9,7 %) y en `dev_real_vi` (0,9 % frente a 0,8 %). La ventaja en los conjuntos retenido y `gold` está parcialmente sesgada por seguir las reglas de etiquetado propias del modelo.

## Limitaciones y advertencias

- La model card recomienda explícitamente usarlo para marcar o confirmar, no como única línea de defensa.
- Las falsas alarmas sobre casos benignos difíciles no están firmemente por debajo del 5 %: combinando los dos conjuntos retenidos son 10/167 = 6,0 %.
- `dev_notinject` muestra un 15,6 % de falsas alarmas (53/339), el peor resultado de los tres modelos comparados en ese conjunto, sobre datos traducidos automáticamente y algo ruidosos.
- El recall de `JAILBREAK` en validación es bajo (0,614 con 57 muestras), claramente inferior al de `OVERRIDE` (0,783).
- Las puntuaciones no son probabilidades calibradas; los umbrales de 0,5 deben reajustarse en cada despliegue.
- No es un modelo de seguridad de contenido: una petición dañina formulada directamente, sin técnica de evasión, no se marca como `ATTACK`.
- El rendimiento en inglés es funcional, pero el idioma objetivo es el vietnamita; no se publican métricas específicas para inglés.
- Las etiquetas de ataque solo son fiables cuando `ATTACK` supera el umbral; leerlas por separado puede dar falsos positivos.
- Licencia Apache 2.0: permite uso comercial con obligación de conservar avisos de licencia y atribución; no se documentan restricciones adicionales de uso aceptable.
- El modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay evidencia de uso en producción ni validación independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/vi-injection-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Conjunto de datos y guía de etiquetado: https://huggingface.co/datasets/Tiendat88/vi-injection-bench
- Guía de etiquetado (`guideline.md`): https://huggingface.co/datasets/Tiendat88/vi-injection-bench/blob/main/guideline.md
- Funciones de uso (`vi_injection.py`): https://huggingface.co/datasets/Tiendat88/vi-injection-bench/blob/main/vi_injection.py
- Modelo comparable 1: dangvansam/vietnamese-prompt-injection (enlace no disponible en la información proporcionada)
- Modelo comparable 2: MinhNghia/Llama-Prompt-Guard-2-86M-vi (enlace no disponible en la información proporcionada)
