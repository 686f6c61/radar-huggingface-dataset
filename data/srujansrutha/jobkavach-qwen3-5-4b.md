# srujansrutha/jobkavach-qwen3.5-4b

## Resumen

JobKavach 4B es un adaptador LoRA (PEFT) sobre el modelo base Qwen3.5-4B, desarrollado por el usuario srujansrutha y entrenado con Adaption AutoScientist (SFT con LoRA). Su proposito es detectar estafas laborales y de tareas que reciben los buscadores de empleo en India a traves de WhatsApp, Telegram, SMS, correo electronico, LinkedIn y portales de empleo, en ingles y hinglish (mezcla de hindi e ingles). El modelo devuelve un objeto JSON con un veredicto (`scam`, `suspicious` o `legit`), una puntuacion de riesgo, uno de 12 tipos de estafa, las senales de alerta detectadas y recomendaciones, incluida la linea de ayuda 1930 de ciberfraude de India.

La relevancia del proyecto radica en que aborda un nicho concreto y de alto impacto social (fraudes de empleo en India) con un modelo pequeno (4B) y desplegable en hardware modesto, como una GPU T4 de Kaggle. El adaptador ocupa 0,4 GB en el repositorio y se distribuye bajo licencia Apache-2.0, lo que facilita su integracion en lineas de ayuda, celdas de colocacion y tablones de empleo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-4B) con adaptador LoRA sobre todas las proyecciones de atencion y MLP |
| Parametros totales | 4B en el modelo base; adaptador LoRA (r=64, alpha=128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea fp16) |
| Idiomas soportados | ingles (en), hindi (hi) y hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=64, alpha=128) aplicado sobre todas las proyecciones de atencion y MLP de Qwen3.5-4B, entrenado mediante SFT con 3 epocas y tasa de aprendizaje coseno. El proceso lo gestiono Adaption AutoScientist, que ejecuto 3 iteraciones y libero el mejor checkpoint. Antes del entrenamiento, Adaptive Data anadio 12 000 filas de dominio y 5 000 filas de aumento general.

El conjunto de datos de entrenamiento contiene 6 420 pares prompt/completion: 2 490 anuncios reales de EMSCAD (licencia CC0) y 3 930 mensajes sinteticos especificos de India distribuidos en 27 arquetipos (10 de estafa, 5 sospechosos y 12 legitimos, incluidos negativos dificiles como tasas oficiales de examenes publicos, jornadas de contratacion presencial y tareas de prueba remuneradas). El conjunto de prueba de 448 mensajes nunca visto combina anuncios reales de EMSCAD, mensajes sinteticos de India generados con plantillas no usadas en entrenamiento y 32 mensajes escritos a mano. La inferencia de referencia se realizo con decodificacion codiciosa, modo de razonamiento desactivado y fp16 sobre una T4 de Kaggle.

## Capacidades

- Generacion de texto estructurado: devuelve JSON con veredicto, puntuacion de riesgo, tipo de estafa, senales de alerta y consejo.
- Clasificacion en tres clases: `scam`, `suspicious` y `legit`.
- Identificacion de 12 tipos distintos de estafa laboral.
- Deteccion de senales de alerta concretas en el mensaje.
- Soporte multilingue limitado a ingles, hindi y hinglish.
- Capacidad conversacional (pipeline text-generation, con plantilla de chat).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento activo (el ejemplo lo desactiva explicitamente con `enable_thinking=False`).

## Casos de uso

- Filtrado de ofertas en portales de empleo: el modelo puede clasificar cada anuncio entrante y marcar como `suspicious` o `scam` los que contengan patrones de estafa, reduciendo la carga de moderacion manual en tablones con alto volumen de publicaciones.
- Lineas de ayuda ciudadana: integrado en un bot de WhatsApp o Telegram, el modelo da una segunda opinion inmediata al usuario que reenvia un mensaje sospechoso y le indica la linea 1930 si ya ha habido perdida economica.
- Celdas de colocacion universitaria: los orientadores pueden pasar mensajes recibidos por estudiantes y obtener un veredicto con senales de alerta y consejo, como apoyo a la formacion en higiene digital.
- Moderacion de grupos de empleo en mensajeria: un moderador puede automatizar la revision de mensajes en grupos de WhatsApp o Telegram con un modelo de 4B desplegable en una T4, devolviendo JSON listo para registrar en una cola de revision.
- Formacion y concienciacion: el campo de senales de alerta del JSON permite generar explicaciones didacticas sobre por que un mensaje es fraudulento, util en talleres de prevencion de fraude.
- Analisis de corpus para investigadores: el modelo puede etiquetar conjuntos de anuncios de empleo en ingles y hinglish para estudios sobre fraude laboral en India, con la advertencia de que las etiquetas `legit` no constituyen prueba de seguridad.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba retenido (448 mensajes):

