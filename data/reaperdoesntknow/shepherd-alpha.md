# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un ajuste fino (SFT) del modelo Qwen3-1.7B desarrollado por Convergent Intelligence LLC (division de investigacion) y publicado por el usuario reaperdoesntknow. Se presenta como el primer modelo de razonamiento orientado a defensa en Hugging Face y esta especializado en producir analisis tacticos con doble perspectiva: razonamiento de ataque (como explotaria un adversario la situacion) y razonamiento de defensa (como contrarrestar, mitigar y sobrevivir). El modelo resuelve un problema de formato y dominio: forzar a un modelo pequeno a estructurar el razonamiento tactico en dos cadenas de pensamiento complementarias.

Tecnicamente es un transformer denso de 1.720.040.448 parametros (1,7 mil millones) con 28 capas, todas con atencion completa, derivado directamente de Qwen/Qwen3-1.7B. Se entrena sobre un dataset de 150 escenarios tacticos con cadenas de razonamiento de ataque y defensa, y la contribucion metodologica declarada es BiCell Depth Dispersal, una tecnica de congelacion asimetrica de capas por zonas de profundidad durante el SFT.

Su relevancia es sobre todo metodologica y de nicho: demuestra una tecnica de entrenamiento por particion de profundidad sobre un modelo pequeno y abre una categoria (defense AI) con licencia Apache 2.0. Con solo 150 escenarios de entrenamiento, es un checkpoint de investigacion en fase alfa, no un sistema de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 28 capas, atencion completa |
| Parametros totales | 1.720.040.448 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 3,5 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Dataset de entrenamiento | ZennyKenny/tactical-military-reasoning-v.1.0 (150 escenarios, MIT) |
| Hardware de entrenamiento | NVIDIA A100 |
| Precision | bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-1.7B sin modificaciones estructurales: 28 capas de transformer denso con atencion completa. La innovacion esta en el procedimiento de ajuste fino, denominado BiCell Depth Dispersal. El modelo se divide en dos zonas por profundidad: Zone Lo (capas 0-13) y Zone Hi (capas 14-27). El entrenamiento se ejecuta en tres fases: en la fase 1 se congelan las capas superiores y se entrenan las inferiores; en la fase 2 se congelan las inferiores y se entrenan las superiores; en la fase 3 se entrenan todas las capas de forma conjunta. Las tres pasadas hacia atras acumulan gradientes antes de un unico paso de optimizador, de modo que cada zona desarrolla especializacion independiente antes de la integracion.

El entrenamiento usa 3 epocas, batch size 2, learning rate 2e-5 con AdamW y weight decay 0,01, en bfloat16 sobre una A100. El enmascaramiento de etiquetas hace que la perdida se calcule solo sobre los tokens del asistente (el razonamiento), no sobre los prompts de escenario. El autor reporta un hallazgo: durante la adaptacion al dominio, las capas inferiores producen aproximadamente 1,7 veces la magnitud de gradiente de las superiores, lo que sugiere que en SFT de dominio las capas de representacion, y no las de razonamiento, son el cuello de botella. No se documenta RLHF ni DPO; es SFT supervisado puro.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Qwen3.
- Razonamiento tactico estructurado con doble perspectiva: cadena de ataque y cadena de defensa sobre un mismo escenario.
- Analisis de escenarios militares: terreno urbano, enjambres de drones, capacidad antiaerea limitada, restricciones de fuego por estructuras civiles.
- Razonamiento de multiples pasos en formato chain-of-thought, heredado del modelo base.
- Capacidad de seguir instrucciones y formato mediante plantilla de chat (apply_chat_template).
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base Qwen3 lo soporta, pero no se verifica en este ajuste).
- Soporte de agentes: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: el modelo base genera etiquetas think; el autor recomienda `enable_thinking=False` para obtener una salida estructurada mas limpia.
- Vision y audio: no disponibles.

## Casos de uso

