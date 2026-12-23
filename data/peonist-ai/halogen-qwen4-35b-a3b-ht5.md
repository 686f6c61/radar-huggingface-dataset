# peonist-ai/halogen-qwen4-35b-a3b-ht5

## Resumen

halogen-qwen4-35b-a3b-ht5 es una cuantizacion de 5 bits de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de aproximadamente 35 000 millones de parametros totales y unos 3000 millones activos por token, publicado por peonist-ai. No es un modelo nuevo, sino un checkpoint derivado del original de Qwen en el formato propietario `.hgn` del motor de inferencia halogen, disenado especificamente para acelerar hardware AMD Strix Halo (arquitectura gfx1151, Ryzen AI Max+ 395).

Su relevancia reside en el enfoque: frente a las cuantizaciones habituales en GGUF para llama.cpp, este repositorio empaqueta el modelo junto a un motor dedicado (halogen-flash-server) con decodificacion especulativa mediante drafters entrenados, una tabla de lookup n-gram y soporte nativo de vision, todo orientado a inferencia local de alta concurrencia sobre una APU con memoria unificada. El checkpoint principal ocupa 23,4 GB, con una divergencia KL de 0,035 respecto al BF16 original y un 92,3 % de coincidencia en el token top-1.

La limitacion critica es que los pesos no cargan en transformers, vLLM ni llama.cpp: solo funcionan con halogen 0.24.0 o superior, y el modelo base Qwen4-35B-A3B no aparece en la informacion proporcionada con especificaciones detalladas, por lo que varios datos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantizado en formato HT de halogen con pesos trellis-coded |
| Parametros totales | 35B (segun el nombre del modelo base Qwen4-35B-A3B; no se detalla el desglose exacto) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible (se mencionan prompts de 30 391 tokens en las mediciones de prefill, sin declarar el maximo oficial) |
| Tipos de cuantizacion | 5 bits por peso (formato HT); el drafter de bloques usa mezcla de 4 y 8 bits; existe una variante hermana de 4 bits (ht4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con licencia adicional LICENSE-DFlash2 para el drafter de bloques) |
| Formato de pesos | `.hgn` (formato propietario de halogen); no compatible con safetensors, GGUF ni otros formatos estandar |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B original, que emplea una arquitectura de mezcla de expertos con aproximadamente 35 000 millones de parametros totales y unos 3000 millones activos por token. El checkpoint almacena el tronco y los expertos enrutados como pesos trellis-coded a 5 bits por peso (formato HT de halogen). No se proporcionan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones del preentrenamiento), ya que la model card solo describe el proceso de cuantizacion y empaquetado.

La innovacion tecnica del repositorio no esta en el modelo base sino en el ecosistema de inferencia que lo acompana. El paquete incluye una tabla de lookup n-gram de 20,5 GB que el modelo lee en la capa 1 y que se carga bajo demanda desde disco mediante cache de ficheros (nunca residente en memoria), dos drafters entrenados para decodificacion especulativa (un draft head MTP de 510 MB y un drafter de bloques DFlash2 de 305 MB con cuantizacion mixta 4/8 bits, que es el predeterminado) y una torre de vision opcional de 893 MB. El motor soporta decodificacion concurrente de 17 a 64 streams en una sola pasada, prompt lookup bajo muestreo manteniendo la distribucion exacta, y selecciona el motor segun el checkpoint indicado.

## Capacidades

