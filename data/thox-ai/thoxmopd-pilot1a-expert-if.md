# Thox-ai/ThoxMOPD-Pilot1a-Expert-IF

## Resumen

ThoxMOPD-Pilot1a-Expert-IF es un ajuste fino del modelo Thox-ai/ThoxMOPD-Pilot1a-MixSFT desarrollado por Thox-ai. Se trata de un modelo de generacion de texto de aproximadamente 596 millones de parametros, con licencia Apache 2.0 y publicado en formato safetensors compatible con Hugging Face Transformers. El ajuste se realizo mediante GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo introducida en DeepSeekMath, utilizando la libreria TRL de Hugging Face.

El modelo esta etiquetado como qwen3 en los metadatos del Hub, lo que sugiere que su arquitectura subyacente deriva de la familia Qwen3, aunque la model card no detalla la arquitectura exacta ni la longitud de contexto. Su proposito declarado en la model card es actuar como "profesor" especializado en instrucciones (IF) dentro del pipeline de fusion Stage 5B del proyecto Pilot 1a de Thox-ai, no como un modelo de proposito general con ganancias demostradas en evaluacion held-out.

La relevancia de esta ficha es mas bien documental y de transparencia: el autor publica explicitamente que esta ejecucion de GRPO no produjo mejoras medibles en su dominio de evaluacion (D4 verifier 0.3958 frente a 0.4033 de su ancestro MixSFT), lo que convierte al modelo en un ejemplo claro de artefacto intermedio de investigacion mas que de modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3 en el Hub; detalles no disponibles) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (formato safetensors en float; cuantizaciones GGUF/AWQ/BnB no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Thox-ai/ThoxMOPD-Pilot1a-MixSFT y se ha entrenado mediante GRPO, metodo citado en el paper DeepSeekMath (arXiv:2402.03300). La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases previas de SFT o DPO en este ajuste concreto (aunque el nombre del ancestro "MixSFT" sugiere una mezcla de datos de SFT previa). El pipeline de entrenamiento uso TRL 1.18.0.dev0, Transformers 5.20.2, PyTorch 2.14.0, Datasets 5.1.0 y Tokenizers 0.23.3.

No se documentan innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La unica verificacion de carga descrita en la model card es una ejecucion en CPU x86 en float32 con Transformers 5.27.1, donde el modelo respondio correctamente a "What is the capital of France?" con "Paris" en modo greedy, descrita explicitamente como comprobacion de carga y no como evaluacion. En la fase Pilot 1a Phase 5 el modelo se uso como profesor "if" en la fusion Stage 5B, cuyo modelo fusionado alcanzo 0.4217 en D4.

## Capacidades

- Generacion de texto conversacional en formato instruccional (pipeline text-generation, etiqueta conversational).
- Ajuste reforzado con GRPO orientado a tareas de instrucciones, segun los metadatos de entrenamiento.
- Compatible con text-generation-inference y endpoints, segun las etiquetas del Hub.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre RLHF/GRPO en modelos pequenos: el modelo sirve como referencia reproducible de una ejecucion GRPO completa con TRL, util para estudiar como se comporta el ajuste por refuerzo en modelos de ~600M de parametros sin ganancias held-out.
- Profesor de destilacion o fusion de modelos: tal como se uso en el pipeline Pilot 1a, puede emplearse como generador de referencias instruccionales para fusionar o destilar en otro modelo.
- Experimentos academicos de alineacion: su licencia Apache 2.0 permite reutilizarlo en estudios comparativos de tecnicas de RL sobre modelos base pequenos.
- Prototipado rapido de chatbots conversacionales: con 596M de parametros cabe en una GPU consumer y permite iterar en local sobre respuestas instruccionales basicas, siempre que no se exija calidad de produccion.
- Evaluacion de pipelines de fusion de modelos: util como punto de comparacion antes y despues de fusiones, dado que el autor publica cifras de referencia en D3 y D4.
- Docencia y formacion tecnica: ejemplo real de model card transparente que documenta resultados negativos de una ejecucion, adecuado para explicar metodologia de evaluacion en RL.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son evaluaciones internas del proyecto Pilot 1a (no son benchmarks estandar como MMLU o HumanEval):

| Metrica | ThoxMOPD-Pilot1a-Expert-IF | ThoxMOPD-Pilot1a-MixSFT (ancestro) | Modelo fusionado Stage 5B |
|---|---|---|---|
| D4 verifier | 0.3958 | 0.4033 | 0.4217 |
| D3 F1 | 0.434 | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 2,4 GB para pesos (596M x 4 bytes) mas activaciones y KV cache, del orden de 4-6 GB segun longitud de secuencia.
- VRAM estimada en bfloat16/float16: aproximadamente 1,2 GB de pesos, con un total practico de 2-4 GB.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Cabe holgadamente en GPU consumer.
- Tambien puede ejecutarse en CPU (el autor publico una verificacion de carga en CPU x86 en float32), con latencia alta.
- Opciones de despliegue: Transformers (pipeline y AutoModelForCausalLM), text-generation-inference y endpoints segun etiquetas del Hub. No se mencionan integraciones verificadas con vLLM, llama.cpp ni Ollama (no hay GGUF publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|
| ThoxMOPD-Pilot1a-Expert-IF | 596M | No disponible | Apache 2.0 | D4 0.3958, D3 F1 0.434 (evaluacion interna) |
| ThoxMOPD-Pilot1a-MixSFT | No disponible | No disponible | No disponible | D4 0.4033 (evaluacion interna) |
| Modelo fusionado Stage 5B (Pilot 1a) | No disponible | No disponible | No disponible | D4 0.4217 (evaluacion interna) |

No se dispone de comparaciones con modelos externos de tamano similar (por ejemplo, Qwen2.5-0.5B o SmolLM2-360M) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor documenta que esta ejecucion GRPO no produjo ganancias medibles en held-out: D4 0.3958 queda por debajo de su ancestro MixSFT (0.4033). No debe asumirse mejora sobre la base.
- La unica verificacion funcional publicada es un prompt greedy sobre la capital de Francia; no hay evidencia de evaluacion amplia.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingue o de contexto largo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos de este tamano y con evaluacion minima debe asumirse riesgo alto en produccion.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de investigacion intermedio, con 115 descargas y 0 likes en el momento de la consulta.
- No hay cuantizaciones publicadas (GGUF, AWQ, etc.), lo que limita el despliegue con llama.cpp u Ollama.
- Cualquier uso en produccion requiere una evaluacion propia independiente, dado que las metricas internas D3/D4 forman parte de un harness privado no replicable con los datos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMOPD-Pilot1a-Expert-IF
- Modelo base: https://huggingface.co/Thox-ai/ThoxMOPD-Pilot1a-MixSFT
- Paper GRPO / DeepSeekMath: https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
