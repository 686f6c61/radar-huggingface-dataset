# onryzen5/test-m3

## Resumen

test-m3 es un modelo de lenguaje de muy pequeno tamano (63.912.192 parametros, aproximadamente 64M) publicado por el usuario onryzen5 en Hugging Face. Por su arquitectura, tokenizer y datos de entrenamiento, es un derivado o republicacion del proyecto MiniMind, concretamente de la variante minimind-3, un modelo educativo disenado para entrenarse desde cero con un coste de aproximadamente 3 dolares y 2 horas en una unica GPU RTX 3090.

El modelo sigue la estela de la familia Qwen3 en cuanto a estructura (Dense, con variante MoE en el proyecto original), emplea un tokenizer BPE con ByteLevel y esta entrenado sobre el dataset jingyaogong/minimind_dataset. Su interes no reside en el rendimiento bruto, sino en ser un banco de pruebas reproducible de todo el pipeline de un LLM: pretraining, SFT, LoRA, DPO, RLAIF (PPO/GRPO/CISPO), tool calling y razonamiento agentico.

Es relevante ahora porque democratiza la experimentacion con tecnicas avanzadas (RLHF, agentic RL, adaptive thinking) en hardware de consumo, y porque su licencia Apache 2.0 permite reutilizacion sin restricciones practicas. No obstante, sus 64M de parametros lo sitúan muy por debajo de cualquier modelo util en produccion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (alineado con Qwen3) |
| Parametros totales | 63.912.192 (aprox. 64M) |
| Parametros activos | no aplica (variante densa) |
| Longitud de contexto | no disponible (soporta extension via YaRN sobre RoPE) |
| Tipos de cuantizacion | no disponible (repo incluye ONNX y safetensors) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de aproximadamente 64M de parametros, con estructura alineada al ecosistema Qwen3. El proyecto original MiniMind implementa todas las capas desde cero en PyTorch nativo, sin depender de abstracciones de alto nivel como transformers o trl para el codigo de entrenamiento. El tokenizer es BPE con ByteLevel, e incorpora tokens especiales para tool calling y razonamiento (etiquetas tool_call, tool_response y think).

El entrenamiento cubre el pipeline completo: pretraining sobre pretrain_t2t(_mini).jsonl, SFT sobre sft_t2t(_mini).jsonl (con tool calling ya integrado en la linea principal), RLHF mediante DPO, y RLAIF con PPO, GRPO y CISPO. Tambien incluye un script nativo de Agentic RL (train_agent.py) para escenarios multi-turno con uso de herramientas. Se emplea YaRN para extrapolacion de longitud de contexto sobre RoPE, y el razonamiento se controla mediante un flag open_thinking junto con la plantilla de chat, sin necesidad de un script separado de entrenamiento de razonamiento.

## Capacidades

- Generacion de texto basica en chino e ingles.
- Razonamiento con modo de pensamiento conmutable (adaptive thinking mediante open_thinking y etiquetas think).
- Tool calling / function calling, integrado en los datos de SFT por defecto.
- Soporte de agentes y razonamiento multi-paso mediante Agentic RL (GRPO/CISPO).
- Capacidades multilingues limitadas a zh y en.
- Compatibilidad con servidores compatibles con la API de OpenAI (campo reasoning_content, tool_calls, open_thinking).
- Capacidad de fine-tuning con LoRA y fusion de pesos via scripts/convert_model.py.
- Evaluacion sobre C-Eval, C-MMLU y OpenBookQA (soporte del proyecto, no resultados publicados del modelo).

## Casos de uso

- Docencia y aprendizaje de LLMs: el modelo permite recorrer el pipeline completo (pretrain, SFT, DPO, RLAIF) en una sola GPU de consumo, sirviendo como material didactico reproducible para cursos de IA.
- Pruebas de concepto de tool calling: al incluir tool calling en el SFT por defecto y un servidor compatible con OpenAI, se puede validar un flujo de function calling end-to-end sin coste de inferencia significativo.
- Investigacion en RL para agentes: el script train_agent.py con GRPO/CISPO permite experimentar con agentic RL en hardware modesto antes de escalar a modelos mayores.
- Validacion de pipelines de despliegue: por su tamano (0,4 GB de repo), es util para probar integraciones con vLLM, llama.cpp, Ollama o Llama-Factory antes de migrar a modelos de produccion.
- Prototipado de interfaces de chat: el WebUI en Streamlit y la compatibilidad con FastGPT u Open-WebUI permiten montar demos de chat con visualizacion de razonamiento y tool calls.
- Experimentacion con cuantizacion y ONNX: al distribuirse en safetensors y ONNX, sirve para comparar latencias y precisiones en distintos formatos de despliegue en edge.
- Benchmarking de tecnicas de extension de contexto: YaRN sobre RoPE permite estudiar extrapolacion de contexto en un modelo pequeno y controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (64M de parametros ocupan aproximadamente 128 MB en pesos), y del orden de 0,5 GB o menos en cuantizaciones de 8 o 4 bits, mas overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4090) es mas que suficiente; el entrenamiento de referencia se realizo en una unica RTX 3090.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia.
- Opciones de despliegue: transformers, llama.cpp, vLLM, Ollama, servidor propio serve_openai_api.py, WebUI Streamlit.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano, se espera throughput muy alto y latencia de milisegundos en GPU moderna, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| test-m3 (este) | 64M | no disponible | Apache 2.0 | Educativo, pipeline completo |
| minimind-3 | 64M | no disponible | Apache 2.0 | Version original del proyecto |
| minimind-3-moe | 198M / 64M activos | no disponible | Apache 2.0 | Variante MoE del mismo proyecto |
| minimind2 | 104M | no disponible | Apache 2.0 | Generacion anterior |
| SmolLM2-135M | 135M | 8K (tipico) | Apache 2.0 | Modelo pequeno de Hugging Face |

La comparativa se limita a modelos de escala similar; no hay datos de rendimiento publicados para test-m3 que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Capacidad linguistica y de razonamiento muy limitada por sus 64M de parametros; no apto para produccion real.
- Idiomas restringidos a chino e ingles; el castellano no esta soportado de forma fiable.
- Riesgo elevado de alucinacion y de respuestas incoherentes en tareas complejas.
- Longitud de contexto no documentada; la extension via YaRN requiere configuracion manual.
- Sesgos derivados del dataset jingyaogong/minimind_dataset, no auditados en la informacion disponible.
- Es un derivado/republicacion de MiniMind; conviene verificar la procedencia y los pesos exactos antes de usarlo en investigacion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el rendimiento del modelo hace inviable ese escenario en la practica.
- El repo es pequeno (0,4 GB) y tiene muy pocas descargas (110) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/onryzen5/test-m3
- Repositorio MiniMind (GitHub): https://github.com/jingyaogong/minimind
- Coleccion MiniMind en Hugging Face: https://huggingface.co/collections/jingyaogong/minimind-66caf8d999f5c7fa64f399e5
- MiniMind-V (multimodal): https://github.com/jingyaogong/minimind-v
- Demo en ModelScope: https://www.modelscope.cn/studios/gongjy/MiniMind
- Video de introduccion: https://www.bilibili.com/video/BV12dHPeqE72
- Dataset: https://huggingface.co/datasets/jingyaogong/minimind_dataset
