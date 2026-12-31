# sergiogmn/juan-mini-4b

## Resumen

Juanito (identificador `sergiogmn/juan-mini-4b`) es un adaptador LoRA de rango 32 entrenado por sergiogmn sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo generativo al uso: funciona como motor de decision binaria o de seleccion entre opciones, emitiendo un unico token como respuesta (`SI`, `NO`, una etiqueta de una lista de 2 a 10 opciones o `?` para abstenerse). Resuelve el problema del enrutado de intenciones y la clasificacion de una sola etiqueta con coste minimo de generacion, a cambio de renunciar a explicaciones y a razonamiento extenso.

Es relevante ahora porque propone una via poco habitual: en lugar de pedir al LLM que razone y luego parsee la respuesta, restringe la salida a un token valido, lo que simplifica el pipeline y reduce la latencia. El adaptador se guarda con PEFT y se integra en el motor Blood del proyecto Juan; requiere fusionarse con el modelo base de 4B parametros antes de usarse. En su benchmark bilingue de 811 decisiones obtiene 634/811 (78,18 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (modelo base) con adaptador LoRA de rango 32 sobre proyecciones query y value de todas las capas de atencion |
| Parametros totales | No disponible para el adaptador; 11.796.480 parametros entrenables en el LoRA. Tamano del modelo base Qwen3-4B-Instruct-2507: 4B (dato del nombre del checkpoint, no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, sin cifra indicada) |
| Tipos de cuantizacion | No disponible para este adaptador; el ecosistema Blood menciona FP8 (14B) e IQ3_XXS (Mega) en otros modelos de la familia |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el cargador Blood espera un unico `model.safetensors` fusionado junto a `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32 aplicado sobre las proyecciones query y value de cada capa de atencion del checkpoint Qwen/Qwen3-4B-Instruct-2507 en la revision `cdbee75f17c01a7cc42f958dc650907174af0554`. El entrenamiento uso 8.994 ejemplos bilingues (ingles y espanol) con supervision unicamente sobre los tokens del asistente, es decir, la respuesta de un token. Se incluyen temperaturas de calibracion ajustadas para la configuracion de evaluacion original, que el autor recomienda revalidar tras cualquier conversion. No se indica si hubo RLHF, DPO u otras etapas de alineacion adicionales.

La innovacion tecnica es la restriccion de salida a un unico token decidido entre un conjunto de opciones, con etiqueta de abstenccion `?` habilitable. En ingles el modelo puntua internamente `YES`, y el arnes de Juan lo mapea a `SI` en los campos `raw` y `probs` sin alterar las probabilidades. El prompt de sistema en ingles es "You are a decision engine. Reply with exactly one token from the allowed options." Las etiquetas binarias en espanol son `SI` y `NO`.

## Capacidades

- Clasificacion binaria de una sola etiqueta (`SI`/`NO` en espanol, `YES`/`NO` puntuado internamente en ingles).
- Seleccion de una opcion entre 2 y 10 alternativas proporcionadas en el prompt.
- Abstenccion explicita con `?` ante entradas ambiguas o incompletas, devolviendo `null` como valor.
- Enrutado de intenciones para separar decisiones; el autor recomienda usar preguntas separadas para decisiones separadas.
- Funcionamiento bilingue con el mismo modelo en ingles y espanol.
- Integracion con la API Blood (`/v1/decide`) del proyecto Juan, con campos `results.<id>.value` y `raw`.
- No emite explicaciones ni justificaciones: la salida es siempre el token de etiqueta.

## Casos de uso

- Enrutado de intenciones en un chatbot: clasificar cada mensaje entrante como, por ejemplo, "quiere devolucion" o "no quiere devolucion" en un solo paso, y dirigir la conversacion al flujo adecuado con mucho menos coste que una generacion libre.
- Validacion previa de solicitudes en atencion al cliente: preguntas como "pide el cliente una devolucion?" sobre el texto del ticket, evaluando los umbrales de confianza antes de escalar a un agente humano.
- Filtro de abstenccion en pipelines de datos: activar `?` para descartar automaticamente registros ambiguos o incompletos antes de una etapa posterior, en lugar de enviar etiquetas dudosas al siguiente modulo.
- Clasificacion de contenido sensible: decision binaria (por ejemplo, "el mensaje contiene una peticion de datos personales?") como primera capa de moderacion, con revision humana cuando el modelo se abstiene.
- Control de acceso conversacional: decidir si una frase del usuario constituye una peticion de accion permitida o prohibida en un asistente interno, con umbral de confianza calibrado y ruta de revision para decisiones consecuentes.
- Enrutado de comandos en asistentes de voz o agents: elegir una de entre 2 y 10 etiquetas (`refund`, `status`, `cancel`, etc.) por turno, manteniendo una latencia baja al generar solo un token.
- Evaluacion comparativa de post-entrenamiento: usarse como referencia de bajo coste frente a modelos generativos en pruebas de razonamiento y negacion, dado que el propio autor advierte de que se pierde la explicabilidad.

## Benchmarks y rendimiento

Tabla extraida de la informacion proporcionada (benchmark bilingue de 811 decisiones; se cuenta la coincidencia exacta con la etiqueta esperada, incluida `?` cuando la respuesta esperada es desconocida; los tamanos de tarea son 200, 200, 200, 150 y 61 en el orden de la tabla):

| Modelo | Resultado |
|---|---|
| Juanito (juan-mini-4b) | 634/811 (78,18 %) |
| Juan y Medio | No disponible en la informacion proporcionada |
| Mega | No disponible en la informacion proporcionada |
| Clef-2 | No disponible en la informacion proporcionada |
| Jev | No disponible en la informacion proporcionada |

El autor indica que las prompts y las interfaces de puntuacion difieren entre sistemas (Juanito y Juan y Medio se ejecutaron en v4 con vLLM sobre L4, con FP8 para el 14B; Mega con Blood sobre una Radeon RX 7900 XTX con IQ3_XXS; Clef-2 con Q4_K_M y llama.cpp; Jev con la API TypeSafe), y que las preguntas se reutilizaron durante el desarrollo, por lo que las diferencias pequenas deben confirmarse en datos nuevos. Los conteos y el checksum del conjunto estan en `juan-family-811.json`.

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Peso del checkpoint: 9 GB, segun indica la documentacion de despliegue del autor para este modelo.
- Inferencia por defecto en CPU mediante Docker Compose 2.30 o superior, con opciones para NVIDIA y AMD descritas en `INSTALL.md#choosing-hardware`.
- Big-VRAM en GPU: no disponible; el ejemplo de carga y fusion usa bfloat16 con `device_map="cpu"`, y el proceso de fusion necesita RAM y disco suficientes en la maquina.
- Cabe en GPU de consumo? No disponible en la informacion proporcionada.
- Despliegue: motor Blood mediante `docker compose -f compose.horse.yaml up --build -d`, con API en el puerto 8080 y endpoint `/v1/decide`. El descargador integrado espera pesos ya fusionados, por lo que para este adaptador debe montarse un directorio local y configurarse `JUAN_DIR`, `JUAN_MODEL=juan-mini-4b` y `JUAN_CALIBRATION` con la ruta local de `calibration.json`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos suficientes de los modelos alternativos de la familia Juan en la informacion proporcionada. Lo unico documentado es el resultado comparativo ya recogido en la seccion de benchmarks (Juanito 634/811; el resto de modelos sin cifra). Frente a alternativas generativas de clasificacion, no se dispone de comparaciones publicadas en esta informacion.

| Modelo | Parametros | Contexto | Resultado en el benchmark de 811 decisiones | Licencia | Dispoibilidad |
|---|---|---|---|---|---|
| Juanito (juan-mini-4b) | 4B base + LoRA rango 32 (11,8 M entrenables) | No disponible | 634/811 (78,18 %) | Apache 2.0 | Adaptador en Hugging Face; requiere fusion con el base |
| Juan y Medio | 14B (por referencia a FP8 en la nota del autor) | No disponible | No disponible | No disponible | No disponible |
| Mega | No disponible | No disponible | No disponible | No disponible | No disponible |
| Clef-2 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Jev | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion proporcionada. No obstante, el entrenamiento se limita a 8.994 ejemplos bilingues, por lo que la cobertura de dominios y matices es acotada.
- Riesgo de alucinacion: el modelo no genera texto libre, pero una eleccion forzada puede ser incorrecta incluso con alta confianza; el autor recomienda validar umbrales sobre entradas representativas y prever una ruta de revision humana para decisiones consecuentes.
- El modelo emite etiquetas sin explicaciones y puede pasar por alto hechos implicitos, negaciones y razonamientos de multiples pasos, lo que limita su uso en decisiones donde el matiz es critico.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial. El modelo base Qwen/Qwen3-4B-Instruct-2507 tiene su propia licencia, que no se detalla en esta informacion; conviene verificarla antes de un despliegue comercial.
- Para este adaptador no se incluyen los pesos fusionados: hay que descargar el modelo base en la revision indicada, fusionar con PEFT (la fusion segura `safe_merge=True` esta recomendada) y montar el directorio resultante. El descargador integrado del proyecto no sirve para el adaptador sin fusionar.
- Las temperaturas de calibracion incluidas se ajustaron para la configuracion de evaluacion original; deben revalidarse tras cualquier conversion o cambio de cuantizacion.
- El uso de `SI` en `probs` es una convencion del arnes tanto en ingles como en espanol; si se consume el checkpoint directamente con PEFT, en ingles hay que esperar la etiqueta `YES`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/juan-mini-4b
- Coleccion Juan: https://huggingface.co/collections/sergiogmn/juan-6b355a460928e785e233bdf4
- Repositorio GitHub: https://github.com/GodGMN/juan
- Motor Blood: https://github.com/GodGMN/juan/blob/main/src/main.blood
- Arnés de decision: https://github.com/GodGMN/juan/blob/main/src/api.blood
- Notas de instalacion y hardware: https://github.com/GodGMN/juan/blob/main/INSTALL.md#choosing-hardware
- Cliente typesafe desde Jev: https://github.com/GodGMN/juan/blob/main/INSTALL.md#use-an-existing-typesafe-client
- Checkpoint base Qwen3-4B-Instruct-2507 (revision usada): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Checksums de ficheros: SHA256SUMS.txt (junto al repositorio del modelo)
- Conteos y dataset del benchmark de 811 decisiones: juan-family-811.json (junto al repositorio del modelo)
