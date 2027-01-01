# Xylolabs/Qwen3.5-4B-EXL3-6.0bpw

## Resumen
Xylolabs/Qwen3.5-4B-EXL3-6.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 6,0 bits por peso del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 de 4B de parametros, orientada a generacion de texto y conversacion, y esta cuantizacion conserva la plantilla de chat original del checkpoint base.

La relevancia de esta release es practica: reduce el checkpoint a 5,06 GB en `model.safetensors`, lo que permite desplegar un modelo de 4B en GPUs con alrededor de 6-8 GB de VRAM con perdida de calidad medida. El autor reporta una divergencia KL media de 0,00321 y un 97,82 % de acuerdo top-1 frente a BF16 en 160 ventanas de evaluacion, lo que indica una degradacion muy contenida para 6,0 bpw.

No hay datos de descargas ni likes (0 en ambos casos) ni informacion de la model card sobre contexto, idiomas o benchmarks de tareas; esta ficha se limita a los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B); pesos cuantizados en formato EXL3 |
| Parametros totales | 2.531.519.488 parametros en los metadatos del Hub; el nombre indica modelo base de 4B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bits por peso (bpw) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria `exllamav3`) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion de Qwen/Qwen3.5-4B (revision `851bf6e806`) mediante el sistema EXL3 de ExLlamaV3, con un peso medio de 6,0 bpw. La cuantizacion no modifica la arquitectura del modelo base: conserva capas, cabezas y plantilla de chat del checkpoint original, pero almacena los pesos en un formato de baja precision pensado para inferencia de alto rendimiento en GPUs NVIDIA.

El autor no detalla el conjunto de datos de calibracion ni el metodo exacto de ajuste de la cuantizacion. La evaluacion de calidad se hizo con ExLlamaV3 1.7.5 sobre una NVIDIA H200, con 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, comparando frente a BF16 con divergencia KL y acuerdo top-1. No se indica si el modelo base utilizo RLHF, DPO u otras fases de alineamiento.

## Capacidades
- Generacion de texto y conversacion multi-turno: el checkpoint incluye la plantilla de chat original del modelo base.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.5-4B, no documentadas en esta model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del Hub aparece vacio.
- Capacidad especial: cuantizacion EXL3 compatible con ExLlamaV3 (tabbyAPI), sin modo thinking documentado aqui.

## Casos de uso
- Servicio de chat local en GPU de consumo: al ocupar 5,06 GB de pesos, el modelo puede cargarse en GPUs de 8 GB con margen para el contexto y el cache KV, cubriendo asistencia conversacional en estaciones de trabajo.
- Prototipado rapido de aplicaciones de texto: la carga via tabbyAPI con una unica orden (`hf download` + `start.sh --model-name`) permite levantar un endpoint compatible con la API de chat en minutos.
- Evaluacion de la cuantizacion frente al BF16: el autor publica KL y acuerdo top-1, lo que permite usar este checkpoint como referencia para comparar tecnicas de cuantizacion sin servidor propio de gran tamano.
- Inferencia de bajo presupuesto en un unico H200 o A100: la evaluacion se ejecuto en una H200, por lo que el formato EXL3 explota kernels especificos de GPU NVIDIA y resulta adecuado para despliegues con throughput controlado.
- Uso en pipeline de texto generativo con plantilla de chat: la inclusion de la plantilla original evita reescribir prompts conversacionales al migrar desde el modelo base.
- Investigacion sobre degradacion de calidad: los datos de WikiText-2, chat y held-out permiten estudiar la sensibilidad del modelo base a la cuantizacion en distintos dominios.
- Despliegue en entornos con disco limitado: el checkpoints de 5,1 GB en el repositorio reduce el almacenamiento necesario frente a los pesos BF16 del 4B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si reporta metricas de fidelidad frente a BF16:

| Metrica | Valor |
|---|---:|
| Tamano del checkpoint | 5.063280 GB |
| WikiText-2 KL | 0.002118895 |
| Chat KL | 0.005679565 |
| Held-out KL | 0.001835316 |
| Mean KL | 0.003211259 |
| Mean top-1 | 97.8245 % |

Condiciones de medida: ExLlamaV3 1.7.5, NVIDIA H200, 80 ventanas de WikiText-2, 40 de chat y 40 held-out. No hay comparacion con otros formatos de cuantizacion en el texto proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 5,1 GB solo para pesos; con cache KV y contexto adicional, el consumo tipico se situa en el rango de 6-8 GB para contextos moderados (estimacion a partir del tamano del fichero, no confirmada por el autor).
- GPU recomendadas: NVIDIA H200 (usada en la evaluacion del autor); el formato EXL3 esta orientado a GPUs NVIDIA modernas.
- GPU de consumo: es plausible su carga en GPUs de 8 GB o superiores, pero el autor no publica requisitos minimos ni pruebas en consumer GPU.
- Opciones de despliegue: ExLlamaV3 / tabbyAPI es el camino documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con EXL3 segun la informacion disponible.
- Latencia y throughput estimados: no disponibles; no se reportan tokens por segundo.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de otros checkpoints cuantizados del mismo modelo base ni de modelos comparables, y esta ficha no inventa cifras.

## Limitaciones y advertencias
- La cuantizacion EXL3 introduce una perdida menor pero medible: 0,00321 de KL media y 97,82 % de acuerdo top-1 frente a BF16; en tareas sensibles conviene validar el comportamiento frente al modelo base.
- Solo es compatible con ExLlamaV3/tabbyAPI; no puede cargarse en vLLM, llama.cpp, Ollama u otros runtimes habituales.
- La model card no documenta contexto maximo, idiomas soportados ni capacidades de tool calling, agentes o vision; no se deben asumir sin verificar el modelo base Qwen3.5-4B.
- No hay evaluaciones de sesgo, toxicidad ni alucinacion en la informacion disponible; el riesgo de alucinacion es el inherente a un modelo de 4B sin datos especificos.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el NOTICE del autor para atribuciones y condiciones adicionales.
- El checkpoint no tiene descargas ni likes registrados (0/0), por lo que carece de validacion por parte de la comunidad.
- El campo de parametros del Hub (2.531.519.488) no coincide en apariencia con el tamano 4B del nombre del modelo base; conviene verificar la configuracion real antes de dimensionar el despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- tabbyAPI: https://github.com/theroyallab/tabbyAPI
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-6.0bpw/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-6.0bpw/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia LICENSE: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-6.0bpw/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3.5-4B-EXL3-6.0bpw/blob/main/NOTICE