- Generacion de texto con modos de razonamiento thinking y non-thinking, controlables mediante niveles de `reasoning_effort` definidos en la plantilla del modelo.
- Tool calling y function calling operativos a traves de la API compatible con OpenAI del servidor halogen.
- Capacidades de agente y razonamiento multi-paso, con mediciones especificas sobre trazas de peticiones de chat, codigo, herramientas y agentes.
- Capacidades de vision opcionales: la torre de vision (`qwen4-35b-a3b-vision.hgn`) se activa con la variable `HALOGEN_VISION_TOWER=1`; sin ella no se carga nada para imagenes.
- Decodificacion especulativa integrada mediante dos drafters entrenados, con seleccion por variable de entorno (`HALOGEN_DRAFTER=mtp` para el draft head, drafter de bloques por defecto).
- Alta concurrencia: modo concurrente activado por defecto con 17 a 64 streams decodificando en una pasada.
- Prompt lookup bajo muestreo que preserva la distribucion de salida exacta.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en estaciones AMD Strix Halo: el caso principal es servir el modelo en una maquina Ryzen AI Max+ 395 con 128 GB de memoria unificada, usando el contenedor halogen-flash-server con acceso a `/dev/kfd` y `/dev/dri`; el checkpoint de 23,4 GB y la cache de la tabla n-gram de hasta 20,5 GB caben holgadamente en esa configuracion.
- Servicio multi-sesion para equipos pequenos: con el modo concurrente activo y `HALOGEN_KV_SLOTS=32`, el servidor mantiene hasta 32 streams decodificando simultaneamente a 537 tok/s agregados en modo greedy, adecuado para un servidor interno de asistente de codigo o chat compartido por un equipo.
- Asistente de programacion con tool calling: la API compatible con OpenAI en el puerto 8731 permite integrar el modelo en clientes tipo IDE y pipelines de CI/CD que invocan herramientas; las mediciones sobre prompts de codigo cortos con respuestas de 256 tokens alcanzan 126 tok/s en un stream greedy.
- Procesamiento de documentos largos con imagenes: activando la torre de vision (`HALOGEN_VISION_TOWER=1`), el modelo puede analizar capturas, diagramas o paginas escaneadas junto a prompts de hasta 30 391 tokens, con un prefill de 4340 tok/s en ese tamano.
- Agentes autonomos de varios pasos: el soporte de tool calling, los modos de razonamiento con `reasoning_effort` y el rendimiento medido sobre trazas reales de agente (145 tok/s greedy en un stream) lo hacen viable para bucles de razonamiento multi-paso en local sin depender de la nube.
- Prototipado y evaluacion de cuantizaciones: para investigadores que comparan fidelidad de cuantizacion, este checkpoint ofrece metricas publicadas frente al BF16 (KL 0,035 y 92,3 % de coincidencia top-1) y una variante hermana de 4 bits (KL 0,067, 89,4 %) para estudiar el compromiso entre memoria y fidelidad.
- Despliegue air-gapped con descarga diferida: la opcion `HALOGEN_DOWNLOAD=peonist-ai/halogen-qwen4-35b-a3b-ht5` permite que el servidor descargue checkpoint, tabla, drafter y tokenizer en el primer arranque, util en entornos con proxy controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion y de rendimiento del motor:

| Metrica | 4-bit (ht4) | 5-bit (ht5) |
|---|---|---|
| Divergencia KL frente a BF16 (menor es mejor) | 0,067 | 0,035 |
| Coincidencia en el token top-1 | 89,4 % | 92,3 % |

Rendimiento medido en una maquina Ryzen AI Max+ 395 (128 GB, ~117 W de potencia de paquete) con el motor 0.24.0, el drafter de bloques y la API HTTP:

| Escenario | tok/s |
|---|---|
| 1 stream, decode | 126 greedy / 113 sampled |
| 8 streams, decode (total) | 328 greedy / 302 sampled |
| 32 streams, decode (total) | 537 greedy / 532 sampled |
| Prefill, prompt de 12 181 tokens | 4480 |
| Prefill, prompt de 30 391 tokens | 4340 |
| 1 stream sobre trazas reales de chat, codigo, tool y agente | 145 greedy / 137 sampled |

Las mediciones de decode usan `HALOGEN_KV_SLOTS=32` (el valor por defecto es 8) y respuestas de 256 tokens; el prefill se mide como tiempo hasta el primer token de un prompt en frio, mediana de dos ejecuciones promediada.

