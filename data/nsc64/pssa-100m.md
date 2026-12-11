# NSC64/pssa-100m

## Resumen

pssa-100m es un modelo de lenguaje de 108,9 millones de parametros desarrollado por NSC64, entrenado desde cero en una unica GPU RTX PRO 6000 Blackwell. Su caracteristica principal es que no utiliza atencion en ningun punto de la red: implementa una arquitectura de espacio de estados (state-space model, SSM) recurrente de tipo Mamba con un banco de memoria asociativa basada en distancia de Poincare, portada a PyTorch desde la implementacion de referencia en Rust de Sparticle62ops/pssa y escalada desde 1,5M hasta 109M de parametros.

El modelo se ha entrenado con 8.000 millones de tokens en tres fases que combinan TinyStories, FineWeb-Edu, open-web-math y codeparrot-clean, y es la continuacion de una version anterior de 4B tokens. El resultado es un modelo que reproduce con fluidez el registro estilistico del ingles en narrativa, web, matematicas y codigo, pero que no retiene conocimiento factual: a esta escala aprende gramatica local y estilo, no hechos.

Su relevancia es fundamentalmente arquitectonica y de investigacion: demuestra que una red puramente recurrente sin atencion puede entrenarse a escala de 100M en hardware de consumo profesional, con un kernel Triton fusionado para el escaneo recurrente, y sirve como banco de pruebas para estudiar alternativas a los transformers clasicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model recurrente tipo Mamba con banco de memoria asociativa (Poincare) y adaptador rank-16, sin atencion |
| Parametros totales | 108.874.752 (101,50M en el nucleo + 7,37M en los 18 bancos de memoria) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el backprop se trunca a 256 tokens y la evaluacion usa secuencias de 512; el estado recurrente es de tamano fijo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de entrenamiento son casi exclusivamente en ingles) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo apila 18 bloques identicos. Cada bloque aplica RMSNorm, calcula un delta mediante softplus, actualiza un estado recurrente con la ecuacion de espacio de estados (h_t = exp(delta_t·A) h_{t-1} + delta_t·B_t·x_t) y produce una salida y_t = <h_t, C_t>. Sobre esa salida se aplica un banco de memoria asociativa que proyecta una consulta q en el espacio de Poincare y calcula pesos con softmax sobre la distancia hiperbolica negativa, seguido de una proyeccion con compuerta, un adaptador rank-16 con activacion SiLU y un MLP. La conexion residual esta escalada por 1/sqrt(profundidad). El modelo tiene d_model 768 y embeddings de 16.384 tokens sin atar (untied) entre entrada y cabeza de salida. Al no haber atencion, el coste computacional por token permanece constante aunque crezca el contexto, porque el estado recurrente tiene tamano fijo.

Respecto a la referencia en Rust se introdujeron dos cambios necesarios a esta escala: el banco de memoria se entrena por gradiente en lugar de por inserciones con compuerta de sorpresa (el umbral de novedad de 3,5 nats deja de dispararse a los pocos cientos de pasos y dejaria la ruta de escritura inactiva durante miles de millones de tokens), y la retropropagacion se trunca a 256 tokens. El escaneo se ejecuta como un kernel Triton fusionado con backward escrito a mano, que coincide con un bucle PyTorch plano en torno a 1e-7 en todos los gradientes.

El entrenamiento cubre 8.000 millones de tokens en tres fases: 3,11B con mezcla 50/50 de TinyStories y FineWeb-Edu; 0,89B de ajuste fino 85/15 web/historia; y 4,00B con mezcla 15/85 historia/web mixta, donde el corpus web mixto es 60% FineWeb-Edu, 20% open-web-math y 20% codeparrot-clean. El tokenizador es un BPE byte-level de 16.384 tokens entrenado sobre TinyStories. La tasa de aprendizaje se mantuvo en 1e-4 durante las fases 1 y 2 con decaimiento coseno hasta 1e-5 en los ultimos 600M tokens, y la fase 3 reinicio en caliente a 1e-4 con forma WSD. El throughput fue de 127k tok/s en la ejecucion de 4B y unos 131k tok/s en la extension a 8B (batch 64, chunk 256, torch.compile en el bloque), con un total de aproximadamente 17,5 horas de GPU.

## Capacidades

- Generacion de texto en registro narrativo (cuentos cortos estilo TinyStories) con gramatica local y coherencia de frase correctas.
- Generacion de texto en registro web enciclopedico, con estilo convincente aunque el contenido sea inventado.
- Generacion de expresiones matematicas en formato LaTeX, con sintaxis plausible pero resultados no verificables.
- Generacion de codigo Python con sintaxis valida y estructura de funciones reconocible, sin garantia de correccion semantica.
- Modelado de lenguaje autoregresivo puro; no se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue; el entrenamiento es en ingles.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- No se mencionan etiquetas think en la model card.

## Casos de uso

