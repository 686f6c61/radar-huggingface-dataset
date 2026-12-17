# twilios12/scamsuchaka-v2

## Resumen

ScamSuchaka v2 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, orientado a la deteccion y clasificacion de mensajes fraudulentos recibidos en la India (SMS, WhatsApp y transcripciones de llamadas). Lo desarrolla el usuario twilios12 y su proposito es responder a tres preguntas sobre cada mensaje: si es real, que senales delatan un fraude y que accion tomar, devolviendo un veredicto estructurado en JSON (scam, suspicious o genuine) junto con el tipo de estafa, las banderas rojas y una recomendacion en el idioma del mensaje.

El modelo cubre ingles, hindi, kannada y telugu, incluyendo variantes code-mixed escritas en alfabeto latino (Hinglish, Kanglish, Tenglish), un escenario frecuente en la mensajeria real de la India. Su relevancia radica en que la mayoria de los clasificadores de spam y fraude estan entrenados para ingles y no capturan la mezcla de idiomas ni los patrones locales (alertas bancarias falsas, "digital arrest", APK maliciosos, KYC, falsos agentes de aduanas, etc.).

El repositorio ocupa 0.5 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo. La licencia declarada es "other", sin detalles adicionales en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (depende del modelo base; el adaptador tiene 128 matrices lora_B segun el script de carga) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible (el adaptador se carga en float16 sobre el base) |
| Idiomas soportados | Ingles (en), hindi (hi), kannada (kn), telugu (te), mas variantes code-mixed Hinglish, Kanglish y Tenglish |
| Licencia | other (sin terminos detallados en la informacion disponible) |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | peft |
| Tamano del repo | 0.5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

ScamSuchaka v2 no es un modelo independiente sino un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B. El autor indica que la carga debe hacerse con `AutoModelForMultimodalLM` en lugar de `AutoModelForCausalLM`, ya que con esta ultima el adaptador no se engancha y se obtiene el modelo base sin ajustar. El script de ejemplo verifica que se han cargado exactamente 128 matrices `lora_B` con suma absoluta distinta de cero, lo que confirma la estructura del adaptador.

El entrenamiento se realizo con un prompt de instruccion fijo que define el rol ("You are ScamSuchaka...") y exige una respuesta JSON con los campos `verdict`, `scam_type`, `red_flags` y `action`. El autor senala que se entreno con ejemplos "look-alike": alertas bancarias reales que se parecen mucho a estafas, para reducir falsos positivos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor menciona que el conjunto de test held-out (584 mensajes) proviene de las mismas fuentes que los datos de entrenamiento y que un clasificador basado en palabras separa las etiquetas de entrenamiento con aproximadamente un 93% de precision, lo que sugiere que parte del rendimiento puede deberse a patrones lexicos.

## Capacidades

- Clasificacion de mensajes en tres veredictos: scam, suspicious o genuine.
- Identificacion del tipo de estafa entre 15 categorias: investment, job_task, loan_app, romance_dating, malware_apk, kyc_update, fake_customer_care, impersonation, digital_arrest, sextortion, lottery_prize, courier_customs, utility_bill, e_challan, o none para mensajes genuinos.
- Extraccion de banderas rojas ("red_flags") en frases cortas en ingles.
- Generacion de una recomendacion de accion (1-2 frases) en el idioma del mensaje recibido.
- Soporte multilingue y code-mixed: ingles, hindi, kannada, telugu, Hinglish, Kanglish y Tenglish.
- Salida estructurada en JSON, adecuada para integracion en pipelines.
- Procesamiento de SMS, mensajes de WhatsApp y transcripciones de llamadas.
- No se declara soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Filtrado de SMS fraudulentos en operadores o agregadores: el modelo puede clasificar en tiempo real los mensajes entrantes y devolver el veredicto en JSON para activar bloqueos o avisos al usuario, gracias a su cobertura de variantes code-mixed que los filtros basados en palabras clave en ingles no detectan.
- Moderacion de WhatsApp Business o canales de atencion: integrado en el backend de una plataforma de mensajeria, permite marcar conversaciones sospechosas antes de que el usuario interactue con el remitente y sugerir una accion concreta en el idioma del usuario.
- Alertas antiphishing para banca movil: el modelo distingue entre alertas bancarias reales y suplantaciones, ya que fue entrenado con ejemplos "look-alike", lo que reduce los falsos positivos que erosionan la confianza del usuario.
- Analisis de transcripciones de llamadas para deteccion de "digital arrest" y falsos agentes: el modelo puede procesar el texto de una llamada y devolver el tipo de estafa junto con las banderas rojas, util para equipos de fraude o lineas de denuncia.
- Educacion y concienciacion ciudadana: una aplicacion o chatbot que el usuario pega un mensaje sospechoso y recibe una explicacion de por que es o no es fraude, con recomendaciones en su propio idioma.
- Investigacion sobre fraude en la India: el adaptador sirve como punto de partida para estudiar patrones de estafas multilingues y code-mixed, y para construir datasets etiquetados en hindi, kannada y telugu.
- Deteccion de APK maliciosos y actualizaciones falsas de KYC: el modelo identifica mensajes que solicitan instalar aplicaciones o actualizar datos bancarios, un vector comun de fraude en la region.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Base Qwen3.5-4B | ScamSuchaka v2 | Ganancia |
|---|---|---|---|
| 25 mensajes reales: veredicto correcto | 56% | 76% | +20 puntos |
| 25 mensajes reales: estafas detectadas (de 15) | 9 de 15 | 12 de 15 | +3 |
| 25 mensajes reales: tipo de estafa correcto (de 15) | 5 de 15 | 10 de 15 | 2x |
| 25 mensajes reales: consejo en el idioma correcto | 92% | 100% | +8 puntos |
| 584 mensajes held-out: veredicto correcto | 80.3% | 93.7% | +13.4 puntos |
| 584 mensajes held-out: genuinos marcados como estafa (de 259) | 27 de 259 | 2 de 259 | 25 menos |

