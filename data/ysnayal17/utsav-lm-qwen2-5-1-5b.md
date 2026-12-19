# ysnayal17/utsav-lm-qwen2.5-1.5b

## Resumen

Utsav-LM es un ajuste fino mediante LoRA de Qwen2.5-1.5B-Instruct, desarrollado por el usuario ysnayal17, especializado en responder preguntas sobre festivales, formas artisticas y tradiciones culturales de la India. El modelo base es un transformer denso de 1.500 millones de parametros con una ventana de contexto de 32.768 tokens, y el ajuste se ha fusionado en pesos fp16 listos para inferencia directa.

El objetivo declarado del autor es doble: mejorar la exactitud factual sobre un conjunto cerrado de 40 festivales y formas artisticas, y reducir las alucinaciones haciendo que el modelo decline responder cuando se le pregunta por festivales inexistentes. Segun la evaluacion del propio autor sobre preguntas retenidas con formulaciones no vistas en entrenamiento, la exactitud global pasa del 67,5 % del modelo base al 97,8 % del ajustado, y la tasa de rechazo correcto ante festivales inventados sube del 0 % al 87,5 %.

Es relevante porque muestra un patron de bajo coste (LoRA con r=16 sobre todas las capas lineales, 3 epocas) para convertir un modelo generalista pequeno en un asistente de dominio fiable y honesto sobre incertidumbre, algo aplicable a cualquier nicho cultural o tecnico. El repositorio tiene 3,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), ajuste LoRA fusionado en pesos fp16 |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al estar en safetensors fp16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion por ventanas deslizantes y RoPE, preentrenado por Alibaba sobre un corpus multilingue y posteriormente alineado con instrucciones. Sobre esa base se aplico un ajuste LoRA con rango 16, alpha 32 y adaptadores en todas las capas lineales, durante 3 epocas con tasa de aprendizaje 2e-4. Los adaptadores se fusionaron en los pesos fp16, de modo que el repositorio contiene un modelo estandar de transformers sin necesidad de cargar LoRA por separado.

El dataset de entrenamiento es ysnayal17/utsav-indian-culture-instruct, un conjunto de instrucciones centrado en 40 festivales y formas artisticas indias. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni menciona fases de RLHF o DPO adicionales. La innovacion principal no es arquitectonica sino de datos y evaluacion: el autor disena preguntas de test con formulaciones nunca vistas en entrenamiento, incluye casos de festivales inexistentes para medir la tendencia a alucinar y reporta tambien la tasa de falsos rechazos sobre festivales reales (0,0 %), lo que indica que la mejora en honestidad no se ha conseguido a costa de rechazar preguntas legitimas.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (system/user/assistant).
- Recuperacion factual sobre 40 festivales y formas artisticas de la India: costumbres, comidas, region, significado, epoca del ano y preguntas inversas (por ejemplo, que festival se celebra en un estado concreto).
- Gestion explicita de la incertidumbre: el modelo responde "I'm not aware of that" cuando se le pregunta por festivales o tradiciones que no existen, en lugar de inventarlos.
- Razonamiento y codigo basicos heredados del modelo base Qwen2.5-1.5B-Instruct, aunque no son el foco del ajuste.
- Soporte de tool calling y function calling heredado del modelo base (Qwen2.5-Instruct lo soporta), no verificado especificamente tras el ajuste.
- Capacidades de agente y razonamiento multi-paso limitadas por el tamano de 1,5B; no es el caso de uso principal.
- Multilingue limitado: la model card declara solo ingles, aunque el modelo base Qwen2.5 tiene cobertura multilingue que podria persistir parcialmente.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente cultural para turismo y educacion: el modelo responde preguntas sobre festivales, comidas tipicas y regiones con alta exactitud factual (100 % en costumbres, comidas, region y significado segun la evaluacion del autor), lo que lo hace adecuado para chatbots de guias culturales o materiales didacticos.
- Filtro anti-alucinacion en aplicaciones de nicho: al rechazar correctamente el 87,5 % de festivales inventados, puede usarse como primera capa en un sistema RAG donde el recuperador no encuentre evidencia, evitando que el modelo complete con informacion falsa.
- Generacion de fichas culturales para catalogos: con 32.768 tokens de contexto puede procesar descripciones largas y producir resumenes estructurados de festivales para bases de datos editoriales.
- Integracion en pipelines de atencion al cliente de agencias de viajes: responde en ingles sobre epocas del ano y regiones de celebracion, con la ventaja de que admite rechazo explicito cuando la consulta sale del dominio cubierto.
- Prototipado rapido en GPU de consumo: al ser un modelo de 1,5B en fp16 (aproximadamente 3 GB de pesos), cabe en tarjetas como RTX 3060, RTX 4060 o superiores, lo que permite desplegar demos locales con llama.cpp u Ollama sin infraestructura dedicada.
- Evaluacion de tecnicas de ajuste LoRA: el repositorio sirve como caso de estudio reproducible de como un LoRA de rango 16 y 3 epocas mejora la exactitud factual y la calibracion de un modelo pequeno, util para investigadores que disenen experimentos similares en otros dominios.
- Base para fine-tuning adicional en otras culturas o dominios: al estar bajo Apache 2.0 y en formato transformers estandar, puede reutilizarse como punto de partida para ajustes sobre tradiciones regionales o tematicas relacionadas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre preguntas retenidas con formulaciones no vistas en entrenamiento. La metrica es exactitud por palabra clave esperada; en los casos "unknown" (festivales inexistentes) solo cuenta como correcto si el modelo declina responder.

