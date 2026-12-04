# Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit es una cuantizacion de 4 bits, en formato MLX, del modelo Qwen/Qwen2.5-14B-Instruct de Alibaba. La publica Xylolabs, un laboratorio que trabaja en tecnicas de cuantizacion post-entrenamiento (su repositorio de referencia es tensix-bfp-gptq), y esta pensada especificamente para ejecutar inferencia sobre Apple Silicon mediante el framework MLX. El modelo base es un transformer decoder-only denso de 14.770.033.664 parametros (unos 14,8 mil millones), con licencia Apache 2.0.

El problema que resuelve esta ficha es concreto: permitir desplegar un modelo de clase 14B en Macs de memoria unificada modesta (desde 16 GB) sin reentrenar ni recurrir a servicios en la nube. Para ello aplica una cuantizacion mixta de 4, 6 y 8 bits con calibracion OBS (basada en la matriz de Hessiana), manteniendo normas, escalas y sesgos en BF16. El resultado ocupa 8,54 GB en disco frente a los 15,69 GB de la variante de 8 bits del mismo autor.

Es relevante ahora porque la familia Qwen2.5-Instruct cubre generacion de texto, codigo, matematicas, tool calling y contexto largo (hasta 32K tokens en la practica segun la tabla de hardware del autor), y esta cuantizacion acerca esas capacidades a un portatil. El autor publica ademas metricas de divergencia KL frente a la referencia BF16, lo que permite evaluar la perdida real por cuantizar en lugar de fiarse de una estimacion teorica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2.5) |
| Parametros totales | 14.770.033.664 (14,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens en configuraciones de 24 GB o mas; 8K en equipos de 16 GB (segun tabla de hardware del autor) |
| Tipos de cuantizacion | MLX 4-bit OBS con mezcla 4/6/8 bits, affine group size 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct es un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos ni capas de estado (SSM). Esta ficha no dispone de los detalles de preentrenamiento del modelo original (numero de tokens, composicion del corpus, fases de RLHF/DPO) porque la model card facilitada solo describe el proceso de cuantizacion; esos datos deben consultarse en la model card de Qwen/Qwen2.5-14B-Instruct.

La innovacion tecnica de esta version es el metodo de cuantizacion: cuantizacion post-entrenamiento con calibracion OBS (Optimal Brain Surgeon, usando informacion de segundo orden via la Hessiana) en lugar de redondeo simple, con precision mixta de 4, 6 y 8 bits segun la sensibilidad de cada capa. Las normas, escalas y sesgos se mantienen en BF16. El autor reporta que esta configuracion alcanza un 90,07% de acuerdo top-1 con la referencia BF16 en WikiText-2 y un 94,17% en prosa reservada, con divergencia KL media de 0,070046 y 0,020581 respectivamente.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat de Qwen2.5-Instruct.
- Razonamiento y resolucion de problemas de complejidad media, heredado del modelo base 14B.
- Generacion y explicacion de codigo en multiples lenguajes (capacidad del modelo base; no verificada especificamente en esta cuantizacion).
- Matematicas y calculo paso a paso.
- Tool calling / function calling, segun las capacidades del modelo base Qwen2.5-Instruct.
- Razonamiento multi-paso y uso como motor de agentes, con contexto de hasta 32K tokens en equipos con memoria suficiente.
- Capacidades multilingues: no disponibles en la informacion proporcionada para esta ficha.
- Sin vision ni audio: es un modelo exclusivamente de texto.
- No se documenta un modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook Pro de 24 GB o mas para autocompletar, explicar y refactorizar codigo sin enviar el codigo a servicios externos, lo que es adecuado para entornos con requisitos de confidencialidad.
- Prototipado de agentes con tool calling: usar el modelo como planificador en un bucle de agente que invoque funciones locales (lectura de ficheros, consultas a APIs internas) aprovechando el soporte de function calling del modelo base y la ventana de 32K tokens.
- Procesamiento de documentos largos en local: resumir o extraer informacion de contratos, informes o transcripciones de hasta decenas de miles de tokens en equipos con 24 GB o mas de memoria unificada, sin coste por token.
- Atencion al cliente en prototipos offline: desplegar un chatbot multi-turno sobre una base de conocimiento inyectada en el contexto para demos y pruebas de concepto en portatiles, con la ventaja de que el contexto de 32K permite incluir bastantes fragmentos recuperados.
- Generacion asistida de texto tecnico: redactar documentacion, changelogs o descripciones de API a partir de esquemas, en un flujo local que evita dependencias de red.
- Evaluacion comparativa de cuantizaciones: usar el par 4-bit/8-bit del mismo autor para medir el impacto de la cuantizacion en una tarea concreta antes de decidir que variante desplegar en produccion, gracias a las metricas KL y top-1 publicadas.
- Educacion e investigacion: experimentar con tecnicas de cuantizacion OBS y precision mixta sobre un modelo de 14B en hardware de consumo, comparando contra la referencia BF16.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no hay MMLU, HumanEval ni GSM8K en la informacion proporcionada).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---|---|
| Tamano en disco | 15,69 GB | 8,54 GB |
| WikiText-2 KL media | 0,001753 | 0,070046 |
| WikiText-2 top-1 | 97,45% | 90,07% |
| Held-out KL media | 0,000887 | 0,020581 |
| Held-out top-1 | 98,16% | 94,17% |

