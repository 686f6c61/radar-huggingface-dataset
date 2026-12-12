# oberoi12/Llama-PropIntent-Qwen2.5-3B-GGUF

## Resumen

Llama-PropIntent-Qwen2.5-3B-GGUF es la version cuantizada en formato GGUF (4 bits, Q4_K_M) del modelo oberoi12/Llama-PropIntent-Qwen2.5-3B-QLoRA, un ajuste fino mediante QLoRA sobre Qwen2.5-3B-Instruct orientado a la extraccion estructurada de intenciones y slots en el dominio proptech (consultas inmobiliarias de alquiler). Lo desarrolla Ratish Oberoi (usuario oberoi12) y su proposito es convertir mensajes libres de potenciales inquilinos en JSON valido con la intencion detectada y los slots rellenados (tipo de inmueble, zona, presupuesto, fechas, mascotas, etc.).

La relevancia de esta publicacion es practica: demuestra que un modelo de 3.085.938.688 parametros, cuantizado a 1,84 GiB, mantiene una precision casi identica a la version bf16 ejecutada en GPU (96,8 % frente a 97,0 % de exactitud de intencion) y puede desplegarse en CPU de portatil con llama.cpp, Ollama o LM Studio. Esto lo hace util para pipelines de extraccion estructurada de bajo coste y baja latencia donde no hay GPU disponible.

El modelo parte de Qwen2.5-3B-Instruct (arquitectura transformer densa, contexto nativo de 32.768 tokens en el modelo base) y hereda la licencia Qwen Research, que restringe el uso a investigacion y evaluacion, sin permiso comercial. El entrenamiento se realizo con un system prompt fijo (esquema JSON y reglas de etiquetado) que debe reproducirse en inferencia para obtener el rendimiento publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-3B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; el ejemplo de uso emplea `-c 4096` y `n_ctx=2048` |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, 1,84 GiB) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial); datos de ajuste bajo Llama 3.1 Community License |
| Formato de pesos | GGUF (llama.cpp); el modelo padre QLoRA en formato PEFT/safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2.5, con 3.085.938.688 parametros, sobre el que se aplico un ajuste fino QLoRA (cuantizacion de 4 bits del modelo base durante el entrenamiento y adaptadores de bajo rango). Posteriormente, el adaptador se fusiono con Qwen2.5-3B-Instruct y el resultado se cuantizo a Q4_K_M con llama.cpp, generando un unico fichero GGUF de 1,84 GiB. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que los datos de ajuste se generaron con Meta Llama 3.1.

La innovacion principal no es arquitectonica sino de especializacion: el modelo fue entrenado con un system prompt fijo que contiene el esquema JSON de salida y las reglas de etiquetado, y espera el turno de usuario con el formato `Today: YYYY-MM-DD (Weekday)\nMessage:\n<enquiry>`. Esta restriccion de formato es clave: la evaluacion publicada (400 consultas de test reservadas, decodificacion greedy) se realizo con ese mismo contrato de entrada, por lo que el rendimiento fuera de ese esquema no esta garantizado. La cuantizacion Q4_K_M conserva practicamente toda la precision del adaptador en bf16 (JSON valido 100,0 % en ambos casos; exactitud de intencion 96,8 % frente a 97,0 %; micro-F1 de slots 0,969 frente a 0,978; exact match 80,2 % frente a 87,2 %).

## Capacidades

