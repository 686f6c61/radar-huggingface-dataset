# Promgubs/Promgubs-AI-V1-Model

## Resumen

Promgubs AI v1 es un modelo de lenguaje de 7B de clase chat y razonamiento publicado por el usuario Promgubs en Hugging Face. No se trata de un entrenamiento desde cero, sino de una fusión (merge) de tres modelos abiertos de la familia Qwen2.5-7B mediante MergeKit: Qwen2.5-7B-Instruct, Qwen2.5-Coder-7B-Instruct y DeepSeek-R1-Distill-Qwen-7B. El objetivo declarado es combinar en un único checkpoint las capacidades conversacionales del primero, las de generación de código del segundo y el razonamiento tipo cadena de pensamiento del tercero.

El repositorio contiene únicamente el modelo de lenguaje fusionado. El sistema completo que menciona el autor incluye además un modelo de visión (Qwen2-VL), un embedder (bge-m3) y un reranker (bge-reranker-v2-m3), que se distribuyen por separado y no forman parte de este checkpoint. La model card deja sin completar varios campos críticos (método exacto de merge, resultados de benchmarks, plantilla de chat definitiva), por lo que la ficha refleja esa falta de datos de forma explícita.

La relevancia de este modelo es limitada pero ilustrativa: es un ejemplo de merging experimental de bajo coste computacional, con licencia Apache-2.0 y formato compatible con `transformers`. No obstante, la ausencia de evaluaciones publicadas y de documentación cerrada impide recomendarlo para producción sin una validación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-7B, fusión de tres checkpoints) |
| Parametros totales | 7B (clase de tamaño declarada; no se detalla el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-7B, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (no se publican versiones GGUF, AWQ ni GPTQ en el repo) |
| Idiomas soportados | No disponibles (no declarados en la model card) |
| Licencia | Apache-2.0 (con avisos de licencias de los modelos base: Apache-2.0 para Qwen y MIT para DeepSeek) |
| Formato de pesos | Pesos de `transformers` (safetensors presumiblemente; no se explicita en la card) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos, no de un entrenamiento adicional. Los tres modelos padre comparten la misma arquitectura base (Qwen2.5-7B), lo que hace viable la fusión directa sin necesidad de alinear arquitecturas. La model card indica que el método de merge es "SLERP / TIES / DARE-TIES (write the winning one here)", es decir, el autor no ha especificado cuál de los tres métodos se aplicó finalmente. Tampoco se documentan hiperparámetros del merge (densidad, pesos por modelo, capas excluidas) ni si se realizó algún ajuste posterior.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el modelo no se entrena: hereda el conocimiento de los tres padres. La innovación técnica se limita a la propia técnica de model merging, que permite combinar especializaciones (chat, código, razonamiento) sin coste de entrenamiento. La plantilla de chat declarada es ChatML, con un system prompt por defecto que comienza con "You are Promgubs AI v1 ...", aunque el texto completo no se proporciona.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-7B-Instruct.
- Generación y comprensión de código, heredada de Qwen2.5-Coder-7B-Instruct.
- Razonamiento paso a paso, heredado de DeepSeek-R1-Distill-Qwen-7B, con posible emisión de etiquetas think en las respuestas.
- Soporte de plantilla ChatML para conversaciones multi-turno.
- Capacidades multilingües: no confirmadas explícitamente en la card, aunque los modelos Qwen2.5 base son multilingües.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el componente de razonamiento podría habilitarlo, pero no hay evidencia publicada.
- Capacidades de visión, audio o multimodalidad: no incluidas en este checkpoint (el modelo de visión Qwen2-VL se distribuye aparte).

## Casos de uso

- Asistente conversacional de propósito general: el modelo puede mantener diálogos multi-turno usando la plantilla ChatML, aprovechando la base Qwen2.5-7B-Instruct. Adecuado para prototipos y demos, no para producción sin evaluación previa.
- Generación de código en entornos de desarrollo: la inclusión de Qwen2.5-Coder-7B-Instruct permite sugerencias de código, autocompletado y explicación de fragmentos. Útil en asistentes de IDE experimentales.
- Razonamiento matemático y problemas lógicos: el padre DeepSeek-R1-Distill-Qwen-7B aporta capacidad de cadena de pensamiento, útil para tareas de resolución de problemas donde se requiere mostrar el razonamiento.
- Experimentación con técnicas de model merging: el checkpoint sirve como caso de estudio para investigadores que quieran reproducir o comparar métodos SLERP, TIES o DARE-TIES sobre modelos Qwen2.5.
- Base para fine-tuning posterior: al estar en formato `transformers` y con licencia Apache-2.0, puede usarse como punto de partida para ajuste supervisado en dominios específicos.
- Evaluación comparativa de merges: útil como referencia en estudios sobre cómo afecta la fusión de modelos especializados al rendimiento en benchmarks de chat, código y razonamiento.
- Integración en pipelines de generación de texto con `transformers`: despliegue sencillo con `AutoModelForCausalLM` y `AutoTokenizer`, adecuado para entornos de investigación con GPU única.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una tabla con las tareas MMLU, GSM8K, ARC-Challenge y HellaSwag, pero los valores aparecen como marcadores de posición ("(from eval_report.md)") sin cifras reales. No se debe asumir ningún rendimiento concreto sin ejecutar evaluaciones propias.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 14-16 GB para un modelo de 7B, incluyendo overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB (requiere cuantización propia, ya que no se publican versiones GGUF/AWQ/GPTQ).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16 con margen; RTX 3090 (24 GB) también es viable.
- Consumer GPU: cabe en RTX 4090, RTX 3090 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la card); vLLM, TGI, llama.cpp u Ollama no están documentados oficialmente para este checkpoint, aunque al ser un modelo Qwen2.5-7B fusionado deberían ser compatibles tras conversión a los formatos correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Promgubs AI v1 | 7B | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct | 7B | 128K (según documentación oficial de Qwen) | Benchmarks públicos de Qwen | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-7B-Instruct | 7B | 128K (según documentación oficial de Qwen) | Benchmarks públicos de Qwen | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 128K (según documentación oficial de DeepSeek) | Benchmarks públicos de DeepSeek | MIT | Hugging Face |

