# Thox-ai/ThoxWave-8B

## Resumen

ThoxWave-8B es un ajuste fino de chat publicado por Thox-ai (THOX.ai), construido como un adaptador LoRA de rango 8 sobre Meta-Llama-3-8B. El repositorio incluye tanto el adaptador en safetensors (83,9 MB) como un GGUF cuantizado en Q4_K_M (4,92 GB), de modo que el modelo es directamente ejecutable sin necesidad de convertir pesos. El contexto de entrenamiento es de 8192 tokens y utiliza la plantilla ChatML. La relevancia de esta publicacion es limitada: se trata de un derivado de un modelo base de 2024, sin datos de benchmarks publicados y con una comunidad practicamente inexistente (228 descargas y 0 likes en el momento de la consulta).

El modelo hereda la arquitectura transformer decoder-only de Llama 3 8B, con 8.030.277.632 parametros totales segun los metadatos de safetensors. El ajuste se realizo mediante SFT con LoRA, segun indican las etiquetas del repositorio. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card esta dominada por notas editoriales del fundador y de la "Chief Agentic Officer" de la empresa, con escasa informacion tecnica verificable.

La licencia es la Meta Llama 3 Community License, que impone restricciones de uso comercial y obligaciones de atribucion. El modelo solo declara soporte para ingles. Para cualquier evaluacion en produccion, conviene tratarlo como un fine-tune de nicho sin validacion externa y considerar directamente el modelo base o alternativas con benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), ajuste mediante LoRA de rango 8 |
| Parametros totales | 8.030.277.632 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento del adaptador) |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M) |
| Modelo base | meta-llama/Meta-Llama-3-8B |
| Plantilla de chat | ChatML |
| Tamano del repositorio | 5,0 GB |
| Libreria | PEFT |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre Meta-Llama-3-8B, un transformer decoder-only con atencion causal estandar, RoPE y tokenizador BPE de 128 256 tokens. No se introduce ninguna modificacion arquitectonica respecto al modelo base: el adaptador anade matrices de bajo rango en las proyecciones del transformer, con un fichero de 83,9 MB que representa aproximadamente el 1 % del tamano del modelo completo.

El entrenamiento consistio en SFT (supervised fine-tuning) con la plantilla ChatML y un contexto de 8192 tokens. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, la mezcla de idiomas ni si se aplicaron etapas posteriores de alineacion como RLHF o DPO. Tampoco se documentan hiperparametros de entrenamiento mas alla del rango del adaptador. No hay innovaciones tecnicas destacables: no se mencionan decodificacion especulativa, atencion lineal ni tecnicas de eficiencia adicionales.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento basico y respuesta a instrucciones heredados del modelo base Llama 3 8B.
- Generacion de codigo y matematicas a nivel del modelo base (sin mejoras documentadas por el ajuste).
- Ejecucion local en dispositivos con al menos 8 GB de RAM gracias al GGUF Q4_K_M incluido.
- Compatibilidad con Ollama mediante la build publicada como thox-ai/thoxwave-8b.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, vision o audio: no disponibles.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Prototipado local de asistentes conversacionales: el GGUF Q4_K_M permite arrancar un chatbot en un portatil con 8 GB de RAM usando Ollama, sin depender de APIs externas, lo que facilita pruebas de concepto con datos sensibles.
- Despliegue en entornos con conectividad limitada: al ejecutarse en local con llama.cpp u Ollama, el modelo sirve para asistentes en dispositivos sin acceso a internet, aunque solo en ingles.
- Fine-tuning incremental sobre el adaptador: al ser un LoRA de rango 8, sirve como punto de partida para ajustes adicionales especificos de dominio con coste computacional reducido.
- Generacion de texto en ingles para tareas de redaccion y resumen: adecuado para pipelines de procesamiento de documentos en ingles donde no se requiera maxima calidad.
- Base para experimentacion academica con PEFT: util para comparar el efecto de un SFT ligero sobre Llama 3 8B en tareas de chat.
- Evaluacion comparativa de tecnicas de cuantizacion: el par adaptador + GGUF Q4_K_M permite estudiar la degradacion de calidad respecto al modelo base en fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mediciones de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion, y senala explicitamente que los resultados se imprimen cuando se miden y se marcan como pendientes hasta entonces.

## Requisitos de hardware

- VRAM/RAM para el GGUF Q4_K_M: aproximadamente 5 GB de pesos mas overhead de contexto; la model card indica hosts con al menos 8 GB de RAM.
- VRAM para el adaptador en fp16 sobre el modelo base: en torno a 16 GB para pesos completos de Llama 3 8B en bf16/fp16, mas cache KV.
- GPU recomendadas: A100 40 GB o H100 para inferencia en precision completa con lotes grandes; RTX 4090 (24 GB) para fp16 con contexto moderado; GPUs consumer de 8-12 GB para el GGUF Q4_K_M.
- Cabe en GPU consumer: si, con el GGUF Q4_K_M en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 4060, RTX 3070), y en CPU con 8 GB de RAM.
- Opciones de despliegue: Ollama (build oficial thox-ai/thoxwave-8b), llama.cpp con el GGUF, Transformers + PEFT con el adaptador, y potencialmente vLLM o TGI cargando el adaptador sobre el modelo base.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks publicados | Disponibilidad |
|---|---|---|---|---|---|
| ThoxWave-8B | 8B (LoRA r8) | 8192 | Llama 3 Community | No | HF + Ollama |
| Meta-Llama-3-8B-Instruct | 8B | 8192 | Llama 3 Community | Si (model card de Meta) | HF + ecosistema amplio |
| Mistral-7B-Instruct-v0.3 | 7B | 32768 | Apache 2.0 | Si | HF + Ollama |
| Qwen2.5-7B-Instruct | 7B | 32768 (128K en variantes) | Apache 2.0 | Si | HF + Ollama |

Frente al modelo base Instruct de Meta, ThoxWave-8B no aporta mejoras documentadas y anade una dependencia de un adaptador sin evaluacion. Frente a Mistral-7B-Instruct y Qwen2.5-7B-Instruct, pierde en contexto (8192 frente a 32K), licencia (Llama 3 frente a Apache 2.0) y evidencia de rendimiento.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el ajuste mejore al modelo base; podria degradarlo en algunas tareas.
- Solo ingles: inadecuado para aplicaciones en castellano u otros idiomas sin un ajuste adicional.
- Contexto limitado a 8192 tokens, inferior a alternativas contemporaneas con 32K o mas.
- Riesgo de alucinacion inherente a Llama 3 8B, sin mitigaciones documentadas en el ajuste.
- Sesgos del modelo base no evaluados ni corregidos de forma documentada.
- Licencia Llama 3 Community: restricciones para empresas con mas de 700 millones de usuarios mensuales, obligacion de atribucion ("Built with Meta Llama 3") y sujecion a la Acceptable Use Policy.
- Documentacion tecnica escasa: la model card dedica mas espacio a notas corporativas que a detalles de entrenamiento, lo que dificulta la reproducibilidad.
- Comunidad minima (228 descargas, 0 likes): sin validacion independiente ni soporte.
- El adaptador requiere cargar el modelo base completo, lo que anula parte de la ventaja de tamano del fichero LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxWave-8B
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Build en Ollama: thox-ai/thoxwave-8b (libreria de Ollama)
- Licencia Llama 3: https://llama.meta.com/llama3/license/
- Acceptable Use Policy de Llama 3: https://llama.meta.com/llama3/use-policy/
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
