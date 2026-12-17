# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.3-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.3-noise0.4 es un ajuste fino del modelo Llama 3.2 3B Instruct de Meta, desarrollado por el grupo de investigacion sympo-paper (Soichiro Nishimori, Yu-Jie Zhang, Thanawat Lodkaew y Masashi Sugiyama) y asociado a su articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). Se trata de un modelo de generacion de texto de 3.212.749.824 parametros, orientado a conversacion, entrenado con el metodo SymPO y la funcion de perdida symmetric ramp sobre datos de comparacion Alpaca con un 40 % de etiquetas de preferencia invertidas de forma aleatoria.

El modelo parte de un checkpoint intermedio (Llama-3.2-3B-Instruct-Alpaca-SFT) y aplica optimizacion de preferencias robusta al ruido de etiquetas, un problema habitual en datasets de RLHF construidos con anotadores humanos o modelos juez. Su relevancia es principalmente metodologica: sirve como referencia reproducible para investigar como las perdidas simetricas mitigan el efecto de preferencias ruidosas durante el entrenamiento con DPO-like objectives.

Al estar construido sobre Llama 3.2 3B Instruct, hereda la arquitectura transformer decoder-only, la ventana de contexto de 128.000 tokens de la familia y el tokenizador con plantilla de chat de Llama 3, aunque el entrenamiento se realizo con longitud maxima de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base (entrenamiento con max length 512) |
| Tipos de cuantizacion | no disponible en la model card (compatible con cuantizacion estandar de transformers/GGUF por derivar de Llama 3.2) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 3.212.749.824 parametros. Se inicializa desde el checkpoint `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT`, que a su vez deriva de `meta-llama/Llama-3.2-3B-Instruct`. El ajuste fino aplica SymPO con la perdida symmetric ramp, con un coeficiente β = 0,3 y un recorte (clipping) de la recompensa implicita β·log(π/π_ref) al intervalo [−20, 20].

El conjunto de datos es el de comparaciones Alpaca de GPT-4-LLM (`comparison_data_v2.json`): respuestas de tres modelos a cada instruccion Alpaca, puntuadas por GPT-4, formando pares con la respuesta mejor y peor puntuadas (se descartan empates). Se retienen 2.000 prompts como split de test. El ruido de etiquetas se introduce invirtiendo aleatoriamente las etiquetas chosen/rejected con probabilidad 0,4 (semilla 0) en el 40 % de los pares de entrenamiento. El entrenamiento se realizo durante 1 epoca, con learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512, longitud maxima de prompt 256, precision bfloat16 y semilla 0.

La innovacion tecnica principal es el uso de perdidas simetricas en la optimizacion de politicas con preferencias ruidosas, disenadas para ser robustas ante etiquetas invertidas. El tokenizador conserva la plantilla de chat de Llama 3 con la que se entreno el modelo.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla Llama 3).
- Razonamiento y respuesta a instrucciones generales heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas (capacidades heredadas del modelo base, no verificadas especificamente en esta ficha).
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card (el modelo base Llama 3.2 Instruct lo soporta, pero no se documenta para este fine-tune).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible (heredadas del modelo base).
- Capacidades especiales (vision, audio, thinking mode): no disponibles; es un modelo puramente de texto.

## Casos de uso

- Investigacion en optimizacion de preferencias robusta al ruido: el modelo sirve como referencia reproducible para comparar perdidas simetricas frente a DPO estandar en presencia de etiquetas invertidas, gracias a que la configuracion de entrenamiento (β = 0,3, 40 % de ruido, semilla 0) esta documentada.
- Reproduccion de experimentos del paper: los autores proporcionan el codigo en `nissymori/SymPO` y el checkpoint permite reproducir las curvas de evaluacion sobre el split de test de 2.000 prompts Alpaca.
- Generacion de texto conversacional en entornos de investigacion: el modelo mantiene la plantilla de chat de Llama 3, por lo que puede usarse con `transformers` y `AutoModelForCausalLM` en bfloat16 para tareas de instruccion general.
- Fine-tuning posterior como punto de partida: al estar inicializado desde un SFT intermedio, puede servir como base para experimentos adicionales de alineacion o RLHF con datos propios.
- Evaluacion de robustez de pipelines de RLHF: permite medir cuanto degrada el ruido de etiquetas el rendimiento conversacional y comparar con el checkpoint SFT base.
- Despliegue ligero en entornos con recursos limitados: con 3.212.749.824 parametros, cabe en GPUs de consumo en cuantizacion de 4 u 8 bits para pruebas de concepto, aunque no es el objetivo principal del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB en bfloat16 (coincide con el tamano del repo de 6,4 GB); en cuantizacion de 8 bits, en torno a 3,5 GB; en 4 bits, en torno a 2 GB (estimaciones basadas en el numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 sin cuantizar; RTX 4090 o RTX 3090 para bfloat16 con margen; RTX 4080/4070 o GPUs con 8-12 GB para cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 u 8 bits en GPUs con 8 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (soporte nativo documentado), `text-generation-inference` (etiqueta `text-generation-inference` en el Hub), `endpoints_compatible`; llama.cpp, Ollama o vLLM no estan documentados explicitamente, pero son compatibles con pesos Llama 3.2 en safetensors tras conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.3-noise0.4 | 3.212.749.824 | 128.000 tokens (base) | No publicado | Llama 3.2 Community License | Hugging Face, 2 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | Publicado por Meta (no reproducido aqui) | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.212.749.824 | 128.000 tokens (base) | No publicado | Llama 3.2 Community License | Hugging Face |
| Modelos DPO estandar sobre Llama 3.2 3B | ~3.212.749.824 | 128.000 tokens | No disponible | Variable segun autor | Hugging Face |

La comparativa con modelos DPO estandar no se puede completar con datos verificables en la informacion disponible. La diferencia principal frente a Llama 3.2 3B Instruct es el metodo de alineacion (SymPO con perdida symmetric ramp y ruido de etiquetas del 40 %) y el dataset de preferencias (Alpaca comparison data de GPT-4-LLM).

## Limitaciones y advertencias

- El modelo se entreno con un 40 % de etiquetas de preferencia invertidas de forma deliberada; aunque el metodo busca ser robusto, el rendimiento esperado es inferior al de un ajuste con etiquetas limpias.
- Entrenamiento con longitud maxima de 512 tokens y prompt maximo de 256, por lo que el rendimiento en contextos largos no esta garantizado aunque la arquitectura base soporte 128.000 tokens.
- El dataset de entrenamiento es Alpaca comparison data con puntuaciones de GPT-4, lo que introduce sesgos del modelo juez y del conjunto Alpaca original.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama 3.2 3B Instruct y del dataset Alpaca; no se documentan evaluaciones de seguridad especificas.
- Idiomas soportados no documentados en la model card; se asumen los del modelo base.
- Restricciones de licencia: Llama 3.2 Community License y Llama 3.2 Acceptable Use Policy; el uso comercial esta sujeto a dichas condiciones y a la politica de uso aceptable de Meta.
- Solo 2 descargas y 0 likes en el Hub en el momento de la consulta; es un checkpoint de investigacion, no un modelo validado para produccion.
- No se han publicado benchmarks propios del checkpoint en la informacion disponible.
- El modelo es solo de texto; no soporta vision, audio ni otras modalidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-beta0.3-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT intermedio: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Paper (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
