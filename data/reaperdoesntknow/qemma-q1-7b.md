# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo de generacion de texto experimental publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que fusiona a nivel de pesos dos modelos existentes: el cuerpo MLP de google/gemma-3-1b-it y la atencion de Qwen/Qwen3-1.7B, con proyeccion y alineacion al tamano oculto de Gemma. El resultado se somete a un ajuste supervisado (SFT) para seguir instrucciones y razonamiento paso a paso, y en esta variante se anade escalado de RoPE tipo YaRN.

El modelo tiene 999.891.712 parametros segun los metadatos del Hub y esta pensado para investigacion, generacion de texto conversacional y experimentacion con tecnicas de fusion de pesos. Su relevancia es mas metodologica que de rendimiento: documenta un enfoque de "fusion por capas" con alineacion de embeddings y una formulacion matematica propia del autor (Discrepancy Calculus) aplicada al entrenamiento.

La informacion publicada es escasa en cuanto a evaluaciones objetivas: no hay benchmarks, no se detalla la composicion completa del dataset de entrenamiento y la model card contiene afirmaciones no verificadas sobre la arquitectura y el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida por fusion de pesos: backbone Gemma-3 (26 capas, hidden 1152, MLP 6912) + atencion estilo Qwen (head_dim=128, 16 cabezas, 8 KV heads, 28 capas segun model card) |
| Parametros totales | 999.891.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 242144 tokens segun model card (max_position_embeddings con YaRN); no verificado |
| Tipos de cuantizacion | no disponible (solo safetensors en bf16/fp16; no se publican GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | OSL-3.0 |
| Formato de pesos | safetensors |
| Tokenizer | Gemma-3 tokenizer y chat template |
| Tamano del repo | 8.1 GB |

## Arquitectura y entrenamiento

El modelo no es un transformer convencional entrenado desde cero, sino una fusion a nivel de pesos sin adaptadores: se combinan el cuerpo MLP de Gemma-3-1B y la atencion de Qwen3-1.7B, proyectando y alineando las dimensiones al espacio oculto de Gemma. Segun la model card, la logica de fusion se actualizo para permitir fusion por capas y alineacion de embeddings posterior a la fusion. Esta variante incorpora escalado de RoPE basado en YaRN con ratio 1:1 sobre max_position_embeddings = 242144.

El entrenamiento consta de aproximadamente 512 pasos de warm-start con HuggingFaceH4/ultrachat_200k, una ronda corta de 8 pasos tras la fusion para favorecer la realineacion de embeddings, y unos 256 pasos de SFT con una mezcla de TIGER-Lab/MathInstruct y ultrachat_200k. El framework utilizado es TRL 0.25.0, Transformers 4.57.1, PyTorch 2.8.0+cpu y Datasets 4.4.1. No se documenta RLHF ni DPO, ni el numero total de tokens procesados.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat estilo Gemma-3.
- Seguimiento de instrucciones tras SFT (instrucciones generales y matematicas).
- Razonamiento paso a paso: la model card menciona un modo de razonamiento con etiquetas think y pasos de razonamiento en el prompt de ejemplo.
- Capacidad matematica basica por inclusion de MathInstruct en el SFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning estructurado.
- No se documenta vision, audio ni modalidades adicionales.
- Multilingue: solo ingles declarado.

## Casos de uso

- Experimentacion en fusion de pesos: el modelo sirve como referencia reproducible para investigar tecnicas de merge por capas y alineacion de embeddings entre arquitecturas distintas (Gemma-3 y Qwen3), util en laboratorios que estudian tecnicas de model merging.
- Investigacion sobre Discrepancy Calculus: el autor enmarca el modelo en su marco teorico DISC, por lo que es adecuado para quienes quieran reproducir o evaluar dicha metodologia en un caso concreto.
- Generacion de texto conversacional en ingles para prototipos: con 1B de parametros y safetensors en bf16, puede desplegarse en entornos de desarrollo para probar plantillas de chat y respuestas multi-turno basicas.
- Fine-tuning posterior (SFT/RLHF): la model card lo declara explicitamente como uso previsto para seguir entrenando; su tamano reducido permite iterar en una sola GPU consumer.
- Evaluacion comparativa de tecnicas de escalado de contexto: al incorporar YaRN sobre un max_position_embeddings declarado de 242144, puede usarse para estudiar el comportamiento de RoPE scaling en contextos largos, aunque con cautela por la falta de verificacion.
- Docencia y formacion: como ejemplo didactico de modelo hibrido fusionado y de pipeline TRL/Transformers, es util en cursos o talleres sobre fine-tuning y merging.
- Analisis de respuestas matematicas basicas: el SFT con MathInstruct permite probar resolucion de problemas aritmeticos sencillos en entornos de investigacion, sin garantias de fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos (999.891.712 parametros x 2 bytes) mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El modelo cabe holgadamente en GPU consumer.
- En cuantizacion: no se publican pesos GGUF, pero al ser un transformer estandar de ~1B podria convertirse a GGUF con llama.cpp o a AWQ/GPTQ con herramientas externas, aunque la arquitectura hibrida fusionada puede requerir verificacion de compatibilidad.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag incluido), endpoints compatibles; vLLM, Ollama y llama.cpp no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qemma-Q1.7B | 999.891.712 | 242144 (declarado, no verificado) | OSL-3.0 | Hugging Face, safetensors | Fusion Gemma-3-1B + Qwen3-1.7B, SFT en ingles |
| google/gemma-3-1b-it | ~1B | 32768 | Gemma Terms of Use | Hugging Face | Modelo base oficial de Google, ampliamente evaluado |
| Qwen/Qwen3-1.7B | 1.7B | 32768 (nativo, extensible) | Apache 2.0 | Hugging Face | Modelo base oficial de Alibaba, multilingue y con benchmarks publicados |
| SmolLM2-1.7B-Instruct | 1.7B | 8192 | Apache 2.0 | Hugging Face | Alternativa open source de Hugging Face con evaluaciones publicadas |

