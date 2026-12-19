# ukisai/Swift-1.5-Qwen3.8-Flash-Next-NVFP4

## Resumen

Swift-1.5-Qwen3.8-Flash-Next-NVFP4 es la version cuantizada en formato NVFP4 del modelo Swift 1.5 Qwen3.8-Flash-Next, un derivado de Qwen3.8-Flash-Next desarrollado por UkisAI. Se trata de un modelo multimodal de tipo imagen-texto a texto, con arquitectura Mixture of Experts (MoE), orientado a razonamiento eficiente en tokens y a tareas agenticas como uso de terminal, ingenieria de software y agentes personales.

La propuesta principal del modelo es reducir el consumo de tokens de razonamiento sin degradar la precision: segun la model card, emplea un 63,4 % menos de tokens de pensamiento y ofrece una aceleracion de 1,8x manteniendo una perdida de precision inferior al 1 % frente al modelo base en modo xhigh. El checkpoint NVFP4 esta derivado directamente del Swift 1.5 BF16 y requiere hardware NVIDIA Blackwell compatible para ejecucion nativa en NVFP4.

El modelo resulta relevante para despliegues en produccion donde el coste por token de razonamiento y la latencia son criticos, especialmente en pipelines agenticos de largo horizonte. El repositorio ocupa 186,5 GB y esta sujeto a una licencia propia (swift-open-license-1.0) con acceso restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal imagen-texto a texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato nativo de NVIDIA), etiquetado como 8-bit/modelopt en metadatos; existen variantes GGUF y GSQ-RCO GGUF del modelo base |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (licencia propia, modelo gated) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next de Qwen y emplea una arquitectura Mixture of Experts con capacidad multimodal (procesamiento de imagen y texto). UkisAI aplica un post-entrenamiento especifico para eficiencia de razonamiento: identifica tokens asociados a "sobrepensamiento patologico" y los penaliza sin atacar directamente la longitud del razonamiento, recuperando despues la precision mediante RL y OPD (on-policy distillation). El resultado son trazas de razonamiento mas cortas y, segun el autor, menos errores de sobrepensamiento.

El dataset de entrenamiento es publico (ukisai/Qwen3.8-27B-multi-turn-agent-sft), aunque el autor indica que no se usa tal cual, sino re-muestreado y convertido en entornos de RL. El post-entrenamiento se adapta especificamente a programacion y trabajo agentico de largo horizonte (agentes personales, uso de terminal, ingenieria de software). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Capacidades multimodales de imagen-texto a texto (pipeline image-text-to-text).
- Generacion de codigo, incluyendo proyectos completos (demo de un juego 3D endless runner generado en 4 minutos 56 segundos frente a 8 minutos 52 segundos del base).
- Uso de terminal y tareas agenticas de largo horizonte (evaluado en Terminal-Bench 2.1).
- Razonamiento multi-paso y flujos conversacionales multi-turno.
- Post-entrenamiento orientado a agentes personales e ingenieria de software.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Agentes de terminal automatizados: el modelo esta entrenado especificamente para uso de terminal y evaluado en Terminal-Bench 2.1, por lo que es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Ingenieria de software asistida: con soporte de generacion de codigo y flujos multi-paso, puede integrarse en pipelines para generar, revisar y depurar codigo en repositorios, reduciendo latencia gracias a la eficiencia de tokens de razonamiento.
- Agentes personales multi-turno: el dataset de SFT es multi-turno y agentico, lo que lo hace adecuado para asistentes que mantienen estado a lo largo de conversaciones largas con llamadas a herramientas.
- Despliegue de bajo coste en inferencia: al reducir un 63,4 % los tokens de pensamiento con aceleracion de 1,8x, es adecuado para servicios donde el coste por peticion de razonamiento es el cuello de botella.
- Aplicaciones multimodales de imagen y texto: el pipeline image-text-to-text permite tareas como descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos.
- Prototipado rapido de videojuegos y aplicaciones interactivas: la demo publica muestra la generacion de un juego 3D jugable localmente a partir de un prompt, util para prototipado creativo asistido.
- Evaluacion comparativa de eficiencia de razonamiento: util en investigacion para estudiar tecnicas de compresion de trazas de pensamiento y su impacto en precision.

## Benchmarks y rendimiento

La model card incluye una seccion de evaluacion comparando el base Qwen3.8-Flash-Next BF16 con el checkpoint Swift 1.5 BF16, pero los valores numericos de la tabla no estan presentes en la informacion proporcionada (solo se describe la estructura: columnas de score, tokens de pensamiento y mediana, con Terminal-Bench 2.1 midiendo tokens totales generados). Los unicos datos cuantitativos disponibles son:

| Metrica | Valor |
|---|---|
| Reduccion de tokens de pensamiento | 63,4 % menos |
| Aceleracion | 1,8x |
| Perdida de precision vs base (xhigh) | < 1 % |
| Tiempo de generacion de demo (juego 3D) | 4 min 56 s (Swift 1.5) vs 8 min 52 s (base) |

No se han publicado resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Ejecucion nativa NVFP4: requiere GPU NVIDIA Blackwell compatible (segun la model card).
- VRAM estimada: no disponible (el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el; el repo ocupa 186,5 GB).
- GPU recomendadas: no disponible; para NVFP4 nativo, gama Blackwell.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: transformers (libreria declarada); existen variantes GGUF y GSQ-RCO GGUF del modelo base para despliegue con llama.cpp/Ollama, aunque no se confirma en la informacion disponible para este checkpoint NVFP4.
- Latencia y throughput: no disponible, salvo la aceleracion relativa de 1,8x frente al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next-NVFP4 | no disponible (MoE) | no disponible | 63,4 % menos tokens de pensamiento, 1,8x mas rapido, <1 % perdida vs base | swift-open-license-1.0 (gated) | Hugging Face, 623 descargas, 28 likes |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | Referencia BF16; mas lento y con mas tokens de razonamiento | no disponible en la informacion | Hugging Face (Qwen) |
| Swift 1.5 Qwen3.8-Flash-Next (BF16) | no disponible | no disponible | Checkpoint de referencia del que deriva el NVFP4 | swift-open-license-1.0 | Hugging Face (ukisai) |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (parametros, contexto y benchmarks no disponibles).

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell para ejecucion nativa NVFP4; en otras GPU sera necesario convertir o usar otra variante.
- Modelo gated: el acceso requiere solicitud y aceptacion de la licencia swift-open-license-1.0, con posibles restricciones para uso comercial (el autor menciona licenciamiento enterprise).
- No se dispone de datos sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion previa a produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de razonamiento, las trazas comprimidas podrian omitir pasos intermedios en tareas complejas.
- La perdida de precision (<1 %) se reporta frente al base en modo xhigh; en otros modos de razonamiento el comportamiento puede variar.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.
- El dataset de entrenamiento es publico pero re-muestreado para RL, por lo que la reproducibilidad exacta del entrenamiento no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-NVFP4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next
- Qwen3.8-Flash-Next (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Dataset de SFT: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- Variante GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Demo jugable: https://ukisai.com/swift-games/flash-next