- Investigacion en arquitecturas alternativas a la atencion: el modelo sirve como referencia reproducible de un SSM de 109M en PyTorch, con kernel Triton y pesos publicados, para comparar perplejidad y coste computacional frente a transformers del mismo tamano.
- Generacion de cuentos sinteticos y datos narrativos: su perplejidad de 3,79 en el split de TinyStories lo hace util para aumentar corpus de historias cortas con estructura gramatical controlada.
- Pruebas de estres de tokenizadores: al usar un BPE de 16.384 tokens entrenado en TinyStories, permite medir el coste en tokens de texto web, matematico y de codigo con identificadores largos y Unicode poco frecuente.
- Prototipado de bajo coste en una sola GPU: con 109M de parametros y un estado recurrente de tamano fijo, se puede desplegar en una GPU consumer para experimentos de inferencia con contexto creciente sin penalizacion de computo por token.
- Benchmark de kernels recurrentes: el escaneo Triton fusionado con backward manual es un caso de estudio para medir precision numerica (1e-7 frente al bucle PyTorch) y rendimiento en GPUs Blackwell.
- Generacion de esqueletos de codigo para pruebas de pipeline: produce firmas de funciones y estructuras de clases en Python que pueden usarse como entrada sintetica en pruebas de herramientas de analisis estatico, nunca como codigo de produccion.
- Estudio de olvido y transferencia entre dominios: las tres fases de entrenamiento permiten analizar como la subida de la cuota web al 85% degrada ligeramente la perplejidad narrativa (de 3,69 a 3,79) mientras mejora la web (de 34,62 a 9,99).

## Benchmarks y rendimiento

Evaluacion sobre 1M de tokens no vistos por corpus, batch 8, longitud de secuencia 512. Las filas de 4B y 8B usan el mismo script y el mismo split de web mixta regenerado.

| Modelo | Story CE | Story ppl | Story acc | Web CE | Web ppl | Web acc |
|---|---|---|---|---|---|---|
| 4B | 1,304 | 3,69 | 65,0% | 3,544 | 34,62 | 37,4% |
| 8B | 1,331 | 3,79 | 64,6% | 2,301 | 9,99 | 54,0% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (108,9M parametros x 4 bytes), mas estados recurrentes y activaciones; en fp16/bf16 baja a unos 0,22 GB.
- No se documentan cuantizaciones oficiales (GGUF, GPTQ, AWQ); el repositorio ocupa 48,2 GB, lo que sugiere que incluye checkpoints intermedios o estados del optimizador ademas de los pesos finales.
- GPU recomendadas: el modelo se entreno en una RTX PRO 6000 Blackwell; para inferencia cabe holgadamente en cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090).
- Despliegue: al ser una arquitectura SSM personalizada con kernel Triton, no es compatible con vLLM, llama.cpp, Ollama ni TGI sin portar la implementacion; requiere el codigo PyTorch del autor (pssa_model) y torch, safetensors y tokenizers.
- Latencia y throughput: se documenta un throughput de entrenamiento de 127k-131k tok/s con batch 64 y chunk 256 en una RTX PRO 6000 Blackwell; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pssa-100m | 108,9M | estado recurrente fijo; evaluado a 512 | SSM Mamba-like sin atencion | GPL-3.0 | Hugging Face |
| Mamba-130m | 130M | 2048 | SSM selectivo | Apache-2.0 | Hugging Face |
| GPT-2 small | 124M | 1024 | Transformer decoder | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Transformer decoder | Apache-2.0 | Hugging Face |

La comparacion de rendimiento con estas alternativas no esta disponible: la model card solo publica perplejidad y accuracy sobre sus propios splits, sin evaluaciones cruzadas con Mamba-130m, GPT-2 small ni TinyLlama.

## Limitaciones y advertencias

- No retiene conocimiento factual: a 109M de parametros solo captura estilo y gramatica local; los textos web generados son inventados con registro convincente.
- Riesgo alto de alucinacion en cualquier consulta factual, matematica o de codigo; los ejemplos de matematicas y codigo de la model card son sintacticamente plausibles pero incorrectos.
- El tokenizador de 16.384 tokens entrenado en TinyStories penaliza Unicode poco frecuente e identificadores largos, con mas tokens por caracter que un tokenizador generalista.
- El entrenamiento es en ingles; no se declaran idiomas soportados y no hay evidencia de capacidad multilingue.
- La licencia GPL-3.0 impone obligaciones de copyleft: el uso comercial o la integracion en productos derivados requiere liberar el codigo bajo la misma licencia, lo que limita su adopcion en produccion propietaria.
- La arquitectura personalizada con kernel Triton no es compatible con los runners de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que anade coste de integracion.
- El modelo es la continuacion de un checkpoint de 4B tokens; las cifras de web mixta no son directamente comparables con la release anterior, que reporto 2,866 nats sobre 1M de tokens de FineWeb-Edu.
- No se documentan sesgos especificos, pero al entrenarse sobre TinyStories, FineWeb-Edu, open-web-math y codeparrot-clean hereda los sesgos de esos corpus sin filtrado ni alineacion documentada (no se menciona RLHF ni DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NSC64/pssa-100m
- Repositorio de referencia de la arquitectura (Rust): https://github.com/Sparticle62ops/pssa
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
