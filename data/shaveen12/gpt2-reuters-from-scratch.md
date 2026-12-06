# Shaveen12/gpt2-reuters-from-scratch

## Resumen

GPT-2 Reuters from scratch es un modelo de lenguaje causal de pequeno tamano desarrollado por el usuario Shaveen12 como parte de una asignatura universitaria (CS4681, Self-Supervised Learning). Se trata de una implementacion de GPT-2 entrenada desde cero, es decir, con pesos inicializados aleatoriamente y sin reutilizar los pesos preentrenados de OpenAI, sobre un corpus de articulos de la agencia Reuters. El modelo emplea la clase `GPT2LMHeadModel` de la libreria transformers con una configuracion reducida: 6 capas, 8 cabezas de atencion, 256 dimensiones de embedding y una ventana de contexto de 256 tokens.

Con 18.116.608 parametros, el modelo se situa muy por debajo de los GPT-2 convencionales (124M en la version small) y esta especializado en un unico dominio: la generacion de texto periodistico en ingles. Su relevancia es fundamentalmente didactica y de investigacion: demuestra el flujo completo de entrenamiento de un transformer causal desde cero, incluyendo tokenizador propio, preparacion de datos y evaluacion con perplejidad. No esta pensado para uso en produccion ni para tareas generales, sino como referencia reproducible de un pipeline de aprendizaje autosupervisado.

El modelo se distribuye con licencia MIT y pesos en formato safetensors, lo que facilita su inspeccion y su uso en entornos de investigacion. Su tamano de repositorio (0,1 GB) y su baja huella de parametros permiten ejecutarlo en hardware muy modesto, incluido un portatil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (GPT2LMHeadModel) |
| Parametros totales | 18.116.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal con la configuracion clasica de GPT-2 pero reducida: 6 capas (`n_layer`), 8 cabezas de atencion (`n_head`), 256 dimensiones de embedding (`n_embd`) y 256 posiciones de contexto (`n_positions`). El vocabulario es de 52.000 tokens y utiliza un tokenizador propio publicado por el mismo autor (`ingeniumacademy/gpt2-reuters-tokenizer`). No se emplearon pesos preentrenados: todos los parametros se inicializaron de forma aleatoria.

El entrenamiento se realizo sobre el dataset `ingeniumacademy/reuters_articles`, con cada ejemplo formado por el titulo y el cuerpo del articulo unidos por un salto de linea y terminados con el token `<|endoftext|>`. Tras eliminar filas vacias, el corpus quedo en 16.544 articulos de entrenamiento, 2.152 de validacion y 2.145 de test. Los articulos tokenizados se concatenaron y dividieron en bloques de 256 tokens, generando 11.870 bloques de entrenamiento, 1.609 de validacion y 1.235 de test, lo que equivale a aproximadamente 3,04 millones de tokens de entrenamiento. Las etiquetas son una copia de los tokens de entrada, de modo que cada token, incluido el de fin de texto, es objetivo de prediccion.

El procedimiento fue de 5 epocas (1.855 pasos) con batch de 32 bloques, optimizador AdamW con tasa de aprendizaje 5e-4 y weight decay 0.01, schedule de warmup lineal del 5% seguido de decaimiento coseno, y precision fp32. El entrenamiento se ejecuto en la GPU de un Apple M4 Pro mediante MPS, con un tiempo de reloj de 143,2 minutos (el autor indica que en condiciones normales serian unos 15 minutos, ya que otro proceso compartia la GPU). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto causal en ingles, especializada en el estilo y la estructura de articulos periodisticos de Reuters.
- Prediccion de siguiente token con objetivo de modelado de lenguaje clasico.
- Generacion condicionada por un titulo o un inicio de articulo, gracias al formato de entrenamiento titulo + cuerpo.
- Manejo del token especial `<|endoftext|>` como separador de documentos.
- Capacidad multilingue: no disponible; el modelo solo se entrena y declara para ingles.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso y agentes: no soportado.
- Modo thinking, vision o audio: no disponible.
- Capacidades de codigo o matematicas: no documentadas ni esperables dado el corpus y el tamano.

## Casos de uso

