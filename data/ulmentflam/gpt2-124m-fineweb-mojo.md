# ulmentflam/gpt2-124m-fineweb-mojo

## Resumen

`ulmentflam/gpt2-124m-fineweb-mojo` es un GPT-2 de 124 millones de parametros entrenado desde cero (inicializacion aleatoria, sin warm-start de los pesos originales de GPT-2) sobre la muestra clasica de 10.000 millones de tokens de FineWeb (`sample-10BT`). Lo publica el usuario `ulmentflam` como artefacto de una ejecucion de entrenamiento reproducible realizada con `llm.mojo`, un port a Mojo/MAX del proyecto `llm.c` de Andrej Karpathy.

El modelo usa la arquitectura GPT-2 estandar (12 capas, 12 cabezas de atencion, 768 canales, BPE de GPT-2, contexto de 1024 tokens) y se distribuye en formato compatible con `transformers` ademas del checkpoint nativo de `llm.mojo`/`llm.c`. Su interes no es competitivo sino de referencia: sirve para validar pipelines de entrenamiento, reproducir resultados y detectar defectos silenciosos en kernels (como el descrito en la propia model card).

La model card aclara explicitamente que se trata de un artefacto de entrenamiento y no de un modelo de ultima generacion: con este presupuesto de datos y escala, el texto generado es localmente coherente pero de baja capacidad. La instantanea actual corrige un bug de desbordamiento de buffer en el kernel fusionado de gradientes de sesgo que dejaba varios tensores de sesgo sin gradiente durante las 22.345 iteraciones del run anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only transformer (12 capas, 12 cabezas, 768 canales) |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (arquitectura GPT-2) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin variantes GGUF/AWQ/GPTQ en el repositorio) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE, licencia source-available con exclusion explicita de Anthropic) |
| Formato de pesos | `model.safetensors` (compatible con `GPT2LMHeadModel`) y `model_22345.bin` (formato nativo `llm.mojo`/`llm.c`) |

## Arquitectura y entrenamiento

Transformer decoder-only con la configuracion clasica de GPT-2 small: 12 capas, 12 cabezas, 768 dimensiones de modelo, tokenizador BPE de GPT-2. Entrenamiento en precision mixta bf16 con pesos maestros y momentos de AdamW en fp32. El dataset es `HuggingFaceFW/fineweb` en su muestra clasica `sample-10BT`, una sola epoca, lo que supone 22.345 pasos de optimizador con 458.752 tokens por paso y un presupuesto total en torno a 10.000 millones de tokens.

El esquema de optimizacion usa learning rate coseno con pico de 6e-4, warmup de 700 pasos y decaimiento hasta 0, weight decay de 0,1. El paralelismo es ZeRO-1 de tipo data-parallel sobre 7 GPU RTX PRO 6000 Blackwell Max-Q. El throughput reportado es de aproximadamente 771.577 tokens por segundo (594,5 ms por paso, mediana de los ultimos 500 pasos). La innovacion tecnica destacable no esta en la arquitectura sino en la infraestructura: el codigo de entrenamiento (`llm.mojo`) replica el diseno minimalista de `llm.c` en Mojo/MAX y en esta version corrige un overrun de scratch-buffer en el kernel fusionado de gradientes de sesgo que provocaba sesgos sin actualizar; el export rechaza ahora cualquier checkpoint cuyos sesgos de matmul esten todos a cero.

## Capacidades

- Generacion de texto autoregresiva en ingles dentro de la ventana de 1024 tokens.
- Coherencia local a nivel de frase y parrafo corto; capacidad de razonamiento y de conocimiento factual muy limitada por tamano y presupuesto de datos.
- No soporta tool calling ni function calling de forma nativa: no hay plantilla de chat ni tokens especiales para herramientas.
- No soporta comportamiento de agente ni razonamiento multi-paso estructurado.
- Mono-idioma ingles; no hay datos de entrenamiento en castellano.
- No dispone de modo de razonamiento (etiquetas think), vision ni audio.
- Reanudacion de entrenamiento: el repositorio incluye el checkpoint nativo `model_22345.bin` y scripts de reproduccion para relanzar el run.

## Casos de uso

