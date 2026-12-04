# pankaj0/llama-3.2-3b-asr-sft-merged

## Resumen

`pankaj0/llama-3.2-3b-asr-sft-merged` es un ajuste fino supervisado (SFT) del modelo Llama-3.2-3B-Instruct de Meta, orientado especificamente a la correccion de errores en transcripciones automaticas de voz (ASR) dentro del dominio de sistemas embebidos y firmware. Lo desarrolla el usuario independiente pankaj0 y se distribuye como modelo fusionado (adapter LoRA ya combinado con los pesos base) a partir del checkpoint cuantizado en 4 bits de Unsloth.

El problema que aborda es concreto: los motores ASR comerciales fallan sistematicamente con jerga tecnica, nombres de registros de hardware, direcciones de memoria, comandos de consola y homofonos foneticos (por ejemplo, transcribir "serial port UART3" como "cereal port UART3", o "esptool.py" como "esptool dot pie"). El modelo recibe la transcripcion ruidosa y devuelve una version limpia, con terminologia correcta y formateo Markdown de registros, perifericos y comandos entre comillas invertidas.

Con 3.212.749.824 parametros y una ventana de contexto heredada de Llama 3.2 (128.000 tokens), es un modelo pequeno y desplegable en hardware modesto, pensado para integrarse como etapa de post-procesado en pipelines de voz a texto. Su relevancia actual radica en que ataca un nicho poco cubierto por los modelos generalistas: la normalizacion tecnica de transcripciones en ingles para documentacion de firmware y depuracion de sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino SFT con LoRA fusionado |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2, sin confirmar por el autor) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba en 4 bits; el repo distribuido contiene safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria peft) |
| Tamano del repositorio | 6.4 GB |
| Modelo base | unsloth/Llama-3.2-3B-Instruct-bnb-4bit |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de Meta con atencion por grupos (GQA) y RoPE, y le aplica un ajuste fino supervisado mediante un adaptador LoRA entrenado con la libreria Unsloth. El adaptador se ha fusionado con los pesos base para producir un checkpoint unico en safetensors, lo que simplifica el despliegue al eliminar la necesidad de cargar el adaptador por separado.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. El enfasis declarado del entrenamiento esta en pares entrada-salida del tipo "transcripcion ASR ruidosa" frente a "transcripcion limpia y tecnicamente correcta", con ejemplos que cubren registros de hardware (RCC_AHB1ENR, WWDG_CR, DMA_SxCR, CFSR), direcciones hexadecimales, perifericos (SPI1, UART3, GPIOC), herramientas de linea de comandos (esptool.py, nrfjprog, west) y terminologia de sistemas operativos de tiempo real como FreeRTOS y NuttX. La innovacion principal no es arquitectonica sino de dominio: la fusion del adaptador y la especializacion en formateo automatico de identificadores tecnicos con comillas invertidas.

## Capacidades

- Correccion fonetica y de homofonos en transcripciones ASR: convierte "cereal stored data bus" en "serial data bus", "COULD bus" en "CAN bus" o "link reg is ter" en "link register".
- Formateo tecnico automatico: envuelve registros, campos de bits, direcciones de memoria y comandos CLI en formato de codigo inline.
- Normalizacion gramatical y de terminologia: transforma lenguaje coloquial o hablado en estilo de documentacion tecnica de ingenieria, preservando la intencion tecnica exacta.
- Generacion de texto conversacional y de instrucciones tecnicas en ingles.
- Capacidad de razonamiento de multiples pasos heredada del modelo base Llama 3.2 Instruct (no validada especificamente en este ajuste).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este ajuste concreto.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible; el modelo es solo texto.

## Casos de uso