Evolucion entre versiones (veredicto correcto en los 25 mensajes reales): base 14, v1 17, v2 19. El autor indica que el rango del 95% para el veredicto en mensajes reales es 57-89% en v2 frente a 37-73% en el base. El conjunto held-out (584 mensajes) proviene de las mismas fuentes que los datos de entrenamiento, y el autor advierte que el resultado en el conjunto real puede ser ligeramente optimista porque se estudiaron los errores de v1 antes de construir v2. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el base Qwen3.5-4B en float16 junto con el adaptador LoRA, se estima un consumo en torno a 8-10 GB de VRAM, aunque no se confirma en la documentacion.
- GPU recomendadas: no especificadas por el autor; el script de ejemplo usa `device_map={"": 0}` con `dtype=torch.float16`, compatible con GPUs consumer de gama alta (por ejemplo RTX 3090/4090 con 24 GB) y con A100/H100 para despliegue en servidor.
- Cabe en GPU consumer: previsiblemente si, en GPUs con 16 GB o mas, aunque no se indica oficialmente.
- Opciones de despliegue: el autor documenta la carga con `transformers>=5.0.0`, `peft`, `accelerate` y `torch`, usando `AutoModelForMultimodalLM` y `PeftModel.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScamSuchaka v2 (adaptador sobre Qwen3.5-4B) | Adaptador LoRA sobre base de 4B aprox. | No disponible | Deteccion de fraude multilingue India | other | Hugging Face (twilios12/scamsuchaka-v2) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Modelo generalista | No disponible | Hugging Face |
| Clasificadores de spam basados en palabras clave | No aplica | No aplica | Reglas/heuristicas | Variable | Multiples |

No se dispone de datos sobre otros adaptadores o modelos comparables de deteccion de fraude multilingue en la India en la informacion proporcionada. El autor reporta que v2 supera al base Qwen3.5-4B en todas las metricas evaluadas y que obtiene mas mensajes reales correctos que cualquier modelo probado, pero no detalla que otros modelos se compararon.

## Limitaciones y advertencias

- El conjunto de evaluacion real tiene solo 25 mensajes, por lo que la estimacion tiene un intervalo de confianza amplio (57-89% en v2).
- El conjunto held-out (584 mensajes) proviene de las mismas fuentes que los datos de entrenamiento, lo que puede inflar el rendimiento reportado.
- Un clasificador simple basado en palabras separa las etiquetas de entrenamiento con aproximadamente un 93% de precision, lo que sugiere que parte del rendimiento puede deberse a patrones lexicos y no a comprension semantica profunda.
- Los errores conocidos de v2 incluyen alertas bancarias inusuales y solicitudes de dinero de contactos guardados.
- La licencia es "other" sin terminos detallados en la informacion disponible; es necesario consultar el repositorio antes de un uso comercial.
- El adaptador falla silenciosamente si se carga con `AutoModelForCausalLM` en lugar de `AutoModelForMultimodalLM`, devolviendo el modelo base sin ajustar.
- La instruccion del prompt debe mantenerse exactamente como se documento, ya que el modelo fue entrenado con ella.
- Riesgo de alucinacion en la generacion de banderas rojas y recomendaciones: no se han publicado evaluaciones especificas sobre la fidelidad de estos campos.
- No se dispone de informacion sobre sesgos conocidos ni sobre el comportamiento con mensajes fuera de los idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/twilios12/scamsuchaka-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
