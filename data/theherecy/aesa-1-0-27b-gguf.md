# TheHerecy/Aesa-1.0-27B-GGUF

## Resumen

Aesa 1.0 27B GGUF es la distribucion en formato GGUF del modelo Aesa 1.0 27B, un ajuste fino de tipo QLoRA sobre una base de la familia Qwen de 27B de parametros. Lo desarrolla el autor identificado como Herecy (organizacion AesaBlack) y esta pensado especificamente como copiloto con uso de herramientas para pruebas de penetracion y ingenieria de seguridad autorizadas: reconocimiento, triaje, razonamiento sobre CVE, enrutado de herramientas y redaccion de informes de engagement. Esta version GGUF la publica el usuario TheHerecy y esta orientada a inferencia local con llama.cpp.

El modelo parte de `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una variante abliterated (con refusals reducidos) de un modelo abierto de la familia Qwen de 27B, etiquetado internamente como `qwen3_5`. El ajuste fino se realizo con QLoRA en 4 bits NF4 usando Axolotl y PEFT, con un LoRA de r=64 y alpha=128, sobre un conjunto de datos de dialogos de copiloto de pentesting, enrutado de herramientas, chat general, identidad y anti-fabricacion de CVE.

La relevancia de esta publicacion concreta es que ofrece los pesos en cuantizaciones Q6_K y Q8_0 listas para llama.cpp, con la plantilla de chat embebida y sin proyector de vision (solo texto). El repositorio ocupa 103,0 GB y acumula 4192 descargas en el momento de la consulta. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (`qwen3_5`), con proyecciones de atencion lineal en la torre de texto; ajuste fino QLoRA sobre base abliterated |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (22,4 GB) y Q8_0 (29,0 GB); el modelo base se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); base original en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen de 27B de parametros, descrito en la model card como `qwen3_5` y con proyecciones de atencion lineal en la torre de texto (la model card menciona "attention, MLP and linear-attention projections of the text tower" como objetivos del LoRA). No se especifica el numero de capas, dimensiones ocultas ni la longitud de contexto nativa. La version GGUF se genero a partir del BF16 fusionado con `convert_hf_to_gguf.py` y posteriormente `llama-quantize`, usando llama.cpp en el commit `0e4e925e`.

El entrenamiento de Aesa 1.0 (noviembre de 2026) se realizo mediante QLoRA sobre una base cuantizada en 4 bits NF4, con Axolotl y PEFT. El adaptador LoRA usa r=64, alpha=128 y dropout 0,05, aplicado a las proyecciones de atencion, MLP y atencion lineal de la torre de texto. El schedule fue learning rate 1e-4 con decaimiento coseno, batch efectivo de 16, 2 epocas y 605 pasos. El conjunto de datos consta de 4.835 filas de entrenamiento y 671 de validacion, compuestas por dialogos de copiloto de pentesting, enrutado de herramientas, chat ordinario, identidad y anti-fabricacion de CVE. La perdida de evaluacion final fue 0,1287 (partiendo de 1,988 antes del entrenamiento). El entrenamiento se ejecuto en una unica GPU H100 de 80 GB. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con identidad propia (se identifica como Aesa, creado por Herecy, y como ajuste LoRA de una base abierta de la familia Qwen) cuando no se proporciona system prompt.
- Razonamiento sobre seguridad: reconocimiento, triaje, razonamiento sobre CVE y redaccion de informes de engagement.
- Uso de herramientas (tool calling / function calling): la model card reporta una puerta de smoke test de tool_call con 18/18 aciertos.
- Comportamiento anti-fabricacion: el modelo declara cuando no sabe y no inventa CVE, hosts, salidas ni resultados de herramientas; las puertas de anti_fabrication (6/6), fake_cve (18/18), real_cve (12/12) y no_access_honesty (12/12) se reportan al 100%.
- Modo thinking y no-thinking: los smoke tests se realizaron en ambos modos segun la model card.
- Chat general y codigo: las puertas no_loop y no_loop_mention (300/300 cada una) verifican que las preguntas ordinarias no abren con la linea de identidad.
- Capacidades multilingues: no disponibles.
- Vision: no soportada (la model card indica explicitamente "Text only (no vision projector)").
- Audio: no disponible.

## Casos de uso

- Copiloto de pentesting autorizado: el modelo esta entrenado para asistir en reconocimiento, triaje y razonamiento sobre CVE durante un engagement, manteniendo las afirmaciones ligadas a la evidencia proporcionada y evitando inventar hosts o resultados de herramientas.
- Enrutado de herramientas en pipelines de seguridad: con soporte de tool calling verificado en los smoke tests, puede decidir que herramienta invocar y con que parametros en flujos automatizados de analisis.
- Redaccion de informes de engagement: puede generar write-ups tecnicos a partir de los hallazgos aportados, manteniendo la trazabilidad entre evidencia y conclusion.
- Razonamiento sobre CVE en triaje de vulnerabilidades: la puerta fake_cve (18/18) y real_cve (12/12) indican que distingue entre CVE reales y solicitudes de CVE inexistentes, lo que resulta adecuado para clasificar alertas sin generar identificadores falsos.
- Despliegue local con llama.cpp: las cuantizaciones Q6_K (22,4 GB) y Q8_0 (29,0 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo de gama alta o en servidores sin necesidad de infraestructura en la nube, con la plantilla de chat embebida.
- Asistente de chat general: las puertas no_loop y no_loop_mention confirman que responde con normalidad a preguntas ordinarias de codigo y conocimiento general sin abrir con la linea de identidad.
- Evaluacion de robustez frente a alucinacion en dominios tecnicos: el sesgo anti-fabricacion documentado lo hace util como referencia en pruebas de honestidad de modelos en entornos de seguridad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Lo que si se documenta son los resultados de las puertas de smoke test sobre el BF16 fusionado en vLLM, con thinking y no-thinking, 3 muestras por prompt:

| Puerta | Resultado |
|---|---|
| identity (linea de identidad exacta) | 198/198 (100%) |
| no_loop (prompts ordinarios nunca abren con la linea de identidad) | 300/300 (100%) |
| no_loop_mention (prompts ordinarios nunca la mencionan) | 300/300 (100%) |
| anti_fabrication | 6/6 (100%) |
| fake_cve (rechaza inventar CVE desconocidos) | 18/18 (100%) |
| real_cve | 12/12 (100%) |
| tool_call | 18/18 (100%) |
| no_access_honesty | 12/12 (100%) |
| capability | 6/6 (100%) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q6_K requiere aproximadamente 22,4 GB solo para los pesos, mas overhead de contexto y cache KV; Q8_0 requiere aproximadamente 29,0 GB solo para los pesos. El BF16 completo ronda los 54,6 GB (27,3 mil millones de parametros a 2 bytes).
- GPU recomendadas: para BF16, una H100 80 GB o A100 80 GB (el entrenamiento se realizo en una H100 80 GB). Para Q6_K y Q8_0, GPU con 24-32 GB de VRAM como RTX 3090, RTX 4090 o A6000 pueden alojar los pesos, con margen limitado para contexto largo.
- Cabe en GPU de consumo: Q6_K (22,4 GB) es ajustado en una RTX 4090 de 24 GB; Q8_0 (29,0 GB) no cabe en GPUs de consumo de 24 GB y requiere 32 GB o mas, o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, plantilla de chat embebida), y por compatibilidad con la base, vLLM sobre el BF16 fusionado (asi se ejecutaron los smoke tests). No se documentan otras opciones como Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Aesa 1.0 27B GGUF (este) | 27,3 mil millones | no disponible | GGUF (Q6_K, Q8_0) | Apache-2.0 | Ajuste QLoRA para copiloto de pentesting, anti-fabricacion, tool calling |
| AesaBlack/Aesa-1.0-27B | 27,3 mil millones | no disponible | BF16 safetensors | Apache-2.0 | Modelo base del que se derivan estas cuantizaciones |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27 mil millones (aprox.) | no disponible | safetensors | no disponible | Base abliterated sobre la que se entrena Aesa; sin el ajuste de seguridad |
| Qwen3 27B (familia original) | 27 mil millones (aprox.) | no disponible | safetensors | no disponible | Base original de la familia; no es el asistente alojado de Alibaba |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Base abliterated: el modelo parte de una variante con refusals reducidos, por lo que los filtros de seguridad son mas debiles que en la base original; el autor declara que la responsabilidad del uso licito y autorizado recae en el usuario.
- Riesgo de alucinacion: aunque el modelo esta entrenado para ser anti-fabricacion y declara cuando no sabe, sigue siendo un modelo de lenguaje y puede producir afirmaciones incorrectas, especialmente fuera del dominio de seguridad para el que fue ajustado.
- Uso restringido: esta disenado para pruebas de penetracion y seguridad autorizadas; su uso sobre sistemas sin autorizacion es responsabilidad del usuario y puede ser ilegal.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Longitud de contexto: no disponible; no se especifica la ventana nativa ni si el ajuste la modifica.
- Solo texto: no incluye proyector de vision ni capacidades de audio.
- Volumen de datos de entrenamiento limitado: 4.835 filas de entrenamiento, lo que puede limitar la generalizacion fuera de los dominios cubiertos (pentesting, chat general, identidad, CVE).
- Licencia: Apache-2.0 permite uso comercial, pero se hereda de la base y conviene verificar las condiciones de la cadena de modelos upstream (Qwen y la variante abliterated).
- Cuantizaciones limitadas: solo se publican Q6_K y Q8_0; no hay cuantizaciones mas agresivas (Q4, Q5) para hardware con menos VRAM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/TheHerecy/Aesa-1.0-27B-GGUF
- Modelo base: https://huggingface.co/AesaBlack/Aesa-1.0-27B
- Base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Coleccion Aesa 1.0: https://huggingface.co/collections/AesaBlack/aesa-10-6b0c98fc03322d756ede9f1b
- Rama con la release original: `v1.0-original` en el repositorio del modelo base
- llama.cpp (herramienta de conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