- Reproducibilidad de pipelines de entrenamiento LLM: sirve como referencia verificable para comprobar que un run desde cero sobre FineWeb 10BT alcanza una perdida de validacion cercana a 3,29 y una accuracy en HellaSwag cercana al 30 %.
- Validacion de kernels y exportaciones: el export a `safetensors` y el checkpoint nativo permiten verificar que los grads de sesgo se aplican y que la conversion a `GPT2LMHeadModel` es correcta.
- Pruebas de integracion con `transformers` y TGI: al estar etiquetado como `text-generation-inference` y `endpoints_compatible`, funciona como modelo de juguete para validar pipelines de despliegue sin consumir recursos.
- Benchmarking de motores de inferencia en Mojo/CUDA: comparar throughput y latencia de `infer_gpt2.mojo` frente a `transformers`, `llama.cpp` o vLLM en un modelo de 124 M reduce el ruido de medicion.
- Generacion de texto de baja exigencia en entornos educativos: ejercicios de sampling, temperatura y top-p con un modelo de 124 M que cabe en cualquier GPU consumer.
- Baseline negativa en evaluaciones: comparar contra modelos modernos del mismo tamano para medir el efecto del contenido de datos y la duracion del entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 3,2869 |
| Perdida de entrenamiento final | 3,3182 |
| HellaSwag (acc_norm) | 3010/10042 = 29,97 % (IC 95 % de Wilson [29,1 %, 30,9 %]) |
| Throughput de entrenamiento | ~771.577 tokens/s (594,5 ms/paso, mediana de los ultimos 500 pasos) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: los 124,4 M de parametros ocupan unos 250 MB en memoria de pesos; el pico real depende del contexto y de los buffers de atencion, pero cabe holgadamente en cualquier GPU con 1 GB de VRAM.
- AMD/Intel CPU: es viable en CPU con los pesos en bf16 o convertidos a fp32 (unos 500 MB), con latencias altas pero funcionales para pruebas.
- GPU recomendadas: cualquier RTX consumer desde una RTX 3060 o incluso integradas modernas; para reproduccion del entrenamiento se usaron 7x RTX PRO 6000 Blackwell Max-Q con ZeRO-1.
- Despliegue: compatible con `transformers` y Text Generation Inference segun los tags del Hub; el repo no distribuye variantes GGUF, por lo que `llama.cpp` y Ollama requeriran conversion previa. `infer_gpt2.mojo` soporta carga directa desde el Hub via `--hf ulmentflam/gpt2-124m-fineweb-mojo`.
- Latencia y throughput de inferencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ulmentflam/gpt2-124m-fineweb-mojo` | 124,4 M | 1024 | MITNC-1.0 | Hugging Face, safetensors + bin nativo |
| GPT-2 124M original (OpenAI) | 124 M | 1024 | MIT (pesos) | Hugging Face (`gpt2`), ampliamente cuantizado |
| `llm.c` GPT-2 124M FineWeb (Karpathy) | 124 M | 1024 | MIT (codigo) | Repositorio `karpathy/llm.c`, sin checkpoint oficial en Hub |

La diferencia frente al GPT-2 de OpenAI es el entrenamiento desde cero sobre FineWeb 10BT en lugar de WebText; frente al port de `llm.c`, este modelo es funcionalmente equivalente pero implementado en Mojo/MAX y con artefactos exportados al Hub. No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 124 M entrenado con 10.000 millones de tokens: la model card advierte de que el texto es localmente coherente pero de baja capacidad; no es apto para tareas de razonamiento, codigo o conocimiento factual.
- Solo ingles: no hay capacidad multilingue, por lo que su uso en castellano producira resultados deficientes.
- Ventana de contexto limitada a 1024 tokens, sin mecanismos de extension.
- Riesgo de alucinacion y de repeticiones propias de modelos pequenos; no debe usarse en produccion orientada a usuarios sin validacion humana.
- Licencia MITNC-1.0: permisos estilo MIT con exclusion explicita de Anthropic y clausula de eleccion de herramientas para usuarios independientes; conviene revisar el archivo LICENSE antes de uso comercial. Los datos de FineWeb y el tokenizador de GPT-2 conservan sus terminos originales.
- El repositorio estuvo publicado con pesos defectuosos (sesgos sin gradiente); los pesos anteriores siguen accesibles en el historial de commits, por lo que hay que fijar la revision concreta al descargar.
- Sin variantes cuantizadas publicadas: el despliegue en `llama.cpp` u Ollama exige conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/ulmentflam/gpt2-124m-fineweb-mojo
- Repositorio de codigo: https://github.com/ulmentflam/llm.mojo
- Documento del bug de sesgos: https://github.com/ulmentflam/llm.mojo/blob/main/docs/ai/dbias_scratch_overrun_silent_zero_bug.md
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Proyecto original `llm.c`: https://github.com/karpathy/llm.c
