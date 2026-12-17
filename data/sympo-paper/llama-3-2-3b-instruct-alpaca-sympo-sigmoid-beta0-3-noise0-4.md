# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.3-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.3-noise0.4 es un ajuste fino del modelo instructivo Llama 3.2 3B de Meta, publicado por el grupo de investigacion sympo-paper junto con el articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre los datos de comparacion Alpaca de GPT-4-LLM aplicando SymPO con una funcion de perdida sigmoide y un 40% de etiquetas de preferencia invertidas aleatoriamente, con el objetivo de estudiar la robustez de la optimizacion de politicas frente a ruido en las preferencias.

Se inicializa desde un checkpoint SFT previo (Llama-3.2-3B-Instruct-Alpaca-SFT) y emplea la arquitectura Transformer decoder-only estandar de Llama 3.2 con 3.212.749.824 parametros. Su relevancia es principalmente de investigacion: sirve como referencia reproducible para evaluar metodos de preference optimization tolerantes al ruido de etiquetas, no como un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa max length 512 y max prompt length 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde el checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT. Sobre esa base se aplica SymPO con perdida sigmoide, con beta = 0.3 y recorte de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-20, 20]. Los datos son los de comparacion Alpaca de GPT-4-LLM (comparison_data_v2.json): para cada instruccion Alpaca, las respuestas de tres modelos puntuadas por GPT-4; se forma el par de preferencia con la respuesta mejor y la peor puntuada (descartando empates) y se reservan 2.000 prompts como test.

El ruido se introduce invirtiendo aleatoriamente las etiquetas de preferencia (chosen y rejected intercambiados) en el 40% de los pares de entrenamiento, con semilla 0. Hiperparametros: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512, max prompt length 256, precision bfloat16 y semilla 0. El tokenizer conserva la plantilla de chat de Llama 3.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de Llama 3).
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas como capacidades del modelo base (no verificadas especificamente en este fine-tune).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; es un modelo solo de texto.

## Casos de uso

- Investigacion sobre preference optimization robusta al ruido: el modelo sirve como punto de comparacion reproducible para medir como afecta el 40% de etiquetas invertidas al rendimiento frente a metodos estandar como DPO.
- Reproduccion de experimentos del articulo SymPO: permite ejecutar el codigo del repositorio nissymori/SymPO con el checkpoint publicado y validar resultados de la tabla del paper.
- Evaluacion de metodos con perdidas simetricas: util para probar variantes de perdida sigmoide, beta y niveles de ruido en un entorno controlado.
- Estudio de degradacion por ruido de etiquetas: comparar este checkpoint con el SFT base y con versiones sin ruido para cuantificar el impacto del 40% de flip.
- Prototipado de asistentes conversacionales de bajo coste: al ser un modelo de 3B, puede ejecutarse en GPU de consumo para pruebas de chat con la plantilla de Llama 3.
- Generacion de respuestas a instrucciones Alpaca en tareas de evaluacion academica: adecuado para benchmarks de instruccion en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas overhead de activaciones y KV cache (del orden de 8-10 GB en funcion de la longitud de contexto).
- En cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones basadas en el tamano de pesos, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 con contexto largo; RTX 4090 o RTX 3090 para uso en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8/4 bits (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en el Hub), y previsiblemente llama.cpp/Ollama/vLLM tras conversión a GGUF o carga directa, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.3-noise0.4 | 3,21 B | no disponible (entrenamiento a 512) | SymPO con perdida sigmoide y 40% ruido | llama3.2 | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (segun Llama 3.2) | Instruct base de Meta | llama3.2 | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21 B | no disponible | SFT sobre Alpaca | llama3.2 | Hugging Face (sympo-paper) |

## Limitaciones y advertencias

- El modelo se entrena con un 40% de etiquetas de preferencia invertidas de forma deliberada; su rendimiento en tareas reales puede ser inferior al del modelo base Llama 3.2 3B Instruct.
- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.
- Riesgo de alucinacion inherente a los modelos de 3B; no se documentan evaluaciones de fidelidad.
- La model card no especifica idiomas soportados ni longitud de contexto oficial; el entrenamiento se limita a 512 tokens, por lo que el comportamiento mas alla de esa longitud no esta garantizado.
- Licencia Llama 3.2 Community License: el uso comercial esta sujeto a los terminos de Meta y a la Acceptable Use Policy; es necesario revisar LICENSE.txt y USE_POLICY.md.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no asumirlas en produccion.
- El checkpoint se inicializa desde un SFT intermedio, no directamente desde el instructivo de Meta, lo que anade una capa de ajuste no evaluada publicamente.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-sigmoid-beta0.3-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos Alpaca de GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
