# sebekblessing/jakoffline-qwen3.5-0.8b

## Resumen
JakOffline Qwen3.5-0.8B es un modelo de lenguaje multimodal de texto e imagen derivado de Qwen/Qwen3.5-0.8B, afinado por el usuario sebekblessing (copyright de Adi Irfan) para asistencia sobre transporte publico de Yakarta y Jabodetabek. El problema que resuelve es la consulta de rutas e informacion de transporte (TransJakarta, Mikrotrans, MRT Jakarta, LRT Jakarta, LRT Jabodebek, KRL Commuter Line y KA Bandara) en entornos completamente sin conexion.

El modelo esta disenado para ejecutarse en dispositivo junto a un enrutador offline determinista GTFS RAPTOR, con soporte de tool calling y cuantizaciones GGUF orientadas a movil y escritorio. Se distribuye en checkpoint fusionado de Hugging Face (safetensors) y en dos GGUF (Q4_K_M y Q8_0), lo que facilita su despliegue en iOS con Metal, Android con Vulkan o CPU, y Linux, macOS y Windows.

Su relevancia actual radica en el caso de uso: un asistente de transporte urbano funcional sin red, con ventana de contexto propia de la familia Qwen3.5, y una licencia no comercial que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (fine-tuning de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0.8B (segun nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (505 MB) y Q8_0 (775 MB); checkpoint safetensors sin cuantizar |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | CC BY-NC-SA 4.0 para el artefacto afinado (base Qwen3.5-0.8B bajo Apache-2.0) |
| Formato de pesos | safetensors (checkpoint fusionado) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, una arquitectura transformer de la familia Qwen3.5 con capacidad image-text-to-text, segun el pipeline declarado. Sobre esa base se ha aplicado un proceso de fine-tuning del que se publica el adaptador LoRA (sebekblessing/jakoffline-qwen3.5-0.8b-lora) y el dataset asociado (sebekblessing/jakoffline-jakarta-transit-dataset). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO.

La innovacion principal del artefacto no es arquitectonica sino de aplicacion: el modelo se empareja con un enrutador determinista GTFS RAPTOR para resolver de forma fiable rutas de transporte, dejando al LLM la tarea conversacional y de tool calling. El repositorio incluye config.json, tokenizer.json y chat_template.jinja, junto con los GGUF listos para llama.cpp. El autor reporta latencias orientativas de aproximadamente 150 ms en GPU Vulkan de escritorio y 450-550 ms en GPU Metal de iPhone con la cuantizacion Q4_K_M.

## Capacidades
- Generacion de texto conversacional y atencion al pasajero en indonesio e ingles.
- Razonamiento y resolucion de consultas de transporte en Yakarta y Jabodetabek.
- Soporte de tool calling para integrarse con el enrutador GTFS RAPTOR offline y otras herramientas deterministas.
- Capacidad multimodal image-text-to-text heredada de la base Qwen3.5 (pipeline declarado en Hugging Face).
- Ejecucion 100% offline en dispositivo (movil y escritorio) junto a un motor de enrutado local.
- Multi-turno conversacional segun la etiqueta "conversational".

## Casos de uso
- Consulta de rutas offline en movil: el modelo interpreta la pregunta del usuario en indonesio y llama a la herramienta de enrutado GTFS RAPTOR local para devolver un itinerario TransJakarta, MRT o KRL sin conexion.
- Asistente de pasajeros sin cobertura de red: integrado en una app iOS o Android que corre el GGUF Q4_K_M en Metal o Vulkan, resuelve dudas sobre horarios, paradas y transbordos en metro, autobus y tren.
- Soporte de microtransporte: consultas sobre rutas Mikrotrans y ultimo kilometro, donde el modelo genera explicaciones y delega el calculo exacto en el routeador determinista.
- Integracion multimodal para lectura de carteles o mapas: gracias al pipeline image-text-to-text, puede ayudar a interpretar imagenes enviadas por el usuario para extraer el origen o destino y luego llamar al routeador.
- Atencion al cliente en comercios y hoteles de Yakarta: el modelo responde preguntas sobre como llegar a destinos usando transportes publicos, con baja latencia en dispositivo.
- Investigacion sobre LLM offline en transporte publico: el dataset y el adaptador LoRA permiten estudiar recuperacion exacta de rutas mediante LLM + herramientas deterministas, replicable a otras redes GTFS.
- Demostracion de despliegue GGUF en llama.cpp para escritorio: prototipos con Linux, macOS y Windows para validar latencias y consumo en Vulkan/CPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta latencias orientativas de inferencia con la cuantizacion Q4_K_M: ~150 ms en GPU Vulkan de escritorio y ~450-550 ms en GPU Metal de iPhone, sin cifras de throughput ni resultados en MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; los tamanos de GGUF (505 MB Q4_K_M, 775 MB Q8_0) sugieren un requisito bajo, pero el autor indica no inferir del recuento de parametros sin verificar.
- GPU recomendadas: no hay lista oficial; el modelo declara ejecucion en iPhone Metal GPU, GPU Vulkan en Android y escritorio, y CPU.
- Compatibilidad consumer: por tamano (0.8B) y cuantizaciones GGUF resultaria apto para GPU de consumo, aunque no se especifica oficialmente.
- Opciones de despliegue: llama.cpp (GGUF), transformers (safetensors), y el runtime propio jakoffline-rs.
- Latencia reportada: ~150 ms (Vulkan desktop) y ~450-550 ms (iPhone Metal) con Q4_K_M; no disponible para Q8_0 ni para transformadores sin cuantizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JakOffline Qwen3.5-0.8B | 0.8B | no disponible | id, en | CC BY-NC-SA 4.0 (base Apache-2.0) | Hugging Face, GGUF, LoRA, dataset |
| Qwen/Qwen3.5-0.8B (base) | 0.8B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Modelos offline de enrutado GTFS | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada con alternativas equivalentes especializadas no esta disponible en la informacion proporcionada; el unico comparable directo es el modelo base Qwen3.5-0.8B del que deriva.

## Limitaciones y advertencias
- Licencia no comercial: CC BY-NC-SA 4.0 prohibe expresamente productos comerciales, apps con publicidad, APIs de pago y redistribucion comercial sin permiso. La base Qwen3.5-0.8B sigue bajo Apache-2.0.
- El codigo de la aplicacion (jakoffline-rs) se distribuye bajo GNU AGPL-3.0, con las obligaciones copyleft derivadas.
- Dominio restringido a Yakarta y Jabodetabek; el comportamiento fuera de esa red de transporte no esta documentado.
- Idiomas limitados a indonesio e ingles; no se reporta soporte de otros idiomas.
- Riesgo de alusinacion en rutas si el modelo se usa sin el enrutador determinista GTFS RAPTOR, para el que esta disenado.
- No se han publicado benchmarks; no hay evidencia publica comparable de calidad frente a modelos de proposito general del mismo tamano.
- Contexto maximo no documentado; conviene validarlo antes de integrar conversaciones de multiples turnos.
- El recuento de parametros en la ficha de Hugging Face esta marcado como no verificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sebekblessing/jakoffline-qwen3.5-0.8b
- Adaptador LoRA: https://huggingface.co/sebekblessing/jakoffline-qwen3.5-0.8b-lora
- Dataset: https://huggingface.co/datasets/sebekblessing/jakoffline-jakarta-transit-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
