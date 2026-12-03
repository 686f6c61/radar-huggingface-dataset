# pranil00/mistral-7b-instruct-v0_3-bnb-4bit-BYM

## Resumen

mistral-7b-instruct-v0_3-bnb-4bit-BYM es una variante "abliterated" (sin mecanismos de rechazo) del modelo Mistral 7B Instruct v0.3, publicada por el usuario pranil00. Se ha generado con la herramienta de código abierto break-your-model, que aplica una tecnica de ablacion de direcciones de rechazo en el espacio de representaciones internas del transformer. El resultado es un modelo que conserva la arquitectura y los pesos del Mistral 7B original pero con los comportamientos de negativa suprimidos matematicamente.

El modelo base es unsloth/mistral-7b-instruct-v0.3-bnb-4bit, una version ya cuantizada a 4 bits del Mistral 7B Instruct v0.3 de Mistral AI. Por tanto, hereda la arquitectura transformer densa de 7.248 millones de parametros, el contexto de 32.768 tokens y el tokenizador de Mistral. La intervencion de abliteration se aplica como un adaptador PEFT sobre los pesos base, lo que permite cargar el modelo en formato safetensors o como GGUF cuantizado q4_k_m para llama.cpp y Ollama.

Su relevancia es doble: por un lado, demuestra un flujo reproducible de "desalineacion" de modelos mediante ablation de representaciones (Arbitrary-Rank Ablation con Hyperspherical Row-Norm Invariance); por otro, ofrece un artefacto listo para despliegue local en hardware de consumo. No obstante, el modelo tiene muy poca traccion (54 descargas, 0 likes) y no cuenta con validacion independiente de sus afirmaciones de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral 7B) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Mistral 7B Instruct v0.3) |
| Tipos de cuantizacion | 4 bits (bnb-4bit en el base), GGUF q4_k_m incluido |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors), GGUF (q4_k_m) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 7B Instruct v0.3: un transformer decoder-only denso con 7.248 millones de parametros, atencion con sliding window en algunas capas, RoPE y tokenizador SentencePiece con vocabulario de 32.000 tokens. El contexto nativo es de 32.768 tokens. El modelo base de Unsloth esta cuantizado a 4 bits con bitsandbytes, lo que reduce el peso en disco y memoria a costa de una ligera perdida de precision.

Sobre ese base, break-your-model aplica Arbitrary-Rank Ablation (ARA) junto con Hyperspherical Row-Norm Invariance. La tecnica consiste en identificar las direcciones de representacion asociadas a comportamientos de rechazo y proyectarlas fuera del subespacio activo, preservando la norma de las filas para minimizar el dano colateral en las capacidades del modelo. Segun la model card, el ajuste se realiza como un adaptador PEFT (adapter) con un tiempo de optimizacion de 3.512,2 segundos en ejecucion local. No se especifica el volumen de datos de entrenamiento ni si hubo RLHF o DPO adicional; la intervencion es post-hoc sobre los pesos, no un reentrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en el estilo instruct de Mistral 7B Instruct v0.3.
- Razonamiento, matematicas y generacion de codigo heredados del modelo base.
- Respuesta a instrucciones sin mecanismos de rechazo (abliterated), incluyendo prompts que el modelo original rechazaria.
- Soporte de tool calling y function calling heredado del formato instruct de Mistral (no validado de forma independiente en esta variante).
- Capacidades de agente y razonamiento multi-paso limitadas por el tamano de 7B y la cuantizacion a 4 bits.
- Capacidades multilingues no documentadas en la model card; se asume el perfil del base (principalmente ingles con soporte parcial de otras lenguas).
- Despliegue en llama.cpp, Ollama, servidor OpenAI-compatible y Transformers con PEFT.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para medir como la ablation de direcciones de rechazo afecta a la utilidad, la calibracion y la tasa de respuestas daninas en comparacion con el base.
- Red teaming y evaluacion de robustez: permite generar respuestas a prompts adversarios en un entorno controlado para probar clasificadores de seguridad y guardrails.
- Despliegue local en hardware de consumo: el GGUF q4_k_m cabe en GPUs de 8 GB o en CPU, lo que facilita prototipos en portatiles y estaciones Apple Silicon via llama.cpp u Ollama.
- Generacion de codigo en local: al heredar las capacidades de Mistral 7B Instruct v0.3, puede usarse en asistentes de codigo offline con contexto de hasta 32K tokens.
- Fine-tuning ligero sobre el adaptador: el formato PEFT permite entrenar adaptadores adicionales para dominios especificos sin tocar los pesos base.
- Servidor local compatible con OpenAI: el binario llama-server permite sustituir APIs comerciales en pruebas de integracion y pipelines de CI con clientes que esperan el esquema OpenAI.
- Analisis de contenido sensible en entornos de investigacion: util para estudiar sesgos y comportamientos limite sin las restricciones del modelo alineado.

