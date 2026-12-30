# pankajpandey-dev/qwen3.5-2b-hinglish-tools-GGUF

## Resumen
Qwen3.5-2B Hinglish Tools (GGUF) es una cuantización en formato GGUF del modelo `pankajpandey-dev/qwen3.5-2b-hinglish-tools`, desarrollado por pankajpandey-dev a partir de la familia Qwen3.5. El modelo resuelve un problema concreto: convertir mensajes en *hinglish* (romanización del hindi, con inglés mezclado) en objetos JSON con acciones estructuradas para cinco tipos de tarea (recordatorios, pagos UPI, búsqueda de trenes, pedidos de comida y consulta del tiempo) o en una acción `ask` de aclaración.

El repositorio publica dos cuantizaciones (Q4_K_M y Q8_0) de un modelo de 1.942.653.248 parámetros (aproximadamente 1,94 B) con licencia Apache-2.0, pensado para ejecutar en local con llama.cpp. Su relevancia práctica radica en que un modelo de ~2 B cuantizado en 1,3–2,1 GB puede ofrecer *tool calling* en hinglish con una latencia baja, aunque solo si se acompaña del prompt de sistema de entrenamiento, que incluye un calendario dinámico con los días siguientes.

La información disponible es limitada: no se publican detalles de arquitectura interna en la model card, ni idiomas declarados en los metadatos del Hub (la model card indica `hi` y `en`), y el benchmark de 81,8 % corresponde al modelo base completo, no a estos GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 1.942.653.248 (~1,94 B, según metadatos del Hub) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (1,32 GB) y Q8_0 (2,08 GB) |
| Idiomas soportados | Hinglish en escritura romana; la model card declara `hi` y `en` |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna por ser un repositorio de cuantizaciones. Los metadatos indican que deriva de `pankajpandey-dev/qwen3.5-2b-hinglish-tools` con relación `quantized`, y que el modelo pertenece a la familia Qwen3.5, con un total de 1.942.653.248 parámetros almacenados. No hay información sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron RLHF o DPO.

La única innovación de uso documentada es el *harness* de entrenamiento/inferencia: el modelo espera un prompt de sistema que define el esquema JSON de las acciones y un calendario de 8 días con etiquetas relativas (`+0` es hoy, `+1` es mañana, etc.). El autor indica además que debe invocarse con `enable_thinking: False` en `chat_template_kwargs` y con la plantilla Jinja activada (`--jinja` en llama-server). Los archivos `mmproj` no son necesarios, lo que descarta la modalidad de imagen en esta ejecución.

## Capacidades
- Conversión de mensajes hinglish en JSON estructurado con una sola acción por mensaje.
- Cinco acciones soportadas: `reminder` (task, date, time), `upi_payment` (to, amount), `train_search` (from, to, date), `food_order` (item, quantity) y `weather` (city, date).
- Acción `ask` con campo `missing` cuando falta un dato obligatorio y acción `none` cuando ningún esquema encaja.
- Reglas de normalización resueltas por el modelo: formato de hora de 24 h, cantidad por defecto 1, día implícito "hoy" para recordatorios y tiempo, petición de aclaración si falta el día en `train_search` y resolución del próximo día concreto a partir de un día de la semana.
- Tool calling / function calling indirecto mediante salida JSON estricta.
- Multi-turno no validado: las limitaciones publicadas indican explícitamente mensajes únicos.
- No hay soporte indicado de visión, audio, agentes multi-paso ni modo de razonamiento (el autor recomienda desactivar el *thinking*).

## Casos de uso
- Pago UPI por voz en local: transcribir una frase como "papa ko dedh hazaar bhej do" y pasarla al modelo con el prompt de calendario para obtener `{"action":"upi_payment","to":"papa","amount":1500}`; el autor insiste en pedir confirmación antes de ejecutar el pago.
- Asistente de recordatorios personales: el modelo convierte "kal subah 9 baje meeting yaad dilana" en `{"action":"reminder","task":"meeting","date":"<mañana>","time":"09:00"}`; encaja en una aplicación de escritorio ligera porque Q4_K_M ocupa 1,32 GB y puede correr con el resto del sistema en una máquina de 8 GB de RAM.
- Demo de asistente por voz published por el autor (enlace en el README): combinación de ASR, el modelo de acciones y un TTS para comandos de escritorio sin depender de la nube.
- Resolución de consultas de transporte: búsqueda de trenes en lenguaje natural con desambiguación de fechas relativas; el modelo devuelve `ask` si falta el día, lo que evita alucinar una fecha.
- Pedidos de comida automatizados: extracción de producto y cantidad ("do samose" → `quantity` 2 con el texto original del usuario) para integrar con el backend de una tienda local.
- Normalización en sistemas de atención al cliente para usuarios romanizados: si el mensaje no encaja con las cinco acciones, la salida `none` permite enrutar a un flujo genérico sin inventar una acción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona un 81,8 % para el modelo completo sobre 22 comandos escritos a mano, pero advierte que las cuantizaciones GGUF no se han evaluado por separado. No hay datos de MMLU, HumanEval, GSM8K ni comparativas cuantitativas.