Los tres modelos padre tienen documentación completa, benchmarks publicados y comunidades activas. Promgubs AI v1 no ofrece ninguno de esos elementos, por lo que, a igualdad de tamaño, los modelos originales son opciones más seguras para cualquier uso serio.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card advierte explícitamente de que el modelo puede producir respuestas incorrectas o inventadas; se recomienda verificar las salidas importantes.
- Sesgos heredados: al ser una fusión, puede acumular sesgos de los tres modelos padre (Qwen2.5-7B-Instruct, Qwen2.5-Coder-7B-Instruct y DeepSeek-R1-Distill-Qwen-7B).
- Emisión de etiquetas think: el modelo puede generar texto de razonamiento con etiquetas think heredadas de DeepSeek-R1-Distill-Qwen-7B, lo que puede complicar el parseo de respuestas en producción.
- Documentación incompleta: el método de merge no está cerrado, los benchmarks no tienen cifras y la plantilla de chat no se detalla por completo. Esto impide reproducir el modelo o evaluar su calidad de forma rigurosa.
- Licencias combinadas: aunque la licencia declarada es Apache-2.0, la card indica que se aplican los avisos de los modelos base (Apache-2.0 para Qwen y MIT para DeepSeek); conviene revisar los términos de cada padre antes de uso comercial.
- Sin versiones cuantizadas publicadas: no hay GGUF, AWQ ni GPTQ en el repositorio, lo que obliga a cuantizar manualmente si se quiere desplegar en hardware limitado.
- Contexto no confirmado: no se especifica la longitud de contexto efectiva tras el merge; no se debe asumir que herede íntegramente los 128K de los padres.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso comunitario ni de validación independiente.
- No incluye visión, embeddings ni reranker: el sistema completo mencionado por el autor requiere modelos adicionales que no están en este checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Promgubs/Promgubs-AI-V1-Model
- Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- DeepSeek-R1-Distill-Qwen-7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- MergeKit (herramienta de merging): https://github.com/arcee-ai/mergekit
