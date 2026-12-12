# UdeSA/coconut-0.2B-gsm8k-aug

## Resumen

Coconut-0.2B-gsm8k-aug es una reproduccion del metodo Coconut (Chain of Continuous Thought, Hao et al., 2024) realizada por el grupo UdeSA, partiendo de GPT-2 como modelo base. Coconut propone un paradigma de razonamiento en el que el modelo no genera pasos intermedios en lenguaje natural, sino que realimenta un numero fijo de estados ocultos como embeddings de entrada antes de pasar a decodificar la respuesta en texto. El resultado es un razonamiento "latente" que sustituye a la cadena de pensamiento textual clasica.

El modelo resuelve un problema de disponibilidad: no existia un checkpoint publico oficial de Coconut entrenado sobre GSM8k, de modo que este repositorio lo entrena para servir de referencia comparativa frente a la variante con halting (PonderNet) del mismo autor, `UdeSA/ALST-0.2B-gsm8k-aug`, y para poder inicializar en caliente esa variante. Segun la model card, la receta reproduce la cifra del paper original (34,1% en GSM8K para GPT-2), obteniendo aqui un 34,57%.

Se trata de un modelo pequeno (GPT-2, ~124M de parametros en el backbone; el identificador del repo indica "0.2B" incluyendo marcadores y envoltorio), especializado exclusivamente en aritmetica de GSM8K, en ingles y con licencia MIT. Es relevante ahora como pieza de investigacion reproducible para estudiar razonamiento latente frente a chain-of-thought textual, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) con bucle de razonamiento latente Coconut |
| Parametros totales | ~0,2B (backbone GPT-2, ~124M, mas embeddings de marcadores latentes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (contexto nativo de GPT-2; no especificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en bf16; sin GGUF publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (PyTorch); no se publican safetensors pese a la etiqueta del repo |

## Arquitectura y entrenamiento

El backbone es GPT-2 (transformer decoder-only, 12 capas, 768 de dimension, 12 cabezas de atencion). Sobre el se aplica el envoltorio `Coconut`, que extiende el vocabulario a 50260 tokens anadiendo tres marcadores latentes: `<|start-latent|>`, `<|end-latent|>` y `<|latent|>`. En inferencia, el modelo emite K pensamientos continuos (estados ocultos realimentados como embeddings de entrada) antes de cambiar a texto y decodificar la respuesta. La profundidad latente entrenada es K = 6, resultado de `c_thought 2 × max_latent_stage 3` (tres grupos de dos pensamientos continuos). Al no incorporar halting, K = 6 es el unico punto de operacion del modelo.

El entrenamiento sigue la receta del paper sin modificaciones: dos fases secuenciales, primero un SFT de chain-of-thought en etapa 0 (`--cot True`) y despues el curriculum latente inicializado en caliente desde ese checkpoint (`--coconut True`). Hiperparametros: AdamW con lr 1e-4, weight decay 0,01, batch 32, `epochs_per_stage 3`, `pad_latent_to_max True`, `uniform_prob 0.0`, 25 epocas por etapa, semilla 0, precision bf16. Los datos son GSM8k-Aug (385.620 ejemplos de entrenamiento, 500 de validacion whynlp y 1.319 de test). No se menciona RLHF ni DPO.

## Capacidades

- Razonamiento aritmetico de problemas de enunciado de primaria (estilo GSM8K) mediante razonamiento latente continuo.
- Generacion de texto basica heredada de GPT-2 (el checkpoint `cot/` es un `GPT2LMHeadModel` estandar).
- Dos modos de inferencia: cadena de pensamiento textual (leaf `cot/`, 43,14% en test) y razonamiento latente de profundidad fija (leaf `coconut/`, 34,57%).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de razonamiento latente con marcadores propios; sin vision ni audio.
- No soporta halting adaptativo (esa funcionalidad corresponde al modelo hermano ALST).

## Casos de uso

- Investigacion sobre razonamiento latente: usar el par `coconut/` frente a `cot/` como linea base controlada para medir la diferencia entre razonamiento continuo y cadena de pensamiento textual en el mismo backbone y dataset.
- Reproducibilidad de resultados: validar la cifra de 34,1% del paper de Coconut sobre GPT-2 con una receta publica y semilla fija (semilla 0), util para replicas academicas.
- Inicializacion en caliente de variantes: servir de punto de partida para entrenar modelos con halting (PonderNet) como `UdeSA/ALST-0.2B-gsm8k-aug`, reduciendo coste de entrenamiento.
- Docencia y divulgacion: ejemplo didactico y ligero (cabe en cualquier GPU consumer) para explicar mecanismos de razonamiento no textuales en transformers.
- Analisis de eficiencia computacional: comparar el coste de K = 6 pasos latentes frente a la generacion de cadenas CoT completas en tareas aritmeticas.
- Experimentos de interpretabilidad: inspeccionar los estados ocultos realimentados como "pensamientos" para estudiar que informacion codifica el espacio latente.
- Pruebas de pipeline de inferencia personalizada: validar integraciones que requieren cargar el modelo con una clase propia (`Coconut`) en lugar de `from_pretrained`.

## Benchmarks y rendimiento

GSM8K test, n = 1.319, decodificacion greedy. Epoca seleccionada sobre el split de validacion whynlp de 500 filas.

| Modelo | Precision en test | Profundidad | Nota |
|---|---:|---:|---|
| Coconut, profundidad latente fija K = 6 | 34,57% | K = 6 | reproduce el 34,1% del paper |
| CoT SFT etapa 0 (`cot/`) | 43,14% | texto | punto de partida del curriculum |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bf16/fp16 para el backbone GPT-2; el repo completo ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; A100/H100 innecesarias.
- Cabe holgadamente en GPU consumer, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con la clase `Coconut` del repositorio del proyecto para el leaf `coconut/`; `AutoModelForCausalLM` para el leaf `cot/`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no hay GGUF ni integracion con esos motores).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coconut-0.2B-gsm8k-aug (este) | ~0,2B | 1024 | 34,57% (latente) / 43,14% (CoT) | MIT | Hugging Face |
| UdeSA/ALST-0.2B-gsm8k-aug | ~0,2B | 1024 | no disponible | no disponible | Hugging Face |
| GPT-2 base (openai-community/gpt2) | 124M | 1024 | no disponible (sin fine-tuning) | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en GSM8K en ingles; no es un modelo de proposito general y su rendimiento fuera de ese dominio sera pobre.
- Precision absoluta baja (34,57% latente, 43,14% CoT): no apto para produccion en tareas aritmeticas reales.
- Riesgo alto de alucinacion fuera de la distribucion de entrenamiento.
- El leaf `coconut/` no carga con `from_pretrained`: requiere la clase `Coconut` y un `state_dict` con claves prefijadas `base_causallm.`, lo que complica el despliegue estandar.
- Los pesos se distribuyen como `pytorch_model.bin` (pickle), no como safetensors, pese a la etiqueta del repositorio; conviene auditar antes de cargar en entornos no confiables.
- Solo ingles; sin soporte multilingue.
- Sin halting adaptativo: la profundidad latente es fija en K = 6.
- Licencia MIT permite uso comercial, pero el modelo base GPT-2 y el dataset GSM8K tienen sus propias condiciones que deben respetarse.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UdeSA/coconut-0.2B-gsm8k-aug
- Modelo hermano con halting: https://huggingface.co/UdeSA/ALST-0.2B-gsm8k-aug
- Paper de Coconut (Hao et al., 2024): https://arxiv.org/abs/2412.06769
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