## Requisitos de hardware
- VRAM estimada: Q4_K_M 1,32 GB de pesos; Q8_0 2,08 GB de pesos. Con la ventana de contexto y la caché KV, la inferencia cabe holgadamente en GPU de 8 GB.
- GPU recomendadas: RTX 3060 8 GB, RTX 4060 8 GB, RTX 4090, A100 y H100 (aunque un modelo de ~2 B no aprovecha las GPU de centros de datos).
- Cabe en GPU de consumo en todas las tarjetas comerciales con 6–8 GB VRAM; en CPU funciona cómodamente con 4–8 GB RAM gracias al tamaño del GGUF.
- Opciones de despliegue: llama.cpp (`llama-server -hf pankajpandey-dev/qwen3.5-2b-hinglish-tools-GGUF:Q8_0 --jinja --port 8080`), llama-cpp-python; no se documentan configuraciones para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican medidas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B Hinglish Tools (este) | 1,94 B | No disponible | Apache-2.0 | GGUF (Q4_K_M, Q8_0) | Fine-tune en hinglish para 5 acciones JSON |
| pankajpandey-dev/qwen3.5-2b-hinglish-tools | 1,94 B | No disponible | Apache-2.0 | Safetensors (según repo base) | Modelo base completo con 81,8 % sobre 22 comandos |
| Modelos Qwen3.5 generalistas de ~2 B | ~2 B | No disponible | Apache-2.0 | GGUF, safetensors | No disponibles en la información proporcionada para comparar resultados |
| Alternativas de *tool calling* en hinge/english | No disponible | No disponible | No disponible | No disponible | No disponibles en la información proporcionada |

La comparativa fiable se limita a la pareja de repos del mismo autor: este GGUF no ha sido puntuado, mientras que el modelo base logra 81,8 % sobre 22 comandos tipados.

## Limitaciones y advertencias
- El 81,8 % procede del modelo completo sobre 22 comandos escritos; las cuantizaciones publicadas aquí no están evaluadas y pueden degradar sistemáticamente el formato JSON.
- Solo cinco acciones; cualquier petición fuera de ellas se reduce a `none`.
- Solo mensajes individuales: no se ha entrenado ni validado para conversaciones multi-turno.
- Solo escritura romana (hinglish): el modelo no ha sido validado para alfabeto devanagari.
- Requiere el prompt de sistema de entrenamiento **con el calendario actualizado**; sin él, las fechas relativas (hoy, día de la semana) probablemente serán incorrectas.
- Recomienda invocarse con `enable_thinking: False`; activar el modo *thinking* puede romper la salida JSON.
- Riesgo de alucinación en nombres, importes o campos: el autor advierte explícitamente que hay que pedir confirmación al usuario antes de cualquier pago o reserva real.
- Licencia Apache-2.0: permite uso comercial, pero no se ha verificado el cumplimiento de la licencia de Qwen3.5 en el modelo base; no hay información al respecto en la ficha.
- Sin `mmproj`: no hay capacidad de imagen, pese a que el repositorio lo mencione.
- Repo creado y actualizado el 27 de diciembre de 2026, con 583 descargas y 1 me gusta; señal de validación comunitaria baja.

## Enlaces
- Repositorio GGUF: https://huggingface.co/pankajpandey-dev/qwen3.5-2b-hinglish-tools-GGUF
- Modelo base completo: https://huggingface.co/pankajpandey-dev/qwen3.5-2b-hinglish-tools
- Demo de voz (Space): https://huggingface.co/spaces/pankajpandey-dev/hinglish-voice-assistant
- Otros enlaces (papers, blogs, repos): no disponibles en la información proporcionada
