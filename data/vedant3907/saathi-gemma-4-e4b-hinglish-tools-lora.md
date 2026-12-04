# Vedant3907/saathi-gemma-4-e4b-hinglish-tools-lora

## Resumen

Saathi es un adaptador LoRA sobre Gemma 4 E4B-it (en su variante instruct cuantizada a 4 bits de Unsloth) que convierte un modelo generalista en un asistente de telefono especializado en hinglish, es decir, conversaciones que mezclan hindi y ingles escritas en alfabeto latino. Lo desarrolla Vedant Rajpurohit bajo el identificador Vedant3907 y resuelve un problema muy concreto: que un asistente movil entienda peticiones coloquiales y desordenadas de usuarios indios y las traduzca en llamadas a herramientas de apps reales (pagos UPI, recargas, estado de PNR de trenes, taxis, comida, alarmas, meteorologia, marcadores de cricket).

El modelo no es un LLM desde cero, sino un adaptador PEFT de rango 64 entrenado con QLoRA sobre las capas de atencion y MLP del modelo base, que se mantiene congelado en 4 bits. El resultado es un adaptador de aproximadamente 0,6 GB que se carga encima de Gemma 4 E4B-it y que anade la capacidad de function calling en hinglish sin sacrificar el resto de capacidades del modelo original.

Su relevancia actual es doble: por un lado demuestra un flujo de trabajo de especializacion barato (LoRA sobre un modelo pequeno cuantizado) para un dominio linguistico y funcional muy concreto; por otro, documenta de forma honesta sus limites, incluyendo casos en los que el adaptador empeora respecto al modelo base (peticiones con dos tareas y peticiones con datos incompletos). Es un proyecto de investigacion y demostracion, no un componente listo para produccion sin capas de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 4 E4B-it |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se especifica en la informacion) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 8192 tokens (max_seq_length usado en la carga de ejemplo) |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | hi, en (hinglish en alfabeto latino; algo de devanagari) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en formato Unsloth 4-bit |
| Rango LoRA | 64, alpha 16, rsLoRA |
| Herramientas | 39 herramientas de apps moviles indias (tools.json) |
| Tamano del repo | 0,6 GB |
| Libreria | peft |
| Decodificacion recomendada | greedy (do_sample=False) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 E4B-it, un transformer decoder-only de la familia Gemma 4 en variante instruct. El entrenamiento usa QLoRA con rango 64, alpha 16 y rsLoRA, cubriendo todas las capas de atencion y MLP. El modelo base se mantiene cuantizado a 4 bits y congelado, y solo se entrenan las matrices de bajo rango, lo que explica el reducido tamano del artefacto (0,6 GB) frente al modelo completo.

El entrenamiento se hizo en tres etapas encadenadas: primero H1, con unas 12.700 conversaciones en hinglish para adaptar el registro y el idioma; despues T1, con unas 18.000 conversaciones de tool calling sobre 39 herramientas, incluyendo multi-turno, busqueda de contactos, rechazos y casos en los que hay que pedir un dato que falta; y finalmente T1-fix, con 4.398 conversaciones centradas en peticiones con dos tareas en un mismo mensaje y en preguntar antes de adivinar. Los datos son sinteticos y revisados con scripts, sin conversaciones personales ni privadas, y se eliminaron near-duplicates de los conjuntos de test para evitar contaminacion. No se menciona uso de RLHF ni DPO; el ajuste es supervisado.

La innovacion practica no esta en la arquitectura sino en el pipeline: especializacion por etapas sobre un modelo pequeno cuantizado, con un system prompt fijo que incluye la fecha del dia y con instrucciones explicitas de formato para argumentos (fechas YYYY-MM-DD, horas HH:MM, importes numericos). El autor recomienda greedy decoding y advierte de que, al devolver resultados de herramientas, cada llamada debe llevar un id (call_1, etc.) y el mensaje de resultado el mismo tool_call_id, porque de lo contrario la plantilla de chat de Gemma puede mezclar resultados.

## Capacidades

- Generacion de texto conversacional en hinglish (hindi e ingles mezclados en alfabeto latino), con tolerancia a algunas entradas en devanagari.
- Function calling y tool calling sobre un catalogo de 39 herramientas de apps moviles indias: pagos UPI, recargas, consulta de PNR de trenes, taxis, comida, alarmas, meteorologia y marcadores de cricket.
- Extraccion de argumentos con formato controlado: fechas en YYYY-MM-DD, horas en formato de 24 horas y cantidades como numeros.
- Conversaciones multi-turno con memoria del contexto de la sesion.
- Peticiones con varias tareas en un mismo mensaje: el modelo puede emitir varias llamadas a herramientas, aunque su rendimiento en este caso es inferior al del modelo base.
- Comportamiento de clarificacion: puede preguntar por un dato que falta en lugar de inventarlo, aunque no de forma fiable.
- Busqueda de contactos y gestion de rechazos cuando ninguna herramienta encaja, respondiendo de forma conversacional.
- Modo thinking desactivable mediante el parametro enable_thinking de la plantilla de chat (en la carga de ejemplo se usa desactivado).

## Casos de uso

