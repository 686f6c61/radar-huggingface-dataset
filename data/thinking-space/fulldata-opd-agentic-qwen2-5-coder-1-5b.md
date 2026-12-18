# Thinking-Space/FullData-OPD-Agentic-Qwen2.5-Coder-1.5B

## Resumen

FullData-OPD-Agentic-Qwen2.5-Coder-1.5B es un modelo de 1.500 millones de parametros obtenido mediante destilacion on-policy (OPD) del modelo profesor Hammer2.1-1.5b sobre el modelo base Qwen2.5-Coder-1.5B-Instruct. Lo desarrolla el grupo Thinking-Space y esta especializado en function calling y flujos agenticos: el objetivo es trasladar a un modelo pequeno de codigo la capacidad de invocar herramientas y encadenar acciones que posee el profesor.

La destilacion se realizo con el conjunto de datos completo xLAM-function-calling-60k (Salesforce), durante 300 pasos con 64 rollouts por paso y una tasa de aprendizaje de 1e-6, con longitudes maximas de 4.096 tokens de prompt y 2.048 de respuesta. El resultado es un modelo de 1,78 mil millones de parametros con licencia Apache 2.0 que mejora a su base en BFCL v3 (de 70,78 a 81,94) y supera incluso al profesor en esa misma metrica (78,95).

Es relevante porque demuestra que la destilacion on-policy permite que un modelo de 1,5B alcance rendimiento de function calling superior a su propio profesor, con un coste de inferencia muy bajo y despliegue viable en GPU de consumo. El modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, decoder-only) |
| Parametros totales | 1.777.088.000 (~1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso 4.096 tokens de prompt y 2.048 de respuesta |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1,78B de parametros, y se somete a destilacion on-policy usando Hammer2.1-1.5b como profesor. La destilacion on-policy (OPD) entrena al estudiante sobre secuencias generadas por el propio estudiante (rollouts), con la senal de supervision del profesor aplicada sobre los tokens muestreados, en lugar de sobre datos fijos off-policy. Se uso el conjunto completo xLAM-function-calling-60k exportado en el paso 300.

La configuracion de entrenamiento fue de 300 pasos, 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y longitudes maximas de 4.096 tokens de prompt y 2.048 de respuesta. El articulo asociado es "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y codigo en ingles, heredada del base Qwen2.5-Coder-1.5B-Instruct.
- Function calling y tool calling: capacidad principal del modelo, entrenada sobre xLAM-function-calling-60k.
- Razonamiento agentico: soporte para invocar herramientas y encadenar pasos en flujos de agentes.
- Formato conversacional con plantilla de chat (apply_chat_template) compatible con transformers.
- Generacion con hasta 2.048 tokens de respuesta en la configuracion de entrenamiento.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede decidir que herramienta invocar y con que argumentos en respuesta a una peticion del usuario, gracias a su entrenamiento especifico en function calling sobre xLAM.
- Asistentes de API y orquestacion de servicios: integrado en un bucle de agente que recibe el resultado de cada llamada y decide la siguiente accion, con la ventaja de un coste de inferencia bajo al ser un modelo de 1,5B.
- Generacion de codigo asistida en produccion: el base Qwen2.5-Coder aporta capacidad de codigo y el ajuste OPD anade la capacidad de llamar a herramientas, util en pipelines que combinan generacion de codigo con ejecucion de funciones.
- Chatbots de atencion al cliente con herramientas: el modelo puede gestionar conversaciones multi-turno e invocar funciones de consulta (estado de pedidos, clima, etc.) en un despliegue economico en GPU de consumo.
- Evaluacion de pipelines de function calling: util como modelo de referencia ligero para comparar estrategias de tool calling o como estudiante en experimentos de destilacion.
- Prototipado rapido de agentes en local: al caber en GPU de consumo y usar transformers, permite iterar sobre disenos de agentes sin infraestructura de servidor.
- Investigacion en destilacion on-policy: el modelo sirve como caso reproducible del metodo OPD descrito en el articulo asociado.

## Benchmarks y rendimiento

| Benchmark | Student Base (Qwen2.5-Coder-1.5B-Instruct) | FullData-OPD-Agentic-Qwen2.5-Coder-1.5B | Teacher (Hammer2.1-1.5b) |
|---|---:|---:|---:|
| BFCL v3 | 70,78 | 81,94 | 78,95 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) alrededor de 7 GB; en bf16/fp16 alrededor de 3,5 GB; en cuantizacion de 8 bits aproximadamente 2 GB; en 4 bits aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bf16 (RTX 3060, RTX 4060, RTX 4090); A100 y H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en bf16 y en tarjetas con 2 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (metodo documentado por el autor), vLLM, TGI (el tag text-generation-inference esta presente), llama.cpp y Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FullData-OPD-Agentic-Qwen2.5-Coder-1.5B | 1,78B | no disponible | 81,94 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 70,78 | Apache 2.0 | Hugging Face |
| Hammer2.1-1.5b (profesor) | 1,5B | no disponible | 78,95 | no disponible | Hugging Face |

El modelo destilado supera tanto a su base como al profesor en BFCL v3 con el mismo orden de parametros, lo que lo posiciona como una opcion ligera para tareas de function calling frente a los modelos de 1,5B de su familia. No se dispone de datos de comparacion con otros modelos de la misma categoria (por ejemplo, series Qwen2.5-1.5B o Llama-3.2-1B) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen2.5-Coder y entrenarse solo en ingles, hereda los sesgos del base y del dataset xLAM.
- Riesgo de alucinacion: como todo modelo de 1,5B, puede generar llamadas a funciones inexistentes o argumentos incorrectos; se recomienda validacion de esquemas en produccion.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada y el entrenamiento uso 4.096 tokens de prompt, por lo que contextos mayores no estan garantizados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset xLAM.
- Caveats para produccion: es un modelo de investigacion con 4 descargas y 0 likes en el momento de la ficha; no hay garantias de soporte ni versionado estable. El ajuste esta orientado a function calling, por lo que su rendimiento en otras tareas puede degradarse respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-Agentic-Qwen2.5-Coder-1.5B
- Articulo: https://arxiv.org/abs/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo profesor: https://huggingface.co/MadeAgents/Hammer2.1-1.5b
- Dataset: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