- Generacion de texto periodistico sintetico para experimentos de aumentacion de datos: el modelo puede producir borradores de articulos en estilo Reuters a partir de un titular, util para probar pipelines de generacion antes de invertir en modelos mayores.
- Docencia y demostracion de entrenamiento desde cero: sirve como ejemplo reproducible de un pipeline completo de aprendizaje autosupervisado (tokenizador, dataset, entrenamiento causal, evaluacion con perplejidad) en cursos de machine learning.
- Pruebas de infraestructura de inferencia: por su tamano reducido (18M de parametros, 0,1 GB), es util para validar despliegues con transformers, text-generation-inference o endpoints compatibles antes de pasar a modelos mayores.
- Generacion de titulares a partir de un cuerpo de texto: el formato de entrenamiento (titulo + cuerpo) permite experimentar con la tarea inversa en entornos de investigacion sobre resumenes extractivos.
- Investigacion sobre sobreajuste y dominio: al estar entrenado sobre un corpus pequeno y especializado, permite estudiar como un modelo pequeno memoriza y generaliza dentro de un unico dominio.
- Prototipado de chatbots de tematica periodistica en entornos controlados: para demos internas donde la coherencia a corto plazo (256 tokens) sea suficiente y no se requiera precision factual.
- Benchmark de referencia para comparar tecnicas de entrenamiento: su perplejidad de validacion (79,62) y de test (64,36) sirven como linea base para evaluar cambios en tokenizacion, tamano de contexto o hiperparametros.

## Benchmarks y rendimiento

El autor publica resultados de perdida y perplejidad, pero no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Split | Valor |
|---|---|---|
| Loss | Validacion | 4,3772 |
| Perplejidad | Validacion | 79,62 |
| Loss | Test | 4,1644 |
| Perplejidad | Test | 64,36 |

Evolucion por epoca:

| Epoca | Loss entrenamiento | Loss validacion |
|---|---|---|
| 1 | 5,2432 | 5,4248 |
| 2 | 4,6328 | 4,7668 |
| 3 | 4,2841 | 4,5010 |
| 4 | 4,1056 | 4,4121 |
| 5 | 4,0123 | 4,3772 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (18M de parametros ocupan unos 72 MB en pesos; el resto es overhead de activaciones y contexto). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una Apple M4 Pro mediante MPS. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3060, RTX 4090, etc.), asi como en portatiles sin GPU dedicada.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el modelo declara compatibilidad con endpoints), y en general cualquier runtime que cargue safetensors. Para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, conversion no documentada por el autor.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera latencia de milisegundos por token en GPU moderna y throughput alto incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 Reuters from scratch | 18,1M | 256 | Desde cero, corpus Reuters (~3,04M tokens) | MIT | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1.024 | Preentrenado en WebText | MIT | Hugging Face |
| DistilGPT-2 | 82M | 1.024 | Destilado de GPT-2 | Apache 2.0 | Hugging Face |
| GPT-2 Reuters from scratch (variantes de curso) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con GPT-2 small o DistilGPT-2 no es equitativa: aquellos se entrenaron sobre corpus web de miles de millones de tokens, mientras que este modelo usa unos 3 millones de tokens de un unico dominio. Su ventaja es la ligereza y la reproducibilidad; su desventaja, la escasa generalidad. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Modelo de muy baja capacidad (18M de parametros) y contexto corto (256 tokens): la coherencia se limita a fragmentos breves y no mantiene hilos narrativos largos.
- Entrenado exclusivamente en ingles y sobre un unico dominio (articulos Reuters); el rendimiento fuera de ese dominio sera pobre.
- Alta probabilidad de alucinacion y de generar contenido factualmente incorrecto; no debe usarse para informacion verificable sin supervision humana.
- Riesgo de sesgos heredados del corpus de Reuters (sesgo editorial, geografico y tematico) y de reflejar el estilo de la agencia.
- Sobreajuste probable dado el reducido corpus y las 5 epocas; la perplejidad de test (64,36) es alta en terminos absolutos.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantias de calidad ni de exactitud; el autor no asume responsabilidad por el contenido generado.
- No soporta tool calling, agentes, vision ni audio; no es adecuado como base para aplicaciones de produccion que requieran razonamiento o precision.
- El tokenizador es propio y distinto del de GPT-2 estandar; hay que cargarlo desde el repositorio indicado para tokenizar correctamente.
- No se documentan procesos de alineacion (RLHF/DPO), por lo que puede generar contenido inapropiado si se le induce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shaveen12/gpt2-reuters-from-scratch
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Dataset: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Repositorio de la libreria transformers: https://github.com/huggingface/transformers
- Documentacion de GPT2LMHeadModel: https://huggingface.co/docs/transformers/model_doc/gpt2
