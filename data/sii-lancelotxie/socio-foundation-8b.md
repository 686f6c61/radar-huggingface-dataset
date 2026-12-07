# SII-LancelotXie/Socio-Foundation-8B

## Resumen

Socio-Foundation-8B es un modelo de lenguaje causal obtenido por ajuste fino (finetune) a partir de Qwen3-8B, desarrollado por el equipo de SII-LancelotXie y presentado junto al articulo "Socio-Foundation: A Model for Generalizable Individual Behavior Simulation via Hierarchical Capability Distillation". Su proposito declarado no es el de un asistente generalista, sino el de simular el comportamiento de individuos concretos de forma generalizable, apoyandose en una taxonomia de capacidades denominada FONTS y evaluada con el benchmark IndiEval.

El modelo conserva la arquitectura Qwen3ForCausalLM con 36 capas transformer, 8.190.735.360 parametros totales y pesos en BF16 distribuidos en cuatro shards safetensors (aproximadamente 16,38 GB). Se distribuye bajo licencia Apache-2.0, lo que permite uso comercial y modificacion, y se carga directamente con Hugging Face Transformers sin necesidad de fusionar adaptadores.

Su relevancia actual reside en que aborda un nicho especifico, la simulacion de comportamiento individual (por ejemplo, prediccion de respuestas humanas ante estimulos), mediante destilacion jerarquica de capacidades en lugar de un simple ajuste supervisado. La model card no detalla la longitud de contexto ni los idiomas soportados, por lo que se heredan de facto las caracteristicas de Qwen3-8B, pero no se confirman explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, BF16) |
| Capas transformer | 36 |
| Tamano del repo | 16,4 GB |
| Modelo base | Qwen/Qwen3-8B (finetune) |
| Version de transformers | >=4.55.4, <5 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B sin modificaciones estructurales: un transformer causal denso de 36 capas con 8,19 mil millones de parametros. El modelo se publica como finetune completo del modelo base, con pesos en BF16 listos para cargar, sin adaptadores que fusionar. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion metodologica descrita en el articulo asociado es la "destilacion jerarquica de capacidades" (hierarchical capability distillation), orientada a transferir al modelo un conjunto estructurado de habilidades que le permitan generalizar en la simulacion de comportamiento individual. El articulo define ademas la taxonomia FONTS y evalua el modelo con el benchmark IndiEval. Los detalles cuantitativos del entrenamiento (tokens, mezcla de datos, fases) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia de Qwen3.
- Razonamiento con modo thinking configurable: la plantilla admite el parametro `enable_thinking`, que activa o desactiva las etiquetas think en la generacion.
- Simulacion de comportamiento individual: prediccion de respuestas y decisiones de personas concretas ante estimulos, segun la metodologia del articulo.
- Capacidades heredadas de Qwen3-8B en codigo, matematicas y razonamiento general (no verificadas de forma independiente en la informacion disponible).
- Soporte de tool calling: no confirmado explicitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Simulacion de encuestados sinteticos: el modelo puede generar respuestas plausibles de perfiles individuales ante cuestionarios, lo que permite pre-testear estudios de opinion antes del trabajo de campo y reducir costes de recogida de datos.
- Investigacion en ciencias sociales computacionales: uso como sujeto sintetico en experimentos de comportamiento, aprovechando la taxonomia FONTS para descomponer la simulacion en capacidades evaluables.
- Modelado de usuarios en sistemas de recomendacion: generar trayectorias de comportamiento de perfiles concretos para entrenar o validar algoritmos de recomendacion sin exponer datos reales de usuarios.
- Generacion de personajes coherentes en narrativa y videojuegos: el modelo puede mantener un perfil de comportamiento consistente en conversaciones multi-turno, adecuado para NPCs con personalidad definida.
- Evaluacion de sistemas conversacionales: emplear el modelo como contraparte simulada de usuario en pruebas automatizadas de asistentes y chatbots, generando respuestas realistas y reproducibles.
- Investigacion academica sobre alineacion y sesgos: al ser un modelo de simulacion de comportamiento, permite estudiar como se reproducen sesgos sociales en agentes sinteticos bajo condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (arXiv:2610.08967) para los resultados de evaluacion en IndiEval, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 20-24 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones a partir del tamano de pesos, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para produccion en BF16; RTX 4090 (24 GB) para inferencia en BF16 ajustada o en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB (RTX 3090/4090) en BF16 con contexto moderado, y en tarjetas de 8-12 GB mediante cuantizacion GGUF de 4 u 8 bits.
- Opciones de despliegue: Hugging Face Transformers (version >=4.55.4, <5), text-generation-inference (el repo incluye la etiqueta endpoints_compatible), y previsiblemente llama.cpp/Ollama y vLLM mediante conversion a GGUF o carga directa, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Socio-Foundation-8B | 8,19 B | no disponible | Apache-2.0 | Simulacion de comportamiento individual (finetune de Qwen3-8B) |
| Qwen3-8B | 8,19 B | no disponible en esta ficha | Apache-2.0 | Asistente generalista, razonamiento y codigo |
| Llama 3.1 8B Instruct | 8,03 B | 128 K | Llama 3.1 Community License | Asistente generalista, uso comercial con restricciones |
| Mistral 7B Instruct | 7,24 B | 32 K | Apache-2.0 | Asistente generalista |

La comparativa se limita a la categoria de tamano (7-8 B); no se dispone de datos de rendimiento comparado para Socio-Foundation-8B, por lo que no es posible establecer una comparacion cuantitativa. Frente a los modelos generalistas, su diferenciador es el ajuste especifico para simulacion de comportamiento, a costa de un rendimiento generalista potencialmente inferior al del Qwen3-8B original.

## Limitaciones y advertencias

- Al ser un finetune especializado en simulacion de comportamiento, puede degradar el rendimiento en tareas generalistas respecto al Qwen3-8B base; no se han publicado evaluaciones que lo confirmen.
- Riesgo de alucinacion inherente a los modelos de 8 B, especialmente en tareas de razonamiento factual o datos numericos.
- La simulacion de comportamiento individual puede reproducir y amplificar sesgos sociales, demograficos o culturales presentes en los datos de entrenamiento; no se documentan analisis de sesgo en la informacion disponible.
- No se especifican los idiomas soportados; el uso en castellano no esta garantizado ni evaluado.
- La longitud de contexto no se declara en la model card; conviene verificar la configuracion del modelo antes de disenar aplicaciones con contextos largos.
- Aunque la licencia Apache-2.0 permite uso comercial, la condicion de finetune de Qwen3-8B implica respetar tambien las condiciones del modelo base.
- El modelo tiene un numero muy bajo de descargas (63) y likes (2) en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- No se confirma soporte de tool calling ni de flujos de agentes; no debe asumirse en produccion sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SII-LancelotXie/Socio-Foundation-8B
- Articulo: https://arxiv.org/abs/2610.08967
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