- Analisis de escenarios tacticos con doble perspectiva: dado un escenario (por ejemplo, un peloton mecanizado en terreno urbano detectando un enjambre de drones), el modelo genera razonamiento de ataque y de defensa en una sola respuesta, util para entrenamiento y estudio de doctrina.
- Formacion y simulacion militar: generar material de estudio con perspectivas opuestas para ejercicios de mesa (wargaming) y evaluacion de decisiones, aprovechando el formato estructurado de ataque/defensa.
- Investigacion en metodologias de SFT: replicar o estudiar BiCell Depth Dispersal sobre modelos pequenos para analizar la especializacion por profundidad de capas y el desequilibrio de gradientes entre zonas.
- Evaluacion de robustez de sistemas de defensa: usar la cadena de ataque generada como lista de posibles vectores de explotacion para revisar contramedidas, siempre como herramienta analitica y no operativa.
- Prototipado de asistentes de analisis con restricciones de recursos: al ser un modelo de 1,7 mil millones de parametros, cabe en GPUs de consumo y sirve para iterar rapidamente sobre prompts y formatos antes de escalar a modelos mayores.
- Generacion de datasets sinteticos de razonamiento tactico: el modelo puede producir pares de razonamiento ataque/defensa que sirvan como semilla para aumentar el corpus, dado el reducido tamano del dataset original (150 escenarios).
- Demostracion y docencia sobre IA aplicada a defensa: ejemplo publico y con licencia Apache 2.0 para discutir limites, sesgos y riesgos de los modelos de dominio militar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como MMLU, HumanEval o GSM8K, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- En cuantizacion de 8 bits: en torno a 2 GB de pesos; en 4 bits, alrededor de 1 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: A100 (usada en entrenamiento), H100, L40S o cualquier GPU con al menos 8 GB de VRAM para bf16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en GPUs de 8 GB con contexto corto.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta endpoints_compatible), vLLM; llama.cpp y Ollama requeririan conversion a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles; no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | 1,72 B | no disponible | Razonamiento tactico dual (ataque/defensa), SFT sobre Qwen3-1.7B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible en la informacion | Modelo generalista con modo thinking, base de este ajuste | Apache 2.0 | Hugging Face |
| Modelos de razonamiento de dominio militar comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion proporcionada otros modelos publicos de razonamiento tactico con doble perspectiva con los que comparar directamente. El referente natural es el modelo base Qwen3-1.7B, del que Shepherd-Alpha hereda arquitectura y capacidades generales, anadiendo especializacion de formato y dominio a costa de un corpus de entrenamiento muy reducido.

## Limitaciones y advertencias

- Version alfa: es un checkpoint de investigacion, no un sistema de produccion; el autor lo declara explicitamente.
- Dataset muy pequeno: 150 escenarios aportan formato y anclaje de dominio, pero profundidad tactica limitada; riesgo alto de sobreajuste al formato y de generalizacion pobre.
- Modo thinking del modelo base: el patron de generacion con etiquetas think de Qwen3 puede imponerse sobre el formato estructurado; se recomienda desactivarlo con `enable_thinking=False`.
- Idioma: solo ingles; no hay soporte multilingue documentado.
- Sesgos: no documentados por el autor; al entrenarse sobre escenarios militares sinteticos, puede reproducir sesgos de ese corpus y presentar el razonamiento de ataque sin las salvaguardas adecuadas.
- Riesgo de alucinacion: elevado en un modelo de 1,7 B con SFT sobre 150 ejemplos; las recomendaciones tacticas pueden ser plausibles pero incorrectas.
- Uso dual: el modelo genera razonamiento de ataque explicitamente; debe tratarse como material analitico y no como guia operativa. El autor aclara que no es un sistema de armas y no controla, apunta ni acciona nada.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el uso de contenido de dominio militar y las regulaciones aplicables.
- Formato de pesos: solo safetensors; no hay GGUF ni cuantizaciones oficiales, lo que limita el despliegue en llama.cpp u Ollama sin conversion manual.
- Contexto: no se especifica en la model card; conviene verificar el limite real del modelo base antes de usarlo con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Web de Convergent Intelligence LLC: https://convergentintel.com
- Structure Over Scale (paper): https://doi.org/10.57967/hf/5165
- DualMind Methodology (paper): https://doi.org/10.57967/hf/5184
- Discrepancy Calculus (paper): https://doi.org/10.57967/hf/5194
