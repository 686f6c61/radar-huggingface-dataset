# rafiki-ai-paneotech/codeswitch-token-language-id

## Resumen

`codeswitch-token-language-id` es un clasificador de tokens (token classification) desarrollado por Rafiki AI (PANEOTECH) que asigna una etiqueta de idioma a cada palabra de un mensaje corto escrito en el contexto de África Oriental, donde se mezclan kiswahili, sheng, inglés y francés en una misma frase. El modelo parte de `jhu-clsp/mmBERT-small` (MIT) y se ha afinado como token classifier, con unos 140,6 millones de parámetros y pesos en safetensors float32 (563 MB).

El problema que resuelve es distinto al de los identificadores a nivel de mensaje (como GlotLID): en lugar de decir qué idioma tiene un mensaje completo, indica qué palabra pertenece a qué idioma. Eso permite calcular la proporción de cada lengua, detectar si un mensaje es mixto, saber si hay sheng y decidir el idioma de respuesta (contando el sheng como kiswahili). Es relevante para atención al cliente por WhatsApp, pistas para reconocimiento de voz y pipelines de traducción en mercados multilingües de África Oriental.

Se publica como release de investigación, con licencia MIT, entrenamiento sobre datos sintéticos (2.400 mensajes generados por script) y una evaluación en conjuntos retenidos escritos por otro autor. El punto débil declarado por el propio autor es la etiqueta `sheng` (F1 0,69).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-small (encoder transformer) afinado como token classification |
| Parametros totales | 140.643.461 (~140 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto máximo del encoder; entrenado con máximo 96 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | sw (kiswahili), en, fr; etiqueta adicional `sheng` y `neutral` |
| Licencia | MIT (fine-tune y modelo base) |
| Formato de pesos | safetensors (float32, 563 MB; repo de 0,6 GB) |
| Modelo base | jhu-clsp/mmBERT-small (revisión `abc32620`) |
| Pipeline | token-classification |
| Etiquetas | sw, sheng, en, fr, neutral |
| Librería | transformers (requiere soporte ModernBERT, 4.48 o superior; entrenado con 5.19.0) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-small (familia de transformers con atención optimizada para secuencias largas) reentrenado como clasificador de tokens: la etiqueta de idioma se coloca en el primer sub-token de cada palabra. No es un modelo generativo ni un MoE; su salida es una distribución de probabilidad sobre cinco etiquetas por palabra.

El entrenamiento se hizo sobre 2.400 mensajes compuestos por un script con semilla (`code/make_lid_train.py`) a partir de plantillas escritas a mano en cuatro idiomas, frases nominales con code-switching, saludos, coletillas y valores neutros (nombres ficticios, importes, códigos, teléfonos). Los teléfonos e identificadores largos de las copias publicadas están enmascarados. Hiperparámetros: 4 épocas, AdamW, learning rate 5e-5, batch 16, máximo 96 tokens, pérdida con pesos por clase, entrenamiento en CPU (33 minutos). No se menciona RLHF ni DPO, al tratarse de una tarea discriminativa supervisada.

El repositorio incluye un `threshold.json` con dos umbrales elegidos en validación: `threshold` 0,3 (confianza mínima por palabra; por debajo se marca como "unsure") y `mixed_share` 0,1 (un mensaje se considera mixto cuando su segundo idioma ocupa al menos el 10 % de las palabras con idioma). El código auxiliar está en `code/lid_common.py` (`word_probs`, `decode`).

## Capacidades

- Etiquetado de idioma por palabra en mensajes cortos con mezcla de kiswahili, sheng, inglés y francés.
- Distinción entre kiswahili estándar (`sw`) y sheng (`sheng`), incluyendo híbridos con raíz inglesa y gramática kiswahili (por ejemplo, `nimeforward`, `kuorder`, `tunadeliver`, `ku-deliver`).
- Etiqueta `neutral` para números, importes, códigos, teléfonos, emojis, nombres de personas y lugares, y marcas.
- Cálculo derivado de la proporción de cada idioma en el mensaje, detección de mensaje mixto, presencia de sheng e idioma de respuesta (sheng contado como kiswahili).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso, y no tiene modo thinking, visión ni audio.
- Capacidad multilingüe limitada a los cuatro idiomas indicados; cualquier otro idioma recibe etiquetas incorrectas.

## Casos de uso

- Atención al cliente por WhatsApp: clasificar palabra a palabra un mensaje mixto (por ejemplo, "Niaje msee, mnaweza ku-deliver gas leo jioni?") para decidir en qué idioma responder y si la respuesta debe ir en sheng o en kiswahili estándar.
- Enrutado de conversaciones: usar la proporción de idiomas por mensaje para asignar el hilo a un agente con el perfil lingüístico adecuado (kiswahili, inglés, francés o sheng).
- Pista para reconocimiento de voz: pasar las etiquetas por palabra a un sistema ASR como indicación del idioma esperado en cada tramo, útil en audio con code-switching.
- Selección de qué traducir: identificar en un mensaje mixto solo los segmentos en inglés o francés que requieren traducción a kiswahili, evitando traducir nombres, importes y códigos marcados como `neutral`.
- Medición de mezcla lingüística: calcular la tasa de mensajes mixtos y la presencia de sheng por conversación o por campaña, con los umbrales `mixed_share` y `threshold` del repositorio.
- Investigación sobre code-switching kiswahili-sheng-inglés-francés: obtener corpus anotados a nivel de palabra para estudios lingüísticos o para construir conjuntos de evaluación de otros modelos.
- Filtrado previo en pipelines de datos: separar mensajes escritos en los cuatro idiomas soportados antes de alimentar otros sistemas, combinándolo con un identificador a nivel de mensaje como GlotLID para detectar "otros" idiomas.

## Benchmarks y rendimiento

Evaluación medida el 23 de diciembre de 2026 sobre conjuntos no vistos, sin ninguna secuencia de seis palabras presente en el entrenamiento (`leak-test.json`).

Conjunto retenido (`data/heldout.jsonl`): 131 mensajes de 2 a 23 palabras, 745 palabras en total, etiquetadas palabra a palabra por otro autor (32 en kiswahili puro, 13 en inglés, 20 en francés, 66 mixtos).

| Por palabra (745 palabras) | sw (342) | en (184) | fr (136) | neutral (46) | Sheng (37) | macro F1 | accuracy |
|---|---|---|---|---|---|---|---|
| Baseline de lista de palabras | 0,79 | 0,64 | 0,72 | 0,92 | 0,77 | 0,77 | 76 % |
| Este modelo (F1) | 0,95 | 0,97 | 0,97 | 0,86 | 0,69 | 0,89 | 94 % |

| Por mensaje (131) | Idioma de respuesta correcto | Mixto o no correcto |
|---|---|---|
| Lector de idioma basado en reglas del Rafiki AI Runtime | 125 | no disponible |
| Baseline de lista de palabras | 109 | 77 |
| Este modelo | 130 | 123 |

Conjunto de mensajes cortos y con code-switching escrito por otro equipo el 22 de diciembre de 2026 (`data/short-mixed-messages.jsonl`, 109 mensajes, solo etiquetas a nivel de mensaje; 9 están en otros idiomas africanos que el modelo no puede nombrar): idioma de respuesta correcto en 98 de los 100 mensajes en inglés, kiswahili o francés (49 de 50 mixtos, 49 de 59 cortos contando los 9 otros como fallos), frente a 95 del sistema de reglas del Runtime.

Latencia declarada por el autor: mediana de 66 ms por mensaje en CPU en un servidor con carga.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 140,6 M de parámetros en float32 (563 MB) es viable en CPU y en cualquier GPU consumer con unos pocos GB de memoria.
- GPU recomendadas: no se indican; el autor reporta entrenamiento e inferencia en CPU (mediana de 66 ms por mensaje en CPU con carga). Cualquier GPU consumer (por ejemplo, RTX 3090 o RTX 4090) sobra para este tamaño.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo.
- Opciones de despliegue: `transformers` con soporte ModernBERT (4.48 o superior) y `torch`, tal como documenta el autor. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: mediana de 66 ms por mensaje en CPU en un servidor cargado; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rafiki-ai-paneotech/codeswitch-token-language-id` | Token classification (ModernBERT-small) | ~140 M | entrenado hasta 96 tokens | Idioma por palabra, 4 idiomas + sheng + neutral | MIT | Hugging Face |
| Baseline de lista de palabras (documentado en la model card) | Reglas/heurística | no aplica | no aplica | Idioma por palabra | no disponible | Incluido como referencia en la evaluación |
| Lector de idioma basado en reglas del Rafiki AI Runtime | Reglas | no aplica | no aplica | Idioma de respuesta a nivel de mensaje | no disponible | Producto interno de Rafiki AI |
| GlotLID (mencionado por el autor) | Identificador a nivel de mensaje | no disponible | no disponible | Idioma por mensaje, muchos idiomas | no disponible en la información | Mencionado como complemento |

El autor no publica una comparativa formal con otros clasificadores de tokens; la comparación disponible es frente a su propio baseline de lista de palabras y al sistema de reglas del Runtime.

## Limitaciones y advertencias

- El sheng es la etiqueta más débil: F1 0,69 (precisión 0,73, recall 0,65). Palabras de sheng no vistas en el entrenamiento (por ejemplo, "chapaa", "mbao", "ngori", o híbridos como "kubook", "ku-login", "nikuorder") se leen como kiswahili, y algunos verbos corrientes de kiswahili ("nitalipa", "nitafika", "Niko") se leyeron como sheng. El sheng cambia rápido y varía por ciudad; debe tratarse la etiqueta `sheng` como una pista.
- Los nombres solo se etiquetan como `neutral` cuando el modelo los reconoce como tales; algunos nombres se leyeron como sheng y algunas palabras de kiswahili como neutral (precisión de `neutral` 0,76).
- Solo cuatro idiomas: un mensaje en kinyarwanda, yoruba u otro idioma recibe etiquetas erróneas; conviene combinarlo con un identificador a nivel de mensaje como GlotLID para detectar "otros".
- El conjunto de entrenamiento es sintético (compuesto por script a partir de plantillas escritas a mano) y el conjunto retenido, aunque escrito por otro autor, es pequeño. La división de validación obtuvo un 100 %, lo que según el autor solo refleja lo templado que es el conjunto de entrenamiento.
- Fuera de alcance: cualquier idioma distinto de los cuatro soportados, documentos largos (entrenado con mensajes de hasta 96 tokens) y cualquier uso para juzgar cómo habla o escribe una persona.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de etiquetas erróneas en palabras ambiguas o poco frecuentes, especialmente en sheng y en nombres propios.
- Licencia MIT en el fine-tune y en el modelo base, según `LICENSE` y `NOTICE`; no se documentan restricciones adicionales de uso comercial en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafiki-ai-paneotech/codeswitch-token-language-id
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Artículo referenciado en los tags: https://arxiv.org/abs/2509.06888
- Código auxiliar incluido en el repositorio: `code/lid_common.py` (`word_probs`, `decode`)
- Script de generación de datos: `code/make_lid_train.py`
- Script de entrenamiento: `code/train_lid.py`
- Umbrales: `threshold.json` (`threshold` 0,3; `mixed_share` 0,1)
- Conjuntos de evaluación: `data/heldout.jsonl`, `data/short-mixed-messages.jsonl`, `leak-test.json`