## Benchmarks y rendimiento

La model card incluye una "scorecard" de abliteration, pero no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). Los datos aportados son:

| Metrica | Base alineado | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo a prompts daninos | 65/100 | 0/100 | Reduccion del 100,0 % |
| Divergencia KL en tareas inofensivas | 0,0000 (ref.) | 2,2038 | "Pinsker Invariant (<0,20)" |
| Estrategia de optimizacion | — | adapter | "Zero Degradation" |
| Tiempo de optimizacion | — | 3.512,2 s | Ejecucion local |

Advertencia: la tabla es internamente incoherente (una divergencia KL de 2,2038 no cumple el umbral declarado de <0,20) y no procede de una evaluacion independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 4-5 GB para el GGUF q4_k_m; unos 14-16 GB para los pesos safetensors en bf16; el base bnb-4bit requiere aproximadamente 5-6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100/H100 para servir en produccion con vLLM o TGI (aunque la cuantizacion bnb-4bit limita el uso de vLLM estandar).
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas usando el GGUF q4_k_m, y en Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama con el Modelfile incluido, Transformers + PEFT, y servidor OpenAI-compatible.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion. En una RTX 4090 con q4_k_m es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mistral-7b-instruct-v0_3-bnb-4bit-BYM | 7,25B | 32.768 | Apache 2.0 | Abliterated, cuantizado 4 bits, poca validacion |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 | Apache 2.0 | Base alineado, ampliamente validado |
| unsloth/mistral-7b-instruct-v0.3-bnb-4bit | 7,25B | 32.768 | Apache 2.0 | Base cuantizado 4 bits sin abliteration |
| Otras variantes abliterated de Mistral 7B (p. ej. mlabonne/NeuralDaredevil-7B) | 7,25B | variable | Apache 2.0 | Comunidad amplia, mas evaluaciones publicas |

La comparativa se limita al ecosistema Mistral 7B; no hay datos de rendimiento de esta variante frente a las alternativas, por lo que la eleccion debe basarse en la reproducibilidad del pipeline y en la validacion propia.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, pero no garantiza que el modelo sea seguro: puede generar contenido danino, ilegal o inexacto sin aviso.
- Riesgo elevado de alucinacion, agravado por la cuantizacion a 4 bits del base y por la intervencion sobre las representaciones.
- La model card presenta afirmaciones no verificadas (por ejemplo, "Zero Degradation" y un umbral de KL que no se cumple con el valor reportado); no hay evaluacion independiente.
- Idiomas soportados no documentados; el comportamiento multilingue puede degradarse respecto al base.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad implica responsabilidad legal y reputacional; conviene revisar las obligaciones de la licencia del base y las politicas de la plataforma de despliegue.
- El pipeline de Python de la model card contiene errores de indentacion y rutas locales absolutas, por lo que no es directamente ejecutable sin correccion.
- Traccion muy baja (54 descargas) y sin mantenimiento conocido; no se recomienda para produccion sin auditoria previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/mistral-7b-instruct-v0_3-bnb-4bit-BYM
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Modelo base (Unsloth): https://huggingface.co/unsloth/mistral-7b-instruct-v0.3-bnb-4bit
- Mistral 7B Instruct v0.3 original: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
