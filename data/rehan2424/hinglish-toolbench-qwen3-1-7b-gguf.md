# Rehan2424/hinglish-toolbench-qwen3-1.7b-GGUF

## Resumen

Hinglish ToolBench es un ajuste fino por LoRA de Qwen3-1.7B orientado a una tarea muy concreta: convertir peticiones escritas en hinglish (mezcla de hindi y ingles), hindi en devanagari o ingles indio en llamadas validadas a un conjunto fijo de 17 herramientas de aplicacion (pagos, trenes, vuelos, taxis, comida, recordatorios, meteorologia, entre otras). Lo desarrolla Rehan2424 y se distribuye en formato GGUF cuantizado, ademas del adaptador LoRA original en PEFT. El modelo base tiene 1.720.574.976 parametros y una ventana de contexto heredada de Qwen3-1.7B.

Su interes practico esta en el escenario *on-device*: con la cuantizacion Q8_0 (1,8 GB) funciona en CPU de portatil mediante llama.cpp y en el navegador via WebAssembly, sin conexion. Es un caso de estudio de destilacion de una capacidad de function calling en un modelo pequeno y de un pipeline de datos con etiquetado primero y verificacion por ida y vuelta.

La relevancia actual viene de sus resultados medidos con rigor: 78,8 de exactitud de tarea en un test sintetico verificado de 703 ejemplos, frente a 29,0 del Qwen3-1.7B base y 80,2 de Gemma 4 26B, con solo un 3,0% de llamadas falsas. En mensajes reales de usuarios baja a 54,4, lo que delimita con honestidad donde falla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | Q8_0 (1,8 GB) y Q4_K_M (1,1 GB); LoRA en PEFT de 70 MB |
| Idiomas soportados | hindi (devanagari), ingles indio y hinglish (code-mixing hi-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso, y aplica un LoRA con r=16, alpha 32, dropout 0,05 y tasa de aprendizaje 2e-4 durante 1,7 epocas en fp16 sobre una GPU Kaggle T4, con un coste de 148 minutos. El adaptador se fusiona en el modelo base y se cuantiza con llama.cpp. La salida esperada es un unico objeto JSON que representa la accion: llamar a una herramienta, pedir una aclaracion o declinar porque ninguna herramienta sirve.

El dataset de entrenamiento tiene 4.214 filas: 2.245 ejemplos sinteticos generados con un pipeline de etiquetado primero (se muestrea la etiqueta y despues un modelo profesor la frasea; 1.338 en estilos mixtos y 907 imitando el estilo de escritura de uno de los dos usuarios reales), 669 copias con erratas tipicas de teclado movil, 850 filas de Hinglish-TOP (Apache 2.0) y 450 de xLAM function-calling-60k (CC-BY-4.0). La innovacion metodologica destacable es la verificacion por ida y vuelta de las etiquetas sinteticas, complementada con una auditoria manual aleatoria cuya tasa de error fue del 3,2%. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de llamadas a funciones (function calling) en formato JSON validable contra esquemas de herramientas.
- Soporte de tool calling sobre un conjunto fijo de 17 herramientas de aplicacion: pagos, trenes, vuelos, taxis, comida, recordatorios, meteorologia y otras.
- Clasificacion de intencion en tres acciones: llamar a herramienta, pedir una aclaracion o responder que ninguna herramienta puede ayudar.
- Comprension de code-mixing hindi-ingles (hinglish) y de hindi en devanagari, ademas de ingles indio.
- Robustez parcial frente a erratas de escritura movil: la exactitud sube a 82,0 en el subconjunto con erratas tipicas.
- Ejecucion offline en CPU y en navegador (WebAssembly), lo que habilita escenarios sin conectividad.
- Modo thinking de Qwen3 controlable; en produccion se recomienda desactivarlo (`enable_thinking: false`) con temperatura 0.
- No dispone de vision, audio ni capacidades multimodales.

## Casos de uso

- Asistente de viajes en movil: el modelo traduce peticiones como "kal subah 7 baje ke baad Delhi se Jaipur ki train dikhao, 3AC chahiye" en una llamada `search_trains` con origen, destino, fecha, clase y hora de salida, lo que permite construir un buscador de trenes conversacional para el mercado indio.
- Reserva de transporte y taxis: convierte frases coloquiales en hinglish en parametros estructurados de origen, destino y hora, adecuado para integrarse en una app de ride-hailing con validacion posterior del esquema.
- Pagos y transferencias por chat: transforma "Priya ko dedh hazaar bhej do" en una llamada de pago con destinatario y cantidad; el modelo solo propone la llamada, por lo que debe ir detras de confirmacion explicita del usuario.
- Pedidos de comida a domicilio: extrae plato, restaurante, direccion y preferencias de mensajes informales, util para un bot de pedidos en WhatsApp con contexto de ciudad del usuario.
- Recordatorios y agenda: genera llamadas de creacion de recordatorios a partir de lenguaje natural mezclado, con soporte de fecha y hora relativas inyectadas en el prompt del sistema.
- Consulta meteorologica conversacional: mapea preguntas informales sobre el tiempo a la herramienta de meteorologia con la ciudad del usuario como argumento.
- Despliegue en dispositivos sin conectividad: con el GGUF Q8_0 de 1,8 GB corre en CPU de portatil o en una pestana del navegador, lo que sirve para demos, prototipos y entornos con requisitos de privacidad que impiden enviar texto a la nube.
- Evaluacion de pipelines de datos para function calling: el repositorio incluye codigo, benchmark y pipeline de datos, por lo que es util como referencia para quien quiera replicar el etiquetado primero con verificacion por ida y vuelta.

## Benchmarks y rendimiento

La exactitud de tarea solo cuenta como correcta una respuesta si aciertan la accion, todos los nombres de herramienta y todos los argumentos.

| Test | n | Este modelo (v3) | v1 | Qwen3-1.7B base | Gemma 4 26B |
|---|---|---|---|---|---|
| Test sintetico verificado | 703 | 78,8 (IC 95%: 75,7-81,7) | 73,5 | 29,0 | 80,2 |
| Mismos mensajes con erratas moviles | 317 | 82,0 | 75,4 | no disponible | no disponible |
| Mensajes reales de usuarios, GGUF 8 bits en CPU | 68 | 54,4 | 41,2 | 19,1 | 50,0 |
| Hinglish-FC (herramientas no vistas) | 674 | 56,7 | 54,4 | 28,8 | no disponible |

Llamadas falsas (invocar una herramienta cuando tocaba preguntar o declinar): 3,0% en v3, frente a 13,7% en v1 y 7,1% en Gemma 4 26B. En el test de mensajes reales, la diferencia v3 frente a v1 es significativa (McNemar exacto, p = 0,02), mientras que v3 frente a Gemma 4 26B no lo es. En el test sintetico, la mejora de v3 sobre v1 es significativa con p = 0,0001.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el GGUF Q8_0 ocupa 1,8 GB y el Q4_K_M 1,1 GB en memoria del sistema.
- GPU recomendadas: no disponibles ni necesarias para inferencia; el entrenamiento se hizo en una T4 de 16 GB.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU de portatil; el Q4_K_M esta pensado para dispositivos con poca memoria, con perdida notable de exactitud en mensajes reales.
- Opciones de despliegue: llama.cpp y `llama-server` con `--jinja -np 1`; el paquete `htb` construye el prompt y valida la respuesta; tambien se puede servir mediante cualquier API compatible con OpenAI. El adaptador LoRA se puede cargar con PEFT sobre Qwen3-1.7B.
- Rendimiento: no se publican cifras de latencia ni de throughput; el entrenamiento completo tardo 148 minutos en una T4.
- Ejecucion en navegador mediante WebAssembly, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud test sintetico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hinglish ToolBench v3 (este) | 1,7B | no disponible | 78,8 | Apache 2.0 | GGUF y LoRA en Hugging Face |
| Qwen3-1.7B base | 1,7B | no disponible | 29,0 | Apache 2.0 | Hugging Face |
| Gemma 4 26B | 26B | no disponible | 80,2 | no disponible en la informacion | no disponible |
| Modelo de los autores de Hinglish-FC | no disponible | no disponible | 73,6 en Hinglish-FC | no disponible | Hugging Face (dataset de test) |

La comparacion mas informativa es la de eficiencia: este modelo alcanza un rendimiento proximo a un modelo 15 veces mayor en el test sintetico, aunque en mensajes reales queda por debajo (54,4 frente a 50,0, sin significacion estadistica). Frente a su base, la mejora es de casi 50 puntos en el test sintetico.

## Limitaciones y advertencias

- Entrenado sobre 17 herramientas fijas: sigue la lista de herramientas de su prompt, pero la transferencia a herramientas no vistas es debil (56,7 en Hinglish-FC frente a 73,6 del modelo especializado en ese formato).
- En mensajes reales de usuarios acierta aproximadamente la mitad de las veces; los fallos tipicos son ortografias inusuales, autocorreccion y peticiones que omiten un detalle sin hacerlo evidente.
- Las herramientas son ficticias: solo propone llamadas, por lo que cualquier conexion a servicios reales exige validacion de esquema y confirmacion del usuario.
- El test de mensajes reales tiene solo 68 ejemplos y no se publica por privacidad, lo que limita la potencia estadistica de las conclusiones.
- Depende del prompt de sistema del benchmark (instrucciones, lista de herramientas, fecha y hora actuales y ciudad del usuario); usarlo fuera de ese formato degrada el resultado.
- No se documentan sesgos especificos; al operar sobre hinglish e hindi, hereda los sesgos del modelo base y de los datos de profesores sinteticos.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las llamadas generadas.
- No hay datos publicados de latencia ni de throughput, lo que dificulta planificar dimensionamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rehan2424/hinglish-toolbench-qwen3-1.7b-GGUF
- Repositorio del proyecto (codigo, benchmark, pipeline de datos): https://github.com/Rehan2424/hinglish-toolbench
- Demo en el navegador: https://huggingface.co/spaces/Rehan2424/hinglish-toolbench
- Dataset de entrenamiento y test: https://huggingface.co/datasets/Rehan2424/hinglish-toolbench
- Dataset Hinglish-FC: https://huggingface.co/datasets/MukulVashistha/hinglish-fc-test
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