| Metrica (%) | Qwen3.5 4B base | JobKavach 4B | Cambio |
|---|---|---|---|
| Precision del veredicto | 66,5 | 89,3 | +22,8 |
| Macro-F1 | 60,3 | 87,1 | +26,8 |
| Estafas detectadas | 90,2 | 92,9 | +2,7 |
| Empleos genuinos marcados (scam o suspicious) | 39,5 | 7,1 | -32,4 |
| Empleos genuinos llamados scam | 1,9 | 4,3 | +2,4 |
| Tipo de estafa correcto | 40,8 | 72,8 | +32,0 |
| JSON valido | 100,0 | 100,0 | 0,0 |

Precision del veredicto por segmento (%):

| Segmento | Base | JobKavach |
|---|---|---|
| Escritos a mano | 81,2 | 78,1 |
| Anuncios reales (EMSCAD) | 51,3 | 87,3 |
| Mensajes de India, plantillas no vistas | 73,3 | 91,7 |

Tasa de victoria de Adaption AutoScientist frente al modelo base: 40,4 % (ejecucion `ca5d811d`), medida con un juez LLM por pares sobre filas retenidas del entrenamiento. El autor senala que el juez suele preferir las respuestas mas largas del modelo base y que el benchmark retenido anterior es el resultado principal.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el ejemplo de uso emplea fp16 con `device_map="auto"`, lo que para un modelo de 4B ronda los 8-10 GB de VRAM, aunque el autor no publica la cifra.
- GPU de referencia: T4 de Kaggle (16 GB) con fp16.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12-16 GB o mas, aunque no se documenta una prueba concreta.
- Opciones de despliegue: transformers + peft + accelerate (segun el ejemplo del autor). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros detectores de estafa laboral. Como referencia interna, el propio autor compara el adaptador con su modelo base:

| Modelo | Parametros | Contexto | Precision veredicto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JobKavach 4B (adaptador LoRA) | 4B base + LoRA | no disponible | 89,3 % | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.5 4B base | 4B | no disponible | 66,5 % | Apache-2.0 | Hugging Face |
| Otros detectores de estafa laboral | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo analiza senales de alerta en el mensaje; no verifica si una empresa o persona es real.
- Los mensajes sinteticos de entrenamiento proceden de plantillas, por lo que pueden escaparse guiones de estafa novedosos.
- Un veredicto `legit` significa "no se han encontrado senales de alerta", no prueba de seguridad.
- No debe usarse para tomar decisiones automatizadas sobre personas; el autor recomienda mantener un humano en el bucle.
- El modelo base esta orientado a texto y el adaptador no aporta capacidades adicionales; el modo de razonamiento se desactiva en el ejemplo de uso.
- El conjunto de prueba incluye solo 32 mensajes escritos a mano, por lo que esa metrica tiene alta varianza.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que sugiere validacion externa limitada.
- La licencia Apache-2.0 permite uso comercial, pero el autor indica que el adaptador y el conjunto de datos se liberan para investigacion y uso de bien publico.
- En caso de perdida economica, el autor remite a la linea 1930 o a cybercrime.gov.in.

## Enlaces

- Hugging Face: https://huggingface.co/srujansrutha/jobkavach-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset en Kaggle: https://www.kaggle.com/datasets/jsrujanvishwakarma/jobkavach-india-job-scams
- Notebook de evaluacion: https://www.kaggle.com/code/jsrujanvishwakarma/jobkavach-eval
- Repositorio GitHub: https://github.com/srujansrutha/JobKavach
- Dataset en Hugging Face: https://huggingface.co/datasets/srujansrutha/jobkavach-india-job-scams