## Requisitos de hardware

- Memoria: el checkpoint ocupa 23,4 GB; hay que prever hasta 20,5 GB adicionales de cache de ficheros para la tabla n-gram (no residente), 305 MB para el drafter de bloques y, opcionalmente, 893 MB para la torre de vision, mas el pool KV y la memoria de trabajo del servidor. En la practica se recomienda una maquina con 128 GB de memoria unificada, como la Ryzen AI Max+ 395 usada en las mediciones, aunque el consumo real de VRAM equivale a la memoria compartida de la APU.
- GPU: disenado exclusivamente para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). No hay soporte documentado para A100, H100, RTX 4090 ni otras GPU.
- GPU de consumo: no aplica; el modelo no cabe en GPU de consumo con VRAM dedicada y los pesos `.hgn` no cargan en motores genericos.
- Despliegue: solo mediante halogen-flash-server 0.24.0 o superior, en contenedor Podman o Docker (`ghcr.io/peonist-ai/halogen-flash-server:0.24.0`), con acceso a `/dev/kfd` y `/dev/dri`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 4340 a 4480 tok/s para prompts de 12k a 30k tokens; decode de 126 tok/s en un stream greedy y hasta 537 tok/s agregados con 32 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halogen-qwen4-35b-a3b-ht5 | 35B totales / 3B activos (MoE), 5 bits | No disponible | KL 0,035 vs BF16; 126 tok/s decode en 1 stream (Strix Halo) | Apache 2.0 | Solo halogen-flash-server en AMD Strix Halo |
| halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos (MoE), 4 bits | No disponible | KL 0,067 vs BF16; ~5 GB menos de memoria | Apache 2.0 | Solo halogen-flash-server en AMD Strix Halo |
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos (MoE) | No disponible | Referencia de fidelidad (KL 0) | Apache 2.0 | Hugging Face; requiere hardware de mayor memoria |

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base Qwen4-35B-A3B en la informacion proporcionada, por lo que no se pueden comparar rendimientos de tarea (razonamiento, codigo, matematicas) frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Incompatibilidad total con el ecosistema estandar: los pesos estan en formato `.hgn` y no cargan en transformers, vLLM ni llama.cpp; el widget de Hugging Face esta desactivado deliberadamente porque ningun motor del Hub puede cargarlos.
- Dependencia de hardware unico: solo funciona en AMD Strix Halo (gfx1151) con el driver configurado y el servidor halogen 0.24.0 o superior; no hay soporte documentado para GPU NVIDIA, AMD discretas ni CPU.
- Requisito de memoria elevado: el checkpoint (23,4 GB) mas la cache de la tabla n-gram (hasta 20,5 GB) exigen una maquina con memoria unificada amplia; no cabe en GPU de consumo.
- Licencia del drafter: el drafter de bloques DFlash2 tiene su propia licencia (LICENSE-DFlash2) distinta de la Apache 2.0 del checkpoint, que debe revisarse antes de uso comercial.
- Fidelidad imperfecta: aunque la cuantizacion de 5 bits es cercana al BF16 (KL 0,035, 92,3 % de coincidencia top-1), sigue habiendo divergencia respecto al modelo original, con el riesgo de alucinacion y deriva que ello implica en tareas sensibles.
- Idiomas y sesgos: no se documentan los idiomas soportados ni sesgos conocidos; la model card no incluye informacion sobre evaluaciones de seguridad, sesgo o toxicidad.
- Contexto maximo no declarado: las mediciones llegan a 30 391 tokens de prompt, pero no se especifica la longitud de contexto oficial del modelo base, lo que dificulta planificar despliegues con ventanas muy largas.
- Madurez del proyecto: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el motor y los formatos son propietarios de un proyecto pequeno, con el riesgo de soporte y continuidad que ello conlleva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Variante de 4 bits: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor de inferencia halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Documentacion de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentacion de imagenes y vision: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.24.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
