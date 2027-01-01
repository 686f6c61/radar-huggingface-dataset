# shadowtalkai/Shadow-Core-1.7B-Demo

## Resumen

Shadow-Core-1.7B-Demo es un modelo de generacion de texto afinado y publicado por shadowtalkai, presentado como el componente de inferencia local y offline del asistente ShadowTalk AI. Segun la model card, se trata de una version modificada (fine-tuned, fusionada y cuantizada) de un modelo base con licencia Apache-2.0; el autor no identifica explicitamente el modelo base en la informacion disponible, aunque las etiquetas del repositorio incluyen `qwen3`.

El modelo se distribuye en formato GGUF y en pesos fp16 safetensors, con el objetivo declarado de ejecutarse integramente en CPU dentro del navegador mediante wllama (WebAssembly de llama.cpp, con SIMD), sin WebGPU y sin conexion a internet. Esta pensado para tareas de escritura, resumenes, apoyo al estudio, codigo corto y matematicas sencillas en un entorno de privacidad estricta, donde los datos del usuario no salen del dispositivo.

Su relevancia actual es practica: ocupa el nicho de asistentes on-device en navegador sin instalacion ni GPU, con despliegue via PWA y un tamano de repositorio de 5,7 GB que incluye cuantizaciones GGUF, pesos fusionados y un adaptador LoRA. Las etiquetas del repositorio incluyen `endpoints_compatible`, lo que sugiere compatibilidad con APIs de tipo endpoint, aunque no se detalla el grado de compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base tipo qwen3 segun las etiquetas; no especificada formalmente en la model card) |
| Parametros totales | 1.700 millones (segun el nombre del modelo; recuento sin verificar y no inferido de los pesos) |
| Parametros activos | No aplica (el modelo no se presenta como MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada de wllama: `n_ctx: 4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M (recomendada) y Q4_0; pesos fp16 safetensors fusionados; adaptador LoRA |
| Idiomas soportados | No disponible en la model card (no hay lista explicita de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors (fp16 fusionados); LoRA adapter en directorio aparte |

## Arquitectura y entrenamiento

La informacion disponible describe un proceso de ajuste, fusion de pesos y cuantizacion a partir de un modelo base Apache-2.0, sin detallar la arquitectura ni el numero de tokens de entrenamiento. Las etiquetas del repositorio apuntan a una base de la familia Qwen3, y la model card indica que el resultado es un modelo de conversacion y generacion de texto de aproximadamente 1,7B de parametros con un contexto configurado de 4096 tokens.

El entrenamiento declarado se orienta a un asistente de proposito generalista en escritura, resumenes, apoyo al estudio, codigo corto y matematicas simples. El system prompt incluido en la model card no define el modelo como asistente de negocio, sino como un asistente offline con identidad marcada: describe al fundador del producto y las caracteristicas de ShadowTalk AI, e instruye a no inventar co-fundadores, inversores o rondas de financiacion. No se documentan etapas de RLHF o DPO, tamanos del dataset ni composicion del corpus de ajuste. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

Las etiquetas recomiendan `chat_template_kwargs: { enable_thinking: false }`, lo que indica que la plantilla de chat puede incluir etiquetas think propias de modelos de razonamiento; la configuracion por defecto recomendada es desactivar ese modo.

## Capacidades

- Generacion de texto y conversacion multi-turno en el navegador (wllama WebAssembly, CPU).
- Escritura y redaccion: borradores, reescritura, correos y textos cortos.
- Resumenes de documentos y notas.
- Apoyo al estudio y explicaciones breves.
- Generacion y explicacion de codigo corto.
- Matematicas simples.
- Tool calling / function calling: no especificado en la model card.
- Razonamiento multi-paso y agentes: no especificado en la model card.
- Multilingue: no especificado (no hay lista de idiomas publicada).
- Capacidades especiales: perfil de asistente offline con identidad de producto definida en el system prompt; opcion de modo de razonamiento mediante etiquetas think controlables desde la plantilla de chat; compatibilidad con PWA y almacenamiento cifrado AES-256-GCM en IndexedDB fuera del modelo.

## Casos de uso

- Asistente offline en navegador: el modelo se carga con wllama (`n_ctx: 4096`, `n_gpu_layers: 0`) y ofrece un chat que funciona sin red. Es adecuado porque el despliegue esta disenado y probado para CPU via WebAssembly, sin GPU ni instalacion.
- Procesamiento de datos sensibles en dispositivos personales: con un perfil de 4096 tokens y pesos Q4_K_M (~1 GB en disco), se puede ejecutar en un portatil domestico para redactar o resumir notas confidenciales sin trafico saliente. La privacidad local es el criterio principal, no el rendimiento maximo.
- Integracion en PWA autoalojada: el repositorio incluye el ajuste de cabeceras COOP/COEP (`Cross-Origin-Opener-Policy: same-origin`, `Cross-Origin-Embedder-Policy: require-corp`) y soporte de wllama `.wasm` cacheado, lo que permite montar un asistente instalable con service worker y funcionamiento completo sin conexion.
- Redaccion de texto corto en movil o portatil de gama media: la opcion Q4_0 esta indicada para CPUs donde se busca mayor velocidad a cambio de calidad ligeramente inferior; es util en tareas de correos, resumenes y notas donde el tiempo de espera por token debe ser bajo.
- Generacion de codigo corto en pipelines de desarrollo offline: snippets de funciones, explicaciones de errores y pequeñas reorganizaciones de codigo, sin enviar el codigo a servidores externos. Para repositorios grandes no es adecuado porque el contexto efectivo esta limitado a 4096 tokens.
- Estudio y repaso asistido: el modelo esta entrenado para apoyo al estudio y explicaciones breves; con temperature 0.3, top_k 40, top_p 0.9 y max_tokens 512, el ajuste recomendado prioriza respuestas estables y concisas.
- Soporte de marca y contenido FAQ: el system prompt incluido ya contiene hechos concretos sobre ShadowTalk AI y su fundador, por lo que el modelo puede responder preguntas de producto de forma consistente si se usa ese prompt; su utilidad depende de mantener el texto del prompt sin cambios y no extrapolar inventando detalles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con modelos similares. Tampoco se publican medidas de latencia o throughput en tokens por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo principal, que se ejecuta en CPU via wllama WebAssembly; para los pesos fp16 safetensors harian falta aproximadamente 3,4 GB de memoria solo de pesos (cifra estimativa, no publicada en la model card).
- GPU recomendadas: no disponibles; el ajuste recomendado es `n_gpu_layers: 0` (solo CPU). No se documenta uso de GPU.
- Cabe en GPU de consumo: no especificado; el objetivo declarado es ejecucion en CPU sobre portatiles corrientes.
- Opciones de despliegue: wllama (API 4.x, WebAssembly) en navegador; GGUF tambien es compatible con llama.cpp y derivados (no confirmado explicitamente en la model card); safetensors para inferencia en Python.
- Latencia y throughput: no publicados; la model card recomienda Q4_K_M como opcion principal y Q4_0 como alternativa "posiblemente mas rapida en algunas CPU, menor calidad".
- Requisitos de plataforma: multihilo en navegador requiere las cabeceras COOP/COEP; para uso realmente offline hay que autoalojar y cachear el archivo `.wasm` de wllama junto al modelo en la PWA.
- Tamano de repositorio: 5,7 GB, que incluye las cuantizaciones GGUF, los safetensors fp16 y el adaptador LoRA. No cargar el repositorio completo si solo se necesita un GGUF.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas del modelo base como para emitir una comparativa cuantitativa fiable. A continuacion se indica lo que no esta disponible.

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shadow-Core-1.7B-Demo | 1,7B (segun nombre, sin verificar) | 4096 | No disponible | Apache-2.0 | Hugging Face (GGUF, safetensors, LoRA); en linea desde 2026-12-30 |
| Alternativas de ~1,5B-2B tipo Qwen/Llama | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor declara que el modelo es una modificacion de un modelo base Apache-2.0 pero no identifica su nombre exacto en la model card; conviene verificar la procedencia del base antes de uso comercial.
- El recuento de parametros del repositorio esta marcado como no verificado y el tamano de 5,7 GB del repo no es extrapolable a requisitos de memoria del modelo cargado.
- No hay datos de entrenamiento, dataset ni tokens publicados, por lo que no se pueden evaluar sesgos ni cobertura linguistica; la lista de idiomas no esta publicada.
- Riesgo de alucinacion en tareas abiertas: el system prompt recomendado incluye datos factuales del producto y una instruccion de no inventar co-fundadores, inversores o rondas de financiacion, lo que sugiere que el modelo puede generar contenido plausible sin base real si no se le acota.
- El system prompt incluye un procedimiento de generacion de ejemplos de entrenamiento dirigido a "Claude" y texto incompleto al final del fragmento disponible; conviene revisar y sanear el prompt antes de llevarlo a produccion.
- El contexto efectivo esta limitado a 4096 tokens; no es apto para documentos largos ni conversaciones muy extensas sin estrategias de truncado o RAG.
- Los ajustes de inferencia estan validados para wllama 4.x; cambios de version de la API o del `.wasm` requieren revalidacion.
- El multihilo en navegador exige cabeceras COOP/COEP que pueden romper otros recursos de la aplicacion anfitriona.
- El modelo se orienta a uso en CPU; no se documenta rendimiento con GPU ni cuantizaciones por debajo de Q4_0.
- No hay benchmark publico que respalde las afirmaciones de calidad de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/shadowtalkai/Shadow-Core-1.7B-Demo
- Web del producto: https://shadowtalk-ai.com
- Sandbox de chat: https://shadowtalk-ai.com/chatbot
- Contacto del autor: shadowtalk@shadowtalk-ai.com
- LinkedIn del autor: https://linkedin.com/in/zain-ahmed-917b6b3a6
- Paper: no disponible
- Repositorio de codigo: no disponible
- Demo adicional: no disponible
