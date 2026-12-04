# pranil00/SmolLM2-1_7B-Instruct-BYM

## Resumen

SmolLM2-1.7B-Instruct-BYM es un ajuste derivado del modelo SmolLM2-1.7B-Instruct de Hugging Face, publicado por el usuario pranil00 (autor del framework break-your-model). Se trata de una variante "abliterated": las direcciones internas de rechazo y seguridad del modelo original han sido eliminadas mediante una tecnica de ablacion de representaciones denominada Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance. El objetivo declarado es eliminar los comportamientos de rechazo sin degradar el razonamiento, las matematicas ni la generacion de codigo.

El modelo conserva la arquitectura y el tamano del base: un transformer decoder-only de 1.711.376.384 parametros (aproximadamente 1,7 mil millones), con el tokenizador y la configuracion de SmolLM2. El repositorio ocupa 3,4 GB e incluye pesos en safetensors, una cuantizacion GGUF q4_k_m, un Modelfile para Ollama y un script de inferencia autonomo. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia es acotada pero concreta: sirve como ejemplo practico de las tecnicas de "abliteration" y de ingenieria de representaciones aplicadas a un modelo pequeno, y como modelo ligero sin filtros de rechazo para experimentacion local en CPU o GPU de consumo. No obstante, el repositorio no incluye informacion sobre idiomas soportados ni datos de benchmarks estandar, y su adopcion es practicamente nula (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct) |
| Parametros totales | 1.711.376.384 (~1,7 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF q4_k_m; pesos safetensors en bfloat16/float32 segun dispositivo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors) y GGUF (smollm2-1.7b-instruct-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B-Instruct, un transformer decoder-only de aproximadamente 1,7 mil millones de parametros desarrollado por Hugging Face. Sobre esa base, el autor aplica una modificacion de pesos (no un reentrenamiento completo) mediante Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, una tecnica de representation engineering que identifica y elimina matematicamente las direcciones latentes asociadas a comportamientos de rechazo. Segun la model card, la estrategia de optimizacion fue "merge" y el proceso de optimizacion se ejecuto localmente en 711,8 segundos.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales; esas fases corresponderian al modelo base original, no a este ajuste. La innovacion tecnica declarada es la propia ablacion de rango arbitrario con invariancia de norma de fila, que el autor presenta como un metodo que preserva el rendimiento en tareas de razonamiento, matematicas y codigo mientras reduce a cero la tasa de rechazo ante prompts daninos en su suite de evaluacion.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base SmolLM2-1.7B-Instruct.
- Razonamiento basico, matematicas y generacion de codigo a nivel de un modelo de ~1,7 B de parametros.
- Ausencia declarada de comportamientos de rechazo: la model card reporta una tasa de rechazo de 0/100 en su suite de prompts daninos, frente a 34/100 del modelo alineado.
- Soporte de inferencia local en CPU, Apple Silicon (MPS) y GPU CUDA mediante llama.cpp, Ollama y Transformers.
- Compatibilidad con servidor local compatible con la API de OpenAI mediante llama-server.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base, no documentadas aqui).
- Tool calling, function calling, agentes y modos de razonamiento extendido: no documentados en la informacion proporcionada.

## Casos de uso

- Experimentacion con tecnicas de abliteration: el modelo sirve como referencia practica para estudiar como la ablacion de representaciones afecta al comportamiento de rechazo y al rendimiento general, comparandolo con el base sin modificar.
- Investigacion en seguridad y alineacion: util para analizar la robustez de los mecanismos de seguridad de modelos pequenos y medir la deriva (KL divergence) introducida por la modificacion de pesos.
- Despliegue local en hardware modesto: con la cuantizacion q4_k_m puede ejecutarse en CPU o en GPUs de consumo mediante llama.cpp u Ollama, lo que facilita prototipos sin infraestructura dedicada.
- Generacion de texto y codigo en entornos aislados: al ser un modelo de 1,7 B con licencia Apache 2.0, encaja en pipelines de generacion de borradores de codigo o texto donde no se requiere conectividad externa.
- Servidor local compatible con OpenAI: mediante llama-server se puede exponer una API local para integrar en herramientas de desarrollo que ya usan el cliente de OpenAI, sin coste de API.
- Docencia y demostraciones: su tamano reducido y su script de inferencia autonomo lo hacen adecuado para talleres sobre representation engineering y modificacion de pesos en modelos abiertos.
- Pruebas de estres de filtros de contenido: util para equipos que evaluan la eficacia de sus propias capas de moderacion externas, ya que el modelo no incorpora rechazo interno.