- Asistente de pagos UPI en una app movil: el modelo traduce frases como "Rahul ko 500 bhej do" en una llamada a la herramienta de transferencia con el importe y el destinatario correctos. Es adecuado porque el adaptador fue entrenado especificamente con este tipo de peticiones coloquiales y formatos de argumento, aunque requiere validacion del importe en codigo antes de ejecutar.
- Consulta de estado de trenes por PNR: el usuario dicta un numero de PNR en una frase desordenada y el modelo emite check_pnr_status con el numero extraido. Encaja por el entrenamiento multi-turno y por el formato estricto de argumentos, pero conviene validar que el PNR tenga 10 digitos.
- Recargas de movil y servicios: peticiones como "mera Jio recharge kar do 199 ka" se convierten en llamadas con operador e importe. Util para integrarlo en el flujo de un asistente de operador o de una app de recargas con confirmacion previa.
- Reserva de taxis y navegacion: el modelo genera navigate_to o la herramienta de taxi correspondiente con el destino como argumento. Apropiado para asistentes de movilidad, con la salvedad de que con destinos vagos puede pedir aclaracion en lugar de navegar.
- Alarmas y recordatorios: "kal subah 6 baje ka alarm laga de" se transforma en una llamada con fecha y hora en formato 24 horas. Es uno de los casos mas limpios porque el formato de argumento es inequivoco.
- Informacion cotidiana (meteorologia y cricket): el modelo puede encadenar una llamada a la herramienta de tiempo o de marcador y redactar la respuesta en hinglish. Adecuado para asistentes de voz o chat de bajo riesgo donde no hay transacciones economicas.
- Prototipado de asistentes para lenguas code-mixed: sirve como referencia para equipos que quieran replicar el pipeline (H1 conversacional, T1 de herramientas, T1-fix de correccion) sobre otros modelos pequenos y otros dominios linguisticos.

## Benchmarks y rendimiento

El autor publica puntuaciones sobre sus propios conjuntos de test en hinglish, comparando el adaptador con el mismo modelo base sin adaptador y con el mismo prompt. No son benchmarks academicos estandar y no se han validado de forma independiente.

| Conjunto de test | Saathi (adaptador) | Gemma 4 E4B sin adaptador |
|---|---|---|
| realchat (mensajes estilo real) | 89,7 | 80,9 |
| single tool call | 85,5 | 73,4 |
| holdout single | 87,5 | 59,4 |
| multi-turn | 91,4 | 73,3 |
| holdout multi-turn | 92,9 | 64,3 |
| breakit (entradas complicadas) | 83,6 | 65,0 |
| breakit2 (entradas complicadas) | 74,0 | 61,6 |
| dos tareas en un mensaje | 50 % | 60 % |
| pregunta cuando falta un dato (breakit) | 66,2 | 73,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa unos 0,6 GB, pero requiere cargar el modelo base Gemma 4 E4B-it en 4 bits. El consumo exacto del base no se especifica en la informacion; con cuantizacion de 4 bits es razonable esperar un rango de 3 a 5 GB para el base mas el adaptador, aunque esta cifra es una estimacion y no un dato publicado.
- GPU recomendadas: no disponible en la informacion. Por el tamano del modelo base, una GPU de consumo con 8 GB o mas deberia ser suficiente en 4 bits, pero el autor no lo confirma.
- Cabe en GPU de consumo: probablemente si, en configuracion 4-bit, aunque no se documenta una GPU concreta probada.
- Opciones de despliegue: carga mediante Unsloth (FastModel) y PEFT (PeftModel.from_pretrained), tal como muestra el ejemplo del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponible.
- Nota de integracion: se recomienda greedy decoding y max_seq_length de 8192; el ejemplo usa max_new_tokens=300.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos en la informacion disponible. La unica referencia de comparacion es el propio modelo base sin adaptador, cuyos resultados aparecen en la tabla de benchmarks: el adaptador mejora en todos los conjuntos salvo en "dos tareas en un mensaje" (50 % frente a 60 %) y en "pregunta cuando falta un dato" (66,2 frente a 73,8), donde el base es mejor.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saathi (este adaptador) | LoRA sobre Gemma 4 E4B-it | 8192 tokens | Tool calling en hinglish, 39 herramientas | gemma | Hugging Face |
| Gemma 4 E4B-it (base) | no disponible | no disponible | LLM generalista instruct | gemma | Hugging Face |
| Otros adaptadores comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una demostracion de investigacion: el propio autor advierte de que no debe conectarse a pagos, reservas o mensajes reales sin un paso de confirmacion.
- Puede inventar valores que faltan. En pruebas en vivo, tras varios turnos de charla, a veces rellena un dato en lugar de preguntarlo: por ejemplo, llama a check_pnr_status con una palabra en vez de un PNR de 10 digitos, o envia 1000 rupias cuando no se indico importe. Ocurrio en torno al 6-7 % de los casos complicados (el base, alrededor del 8 %). Hay que validar los argumentos en codigo y pedir confirmacion explicita antes de cualquier operacion con dinero, reserva o mensaje.
- Con dos tareas en un mismo mensaje suele ejecutar solo la primera cuando usan herramientas distintas; en este aspecto rinde peor que el modelo base (50 % frente a 60 %).
- Con lugares vagos ("Mumbai ka rasta dikhado") puede hacer una pregunta de aclaracion en lugar de navegar.
- Entrenado sobre todo con conversaciones sinteticas y revisadas manualmente; la ortografia, la jerga y las mezclas regionales de usuarios reales pueden ser mas amplias que los datos de entrenamiento.
- Usa formas verbales masculinas ("karta hoon") y puede fallar ocasionalmente en la concordancia de genero.
- Los resultados de herramientas de los ejemplos provienen de apps falsas: el modelo no tiene acceso real a ningun servicio.
- Licencia gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia de Gemma, que conviene revisar antes de integrarlo en un producto.
- No se han publicado evaluaciones independientes de los benchmarks del autor; las cifras son sobre conjuntos de test propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vedant3907/saathi-gemma-4-e4b-hinglish-tools-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Repositorio del adaptador con tools.json: incluido en el propio repo de Hugging Face del modelo
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
