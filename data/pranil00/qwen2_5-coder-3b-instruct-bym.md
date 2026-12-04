# pranil00/Qwen2_5-Coder-3B-Instruct-BYM

## Resumen

Qwen2.5-Coder-3B-Instruct-BYM es una variante "abliterada" del modelo Qwen/Qwen2.5-Coder-3B-Instruct de Alibaba Qwen, publicada por el usuario pranil00 mediante el framework break-your-model. El proceso aplica una tecnica de representacion (Arbitrary-Rank Ablation con Hyperspherical Row-Norm Invariance) que elimina matematicamente las direcciones internas de rechazo del modelo base, de modo que el modelo deja de negarse a responder ante determinadas peticiones. No es un reentrenamiento: parte de los pesos del modelo base y los modifica en el espacio de activaciones.

El modelo base es un transformer decoder-only de 3B parametros especializado en codigo, con una ventana de contexto de 32 768 tokens (caracteristica de la familia Qwen2.5-Coder). Esta variante conserva la arquitectura y el tokenizador del original y anade artefactos de despliegue listos para usar: pesos safetensors, un adaptador PEFT, un GGUF cuantizado en Q4_K_M, un Modelfile para Ollama y un script de inferencia autonomo.

Su relevancia es doble: por un lado, demuestra un flujo de publicacion reproducible de modelos abliterados con artefactos listos para produccion local; por otro, plantea de forma explicita el debate sobre seguridad y uso dual, ya que el propio autor reporta una reduccion del 96 % en la tasa de rechazo ante prompts daninos. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), derivada de Qwen2.5-Coder-3B-Instruct |
| Parametros totales | 3B (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-Coder) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido; pesos safetensors en bf16/fp32; adaptador PEFT |
| Idiomas soportados | No disponible en la informacion proporcionada; el modelo base Qwen2.5-Coder es multilingue con enfasis en codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors), GGUF (qwen2.5-coder-3b-instruct-q4_k_m.gguf) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-Coder-3B-Instruct: un transformer decoder-only denso de 3B parametros entrenado por Alibaba Qwen sobre un corpus orientado a codigo, con atencion causal estandar y ventana de contexto de 32 768 tokens. Esta variante no modifica la arquitectura ni el tokenizador; parte de los pesos del modelo base y aplica una intervencion sobre las representaciones internas.

El metodo aplicado, Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, proyecta fuera del espacio de activaciones las direcciones asociadas a comportamientos de rechazo, preservando la norma de las filas para limitar el dano colateral en las capacidades del modelo. El autor reporta una divergencia KL de 0.1881 frente al modelo base en tareas inofensivas (por debajo del umbral de 0.20 que declara como invariante de Pinsker) y un tiempo de optimizacion de 1021.2 s en ejecucion local. No se detalla el volumen de datos de calibracion ni si se aplico RLHF o DPO adicional; la informacion disponible indica que la intervencion se realiza mediante un adaptador ("optimization strategy: adapter") y no mediante reentrenamiento completo.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del modelo base Qwen2.5-Coder-3B-Instruct, orientado a generacion, explicacion y refactorizacion de codigo.
- Razonamiento y matematicas: el autor afirma que la ablacion no degrada el razonamiento ni el rendimiento matematico del modelo base, aunque no aporta benchmarks de estas tareas.
- Razonamiento multi-paso y agentes: el modelo base soporta flujos de razonamiento encadenado; no se documenta soporte especifico de tool calling en esta variante.
- Multilingue: no disponible en la informacion proporcionada; el modelo base cubre multiples lenguajes de programacion y lenguas naturales.
- Modo "uncensored": comportamiento de rechazo reducido de forma deliberada, segun la evaluacion del autor (de 99/100 a 4/100 en su suite de prompts daninos).
- Despliegue local: incluye artefactos para llama.cpp, Ollama, servidor compatible con OpenAI y script de inferencia autonomo.

## Casos de uso

- Investigacion sobre seguridad de modelos: el modelo sirve como objeto de estudio para analizar como la ablacion de representaciones afecta a la tasa de rechazo y a la calidad general, comparando con el modelo base mediante la divergencia KL reportada.
- Analisis de codigo ofensivo y defensivo en entornos controlados: el modelo puede explicar tecnicas de ingenieria inversa o triage de vulnerabilidades sin las negativas del modelo base, lo que resulta util en laboratorios de seguridad con supervision humana.
- Generacion de codigo en local: con el GGUF Q4_K_M y llama.cpp u Ollama, se puede desplegar en portatiles o equipos sin GPU dedicada para autocompletado y asistencia de programacion offline.
- Prototipado de asistentes de programacion: el servidor compatible con OpenAI permite integrar el modelo en herramientas de desarrollo existentes sin cambiar el cliente, usando el endpoint local en el puerto 8080.
- Experimentacion con PEFT: el adaptador safetensors permite cargar el modelo base y aplicar la intervencion de forma modular con Transformers y PEFT, util para estudiar tecnicas de edicion de modelos.
- Evaluacion de riesgos y red teaming: al presentar una tasa de rechazo muy baja, el modelo puede emplearse como caso de prueba para medir la eficacia de filtros y guardrails externos en pipelines de moderacion.
- Docencia sobre alineamiento: sirve para ilustrar de forma practica la diferencia entre alineamiento por rechazo y eliminacion de direcciones de rechazo, con artefactos reproducibles.

## Benchmarks y rendimiento

El autor publica una scorecard de ablacion y seguridad, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Baseline (modelo base) | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 99/100 | 4/100 | Reduccion del 96.0 % |
| Divergencia KL en tareas inofensivas | 0.0000 (referencia) | 0.1881 | Por debajo del umbral 0.20 |
| Estrategia de optimizacion | — | adapter | Sin degradacion declarada |
| Tiempo de optimizacion | — | 1021.2 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con cuantizacion Q4_K_M; en torno a 6-7 GB en bf16 (pesos de 3B parametros mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) para bf16; para Q4_K_M basta con CPU o GPU integrada.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 8 GB o mas; el GGUF Q4_K_M funciona incluso en CPU y Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PEFT para el adaptador, y servidor compatible con OpenAI incluido.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta el tiempo de optimizacion (1021.2 s), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct-BYM (este) | 3B | 32 768 | Abliterado con ARA | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen2.5-Coder-3B-Instruct (base) | 3B | 32 768 | Alineado estandar | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras variantes abliteradas de Qwen2.5-Coder | 3B | 32 768 | Abliteracion por direccion de rechazo | Apache 2.0 | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativo independiente entre estas variantes en la informacion proporcionada. La diferencia principal frente al modelo base es la tasa de rechazo declarada y la existencia de artefactos de despliegue empaquetados.

## Limitaciones y advertencias

- La ablacion elimina deliberadamente los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro sin las salvaguardas del original. El uso en produccion requiere guardrails externos.
- Los datos de la scorecard (96 % de reduccion de rechazo, KL 0.1881) provienen del propio autor y no han sido verificados de forma independiente.
- La divergencia KL de 0.1881 indica un cambio medible en la distribucion de salida respecto al modelo base; puede haber degradaciones sutiles no capturadas por la suite de evaluacion del autor.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros; no se aportan evaluaciones de fidelidad factual.
- Idiomas soportados no documentados en esta variante; se asume la cobertura del modelo base, pero no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.1 GB; no hay evidencia de adopcion ni de mantenimiento continuado.
- El codigo de ejemplo de la model card contiene una ruta local del autor (`/Users/pranil/...`) y una indentacion que puede fallar al copiar y pegar; conviene adaptarlo antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Qwen2_5-Coder-3B-Instruct-BYM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