La lectura practica: la variante de 4 bits pierde aproximadamente 7,4 puntos de acuerdo top-1 en WikiText-2 respecto a la de 8 bits, pero solo 4 puntos en prosa reservada, lo que sugiere que el texto fuera de distribucion del benchmark penaliza mas la cuantizacion agresiva. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para la variante de 4 bits, con contexto limitado a 8K tokens.
- 24 GB o mas: contexto de hasta 32K tokens segun la tabla del autor (MacBook Pro, Mac mini).
- 36, 48, 64, 128 y 256 GB: todas las configuraciones de la tabla del autor apuntan a la variante de 4 bits con 32K de contexto; la de 8 bits (15,69 GB) requiere al menos 24 GB y deja menos margen para el contexto.
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon (M-series). No hay soporte documentado para CUDA en esta publicacion.
- Cabe en GPU de consumo tipo RTX 4090 solo si se reconvierte a otro formato (GGUF/AWQ/GPTQ), lo que no esta cubierto por este repositorio.
- Despliegue: `mlx_lm.generate` para generacion por linea de comandos y `mlx_lm.server` para exponer una API compatible con el formato de chat; tambien es posible cargarlo desde Python con la libreria mlx-lm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit | 14,8B | 32K (8K en 16 GB) | 4-bit OBS mixta MLX, 8,54 GB | Apache 2.0 | Hugging Face, via mlx-lm |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 14,8B | 32K | 8-bit affine MLX, 15,69 GB | Apache 2.0 | Hugging Face, via mlx-lm |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14,8B | 32K (segun modelo base) | Sin cuantizar | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-14B-Instruct (GGUF, AWQ, GPTQ) | 14,8B | Depende del runtime | 4-8 bits | Apache 2.0 | Hugging Face |

La diferencia clave frente a las alternativas GGUF/AWQ/GPTQ es el runtime: esta version solo es utilizable con MLX en Apple Silicon, mientras que las otras permiten llama.cpp, vLLM o TGI sobre GPU. No se dispone de datos de rendimiento de capacidades para comparar contra otras cuantizaciones del mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad medible: 90,07% de acuerdo top-1 en WikiText-2 frente a la referencia BF16 implica que aproximadamente 1 de cada 10 tokens predichos difiere del modelo sin cuantizar; en tareas sensibles a la precision (codigo, matematicas) esto puede degradar resultados.
- Solo Apple Silicon: el formato MLX no se ejecuta en GPU NVIDIA ni en CPU x86 sin conversion previa; no es apto para servidores convencionales.
- Contexto reducido en equipos de 16 GB (8K tokens), lo que limita los casos de uso de documentos largos en el hardware mas economico.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento en castellano contra el modelo base antes de desplegar.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct; la cuantizacion puede amplificarlo en dominios poco representados.
- Sesgos: no disponibles en la informacion proporcionada; se heredan los del modelo base, que no documenta mitigaciones especificas en esta ficha.
- Modelo con muy poca traccion (3 descargas, 0 likes en el momento de la consulta): no hay validacion comunitaria independiente de las metricas publicadas por el autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen2.5 en su model card original por si hubiera condiciones adicionales.
- No hay garantia de mantenimiento: la publicacion es de diciembre de 2026 y el autor no documenta un plan de actualizaciones mas alla de la version inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Variante de 8 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
