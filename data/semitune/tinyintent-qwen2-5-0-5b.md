# semitune/tinyintent-qwen2.5-0.5b

## Resumen

TinyIntent es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, desarrollado por el autor independiente semitune, cuyo objetivo es convertir comandos de voz o texto de un telefono en un unico objeto JSON con una intencion y sus entidades asociadas. El modelo resuelve el problema del parsing de intenciones en asistentes moviles sin depender de la nube: esta disenado para ejecutarse completamente offline en un telefono Android de gama baja de 2021 (Samsung Galaxy A32 4G, solo CPU) a traves de llama.cpp.

La relevancia de esta ficha reside en su enfoque de eficiencia extrema: con solo 494 millones de parametros totales y una cuantizacion Q4_K_M de 398 MB, consigue un 98,5 % de coincidencia exacta en un conjunto de 342 comandos de prueba, frente al 31,3 % del modelo base con prompting few-shot. Es un ejemplo practico de como un ajuste fino pequeno y especializado supera ampliamente al modelo generalista en una tarea concreta y con restricciones severas de hardware.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, e incluye tanto el adaptador LoRA (r=16, alpha=32) como los pesos fusionados en formato GGUF. La arquitectura subyacente es un transformer decoder-only de la familia Qwen2.5, con un contexto nativo de 32.768 tokens en el modelo base, aunque la tarea objetivo no requiere ventanas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base (no especificado para la tarea) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 398 MB); adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo fusionado Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros con atencion causal estandar y soporte de plantilla de chat. Sobre esta base se aplico un ajuste fino con LoRA de rango 16, alpha 32, aplicado a todas las capas lineales. El entrenamiento utilizo 7.210 ejemplos generados a partir de plantillas y listas de palabras del propio autor, durante 3 epocas, con una tasa de aprendizaje de 2e-4 (coseno, 5 % de warmup), batch de 16 y calculo de la perdida unicamente sobre la respuesta JSON.

Tras el entrenamiento, el adaptador se fusiono con el modelo base, se convirtio a GGUF y se cuantizo a Q4_K_M con llama.cpp. No se menciona el uso de RLHF ni DPO; el proceso es un ajuste supervisado clasico orientado a una tarea de extraccion estructurada. La innovacion principal no es arquitectonica sino de despliegue: un modelo de menos de 500 millones de parametros que cabe en 398 MB y se ejecuta en CPU de un telefono de gama baja con latencia mediana de 1,6 segundos.

## Capacidades

- Generacion de JSON estructurado: transforma un comando en un objeto con campos `intent` y `entities`.
- Clasificacion de intenciones: cubre 14 intenciones predefinidas (set_timer, set_alarm, create_reminder, send_message, call_contact, play_media, open_app, flashlight, set_volume, open_setting, web_search, navigate, add_note, unknown).
- Extraccion de entidades: identifica texto, fecha, hora y otros parametros dentro del comando.
- Ejecucion offline en dispositivo: disenado para llama.cpp en CPU, sin conexion a red.
- Soporte de plantilla de chat: utiliza la plantilla nativa de Qwen2.5 y decodificacion greedy.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni razonamiento extendido mas alla de la tarea de parsing.

## Casos de uso

- Asistentes de voz offline en moviles: el modelo convierte comandos como "pon una alarma a las 7" en JSON estructurado sin enviar audio ni texto a la nube, lo que preserva la privacidad y funciona sin conectividad.
- Automatizacion de tareas del sistema en Android: integrado en una app o servicio, traduce comandos a intenciones que disparan APIs del sistema (temporizador, linterna, volumen, apertura de apps).
- Procesamiento de lenguaje natural en el borde (edge NLP): sirve como componente de extraccion de intenciones en dispositivos con recursos limitados, como wearables o IoT, gracias a sus 398 MB en Q4_K_M.
- Prototipado rapido de interfaces conversacionales: permite validar flujos de comando-respuesta en local antes de invertir en infraestructura cloud.
- Filtrado y enrutamiento de comandos: clasifica entradas como `unknown` para derivar casos no reconocidos a un sistema mayor o a un humano.
- Educacion y experimentacion: el repositorio incluye scripts de entrenamiento y datos, lo que lo hace util para aprender a ajustar modelos pequenos con LoRA y desplegarlos con llama.cpp.
- Integracion en pipelines de CI/CD para pruebas de regresion de parsing: al ser determinista con temperatura 0, permite verificar que los cambios en el esquema de intenciones no rompen la extraccion.

## Benchmarks y rendimiento

Resultados sobre 342 comandos en ingles reservados, ejecutados en el telefono (6 hilos, Q4_K_M, decodificacion greedy):

| Modelo | Coincidencia exacta | Precision de intencion | Latencia p50 |
|---|---|---|---|
| TinyIntent (este modelo) | 98,5 % | 99,7 % | 1,6 s |
| Qwen2.5-0.5B-Instruct con prompt few-shot | 31,3 % | 52,3 % | 2,4 s |

El autor advierte que todos los datos fueron escritos por una sola persona y que los conjuntos de entrenamiento y prueba comparten el estilo de redaccion del autor, por lo que las cifras son probablemente optimistas para usuarios reales. Solo ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo Q4_K_M ocupa 398 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica para el caso de uso objetivo; cualquier GPU consumer moderna puede ejecutarlo con holgura si se desea.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria; tambien en CPU de telefonos de gama baja.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja --temp 0`), PEFT sobre el modelo base con Transformers, y potencialmente Ollama o vLLM para el adaptador fusionado.
- Latencia y throughput estimados: latencia mediana de 1,6 s por comando en un Samsung Galaxy A32 4G con 6 hilos y Q4_K_M; no se documenta throughput en otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyIntent (este modelo) | 494 M | 32.768 (base) | Parsing de intenciones a JSON, offline | Apache 2.0 | Hugging Face + GitHub |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Modelos de clasificacion de intenciones basados en BERT | 100-300 M | 512 | Clasificacion supervisada, sin generacion JSON | Variable | Variable |

La comparativa directa con el modelo base muestra una mejora de 67 puntos porcentuales en coincidencia exacta gracias al ajuste fino. Frente a clasificadores BERT, TinyIntent ofrece salida JSON generativa con entidades, aunque con mayor latencia en CPU. No se dispone de comparaciones con otros modelos especializados en parsing de comandos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de autor unico: los datos de entrenamiento y prueba fueron escritos por una sola persona, por lo que el rendimiento en usuarios reales puede ser inferior al reportado.
- Solo ingles: no soporta comandos en otros idiomas, incluido el castellano.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir JSON malformado o intenciones fuera del esquema si la entrada se aleja de los patrones de entrenamiento.
- Esquema cerrado: limitado a 14 intenciones predefinidas; cualquier comando fuera de ese conjunto se clasifica como `unknown`.
- Dependencia de la plantilla de chat y del prompt de sistema exacto: el uso con otro prompt puede degradar la precision.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5.
- Advertencia para produccion: validar el JSON de salida con un esquema estricto y manejar casos `unknown` con fallback, dado que las metricas publicadas son optimistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semitune/tinyintent-qwen2.5-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio GitHub (codigo, datos y scripts): https://github.com/Samarth0016/tinyintent
- Articulo del autor: https://samarthai.me/writing/teaching-a-budget-phone
