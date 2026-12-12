# tmtdev/Qwen2.5-3B-Instruct-LegalQA-V2

## Resumen

Qwen2.5-3B-Instruct-LegalQA-V2 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct de Alibaba, orientado a tareas de preguntas y respuestas en el ambito legal (LegalQA). Lo publica el usuario tmtdev en Hugging Face y se distribuye exclusivamente en formato GGUF, empaquetado con la libreria Unsloth, lo que lo hace directamente consumible por llama.cpp, llama-cpp y Ollama.

El modelo parte de la arquitectura transformer densa de Qwen2.5 con 3.085.938.688 parametros (aproximadamente 3,09 mil millones), un tamano que lo situa en la franja de modelos pequenos ejecutables en hardware de consumo. El ajuste fino se ha realizado sobre el checkpoint Instruct ya alineado, de modo que hereda las capacidades conversacionales y de instrucciones del modelo base y las especializa hacia el dominio juridico.

Su relevancia practica radica en la combinacion de tres factores: el formato GGUF listo para desplegar, el bajo coste computacional del tamano 3B y la especializacion en un dominio vertical como el legal. No obstante, la informacion publicada es muy escasa: no se detallan datos de entrenamiento, licencia, idiomas ni resultados de evaluacion, lo que limita su adopcion en entornos de produccion sin una validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF pero no se publican en este repo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 5,2 GB; incluye Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen2.5-3B-Instruct, que emplea la arquitectura transformer densa de la familia Qwen2.5 (con mecanismos de atencion estandar, RoPE y capas de normalizacion RMSNorm, segun la arquitectura publica del modelo base). Al tratarse de un fine-tuning sobre el modelo Instruct, conserva la tokenizacion y el vocabulario originales de Qwen2.5.

El autor indica que el ajuste fino y la conversion a GGUF se realizaron con Unsloth, lo que sugiere el uso de tecnicas de entrenamiento eficiente en memoria (como LoRA o QLoRA) y una conversion rapida a cuantizaciones GGUF. No se especifica el numero de tokens de entrenamiento, la composicion del dataset LegalQA, si hubo RLHF o DPO adicional, ni hiperparametros del ajuste. Tampoco se documenta ninguna innovacion tecnica mas alla del propio proceso de cuantizacion.

## Capacidades

- Generacion de texto y respuestas conversacionales multi-turno, heredadas del modelo Instruct base.
- Respuesta a preguntas de dominio legal (LegalQA) como capacidad principal del ajuste fino.
- Seguimiento de instrucciones y formato conversacional con plantilla Jinja (`--jinja` en llama.cpp).
- Razonamiento basico y generacion de codigo, en la medida en que lo conserva el modelo base Qwen2.5-3B-Instruct.
- Soporte de tool calling: no documentado de forma explicita en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma que el ajuste fino lo preserve.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades multimodales: no disponibles (la plantilla de uso menciona `llama-mtmd-cli` de forma generica, pero este modelo es de texto).

## Casos de uso

- Asistente de consultas legales internas: desplegado con Ollama o llama.cpp en una estacion de trabajo, el modelo puede responder preguntas frecuentes sobre normativa y procedimientos, con la ventaja de que el dato no sale de la infraestructura propia.
- Primera capa de triaje en un despacho: clasificar y responder consultas iniciales de clientes antes de derivarlas a un abogado, aprovechando el bajo coste de inferencia del tamano 3B.
- Generacion de borradores de documentos legales sencillos: redaccion asistida de plantillas, resumenes de contratos o explicaciones de clausulas, siempre con revision humana posterior.
- Prototipado rapido de aplicaciones legales: al estar en GGUF y con Modelfile para Ollama, permite levantar un endpoint local en minutos para validar ideas de producto sin coste de GPU en la nube.
- Educacion juridica: responder dudas de estudiantes con explicaciones en lenguaje natural, ejecutandose en portatiles con GPU de consumo gracias a la cuantizacion Q4_K_M.
- Filtrado y enrutado en pipelines RAG: usar el modelo como componente ligero que reformula preguntas o decide que documentos recuperar antes de invocar un modelo mayor, reduciendo latencia y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB con Q4_K_M y unos 5 GB con Q8_0, segun el tamano de los ficheros GGUF publicados y el overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4090); para Q8_0 se recomienda 8 GB o mas. En A100 o H100 se ejecutaria con holgura, aunque el modelo es demasiado pequeno para aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp a velocidades moderadas.
- Opciones de despliegue: llama.cpp (`llama-cli --jinja`), Ollama (Modelfile incluido), llama-cpp-python y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct-LegalQA-V2 | ~3,09 B | no disponible | no disponible | GGUF | Ajuste legal de Qwen2.5-3B-Instruct |
| Qwen2.5-3B-Instruct (base) | ~3,09 B | 32.768 tokens (segun model card oficial de Qwen) | Apache 2.0 (segun model card oficial de Qwen) | safetensors, GGUF | Modelo generalista de referencia |
| Llama 3.2 3B Instruct | ~3,2 B | 128.000 tokens (segun model card oficial de Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista de Meta |
| Phi-3.5-mini-instruct | ~3,8 B | 128.000 tokens (segun model card oficial de Microsoft) | MIT | safetensors, GGUF | Alternativa generalista de Microsoft |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar la calidad, cobertura ni actualidad de la base legal utilizada.
- Riesgo alto de alucinacion en materia legal: un modelo de 3B ajustado sin evaluacion publicada puede inventar articulos, plazos o jurisprudencia; no debe usarse como fuente de verdad sin verificacion.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en un producto.
- Idiomas no declarados: aunque el modelo base Qwen2.5 es multilingue, no hay garantia de que el ajuste fino LegalQA conserve el rendimiento en castellano.
- Longitud de contexto no documentada: se desconoce si el ajuste fino preserva la ventana de 32.768 tokens del modelo base.
- Sin senales de adopcion (0 descargas, 0 likes al momento de la consulta): no hay evidencia de comunidad ni de pruebas independientes.
- El ajuste fino sobre un modelo Instruct puede degradar capacidades generales (codigo, matematicas, tool calling) si el dataset legal es muy estrecho.
- No apto para asesoramiento legal real sin supervision de un profesional cualificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tmtdev/Qwen2.5-3B-Instruct-LegalQA-V2
- Unsloth (herramienta de fine-tuning y conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
