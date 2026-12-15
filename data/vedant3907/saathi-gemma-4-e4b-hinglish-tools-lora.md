# Vedant3907/saathi-gemma-4-e4b-hinglish-tools-lora

## Resumen

Saathi es un adaptador LoRA sobre Gemma 4 E4B-it (en su variante cuantizada a 4 bits de Unsloth) que convierte el modelo base en un asistente de movil orientado a usuarios indios que se comunican en Hinglish, es decir, hindi y ingles mezclados en escritura latina. Lo desarrolla Vedant Rajpurohit (usuario Vedant3907 de Hugging Face) como parte de una coleccion de modelos Hinglish para chat, tool calling y comedia.

El adaptador resuelve un problema concreto: que un asistente movil entienda peticiones coloquiales y mezcladas de idioma y traduzca correctamente la intencion a llamadas a funciones sobre 39 herramientas de apps indias (pagos UPI, recargas, estado de PNR de trenes, taxis, comida, alarmas, meteorologia, marcador de cricket, etc.). Se entrena con QLoRA de rango 64 y alpha 16 sobre todas las capas de atencion y MLP, en tres fases sucesivas: conversacion Hinglish, tool calling y una ronda de correccion centrada en peticiones multitarea y en preguntar antes de adivinar.

Es relevante porque demuestra que un ajuste ligero y de bajo coste (el repositorio ocupa 0,6 GB) sobre un modelo pequeno cuantizado puede mejorar de forma notable el rendimiento en un dominio linguistico y funcional muy especifico, con mejoras de entre 10 y 30 puntos en sus propios conjuntos de evaluacion frente al modelo base sin adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E4B-it; QLoRA con rango 64, alpha 16, rsLoRA, aplicado a todas las capas de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es Gemma 4 E4B-it, tamano exacto de parametros no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de uso configura max_seq_length=8192 |
| Tipos de cuantizacion | Modelo base cargado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Hindi y ingles (Hinglish en escritura romana; maneja algo de devanagari) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con QLoRA sobre `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una version de 4 bits de Gemma 4 E4B instruct. El adaptador usa rango 64, alpha 16 y rsLoRA, y se aplica a todas las capas de atencion y MLP. El entrenamiento se hizo con Unsloth y sigue un linaje por fases: primero H1 (conversacion Hinglish), despues T1 (tool calling) y finalmente T1-fix (correccion de multitarea y de "preguntar antes de adivinar").

Los datos son chats sinteticos de Hinglish escritos y revisados con scripts, sin conversaciones personales ni privadas: aproximadamente 12.700 chats de conversacion Hinglish en la fase H1, unos 18.000 chats de tool calling sobre 39 herramientas en T1 (incluyendo multiturno, busqueda de contactos, rechazos y casos de pedir detalles faltantes) y 4.398 chats en T1-fix centrados en dos tareas en un mismo mensaje. No se mencionan datos de RLHF, DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en Hinglish (hindi e ingles mezclados en escritura romana), con manejo parcial de devanagari.
- Tool calling y function calling sobre 39 herramientas de apps moviles indias (pagos UPI, recargas, PNR de trenes, taxis, comida, alarmas, meteorologia, marcador de cricket, navegacion, etc.).
- Razonamiento multiturno y multi-step: encadena llamadas a herramientas con resultados intermedios y mantiene el contexto de la conversacion.
- Peticiones multitarea: puede emitir varias llamadas a herramientas en un mismo turno, aunque con limitaciones (ver seccion de limitaciones).
- Gestion de detalles faltantes: en teoria pregunta al usuario cuando falta un dato obligatorio, en lugar de inventarlo, aunque no siempre lo cumple.
- Formato estructurado de argumentos: fechas en YYYY-MM-DD, horas en HH:MM de 24 horas y cantidades como numeros.
- Modo thinking desactivado en los ejemplos de uso (enable_thinking=False), con plantilla de chat de Gemma y soporte de la lista de herramientas en el prompt.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de voz o chat para pagos UPI: el modelo traduce frases como "Sharma ji ko 500 bhej de" a una llamada `send_money` con destinatario y cantidad, y puede encadenar la confirmacion antes de ejecutar. Es adecuado porque fue entrenado especificamente sobre herramientas de pago indias y Hinglish coloquial.
- Consulta de estado de trenes por PNR: el modelo extrae el numero de PNR de una frase desordenada y llama a `check_pnr_status`; despues resume la respuesta en Hinglish. Util para asistentes de viaje o bots de atencion al cliente ferroviaria.
- Navegacion y taxis: convierte "Andheri station ka rasta dikha" en `navigate_to(destination="Andheri station")` y responde con distancia y tiempo. Apropiado para integraciones con apps de mapas o transporte.
- Gestion de alarmas y recordatorios: interpreta "kal subah 6 baje ka alarm laga de" y genera la llamada con fecha y hora en formato normalizado. Encaja en asistentes personales de movil.
- Consulta de meteorologia y marcador de cricket: responde a preguntas cotidianas en Hinglish llamando a las herramientas correspondientes, con resumenes breves y naturales.
- Pedidos de comida a domicilio: mapea peticiones como "biryani mangwa do" a la herramienta de pedido con los argumentos adecuados, siempre que se anada un paso de confirmacion en codigo.
- Prototipado de asistentes para mercados indios: sirve como base para equipos que quieran evaluar tool calling en Hinglish antes de invertir en un modelo mayor o en datos propios.

## Benchmarks y rendimiento

Resultados publicados por el autor en sus propios conjuntos de prueba Hinglish (mayor es mejor). "Plain Gemma" es el mismo modelo base con el mismo prompt y sin adaptador.

| Conjunto de prueba | Saathi (este adaptador) | Plain Gemma 4 E4B |
|---|---|---|
| realchat (mensajes de estilo real) | 89,7 | 80,9 |
| single tool call | 85,5 | 73,4 |
| holdout single | 87,5 | 59,4 |
| multi-turn | 91,4 | 73,3 |
| holdout multi-turn | 92,9 | 64,3 |
| breakit (entradas dificiles) | 83,6 | 65,0 |
| breakit2 (entradas dificiles) | 74,0 | 61,6 |
| two tasks in one message | 50 % | 60 % |
| asks when detail is missing (breakit) | 66,2 | 73,8 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base se carga en 4 bits con `load_in_4bit=True`, lo que reduce el consumo frente a la version en precision completa. El repositorio del adaptador ocupa 0,6 GB.
- GPU recomendadas: no disponibles; al ser un modelo base de 4 bits, es probable que quepa en GPUs de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (`FastModel.from_pretrained` con `load_in_4bit=True`) y PEFT (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de uso: se recomienda decodificacion greedy (`do_sample=False`) y una longitud maxima de secuencia de 8192 en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Hinglish tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saathi (este adaptador) | Adaptador LoRA sobre Gemma 4 E4B-it (4 bits) | No disponible (ejemplo con 8192) | 85,5 en single tool call; 91,4 en multi-turn (pruebas propias) | Gemma | Hugging Face, 35 descargas |
| Gemma 4 E4B-it (base, sin adaptador) | Gemma 4 E4B-it | No disponible | 73,4 en single tool call; 73,3 en multi-turn (pruebas propias) | Gemma | Hugging Face |
| Otros modelos Hinglish de la coleccion del autor | No disponible | No disponible | No disponible | No disponible | Hugging Face (coleccion Hinglish AI) |

No se dispone de datos de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una demo de investigacion: el autor advierte explicitamente de que no se conecte a pagos, reservas o mensajes reales sin un paso de confirmacion.
- Puede inventar valores faltantes: en pruebas en vivo, tras varios turnos de charla, a veces rellena un dato en lugar de preguntar (por ejemplo, llama a `check_pnr_status` con una palabra en vez de un PNR de 10 digitos, o envia 1000 rupias sin que se hayan indicado). Ocurrio en torno al 6-7 % de los casos dificiles (Gemma base: alrededor del 8 %). Conviene validar los argumentos en codigo y pedir confirmacion "Haan/Nahi?" antes de cualquier accion con dinero, reserva o mensaje.
- Peticiones con dos tareas en un mismo mensaje: a menudo solo ejecuta la primera cuando las dos usan herramientas distintas (50 % frente al 60 % del modelo base).
- Lugares vagos: ante peticiones como "Mumbai ka rasta dikhado" puede hacer una pregunta aclaratoria en lugar de navegar.
- Sesgo de datos: entrenado sobre todo con chats sinteticos de Hinglish revisados a mano; la ortografia, la jerga y las mezclas regionales de usuarios reales pueden ser mas amplias que los datos de entrenamiento.
- Genero: Saathi habla con formas masculinas ("karta hoon") y puede desviarse ocasionalmente.
- Resultados de herramientas simulados: los ejemplos usan apps falsas y el modelo no tiene acceso real a ningun servicio.
- Licencia Gemma: conviene revisar los terminos de la licencia Gemma para uso comercial y redistribucion.
- No hay datos publicados sobre sesgos adicionales, riesgos de alucinacion fuera del dominio de herramientas ni limitaciones de contexto mas alla de las indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Vedant3907/saathi-gemma-4-e4b-hinglish-tools-lora
- Coleccion Hinglish AI del autor: https://huggingface.co/collections/Vedant3907/hinglish-ai-6a537b9d9a51be312a9d66a9
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
