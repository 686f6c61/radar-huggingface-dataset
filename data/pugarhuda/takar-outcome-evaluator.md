# PugarHuda/takar-outcome-evaluator

## Resumen

Takar Outcome Evaluator es un adaptador de tipo reward model desarrollado por PugarHuda para la red Telegraph, orientada a mercados de predicción. Se construye sobre el encoder `answerdotai/ModernBERT-base` mediante un adaptador LoRA de rango 8 y una cabeza de recompensa de un único logit, empaquetado en el formato de delta safetensors `lora-v1` de Telegraph. Su funcion es puntuar como de bien resuelve una respuesta de un minero el evento planteado, penalizando respuestas fuera de tema que el juicio por defecto de la red no detectaba.

El modelo aborda un problema concreto de los mercados de predicción descentralizados: distinguir respuestas que resuelven el evento de las que son ruido, topicos ajenos o evasivas. Para ello se entrena con pares generados a partir de 3.697 mercados resueltos y 1.865 abiertos de Manifold, mas 4.000 payloads fuera de tema reales del feed de la red, cubriendo cinco modos de fallo (topico, inconsistente, prematuro, evasivo y basura).

Es relevante ahora por su caracter de estudio de fallos y por su resultado de red: el adaptador fue **rechazado** en la comprobacion remota del nodo el 20 de noviembre de 2026, al ordenar correctamente solo 7 de 15 pares publicos (46,7 %, con un minimo exigido del 70 %). El autor lo presenta explicitamente como un estudio de cinco modos de fallo, no como un evaluador operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-base) con adaptador LoRA rango 8 y cabeza de recompensa de un logit |
| Parametros totales | no disponible (adaptador de 6.776.916 bytes; base ModernBERT-base de ~150M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada truncada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors delta `lora-v1`; ejecucion via ONNX fp32 + WASM) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (delta LoRA `lora-v1`); foundation en ONNX fp32 y motor WASM |
| Modelo base | answerdotai/ModernBERT-base (foundation `modernbert-base-lora16-v1`) |
| Tamano del paquete | 6.776.916 bytes |
| Hash keccak256 (v2) | `0xfeac3f314909f8a881f67226552445156d347df6682f4f3743eec60e50eedd3e` |
| Clase de tarea | hibrida (la respuesta es el cuerpo completo de la respuesta del minero) |
| Entrada | `"### Task:\n" + question + "\n\n### Answer:\n" + answer`, tokenizador del nodo, max. 512 tokens |
| Salida | un logit de recompensa; mayor es mejor |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre el encoder ModernBERT-base, que combina atencion eficiente con contexto extendido en su version original, aunque aqui la entrada se trunca a 512 tokens. Sobre el encoder se anade un adaptador LoRA de rango 8 y una cabeza de recompensa que produce un unico logit escalar. El empaquetado sigue el formato de delta safetensors `lora-v1` de Telegraph y requiere el foundation `modernbert-base-lora16-v1` y el motor WASM de la red para que las puntuaciones sean comparables bit a bit entre validadores.

El entrenamiento usa pares construidos a partir de 3.697 mercados resueltos y 1.865 abiertos de Manifold, mas 4.000 payloads fuera de tema reales del feed de la red. Se definen cinco tipos de par: topico (respuesta a otro evento), consistente (resultado que contradice su propia evidencia), prematuro (respuesta confiada a un mercado abierto), evasivo (esquiva un mercado cerrado) y basura (payload mal enrutado). Se excluyen deliberadamente los pares YES-versus-NO, porque un encoder de 150M no puede saber quien gano. El split es de 4.454 pares de entrenamiento, 542 de validacion y 537 de test, dividido por mercado. El dataset paso la compuerta de Telegraph kit con una sonda bag-of-words del 62,2 % y un atajo de longitud del 50,2 %, lo que indica que el modelo no aprende solo por longitud.

## Capacidades

