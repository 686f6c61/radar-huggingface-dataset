# ukisai/Swift-Qwen3.8-Flash-Next

## Resumen

Swift 1.5 Qwen3.8-Flash-Next es un ajuste fino derivado (finetune) del modelo Qwen/Qwen3.8-Flash-Next, desarrollado por UkisAI y publicado bajo la licencia swift-open-license-1.0. Su propuesta central es la eficiencia en el razonamiento: segun la model card, reduce el consumo de tokens de pensamiento en un 63,4 % y acelera la generacion 1,8 veces respecto al modelo base, con una perdida de precision inferior al 1 % en el modo xhigh. Esta orientado a tareas de codigo, agentes de largo horizonte, uso de terminal y razonamiento multi-paso.

El modelo es de tipo MoE (mixture of experts) y multimodal de entrada imagen-texto, con 179.999.981.459 parametros totales segun los metadatos del Hub y un repositorio de 360 GB en safetensors. El pipeline declarado es image-text-to-text, lo que indica soporte de entrada de imagenes junto con texto. La ficha se centra en el checkpoint BF16 y en sus derivados cuantizados publicados en GGUF.

Su relevancia actual radica en el coste de inferencia: los modelos de razonamiento con trazas de pensamiento largas consumen muchos tokens por respuesta, y este ajuste ataca precisamente ese sobrepensamiento patologico sin recortar la longitud de forma directa, sino penalizando los tokens asociados a el y recuperando precision mediante RL y OPD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal imagen-texto; arquitectura exacta no disponible |
| Parametros totales | 179.999.981.459 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF y GSQ-RCO GGUF publicados como derivados |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (licencia "other", con acceso restringido/gated y licenciamiento enterprise) |
| Formato de pesos | safetensors (libreria transformers); GGUF en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un modelo MoE multimodal de entrada imagen-texto, y aplica un post-entrenamiento propio de UkisAI. Segun la model card, el enfoque consiste en identificar los tokens vinculados a sobrepensamiento patologico y penalizarlos sin atacar directamente la longitud del razonamiento; posteriormente se recupera la precision mediante RL y OPD (on-policy distillation). El resultado son trazas de razonamiento mas cortas y, segun el autor, menos errores de sobrepensamiento.

El post-entrenamiento se adapta especificamente a codigo y trabajo agente de largo horizonte (agentes personales, uso de terminal y ingenieria de software). El dataset de entrenamiento declarado es ukisai/Qwen3.8-27B-multi-turn-agent-sft, aunque la model card aclara que no se usa tal cual: se remuestrea y se convierte en entornos de RL. No se detallan el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto y razonamiento con trazas de pensamiento comprimidas (etiquetas think), con el objetivo declarado de reducir tokens de pensamiento un 63,4 %.
- Generacion de codigo, incluyendo proyectos completos: en la demo publicada el modelo genera un juego 3D endless runner jugable localmente.
- Razonamiento multi-paso y trabajo agente de largo horizonte: agentes personales, uso de terminal y tareas de ingenieria de software.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque las etiquetas agentic y terminal-bench apuntan a uso con herramientas.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento eficiente (efficient-thinking, token-efficient) como rasgo diferencial frente al modelo base.

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo esta post-entrenado para uso de terminal y evaluado en Terminal-Bench 2.1, por lo que encaja en agentes que ejecutan comandos, interpretan salidas y corrigen errores en bucle.
- Ingenieria de software asistida: generacion de proyectos completos y codigo de aplicacion; la demo de un juego 3D jugable en menos de 5 minutos ilustra su uso para prototipado rapido de aplicaciones.
- Agentes personales multi-turno: el dataset de SFT es de agente multi-turno, lo que lo hace adecuado para asistentes conversacionales con memoria de sesion y varias herramientas.
- Pipelines de CI/CD con razonamiento acotado: al reducir tokens de pensamiento y latencia, es viable en tareas de revision de codigo o generacion de parches donde el coste por token de razonamiento es critico.
- Analisis de imagenes con texto asociado: al ser image-text-to-text, puede usarse para describir capturas de pantalla, diagramas o interfaces y convertirlos en instrucciones o codigo.
- Evaluacion de tareas de razonamiento en produccion: el modo xhigh con perdida de precision inferior al 1 % permite sustituir al modelo base en cargas de razonamiento intensivo manteniendo calidad.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion comparando el checkpoint BF16 del base Qwen3.8-Flash-Next con Swift 1.5 BF16, con columnas de puntuacion, tokens de pensamiento y mediana de tokens. Los datos concretos de esa tabla no estan disponibles en la informacion proporcionada (solo se cita el benchmark Terminal-Bench 2.1, donde la columna de tokens mide tokens totales generados en lugar de tokens de pensamiento).

Datos declarados en el texto de la model card:

| Metrica | Valor |
|---|---|
| Reduccion de tokens de pensamiento | 63,4 % |
| Aceleracion | 1,8x |
| Perdida de precision (modo xhigh) | <1 % frente al base |
| Demo de generacion de juego (base) | 8 min 52 s |
| Demo de generacion de juego (Swift 1.5) | 4 min 56 s |

## Requisitos de hardware

- Con 180.000 millones de parametros totales en BF16, el checkpoint completo requiere aproximadamente 360 GB de VRAM o memoria agregada, lo que exige nodos multi-GPU de centro de datos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el despliegue en BF16 requiere configuraciones tipo H100/A100 en multiples unidades.
- No cabe en GPU de consumo en BF16. Las versiones GGUF y GSQ-RCO GGUF publicadas por el autor permiten cuantizacion para reducir requisitos, aunque no se detallan tamanos ni VRAM minima.
- Opciones de despliegue: transformers (libreria declarada); llama.cpp/Ollama/vLLM son compatibles con los derivados GGUF, aunque no se confirma soporte explicito en la informacion disponible.
- Latencia y throughput: no disponibles; la unica referencia es la aceleracion 1,8x frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-Flash-Next | 179.999.981.459 | no disponible | 63,4 % menos tokens de pensamiento, 1,8x mas rapido, <1 % perdida vs base | swift-open-license-1.0 (gated, enterprise) | Hugging Face (gated) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | referencia de comparacion en la model card | no disponible | Hugging Face |
| Swift-1.5-Qwen3.8-Flash-Next-GGUF | derivado cuantizado | no disponible | no disponible | no disponible | Hugging Face |
| Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF | derivado cuantizado | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos de la misma categoria para una comparativa mas amplia.

## Limitaciones y advertencias

- Licencia restrictiva: swift-open-license-1.0 con modelo gated y licenciamiento enterprise; es necesario revisar los terminos antes de uso comercial.
- La reduccion de tokens de pensamiento y la aceleracion son cifras declaradas por el autor; no se dispone de la tabla completa de benchmarks para verificarlas.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo de razonamiento y generacion de codigo, es un riesgo inherente a verificar en produccion.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin verificarla.
- Parametros activos no disponibles: impide estimar con precision el coste de inferencia por token del MoE.
- Al ser un finetune sobre Qwen3.8-Flash-Next, hereda las limitaciones del modelo base, que no se detallan en la informacion proporcionada.
- El dataset de entrenamiento no se usa tal cual (se remuestrea y convierte en entornos de RL), por lo que su contenido no refleja necesariamente la distribucion final de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/ukisai/Qwen3.8-27B-multi-turn-agent-sft
- GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GGUF
- GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Demo jugable: https://ukisai.com/swift-games/flash-next
- Video demo: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/resolve/main/swift-1.5-flash-next-demo.mp4
