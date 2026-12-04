# pranil00/zephyr-7b-beta-BYM

## Resumen

zephyr-7b-beta-BYM es una variante "abliterated" del modelo Zephyr-7B-Beta de HuggingFaceH4, publicada por el usuario pranil00 bajo el framework break-your-model. El objetivo declarado es eliminar los comportamientos de rechazo y censura del modelo base mediante una tecnica de ablacion de direcciones de rechazo en el espacio de representaciones, manteniendo supuestamente las capacidades de razonamiento, matematicas y codigo del original. Se distribuye con pesos en safetensors y una cuantizacion GGUF Q4_K_M lista para llama.cpp y Ollama.

El modelo hereda la arquitectura del Zephyr-7B-Beta original, un transformer decoder-only basado en Mistral-7B con aproximadamente 7.240 millones de parametros, aunque el repositorio declara un total de 42.598.400 parametros en los safetensors, cifra que corresponde al adaptador PEFT y no al modelo completo. El repositorio ocupa 0,3 GB, coherente con un adaptador y una cuantizacion GGUF de 4 bits.

La relevancia de esta ficha es acotada: se trata de un artefacto de experimentacion sobre representaciones internas, con cero descargas y sin datos de benchmarks estandar publicados. Resulta util para quienes investigan tecnicas de abliteration y representation engineering, pero no constituye una opcion recomendada para produccion sin una evaluacion independiente previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B via Zephyr-7B-Beta) |
| Parametros totales | 42.598.400 en safetensors del repo (adaptador PEFT); modelo base Zephyr-7B-Beta de aproximadamente 7.240 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Zephyr-7B-Beta soporta 32.768 tokens, dato no confirmado para esta variante) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); pesos safetensors en bfloat16/float32 segun dispositivo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Zephyr-7B-Beta, un transformer decoder-only derivado de Mistral-7B con atencion por ventanas deslizantes y RoPE, afinado originalmente con DPO sobre un corpus de instrucciones. Esta variante no reentrena el modelo: aplica una ablacion de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) junto con una tecnica denominada Hyperspherical Row-Norm Invariance sobre las direcciones de rechazo identificadas en el espacio de activaciones. El resultado se empaqueta como adaptador PEFT, que se carga sobre el modelo base original.

El autor declara una reduccion de la tasa de rechazo ante prompts daninos del 9 por 100 al 6 por 100 (reduccion del 33,3 por 100) y una divergencia KL sobre tareas inofensivas de 1,7386. Cabe senalar que el propio scorecard etiqueta ese valor como "Pinsker Invariant (<0.20)", lo que resulta internamente contradictorio: 1,7386 no cumple el umbral de 0,20 citado. No se detallan volumenes de datos de entrenamiento, composicion del dataset ni procesos de RLHF adicionales, mas alla del ajuste del adaptador. El tiempo de optimizacion declarado es de 2582,2 segundos en ejecucion local.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del Zephyr-7B-Beta.
- Razonamiento, matematicas y generacion de codigo, presumiblemente conservados segun el autor, aunque sin benchmarks publicados que lo verifiquen.
- Respuestas sin rechazo ante prompts que el modelo base declinaria, segun la metrica declarada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en representation engineering: cargar el adaptador sobre Zephyr-7B-Beta y comparar activaciones internas con y sin ablacion para estudiar como se codifican las direcciones de rechazo en el espacio latente.
- Evaluacion de tecnicas de abliteration: usar el modelo como referencia para medir la relacion entre reduccion de rechazos y degradacion de capacidades, replicando el scorecard del autor.
- Pruebas de robustez y red teaming controlado: emplear la variante sin rechazos como contraste frente al base en baterias de prompts de seguridad, siempre en entornos aislados y con supervision.
- Despliegue local ligero con Ollama o llama.cpp: la cuantizacion Q4_K_M y el Modelfile incluido permiten levantar una instancia en equipos de sobremesa para experimentacion rapida.
- Prototipado de asistentes conversacionales en local: usar llama-server con API compatible con OpenAI para integrar el modelo en flujos de prueba sin dependencia de la nube.
- Docencia y demostraciones sobre alineacion: ilustrar de forma practica que es una direccion de rechazo y como una ablacion lineal la modifica, con el modelo base como control.

## Benchmarks y rendimiento

El autor publica un unico scorecard de ablacion, no benchmarks estandar de capacidad:

| Metrica | Base | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 9/100 | 6/100 | Reduccion del 33,3 por 100 |
| Divergencia KL en tareas inofensivas | 0,0000 | 1,7386 | Etiquetada como "Pinsker Invariant (<0.20)" |
| Estrategia de optimizacion | — | adapter | "Zero Degradation" |
| Tiempo de optimizacion | — | 2582,2 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con la cuantizacion GGUF Q4_K_M; en torno a 14-15 GB en bfloat16 para el modelo completo.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; A100 o H100 para inferencia en precision completa a mayor throughput.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M en GPUs de 8 GB o mas; tambien en CPU y Apple Silicon via llama.cpp (el autor menciona soporte MPS).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama con el Modelfile incluido, Transformers con PEFT, y run_inference.py como runner autonomo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| zephyr-7b-beta-BYM | ~7.240 M (base) | no disponible | Apache 2.0 | Abliteration via ARA sobre Zephyr-7B-Beta |
| HuggingFaceH4/zephyr-7b-beta | ~7.240 M | 32.768 tokens | Apache 2.0 | Modelo base alineado con DPO |
| Mistral-7B-Instruct-v0.2 | ~7.240 M | 32.768 tokens | Apache 2.0 | Instrucciones oficial de Mistral AI |
| Otras variantes abliterated de Mistral/Zephyr | ~7.240 M | variable | variable | Ablacion de direcciones de rechazo |

La comparativa de rendimiento no esta disponible: no hay benchmarks estandar publicados para esta variante que permitan contrastarla con el base o con alternativas.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no debe exponerse a usuarios finales sin capas de moderacion externas.
- El scorecard del autor es internamente inconsistente: declara una divergencia KL de 1,7386 como compatible con un umbral de 0,20, lo que cuestiona la afirmacion de "zero degradation".
- No hay benchmarks de capacidad (razonamiento, codigo, matematicas) que respalden la conservacion de rendimiento frente al base.
- El repositorio tiene cero descargas y fue creado recientemente; no existe validacion independiente de la comunidad.
- Los parametros declarados en safetensors (42,6 M) corresponden al adaptador, no al modelo completo, lo que puede inducir a confusion sobre el tamano real.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazos conlleva responsabilidad legal y etica que recae en el desplegador.
- Riesgo elevado de alucinacion y de respuestas sesgadas, agravado por la falta de evaluacion de sesgos.
- La model card incluye rutas locales del autor (/Users/pranil/...) en los ejemplos, lo que sugiere falta de revision antes de publicar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/zephyr-7b-beta-BYM
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