- Puntuacion de recompensa: asigna un logit escalar a un par pregunta-respuesta, donde mayor es mejor.
- Deteccion de respuestas fuera de tema: penaliza respuestas que no guardan relacion con el evento planteado.
- Deteccion de inconsistencia interna: identifica resultados que contradicen su propia evidencia.
- Deteccion de respuestas prematuras: marca respuestas confiadas a mercados aun abiertos.
- Deteccion de evasivas: senala respuestas que esquivan mercados ya cerrados.
- Deteccion de payloads mal enrutados: descarta material que no corresponde a la tarea.
- Clasificacion de pares: ordena dos respuestas candidatas a la misma pregunta.
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Estudio de modos de fallo en evaluadores de mercados de predicción: el adaptador sirve como referencia documentada de cinco patrones de respuesta incorrecta (topico, inconsistente, prematuro, evasivo y basura) y de como un encoder pequeno los separa o no.
- Filtrado de ruido en feeds de preguntas: el modelo puede puntuar respuestas de mineros y descartar payloads mal enrutados antes de pasarlos a un juicio humano, aunque su tasa de acierto en pares de red fue baja.
- Generacion de datos de entrenamiento para reward models: los pares sinteticos y reales descritos (4.454 de entrenamiento) pueden reutilizarse como semilla para entrenar evaluadores mas grandes.
- Investigacion sobre transferencia de dominio: el contraste entre el 99,81 % en test sintetico y el 46,7 % en pares de red es un caso de estudio util sobre sobreajuste al generador de pares.
- Prototipado de pipelines de resolucion en redes de mercados de predicción: sirve para validar la integracion con el motor WASM de Telegraph y el formato `lora-v1` antes de desplegar un evaluador real.
- Docencia y auditoria de reward models: el paquete incluye hash keccak256, dataset gate y resultados de red, lo que facilita reproducir el analisis.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Precision pairwise en test (pares sinteticos) | 99,81 % | baseline de longitud 50,8 % |
| Motor real, 40 pares reservados | 40 / 40 | no disponible |
| Comprobacion remota del nodo, 15 pares publicos | 7 / 15 (46,7 %) | minimo exigido 70 % |
| Dataset gate, sonda bag-of-words | 62,2 % | no disponible |
| Dataset gate, atajo de longitud | 50,2 % | no disponible |

El autor advierte que el 99,81 % se midio sobre pares del mismo generador que los de entrenamiento y no predice el rendimiento sobre los pares ocultos de la red. El resultado de red (46,7 %) es el dato relevante para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el adaptador pesa 6,7 MB y el foundation ModernBERT-base ronda los 150M de parametros, por lo que cabe en GPUs de consumo con holgura.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el foundation en fp32; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, dado el tamano del encoder base y del adaptador.
- Opciones de despliegue: el autor indica que la puntuacion requiere el foundation de Telegraph y su motor, via `telegraph-wasm-baseline` (`foundation_lora_fp32.onnx` + `foundation_engine.wasm`) y `go run ./cmd/adapterexec --package EVENT_OUTCOME_RESOLUTION.safetensors`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Takar Outcome Evaluator | Adaptador sobre ModernBERT-base (~150M) | 512 tokens | MIT | Rechazado en red (46,7 %) |
| Modelo base ModernBERT-base | ~150M | 8.192 tokens (version original) | Apache 2.0 | Disponible en Hugging Face |
| Reward models genericos de mercados de predicción | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de benchmarks de alternativas comparables en la misma tarea de evaluacion de resolucion de eventos, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El adaptador fue rechazado en la comprobacion remota del nodo: solo acerto 7 de 15 pares publicos (46,7 %), por debajo del minimo del 70 %.
- El 99,81 % de test se midio sobre pares del mismo generador que los de entrenamiento; no se transfiere a los pares de la red.
- El autor lo describe explicitamente como un estudio de cinco modos de fallo, no como un evaluador operativo.
- No puede resolver flip YES-versus-NO: un encoder de 150M no conoce quien gano.
- Entrada truncada a 512 tokens, lo que limita respuestas largas.
- Idiomas soportados no disponibles; el entrenamiento se basa en el feed de Telegraph y mercados de Manifold, probablemente en ingles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el uso en red exige el foundation y el motor de Telegraph para comparabilidad bit a bit.
- El paquete tiene un hash keccak256 especifico (v2); la version v2.1 usa los mismos pesos re-hasheados.

## Enlaces

- Hugging Face: https://huggingface.co/PugarHuda/takar-outcome-evaluator
- Repositorio del autor (evaluador): https://github.com/PugarHuda/takar/tree/main/evaluator
- Repositorio del baseline WASM de Telegraph: https://github.com/telegraphprotocol/telegraph-wasm-baseline
- Release del foundation: https://github.com/telegraphprotocol/telegraph-foundation/releases/tag/modernbert-base-lora16-v1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