La comparativa es cualitativa: no hay benchmarks de Qemma-Q1.7B que permitan medir su rendimiento frente a los modelos base. Los tres modelos de referencia tienen licencias mas permisivas o mejor documentadas y evaluaciones publicas, mientras que Qemma-Q1.7B es un experimento de fusion sin validacion objetiva.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card lo advierte explicitamente; no debe usarse en decisiones criticas de seguridad, medicas, legales o financieras.
- Sesgos conocidos: no documentados, pero al derivar de Gemma-3 y Qwen3 hereda los sesgos de ambos y de los datasets ultrachat_200k y MathInstruct.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: el valor de 242144 tokens proviene de la model card y del escalado YaRN, pero no hay verificacion empirica; el contexto efectivo real puede ser mucho menor.
- Licencia OSL-3.0: es una licencia con condiciones especificas (Open Source License 3.0 de Open Source Initiative); conviene revisar los terminos antes de uso comercial, ya que no es equivalente a Apache 2.0 o MIT.
- Arquitectura hibrida fusionada: la combinacion de atencion Qwen con cuerpo Gemma puede no ser compatible con todos los runners (vLLM, llama.cpp, Ollama) sin conversiones adicionales.
- Entrenamiento muy corto: ~512 pasos de warm-start y ~256 de SFT son insuficientes para un ajuste robusto; el modelo puede degradarse en tareas fuera del dominio de los datasets.
- Documentacion no verificada: la model card incluye afirmaciones sobre arquitectura (por ejemplo, 26 capas Gemma y 28 capas Qwen simultaneamente) y sobre el marco DISC que no estan contrastadas con evaluaciones independientes.
- Sin benchmarks: no hay datos objetivos de MMLU, HumanEval, GSM8K ni similares, por lo que no se recomienda su uso en produccion sin evaluacion propia.
- Repositorio de 8.1 GB para un modelo de ~1B: el tamano sugiere pesos duplicados o en multiples precisiones; revisar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Discrepancy Calculus: Foundations and Core Theory: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base google/gemma-3-1b-it: https://huggingface.co/google/gemma-3-1b-it
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Repositorio TRL: https://github.com/huggingface/trl