| Aspecto | Base (Qwen2.5-1.5B-Instruct) | Utsav-LM |
|---|---|---|
| Costumbres (customs) | 80,0 % | 100,0 % |
| Comidas (foods) | 33,3 % | 100,0 % |
| Vision general (overview) | 85,0 % | 100,0 % |
| Region | 81,8 % | 100,0 % |
| Preguntas inversas (reverse) | 42,5 % | 100,0 % |
| Significado (significance) | 87,5 % | 100,0 % |
| Epoca del ano (timing) | 70,0 % | 87,5 % |
| Festivales inexistentes (unknown) | 0,0 % | 87,5 % |
| **Global** | **67,5 %** | **97,8 %** |
| Falsos rechazos en festivales reales | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3 GB solo para pesos, mas 1-2 GB de overhead de contexto y KV cache; en torno a 4-5 GB en total con contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 2 GB de pesos; en 4 bits (GGUF Q4_K_M): aproximadamente 1 GB de pesos, con un total de 2-3 GB incluyendo contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para fp16 con contexto largo; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta con 6-8 GB de VRAM en fp16 y en tarjetas con 4 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (pipeline de text-generation, como muestra la model card), vLLM, llama.cpp, Ollama y TGI, siempre que se conviertan los pesos a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de 1,5B se espera una generacion de decenas de tokens por segundo en GPU de consumo, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Utsav-LM (Qwen2.5-1.5B + LoRA) | 1,5B | 32.768 | Cultura india, honestidad ante desconocimiento | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Asistente generalista multilingue | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2B | 128.000 | Asistente generalista | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8.192 | Asistente generalista | Gemma Terms of Use | Hugging Face |

Frente a los generalistas, Utsav-LM sacrifica cobertura tematica amplia a cambio de una mejora muy marcada en exactitud factual dentro de su dominio (97,8 % frente al 67,5 % de su base) y de una tasa de rechazo ante preguntas sin respuesta que ninguno de los comparables garantiza. Los modelos generalistas conservan mayor amplitud de conocimiento y, en el caso de Llama 3.2 1B, mayor contexto, pero no estan ajustados para admitir desconocimiento en un nicho concreto.

## Limitaciones y advertencias

- Cobertura acotada: el ajuste cubre 40 festivales y formas artisticas; fuera de ese conjunto el modelo recurre al conocimiento del base Qwen2.5-1.5B-Instruct, con la exactitud y las alucinaciones propias de un modelo de 1,5B.
- Fechas de festivales lunares: se indican como meses o estaciones, no como fechas exactas de un ano concreto, lo que limita su uso en planificacion de viajes o calendarios.
- Evaluacion basada en palabras clave: la metrica del autor mide recuperacion factual, no fluidez ni completitud de las respuestas; el rendimiento percibido por usuarios puede diferir del 97,8 % reportado.
- Tasa de rechazo imperfecta: el 87,5 % en festivales inexistentes implica que en aproximadamente 1 de cada 8 casos el modelo aun podria inventar contenido.
- Idioma: la model card declara solo ingles; el uso en espanol u otras lenguas no esta garantizado ni evaluado.
- Sesgos: no se han publicado analisis de sesgos; al tratar un dominio cultural concreto, existe riesgo de simplificaciones o generalizaciones regionales.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, pero conviene conservar la atribucion y revisar las condiciones del modelo base Qwen2.5 (tambien Apache 2.0).
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad; el modelo no ha sido auditado de forma independiente.
- Caveat de produccion: el ajuste se ha fusionado en fp16 sin cuantizaciones oficiales publicadas; habra que validar el comportamiento tras cuantizar a 4 u 8 bits, ya que la honestidad ante preguntas desconocidas puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ysnayal17/utsav-lm-qwen2.5-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/ysnayal17/utsav-indian-culture-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