- Extraccion estructurada de intenciones y slots en dominio inmobiliario: genera JSON valido con intencion y entidades (tipo de inmueble, zona, presupuesto, fechas, mascotas, numero de habitaciones).
- Generacion de texto conversacional heredada de Qwen2.5-3B-Instruct.
- Salida JSON estrictamente formateada (100,0 % de JSON valido en la evaluacion publicada con el system prompt del repositorio).
- Procesamiento de consultas en lenguaje natural informal (por ejemplo, "hiya can I see the 2 bed in Clapham sat morning? budget £1.2k pcm, got a dog").
- Manejo de fechas relativas mediante el contexto temporal inyectado en el turno de usuario (`Today: ...`).
- Capacidades multilingues limitadas: la model card declara solo ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Triaje automatico de consultas de alquiler: el modelo recibe el mensaje de un inquilino y devuelve un JSON con la intencion (visita, informacion, solicitud) y los slots extraidos, lo que permite enrutar cada consulta al equipo o flujo correspondiente sin intervencion manual.
- Rellenado de formularios en portales inmobiliarios: a partir de un mensaje libre, se precargan campos estructurados (zona, presupuesto en libras por mes, numero de habitaciones, fechas de visita) reduciendo la friccion en la captacion de leads.
- Preprocesado para CRM inmobiliario: el JSON de salida se ingesta directamente en un CRM o base de datos, normalizando consultas heterogeneas en registros consistentes; el 100 % de JSON valido en la evaluacion lo hace apto para pipelines automatizados.
- Despliegue en entornos sin GPU: con 1,84 GiB en Q4_K_M, el modelo corre en CPU de portatil mediante llama.cpp u Ollama, lo que permite procesar consultas en oficinas de agencia o en el borde sin infraestructura de aceleradores.
- Enriquecimiento de conversaciones de chat web: integrado en el endpoint `/v1/chat/completions` compatible con OpenAI que expone llama-server, se puede insertar como paso de extraccion dentro de un chatbot de atencion al cliente existente.
- Filtrado y priorizacion de leads: la intencion y los slots detectados permiten puntuar y ordenar consultas por urgencia o ajuste al inventario disponible, usando la salida estructurada como entrada de un motor de reglas.
- Prototipado y evaluacion de esquemas de extraccion: al ser un modelo pequeno y de licencia de investigacion, sirve para validar rapidamente disenos de esquema JSON y reglas de etiquetado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 400 consultas de test reservadas, decodificacion greedy:

| Modelo | JSON valido | Exactitud de intencion | Micro-F1 de slots | Exact match |
|---|---:|---:|---:|---:|
| LoRA adapter, bf16 (vLLM, GPU) | 100,0 % | 97,0 % | 0,978 | 87,2 % |
| Este GGUF, Q4_K_M (llama.cpp, CPU) | 100,0 % | 96,8 % | 0,969 | 80,2 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q4_K_M ocupa 1,84 GiB y la inferencia en CPU necesita aproximadamente 2-3 GiB de RAM segun el contexto configurado.
- GPU recomendadas: no disponibles ni necesarias; cualquier GPU con al menos 4 GB de VRAM puede alojar el modelo, pero el caso de uso documentado es CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, etc.) e incluso en CPU de portatil.
- Opciones de despliegue: llama.cpp (`llama-server` con endpoint OpenAI-compatible), Ollama (`ollama run hf.co/...`), LM Studio y llama-cpp-python.
- Latencia y throughput: no se publican cifras concretas; la model card solo indica que se ejecuto en CPU con llama.cpp. El contexto de ejemplo es de 2048-4096 tokens, muy por debajo del maximo del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-PropIntent-Qwen2.5-3B-GGUF | 3.085.938.688 | 32.768 (base) | Extraccion estructurada proptech, GGUF Q4_K_M | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct | 3.085.938.688 | 32.768 | Instruccion general | Qwen Research (no comercial) | Hugging Face |
| Llama 3.2 3B Instruct | 3.000 millones aprox. | 128.000 | Instruccion general | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a modelos de la misma escala porque no se dispone de datos de benchmarks comunes entre ellos en la informacion proporcionada; no es posible afirmar superioridad o inferioridad en tareas generales sin esas mediciones.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial (investigacion y evaluacion); cualquier despliegue en produccion comercial requiere autorizacion expresa del titular de la licencia.
- Los datos de ajuste se generaron con Meta Llama 3.1 y estan sujetos adicionalmente a la Llama 3.1 Community License, lo que anade obligaciones de atribucion y restricciones.
- El modelo depende de un system prompt fijo y de un formato de turno de usuario concreto (`Today: ...\nMessage:\n...`); usarlo fuera de ese contrato degrada la calidad de la extraccion.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion en slots no presentes en el mensaje: el exact match cae al 80,2 % en la version cuantizada, lo que implica que aproximadamente una de cada cinco salidas no coincide exactamente con la referencia.
- La cuantizacion Q4_K_M reduce el exact match en 7 puntos porcentuales respecto al adaptador bf16 (80,2 % frente a 87,2 %), aunque la exactitud de intencion y el micro-F1 de slots apenas varian.
- Modelo muy especializado: su rendimiento en tareas generales de generacion de texto no esta medido y probablemente sea inferior al de Qwen2.5-3B-Instruct sin ajustar.
- Sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oberoi12/Llama-PropIntent-Qwen2.5-3B-GGUF
- Modelo padre (QLoRA): https://huggingface.co/oberoi12/Llama-PropIntent-Qwen2.5-3B-QLoRA
- Repositorio de codigo: https://github.com/ratishoberoi/propintent-qlora
- Demo (Space): https://huggingface.co/spaces/oberoi12/propintent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Licencia Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/blob/main/LICENSE
