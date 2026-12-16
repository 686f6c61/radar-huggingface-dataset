# Zesearch/Zevo-Math-L3

## Resumen

Zevo-Math-L3 es un modelo de lenguaje especializado en matematicas desarrollado por Zesearch (Zevo) mediante un proceso de evolucion autonoma de modelos en nivel de autonomia L3, en el que el propio sistema elige los datos de entrenamiento, el metodo y los detalles de ejecucion a partir de un modelo base especificado por el usuario. El modelo base es Qwen/Qwen2.5-Math-7B, sobre el que se aplica un ajuste fino con GRPO (Group Relative Policy Optimization) en la iteracion 15 de la ejecucion publica.

El checkpoint liberado es el seleccionado por validacion de la ejecucion, no necesariamente la ultima iteracion entrenada, y los resultados de test se evaluaron de forma independiente sin usarse para la seleccion. Con 7.615.616.512 parametros, licencia Apache 2.0 y pesos en safetensors, el modelo se orienta a investigacion sobre evolucion autonoma de modelos y a tareas de razonamiento matematico en ingles.

Su relevancia actual radica en que documenta de forma trazable (journal publico de la ejecucion, paper y metadatos de evaluacion) un pipeline de mejora automatica de un modelo matematico de 7B, con una mejora declarada del promedio de test de 31,05 % (baseline inicial) a 51,09 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, segun tag `qwen2` y modelo base Qwen2.5-Math-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-Math-7B, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parametros. El ajuste se realizo con GRPO, un metodo de optimizacion de politica con recompensas por grupo que no requiere un modelo critico separado, aplicado en la etapa seleccionada de la iteracion 15 de la ejecucion `b53669b5-9936-4055-bf10-c970a2505b37`.

La particularidad del proyecto es el proceso de entrenamiento: Zevo selecciona de forma autonoma los datos, el metodo y los detalles de ejecucion en nivel de autonomia L3, mientras que el modelo base lo fija el usuario. El repositorio publica metadatos de evaluacion y el journal de la ejecucion, pero excluye el estado del optimizador y los logs internos de ejecucion. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos, con enfasis en aritmetica, problemas de competicion y razonamiento paso a paso.
- Razonamiento matemático multi-paso orientado a respuestas finales verificables (formato de evaluacion tipo GSM8K, MATH500, AIME, AMC).
- Conversacion mediante plantilla de chat (`apply_chat_template`) con roles system/user/assistant.
- Generacion determinista soportada (`do_sample=False` en el ejemplo oficial).
- Compatibilidad con `text-generation-inference` y endpoints compatibles (tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion de investigacion sobre evolucion autonoma de modelos: el modelo sirve como artefacto reproducible para estudiar como un pipeline autonomo mejora un base matemático de 7B, con journal publico y metadatos de evaluacion incluidos.
- Resolucion de problemas aritmeticos y algebraicos en entornos educativos: el modelo responde a problemas escolares de varios pasos, adecuado por su entrenamiento especifico en GSM8K (91,36 % en test).
- Generacion de soluciones matematicas de nivel de competicion como asistente de estudio: util para MATH500 (75,60 %) y problemas tipo AMC (55,00 %), aunque con rendimiento limitado en AIME (11,11 %).
- Prototipado de tutores matematicos en ingles: al estar entrenado para conversacion con plantilla de chat, puede integrarse en interfaces de preguntas y respuestas matematicas de un solo turno o multi-turno corto.
- Baseline para comparativas de metodos de RL/GRPO: el checkpoint permite reproducir comparaciones frente al baseline inicial (31,05 %) y a la referencia humana (49,88 %) citadas en el paper.
- Servicio de inferencia via TGI o endpoints compatibles: los tags del Hub indican compatibilidad con `text-generation-inference`, lo que facilita desplegarlo como API de generacion de texto.
- Filtrado y verificacion de respuestas matematicas en pipelines de datos: puede usarse para generar candidatos de solucion que luego se validan con un verificador simbolico o con reglas.

## Benchmarks y rendimiento

Los resultados publicados son porcentajes; los promedios de suite ponderan por igual cada benchmark dentro de su split. Validacion y test usan conjuntos distintos y no son intercambiables.

| Metrica | Valor (%) |
|---|---:|
| Promedio suite validacion | 55,18 |
| Promedio suite test | 51,09 |
| Baseline inicial test (comparacion del paper) | 31,05 |
| Referencia humana test (comparacion del paper) | 49,88 |

Benchmarks de validacion:

| Benchmark | Valor (%) |
|---|---:|
| val-omni | 23,50 |
| val-hendrycks | 86,86 |

Benchmarks de test:

| Benchmark | Valor (%) |
|---|---:|
| gsm8k | 91,36 |
| math500 | 75,60 |
| minerva | 32,72 |
| olympiad | 40,74 |
| aime2426 | 11,11 |
| amc23 | 55,00 |

Nota del autor: la comparacion con baseline y referencia humana sigue las tablas del paper; los baselines del modelo inicial se promedian entre sus evaluaciones de referencia y se excluye el baseline marcado como Medicine L2. "Human Ref." denota un checkpoint de referencia disenado por humanos, no precision humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque el autor no publica variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits mediante herramientas de terceros.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo oficial), `text-generation-inference` (tag del Hub) y endpoints compatibles; llama.cpp/Ollama no estan documentados por el autor, aunque el formato Qwen2 suele ser convertible.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Math-L3 | 7,6B | No disponible | Test suite 51,09 %; GSM8K 91,36 %; MATH500 75,60 % | Apache 2.0 | Hugging Face (Zesearch) |
| Qwen2.5-Math-7B (modelo base) | ~7,6B | No disponible en la informacion | Baseline inicial citado: 31,05 % en test | Apache 2.0 (segun el ecosistema Qwen2.5) | Hugging Face (Qwen) |
| Referencia humana del paper | No disponible | No disponible | 49,88 % en test | No disponible | No disponible |

No se dispone de datos de otros modelos matematicos comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la referencia humana citada en el paper.

## Limitaciones y advertencias

- El propio autor advierte de que las puntuaciones describen la suite de evaluacion reportada y no garantizan fiabilidad en entradas arbitrarias; las salidas pueden ser incorrectas o sesgadas.
- Riesgo de alucinacion en problemas matematicos fuera de distribucion: el rendimiento cae drasticamente en AIME (11,11 %) y Minerva (32,72 %), lo que sugiere poca generalizacion a problemas muy dificiles.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documenta la longitud de contexto; no debe asumirse la del modelo base sin verificarla en los ficheros de configuracion.
- El uso esta sujeto a la licencia del modelo base (Apache 2.0) y a sus terminos aplicables; conviene revisar ambos antes de uso comercial.
- El checkpoint es el seleccionado por validacion, no necesariamente la ultima iteracion; su comportamiento puede diferir del de la iteracion final de la ejecucion.
- El repositorio excluye estado del optimizador y logs internos, por lo que la reproducibilidad completa del entrenamiento no esta garantizada.
- No se publican datos sobre sesgos especificos, seguridad ni evaluaciones de robustez.
- El modelo esta orientado a investigacion; no se recomienda su uso en produccion sin evaluacion adicional en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Math-L3
- Paper: https://arxiv.org/pdf/2612.22933
- Ejecucion publica (journal y entrenamiento): https://console.zevoai.dev/runs/b53669b5-9936-4055-bf10-c970a2505b37?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Math: https://huggingface.co/collections/Zesearch/zevo-math-6b14a9ed5aa894b8be7969f6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B
