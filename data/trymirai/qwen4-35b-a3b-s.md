# trymirai/Qwen4-35B-A3B-S

## Resumen

Mirai's Qwen4-35B-A3B Small Quantization es un checkpoint cuantizado del modelo Qwen4-35B-A3B de Alibaba, publicado por Mirai Labs bajo el identificador `trymirai/Qwen4-35B-A3B-S`. Su objetivo es reducir el coste de memoria y acelerar la inferencia local en Apple silicon mediante una cuantizacion de 2 bits con trellis-coded quantization, manteniendo una calidad cercana al modelo original en BF16.

El modelo conserva la naturaleza multimodal de su base (pipeline `image-text-to-text`) y esta pensado para ejecutarse con la libreria propietaria `uzu` y la CLI `mirai`, distribuidas via Homebrew para macOS 27 o superior. Segun la model card, alcanza 0,1086 KL y un 90,5 % de acuerdo top-1 frente al BF16 en la evaluacion romakl de 20 conversaciones.

Su relevancia actual radica en que demuestra que es posible comprimir un modelo de 35B con arquitectura MoE (15.007.831.543 parametros almacenados) hasta un formato de 2 bits utilizable en portatiles Apple, con mejoras declaradas del 21 % en decodificacion y del 8 % en prefill respecto a la version Mirai S anterior en un M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B); detalles finos no disponibles |
| Parametros totales | 15.007.831.543 (según metadatos del Hub; el nombre indica 35B-A3B, discrepancia no aclarada) |
| Parametros activos | 3B (según el sufijo A3B del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (trellis-coded quantization, QTIP-style); tabla de embeddings n-gram en 4-bit entero; el tag incluye "8-bit" sin detalle |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `uzu`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal de Alibaba, y aplica post-training quantization seguida de quantization-aware distillation. La cuantizacion emplea tail-biting trellis-coded quantization, una variante estilo QTIP en la que los estados inicial y final del trellis coinciden, de modo que no se gastan bits en codificar el estado inicial. Los bits asignados a cada experto se eligen a partir de la KL medida dentro del modelo ya cuantizado, y se aplican rotaciones Hadamard aleatorias sobre bloques de 128x128 para reducir los valores atipicos de los pesos.

La model card no ofrece datos sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base mas alla de su condicion de MoE con 3B de parametros activos.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Capacidad de codigo y agentes inferida de los benchmarks reportados (AppWorld, DABstep, Terminal-Bench 2.1), aunque no se detalla soporte explicito de tool calling.
- Razonamiento multi-paso orientado a tareas de agente, segun las evaluaciones declaradas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Ejecucion local en Apple silicon mediante la CLI `mirai` y la libreria `uzu`.

## Casos de uso

- Asistente multimodal local en portatiles Apple: el modelo acepta imagen y texto y puede ejecutarse con `mirai --model trymirai/Qwen4-35B-A3B-S` en macOS 27 o superior, lo que permite prototipar aplicaciones de vision-lenguaje sin GPU dedicada.
- Automatizacion de tareas de agente en escritorio: los resultados reportados en AppWorld (52 %) y Terminal-Bench 2.1 (71 % en la version anterior) lo sitúan como candidato para agentes que operan herramientas y terminal en entornos locales.
- Analisis de documentos con imagenes: al soportar image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o formularios en flujos de oficina sin enviar datos a la nube.
- Evaluacion y desarrollo de pipelines de cuantizacion: el checkpoint sirve como referencia para investigadores que quieran medir el impacto de la cuantizacion 2-bit con trellis-coded quantization frente al BF16 en tareas concretas.
- Prototipado de asistentes de codigo en local: la combinacion de tamano reducido y soporte de agentes permite integrarlo en editores o scripts de desarrollo en equipos Apple.
- Investigacion en compresion de modelos MoE: la asignacion de bits por experto basada en KL medida es un metodo reproducible para estudiar el equilibrio entre tamano y calidad en arquitecturas MoE.

## Benchmarks y rendimiento

| Metrica | Mirai Qwen4-35B-A3B-S | Qwen4-35B-A3B (BF16) |
|---|---|---|
| KL en romakl (20 conversaciones) | 0,1086 | 0 (referencia) |
| Acuerdo top-1 vs BF16 | 90,5 % | 100 % |
| AppWorld | 52 % (version Mirai S anterior) | 52 % |
| DABstep | 71 % (version Mirai S anterior) | 74 % |
| Terminal-Bench 2.1 | 71 % (version Mirai S anterior) | 79 % |

Nota: los resultados de AppWorld, DABstep y Terminal-Bench corresponden a la version Mirai S anterior, no necesariamente al checkpoint actual. La model card indica que la version actual decodifica un 21 % mas rapido y hace prefill un 8 % mas rapido en un M5 Pro respecto a esa version anterior, con la misma calidad.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el repo ocupa 143,3 GB, aunque el checkpoint esta en 2 bits y el tamano real en memoria sera menor.
- GPU recomendadas: no se especifican GPU dedicadas; el objetivo declarado es Apple silicon (probado en M5 Pro).
- Cabe en GPU consumer: no disponible; el enfoque es ejecucion local en Mac con memoria unificada.
- Opciones de despliegue: CLI `mirai` via Homebrew (`brew install --cask mirai`), libreria `uzu`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mejoras relativas del 21 % en decodificacion y 8 % en prefill en M5 Pro frente a Mirai S; valores absolutos no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| trymirai/Qwen4-35B-A3B-S | 15.007.831.543 (3B activos) | no disponible | Apache 2.0 | safetensors (`uzu`) | Cuantizacion 2-bit para Apple silicon |
| Qwen/Qwen4-35B-A3B | 35B (3B activos, segun nombre) | no disponible | Apache 2.0 | safetensors | Modelo base en BF16; referencia de calidad |
| Mirai S (version anterior) | no disponible | no disponible | Apache 2.0 | safetensors (`uzu`) | 21 % mas lento en decodificacion y 8 % en prefill que la version actual |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce degradacion medible: 0,1086 KL y 90,5 % de acuerdo top-1 frente al BF16, con caidas de hasta 8 puntos en Terminal-Bench 2.1 en la version anterior.
- Existe una discrepancia entre el nombre del modelo (35B-A3B) y los parametros almacenados en el Hub (15.007.831.543); conviene verificar el tamano real antes de planificar despliegues.
- La ejecucion depende de la libreria `uzu` y la CLI `mirai`, ambas de Mirai Labs, y de macOS 27 o superior; no hay soporte documentado para otros ecosistemas.
- No se detallan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion de riesgos en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo cuantizado, puede amplificar errores del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir tambien su propia licencia y condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Qwen4-35B-A3B-S
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de cuantizacion: https://trymirai.com/blog/quantization
- Repositorio Uzu: https://github.com/trymirai/uzu#development
