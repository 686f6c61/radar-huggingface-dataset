# RedHatAI/starcoder2-7b-FP8

## Resumen

RedHatAI/starcoder2-7b-FP8 es una version cuantizada a FP8 del modelo bigcode/starcoder2-7b, desarrollado originalmente por BigCode (colaboracion entre Hugging Face y ServiceNow) y optimizado por Neural Magic (ahora parte de Red Hat). El modelo base es un transformer decoder-only de 7.400 millones de parametros especializado en generacion de codigo, y esta version FP8 reduce el peso en disco y la huella de VRAM aproximadamente a la mitad (de ~15 GB en FP16 a ~7,9 GB) manteniendo una calidad muy cercana al original.

La cuantizacion se aplica tanto a pesos como a activaciones de las capas lineales de los bloques transformer, usando cuantizacion simetrica per-tensor con AutoFP8 y 512 secuencias de calibracion de UltraChat. El resultado es un checkpoint listo para servir con vLLM >= 0.5.2, lo que lo hace atractivo para despliegues de generacion de codigo en produccion donde el coste de GPU y la latencia importan.

Es relevante ahora porque permite ejecutar un modelo de codigo de 7B en GPUs de consumo con VRAM limitada o duplicar el throughput en GPUs de datacenter, manteniendo una licencia OpenRAIL-M que permite uso comercial con restricciones. La perdida de calidad medida es marginal: 39,30 en HumanEval+ frente a 39,65 del modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (StarCoder2) |
| Parametros totales | 7.400.416.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (segun ejemplo de despliegue de la model card) |
| Tipos de cuantizacion | FP8 (pesos y activaciones, simetrica per-tensor) |
| Idiomas soportados | Ingles (la model card declara uso fuera de alcance para otros idiomas) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (compressed-tensors, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base StarCoder2-7b es un transformer decoder-only con atencion por multi-head y sesgo por grupo (grouped query attention), entrenado por BigCode sobre The Stack v2, un corpus de codigo fuente con licencias permisivas que cubre mas de 600 lenguajes de programacion. El modelo base se entreno con objetivos de modelado de lenguaje causal sobre codigo y texto tecnico, e incluye tecnicas como fill-in-the-middle (FIM) que lo hacen util para autocompletado en editores.

Esta version FP8 no reentrena el modelo: aplica cuantizacion post-entrenamiento con LLM Compressor (AutoFP8) sobre los pesos y activaciones de las capas lineales, dejando `lm_head` sin cuantizar. Se usan 512 secuencias de calibracion de UltraChat con longitud maxima de 4096 tokens. La cuantizacion es simetrica per-tensor, con un unico factor de escala lineal que mapea las representaciones FP8 de pesos y activaciones. No hay RLHF ni DPO en esta etapa: es puramente una optimizacion de inferencia.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion (Python, JavaScript, Java, C++, Go, Rust, entre otros).
- Relleno de codigo intermedio (fill-in-the-middle) para autocompletado en IDE.
- Generacion de texto tecnico y explicaciones de codigo.
- Razonamiento basico sobre fragmentos de codigo y documentacion.
- Respuesta a instrucciones en formato chat mediante plantilla de chat del tokenizer.
- Compatible con tool calling a nivel de infraestructura (vLLM expone API compatible con OpenAI), aunque el modelo no esta especificamente entrenado para function calling.
- Capacidades multilingues limitadas: la model card restringe el uso a ingles.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo soporta fill-in-the-middle y puede integrarse en extensiones de editor para sugerir lineas o bloques de codigo en tiempo real, con latencia baja gracias al formato FP8 y vLLM.
- Asistente de generacion de tests unitarios: dado un fragmento de codigo, el modelo produce casos de prueba en el mismo lenguaje, util en pipelines de CI/CD para aumentar cobertura.
- Documentacion automatica de funciones y modulos: genera docstrings y comentarios tecnicos a partir del codigo fuente, apropiado para proyectos con gran volumen de codigo legacy.
- Traduccion entre lenguajes de programacion: el modelo puede reescribir fragmentos de un lenguaje a otro (por ejemplo, Python a Go) manteniendo la logica, util en migraciones.
- Generacion de scripts de automatizacion y DevOps: produce scripts de shell, Dockerfiles o manifiestos de Kubernetes a partir de descripciones en lenguaje natural.
- Servicio de inferencia en produccion con vLLM: al ser un checkpoint FP8 compatible con vLLM >= 0.5.2, se puede desplegar con API compatible con OpenAI para alimentar herramientas internas de desarrollo.
- Analisis y explicacion de codigo heredado: dado un fragmento complejo, el modelo explica su funcionamiento paso a paso, util para onboarding de nuevos desarrolladores.

## Benchmarks y rendimiento

| Benchmark | starcoder2-7b-FP8 | starcoder2-7b (sin cuantizar) |
|---|---|---|
| HumanEval+ | 39,30 | 39,65 |

No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, GSM8K o HumanEval estandar para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para pesos FP8 mas overhead de KV cache; en la practica se recomienda al menos 10-12 GB para contexto de 4096 tokens.
- GPU recomendadas: NVIDIA L40S, L4, A100, H100 (con soporte FP8 nativo), y GPUs Ada Lovelace como RTX 4090 y RTX 4080.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y potencialmente en RTX 4070 Ti Super (16 GB) con contexto reducido.
- Opciones de despliegue: vLLM >= 0.5.2 es el backend recomendado y el unico oficialmente soportado para FP8; el formato compressed-tensors es compatible con vLLM y TGI. No se garantiza compatibilidad con llama.cpp u Ollama para este checkpoint FP8 concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/starcoder2-7b-FP8 | 7,4B | 4096 | 39,30 | bigcode-openrail-m | Hugging Face |
| bigcode/starcoder2-7b | 7,4B | 4096 | 39,65 | bigcode-openrail-m | Hugging Face |
| bigcode/starcoder2-3b | 3B | 4096 | no disponible | bigcode-openrail-m | Hugging Face |
| CodeLlama-7b | 6,7B | 16384 | no disponible | Llama 2 custom | Hugging Face |

La comparativa con CodeLlama y otros modelos de codigo se limita a parametros y contexto, ya que no se dispone de resultados de HumanEval+ en la informacion proporcionada para esos modelos.

## Limitaciones y advertencias

- La cuantizacion FP8 introduce una perdida de calidad pequena pero medible (0,35 puntos en HumanEval+); no es identica al modelo original.
- La model card restringe el uso previsto a ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes, imports erroneos o logica incorrecta que compile pero falle en ejecucion.
- Sesgos conocidos: el modelo base se entrena sobre The Stack v2 y puede reflejar sesgos de estilo, practicas y licencias del codigo fuente utilizado.
- Restricciones de licencia: bigcode-openrail-m permite uso comercial pero impone obligaciones de atribucion y restricciones de uso (por ejemplo, prohibicion de usos ilegales o daninos); es necesario revisar el acuerdo completo.
- El checkpoint FP8 esta optimizado para vLLM; su uso en otros runtimes puede no funcionar o degradar el rendimiento.
- La longitud de contexto de 4096 tokens es limitada frente a modelos mas recientes con ventanas de 32K o 128K.
- No se garantiza soporte de tool calling nativo ni de agentes multi-paso; cualquier orquestacion de agentes debe implementarse a nivel de aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/starcoder2-7b-FP8
- Modelo base: https://huggingface.co/bigcode/starcoder2-7b
- Licencia bigcode-openrail-m: https://huggingface.co/spaces/bigcode/bigcode-model-license-agreement
- AutoFP8: https://github.com/neuralmagic/AutoFP8
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://docs.vllm.ai/en/latest/
- HumanEval+: https://github.com/openai/human-eval
- Fork de EvalPlus de Neural Magic: https://github.com/neuralmagic/evalplus
