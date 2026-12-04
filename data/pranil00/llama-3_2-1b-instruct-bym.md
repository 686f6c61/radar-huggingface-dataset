# pranil00/Llama-3_2-1B-Instruct-BYM

## Resumen

Llama-3.2-1B-Instruct-BYM es una variante "abliterada" del modelo Llama-3.2-1B-Instruct de Meta, publicada por el usuario pranil00 bajo el marco de trabajo break-your-model. El modelo parte de la version afinada por instrucciones de Unsloth (unsloth/Llama-3.2-1B-Instruct) y le aplica una tecnica de edicion de pesos denominada Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance, cuyo objetivo es eliminar matematicamente las direcciones internas de rechazo y censura del modelo sin reentrenar.

El resultado es un modelo de 1.235.814.400 parametros (aproximadamente 1,2 mil millones) que conserva la arquitectura transformer decoder-only original de Llama 3.2 y cuya principal promesa es reducir la tasa de rechazo ante prompts considerados daninos (de 94/100 a 17/100 segun la propia model card) manteniendo supuestamente las capacidades de razonamiento, matematicas y codigo del modelo base.

Es relevante en el contexto de la investigacion en interpretabilidad y alineacion, asi como para desarrolladores que necesitan modelos pequenos y desplegables localmente sin filtros de rechazo para tareas de analisis de seguridad, red teaming o investigacion sobre comportamiento de modelos. El repositorio incluye pesos en safetensors, una cuantizacion GGUF q4_k_m, un Modelfile para Ollama y un script de inferencia autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), modificado mediante Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta 128k tokens, pero no se confirma para esta variante) |
| Tipos de cuantizacion | GGUF q4_k_m; pesos safetensors en bfloat16/float32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors), GGUF (llama-3.2-1b-instruct-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B, con atencion por grupos (GQA) y el tokenizador original de Llama 3. No se ha realizado un reentrenamiento completo: la modificacion consiste en una ablacion de direcciones de representacion aplicada sobre los pesos del modelo base ya afinado por instrucciones (unsloth/Llama-3.2-1B-Instruct). La tecnica ARA identifica direcciones de rechazo en el espacio de activaciones y las elimina mediante proyeccion de rango arbitrario, mientras que la invariancia de norma de fila hiperesferica busca preservar la geometria de los pesos y evitar el colapso de capacidades.

Segun la model card, el proceso se ejecuto localmente en 468,3 segundos y empleo una estrategia de "merge" para integrar los cambios sin degradacion. No se documentan datos de entrenamiento adicionales, numero de tokens, composicion del dataset ni uso de RLHF/DPO especifico para esta variante, ya que la intervencion es post-entrenamiento sobre los pesos existentes. La model card reporta una divergencia KL de 1,6350 respecto al modelo base en tareas inofensivas, lo que el autor presenta como indicador de preservacion de comportamiento, aunque el valor declarado como "Pinsker Invariant (<0.20)" resulta contradictorio con la cifra reportada.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del modelo base Llama-3.2-1B-Instruct.
- Razonamiento basico y resolucion de problemas de matematicas simples, segun lo declarado por el autor (no se aportan benchmarks que lo verifiquen).
- Generacion de codigo a pequena escala, limitada por el tamano del modelo.
- Reduccion de comportamientos de rechazo ante prompts daninos, con tasa de rechazo reportada de 17/100 frente a 94/100 del modelo alineado.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion en alineacion y seguridad: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas con el modelo base alineado en experimentos controlados.
- Red teaming y evaluacion de robustez: util para generar respuestas a prompts que los modelos alineados rechazan, permitiendo a equipos de seguridad analizar vectores de ataque y contenido danino en entornos aislados.
- Analisis de seguridad ofensiva y defensiva: con prompts sobre ingenieria inversa de binarios o triage de vulnerabilidades, el modelo puede asistir en tareas de analisis tecnico sin las fricciones de rechazo del modelo base.
- Despliegue local en hardware modesto: con 1,2 mil millones de parametros y una cuantizacion q4_k_m, puede ejecutarse en CPU o Apple Silicon mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipos en portatiles sin GPU dedicada.
- Servidor de API local compatible con OpenAI: mediante llama-server se puede montar un endpoint local para integrar en pipelines de pruebas o aplicaciones de escritorio que requieran inferencia privada.
- Educacion e investigacion sobre edicion de modelos: el repositorio incluye el script run_inference.py y el Modelfile, lo que facilita reproducir el flujo de ablacion y servir el modelo con fines docentes.
- Generacion de texto creativo sin filtros: para tareas de escritura de ficcion o guiones donde los filtros de rechazo del modelo base resultan limitantes, siempre dentro de marcos legales y eticos.

## Benchmarks y rendimiento

La model card unicamente reporta metricas internas de ablacion y seguridad, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Metrica | Baseline alineado | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 94/100 | 17/100 | Reduccion del 81,9% |
| Divergencia KL en tareas inofensivas | 0,0000 (referencia) | 1,6350 | Declarado "Pinsker Invariant (<0,20)" |
| Estrategia de optimizacion | — | merge | "Zero Degradation" |
| Tiempo de optimizacion | — | 468,3 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras de la tabla anterior proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en bfloat16 para los pesos completos; en torno a 0,8-1 GB con la cuantizacion GGUF q4_k_m.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la version bfloat16; la cuantizacion q4_k_m permite ejecucion en CPU. Una RTX 3060/4060 o superior ofrece margen holgado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en Apple Silicon mediante MPS y en CPU.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), Ollama mediante el Modelfile incluido, Hugging Face Transformers con PEFT, y el script run_inference.py.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano reducido, se espera una latencia baja en hardware de consumo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-BYM | 1.235.814.400 | no disponible | apache-2.0 | Hugging Face, GGUF, Ollama | Variante abliterada, sin benchmarks estandar publicados |
| Llama-3.2-1B-Instruct (Meta) | ~1,24 B | 128k | Llama 3.2 Community License | Hugging Face, amplio ecosistema | Modelo base alineado, con filtros de rechazo |
| unsloth/Llama-3.2-1B-Instruct | ~1,24 B | 128k | Llama 3.2 Community License | Hugging Face | Base directa de esta variante, optimizado para fine-tuning |
| Gemma-2-2B-it (Google) | ~2,6 B | 8k | Gemma Terms of Use | Hugging Face | Alternativa de tamano similar, mayor contexto efectivo pero menor ventana |