- Post-procesado de dictado tecnico en entornos de desarrollo: un ingeniero dicta una nota sobre un fallo de HardFault y el modelo devuelve la nota con el registro `CFSR`, la direccion `0xE000ED28` y el periferico correctamente formateados, lista para pegar en un issue o en un commit.
- Generacion de documentacion a partir de transcripciones de reuniones de firmware: convierte el audio transcrito de una sesion de depuracion en texto tecnico normalizado, corrigiendo nombres de registros y comandos de herramientas como OpenOCD o nrfjprog.
- Asistentes de voz para soporte de sistemas embebidos: se coloca como etapa posterior al ASR en un asistente que responde consultas sobre configuracion de UART, SPI o FreeRTOS, garantizando que la consulta llegue al backend con los identificadores correctos.
- Limpieza de corpus de transcripciones para entrenamiento: normaliza grandes volumenes de transcripciones ruidosas de charlas tecnicas o tutoriales antes de usarlas como datos de entrenamiento de otros modelos.
- Subtitulado tecnico de videos y webinars de electronica: corrige la jerga de transcripciones automaticas de YouTube u otras plataformas en contenido sobre microcontroladores y RTOS.
- Integracion en pipelines CI/CD de documentacion: un paso automatizado que pasa las transcripciones de notas de voz de los ingenieros por el modelo antes de publicarlas en un wiki interno, reduciendo erratas en terminos tecnicos.
- Correccion de comandos dictados antes de su ejecucion en terminal: el modelo repara comandos como "esptool dot pie" a `esptool.py` y los formatea, reduciendo errores en flujos de trabajo por voz.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test retenido de 30 muestras de transcripciones ASR ruidosas del dominio de sistemas embebidos, segun la model card:

| Metrica | Resultado |
|---|---|
| Word Error Rate (WER) | 0.1755 (17,55 %) |
| Character Error Rate (CER) | 0.1136 (11,36 %) |
| BERTScore (F1) | 0.9787 (97,87 %) |

No se han publicado comparaciones con otros modelos en la informacion disponible. Los resultados por muestra indican un rendimiento variable: desde WER del 0,0 % en casos sencillos (redireccion de consola UART) hasta el 24,1 % en casos con multiples errores encadenados (HardFault y CFSR). El tamano reducido del conjunto de evaluacion (30 muestras) limita la solidez estadistica de estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,4 GB solo para pesos, mas overhead de contexto y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- Cuantizacion en 4 bits (GGUF Q4_K_M): alrededor de 2 GB de pesos, desplegable en GPUs de consumo con 4-6 GB de VRAM.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 para despliegues con alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en cuantizacion de 4 bits; en FP16 requiere 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, transformers con peft; el checkpoint fusionado en safetensors es compatible con el stack estandar de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pankaj0/llama-3.2-3b-asr-sft-merged | 3,2 B | no disponible | Correccion ASR tecnica (ingles) | no disponible | Hugging Face |
| Llama-3.2-3B-Instruct (Meta) | 3,2 B | 128 K | Instrucciones generales | Llama 3.2 Community License | Hugging Face, amplia adopcion |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Instrucciones generales multilingue | Apache 2.0 | Hugging Face |
| Whisper large-v3 (OpenAI) | 1,55 B | 30 s de audio | Reconocimiento de voz (ASR) | MIT | Hugging Face, OpenAI |

La comparacion con Whisper no es directa: Whisper realiza la transcripcion y este modelo la corrige despues, por lo que son complementarios. Frente a Llama-3.2-3B-Instruct y Qwen2.5-3B-Instruct, la ventaja de este ajuste es la especializacion en jerga de sistemas embebidos y el formateo automatico; la desventaja es la falta de datos publicos sobre licencia, idiomas y contexto, y su naturaleza de proyecto individual sin validacion externa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor o asumir la licencia del modelo base Llama 3.2, que impone restricciones adicionales.
- Solo ingles: la model card declara unicamente el idioma ingles, por lo que no se recomienda su uso en castellano u otros idiomas sin validacion previa.
- Conjunto de evaluacion muy pequeno (30 muestras) y sin comparativa con otros modelos; las metricas publicadas no garantizan el rendimiento en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar registros, direcciones o comandos plausibles pero incorrectos, especialmente en dominios no cubiertos por el entrenamiento.
- Especializacion estrecha: fuera del dominio de sistemas embebidos y firmware, su rendimiento puede degradarse respecto al modelo base.
- Proyecto individual con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni mantenimiento conocido.
- El modelo base de partida estaba cuantizado en 4 bits (bnb-4bit); la calidad del ajuste puede estar condicionada por esa cuantizacion previa.
- No se detalla la longitud de contexto efectiva tras el ajuste; conviene verificar el comportamiento con entradas largas antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pankaj0/llama-3.2-3b-asr-sft-merged
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
- Llama 3.2 (Meta): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
- Paper de Llama 3: https://arxiv.org/abs/2407.21783