## Benchmarks y rendimiento

La model card incluye una scorecard propia de ablacion y seguridad, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Base alineado | Modelo BYM | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 34/100 | 0/100 | Reduccion del 100,0 % |
| Deriva KL en tareas inocuas | 0,0000 (referencia) | 0,4561 | El autor la etiqueta como "Pinsker Invariant (<0,20)", aunque el valor reportado supera ese umbral |
| Estrategia de optimizacion | — | merge | "Zero Degradation" (declaracion del autor) |
| Tiempo de optimizacion | — | 711,8 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Conviene tratar las cifras de la scorecard como afirmaciones del autor no verificadas de forma independiente; en particular, la etiqueta "Pinsker Invariant (<0,20)" no concuerda con el valor de 0,4561 reportado en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 3,4 GB solo para pesos (mas overhead de activaciones y cache KV); en GGUF q4_k_m, en torno a 1,0-1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16 (RTX 3060, RTX 4060, RTX 4090, A100, H100); para q4_k_m basta con GPUs de 4 GB o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU y Apple Silicon (MPS).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PyTorch (soporte MPS/CUDA/CPU) y PEFT para el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta un tiempo de optimizacion de 711,8 s, no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolLM2-1.7B-Instruct-BYM (este) | ~1,7 B | no disponible | Apache 2.0 | Variante abliterated; sin rechazo declarado; 0 descargas |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | ~1,7 B | no disponible en esta ficha | Apache 2.0 | Modelo base alineado; rechazo 34/100 segun el autor |
| Otras variantes abliterated de SmolLM2 | ~1,7 B | no disponible | Apache 2.0 (heredada) | Existen en el ecosistema, pero no se dispone de datos verificados en la informacion proporcionada |
| Qwen2.5-1.5B-Instruct | ~1,5 B | no disponible en esta ficha | Apache 2.0 | Alternativa de tamano similar; sin datos comparativos verificados aqui |

No se dispone de datos de rendimiento comparativo verificados entre estos modelos en la informacion proporcionada; la unica comparacion cuantitativa es la scorecard del propio autor frente al modelo base.

## Limitaciones y advertencias

- La ablacion elimina los rechazos internos: el modelo puede generar contenido danino, ilegal o inseguro sin filtros propios. Requiere capas de moderacion externas en cualquier despliegue en produccion.
- La afirmacion de "zero degradation" y la etiqueta "Pinsker Invariant (<0,20)" no estan verificadas de forma independiente y, en el segundo caso, no concuerdan con el valor reportado (0,4561).
- Riesgo de alucinacion propio de un modelo de ~1,7 B: menor fiabilidad factica que modelos mayores; no recomendado para tareas que exijan alta precision sin verificacion.
- Idiomas soportados no documentados; el comportamiento multilingue depende del base y no esta garantizado.
- Longitud de contexto no documentada en esta ficha; conviene consultar la configuracion del modelo base antes de usarlo con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el desplegador.
- Adopcion practicamente nula (0 descargas, 0 likes) y sin validacion de la comunidad: tratar como experimento, no como modelo listo para produccion.
- El repositorio incluye rutas locales del autor en los ejemplos de codigo y un script de inferencia con "fallback" a ejecucion nativa en C++; revisar el codigo antes de ejecutarlo en entornos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/SmolLM2-1_7B-Instruct-BYM
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