La comparativa se limita a modelos de la misma categoria (1-3 mil millones de parametros, orientados a instrucciones). No se dispone de datos de rendimiento comparativo verificables para esta variante abliterada frente a las alternativas.

## Limitaciones y advertencias

- La eliminacion de direcciones de rechazo puede incrementar la probabilidad de generar contenido danino, ilegal o eticamente problematico; el uso en produccion requiere salvaguardas externas.
- Los datos de la model card (reduccion de rechazo, divergencia KL) proceden del autor y no han sido verificados de forma independiente; la cifra de divergencia KL de 1,6350 contradice la afirmacion de "Pinsker Invariant (<0,20)".
- No se han publicado benchmarks estandar de capacidad, por lo que no hay evidencia verificable de que el rendimiento en razonamiento, matematicas o codigo se mantenga intacto tras la ablacion.
- El modelo, con 1,2 mil millones de parametros, tiene capacidades limitadas en tareas complejas de razonamiento, matematicas avanzadas y generacion de codigo extenso, independientemente de la ablacion.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan evaluaciones de factualidad.
- Idiomas soportados no documentados; se desconoce si la ablacion afecta al comportamiento multilingue.
- La licencia apache-2.0 declarada puede entrar en conflicto con la licencia del modelo base Llama 3.2 (Llama 3.2 Community License), que impone restricciones adicionales; conviene revisar la compatibilidad antes de uso comercial.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- El autor no ofrece garantias ni soporte; el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Llama-3_2-1B-Instruct-BYM
- Modelo base (Unsloth): https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Repositorio del marco break-your-model: https://github.com/PranilShah-08/break-your-model
- Modelo original Llama 3.2 (Meta): no disponible en la informacion proporcionada
- Paper de Arbitrary-Rank Ablation (ARA): no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada
