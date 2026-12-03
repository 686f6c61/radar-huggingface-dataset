# Xylolabs/granite-3.3-8b-base-MLX-4bit

## Resumen

Granite-3.3-8b-base-MLX-4bit es una cuantizacion en 4 bits del modelo base ibm-granite/granite-3.3-8b-base de IBM, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple Silicon. El modelo original es un transformer decoder-only de 8.170 millones de parametros (8,17 B) entrenado por IBM Research como modelo base de la familia Granite 3.3, pensado para generacion de texto y como punto de partida para ajuste fino. Esta version no anade capacidades nuevas: su proposito es reducir el peso del modelo a unos 6 GB para que pueda ejecutarse en Macs con memoria unificada de 16 GB o mas.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 8 B en hardware de consumo Apple sin depender de GPUs dedicadas ni de servicios en la nube. La cuantizacion emplea una estrategia mixta de 4, 6 y 8 bits con calibracion OBS (basada en la matriz de Hessiana) y grupos de tamano 64, manteniendo normas, escalas y sesgos en BF16. Segun la model card, esto conserva un 92,66 % de acuerdo top-1 con la referencia BF16 en WikiText-2, con una divergencia KL media de 0,0234.

Al tratarse de un modelo *base* (no instruct), no incorpora plantilla de chat ni ajuste por instrucciones: genera continuaciones de texto a partir de un prompt. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia IBM Granite 3.3); cuantizacion MLX affine con grupos de 64 |
| Parametros totales | 8.170.835.968 (8,17 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits mixto (4/6/8 bits) con calibracion OBS; existe variante 8 bits del mismo autor |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 6,0 GB |
| Modelo base | ibm-granite/granite-3.3-8b-base (revision `cfb7adb4`) |
| Tipo de modelo | Base (no instruct, sin ajuste por instrucciones) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de la familia Granite 3.3 de IBM, con 8,17 B de parametros. La informacion proporcionada no detalla la composicion del dataset de preentrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; al ser un modelo base, lo habitual es que no incluya ajuste por preferencias, pero este dato no se confirma en la documentacion disponible.

La innovacion tecnica de esta publicacion concreta esta en el proceso de cuantizacion. Xylolabs aplica una cuantizacion afin con grupos de 64 elementos en la que no todos los tensores usan 4 bits: se asigna precision mixta de 4, 6 u 8 bits segun la sensibilidad de cada capa, calibrada mediante el metodo OBS (Optimal Brain Surgeon) basado en la matriz de Hessiana. Las normas, escalas y sesgos se mantienen en BF16 para preservar estabilidad numerica. El resultado son 5,99 GB de pesos que, segun la evaluacion del autor, logran un 92,66 % de coincidencia top-1 con el modelo BF16 en WikiText-2 y un 92,45 % en prosa reservada, con divergencias KL de 0,0234 y 0,0193 respectivamente. La variante de 8 bits del mismo autor alcanza un 98,05 % de top-1 con 8,68 GB.

## Capacidades

- Generacion de texto autoregresiva como modelo base: completa y continua prompts, sin formato de chat ni seguimiento nativo de instrucciones.
- Razonamiento y conocimiento general heredados del preentrenamiento de Granite 3.3 (sin datos de benchmarks disponibles en la informacion proporcionada).
- Generacion de codigo y texto tecnico como capacidad derivada del corpus de preentrenamiento (no verificada con datos en esta ficha).
- Punto de partida para ajuste fino (fine-tuning) supervisado o LoRA sobre tareas concretas.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte de memoria unificada.
- Capacidades multilingues: no disponibles en la documentacion; no se confirma que idiomas cubre.
- No incluye tool calling, function calling, modo thinking ni capacidades de vision o audio: es un modelo de texto base.

## Casos de uso

- Prototipado local en Mac: usar `mlx_lm.generate` para probar continuaciones de texto en un MacBook Air de 16 GB sin GPU dedicada, gracias a los 5,99 GB de pesos y al soporte de MLX.
- Base para ajuste fino con LoRA: partir de este checkpoint cuantizado o del BF16 original para adaptar el modelo a dominios como legal, sanitario o documentacion tecnica, aprovechando la licencia Apache 2.0.
- Generacion de texto asistida en editores: integracion como motor de autocompletado o continuacion de parrafos en herramientas de escritura que corran en local, con contexto de hasta 32K tokens.
- Investigacion sobre cuantizacion: servir como referencia reproducible para comparar tecnicas de cuantizacion (OBS mixta frente a affine pura) midiendo KL y acuerdo top-1 frente al BF16.
- Procesamiento por lotes de documentos largos: resumir o transformar textos de decenas de miles de tokens en un Mac Studio, aprovechando la ventana de 32K y la ausencia de costes de API.
- Entornos con requisitos de privacidad: inferencia totalmente offline en hardware Apple para datos que no pueden salir de la maquina, como borradores internos o notas clinicas.
- Evaluacion comparativa de modelos base: usar el checkpoint como baseline de 8 B en experimentos de scaling o de calidad de cuantizacion en el ecosistema MLX.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano de pesos | 8,68 GB | 5,99 GB |
| KL media en WikiText-2 | 0,000957 | 0,023402 |
| Acuerdo top-1 en WikiText-2 | 98,05 % | 92,66 % |
| KL media en prosa reservada | 0,001078 | 0,019255 |
| Acuerdo top-1 en prosa reservada | 97,97 % | 92,45 % |

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 6 GB para los pesos en 4 bits; con cache KV para 32K de contexto, la model card indica que cabe en 16 GB de memoria unificada.
- Hardware validado por el autor: MacBook Air, Mac mini, MacBook Pro y Mac Studio con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada, todos con contexto de 32K.
- GPU dedicadas: no aplica de forma nativa; MLX esta disenado para Apple Silicon. Para CUDA habria que usar el modelo original en otro formato (por ejemplo GGUF o safetensors estandar).
- Cabe en GPU de consumo Apple: si, desde un Mac con 16 GB. No se documenta soporte para RTX 4090, A100 o H100 en esta publicacion.
- Opciones de despliegue: `mlx_lm` (generacion por linea de comandos y API Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/granite-3.3-8b-base-MLX-4bit | 8,17 B | 32K | 4 bits mixto (OBS) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/granite-3.3-8b-base-MLX-8bit | 8,17 B | 32K | 8 bits affine | Apache 2.0 | Hugging Face, MLX |
| ibm-granite/granite-3.3-8b-base (BF16) | 8,17 B | 32K (segun model card del original) | Sin cuantizar | Apache 2.0 | Hugging Face, transformers |

No se dispone de datos de benchmarks de tarea que permitan comparar el rendimiento cualitativo con otras familias de 8 B; la comparacion anterior se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato de chat; usarlo como asistente requiere ajuste fino o ingenieria de prompts especifica.
- La cuantizacion a 4 bits introduce degradacion medible: un 7,34 % de desacuerdo top-1 frente al BF16 en WikiText-2, con riesgo de errores acumulados en generaciones largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos publicados sobre tasas de factualidad en esta version.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para este checkpoint; los sesgos del corpus de preentrenamiento de Granite 3.3 se heredan sin mitigacion adicional.
- Idiomas soportados no confirmados en la documentacion; no se debe asumir cobertura multilingue sin verificar.
- Dependencia de hardware Apple Silicon: el formato MLX no es portable a CUDA ni a CPU x86 sin conversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, conviene tratar el checkpoint con cautela en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de IBM por si hubiera condiciones adicionales no reflejadas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-MLX-4bit
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/granite-3.3-8b-base-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
