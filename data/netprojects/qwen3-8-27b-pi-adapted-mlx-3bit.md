# netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit

## Resumen

Qwen3.8-27B-pi-adapted-MLX-3bit es una cuantizacion en 3 bits para Apple Silicon del adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted`, que a su vez es un ajuste por aprendizaje por refuerzo del modelo base `Qwen/Qwen3.8-27B`. El resultado es un modelo de 28.489.216.752 parametros (unos 28,5 mil millones) orientado a tareas de ingenieria de software y uso de terminal, pensado para funcionar como motor del agente de programacion pi (earendil-works/pi). La build la publica el usuario `netprojects` y esta pensada para ejecutarse localmente en Macs con 24 GB de memoria unificada.

El modelo conserva la torre de vision del Qwen3.8-27B original (pipeline `image-text-to-text`) y la capa MTP (multi-token prediction) de Qwen, por lo que no es un modelo puramente textual. La cuantizacion es mixta: la mayoria de capas lineales van a 3 bits (afin, grupo de 64), mientras que el embedding de tokens, la capa de salida y las capas mas sensibles (`v_proj` y `down_proj` de las ocho primeras, las ocho ultimas y cada tercera capa intermedia) se mantienen a 4 bits, lo que da una media de unos 3,9 bits por peso y un tamano de repo de 13,8 GB.

Su relevancia practica es doble: por un lado, demuestra que un ajuste RL orientado a agentes de codigo puede comprimirse hasta 3 bits sin perder completamente la utilidad (91,4% de coincidencia en el siguiente token respecto a bf16, KL de 0,0884); por otro, ofrece una via realista de ejecutar un modelo de 28B con vision en hardware de consumo Apple. El autor advierte de que esta build ha sido reemplazada por una version posterior con asignacion de bits por capa (LayerFit), aunque se mantiene publicada para configuraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con torre de vision y capa MTP, adaptado mediante LoRA y cuantizado para MLX |
| Parametros totales | 28.489.216.752 (28,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3 bits mixto (mayoria de lineales a 3 bits, ~3,9 bits/peso de media); variantes 2,5, 4, 6 y 8 bits y bf16 disponibles en el mismo repositorio de autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx`; tambien hay builds GGUF en el ecosistema del autor |
| Tamano del repositorio | 13,8 GB |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (revision e786f84), sobre Qwen/Qwen3.8-27B (revision 3756181) |
| Metodo de adaptacion | LoRA entrenado con RL (AsyncGRPO en TRL) |
| Librerias de inferencia | mlx-lm (>=0.32.2), mlx-vlm, LM Studio (MLX) |
| Fidelidad vs bf16 | 91,4% de mismo siguiente token; KL 0,0884 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.8-27B: un transformer denso de unos 28,5B parametros con torre de vision (de ahi el pipeline `image-text-to-text`) y una capa de prediccion multi-token (MTP) que Qwen incluye en el modelo base. Sobre ese modelo, `harness-hub` entreno un adaptador LoRA mediante aprendizaje por refuerzo con AsyncGRPO implementado en TRL, con el objetivo explicito de convertirlo en el motor del agente de programacion pi en tareas de ingenieria de software y terminal. El adaptador se fusiono con el modelo base en la revision `e786f84` y se convirtio a MLX con mlx-vlm, incluyendo el codificador de vision y la capa MTP.

La cuantizacion de esta build es mixta y selectiva: la mayoria de capas lineales usan cuantizacion afin de 3 bits con grupo de 64, mientras que el embedding de tokens, la capa de salida y las capas `v_proj` y `down_proj` mas sensibles (primeras ocho, ultimas ocho y cada tercera capa intermedia) se mantienen a 4 bits. El autor reporta que esta configuracion conserva el 91,4% de coincidencia en el siguiente token respecto al modelo en bf16, con una divergencia KL de 0,0884, un dato notablemente peor que las builds de 4, 6 y 8 bits (95,6%, 99,0% y 99,1% respectivamente), lo que sitúa a esta variante en el extremo agresivo de la compresion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de DPO o RLHF mas alla del RL con AsyncGRPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Qwen3.8-27B base.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision incluida en la conversion MLX.
- Ejecucion de tareas de agente de codigo: el adaptador fue entrenado especificamente para el harness pi en tareas de ingenieria de software y terminal.
- Uso de herramientas y llamadas a funciones a traves de la API Chat Completions (formato OpenAI), que es el modo con el que se entreno y evaluo el adaptador.
- Razonamiento multi-paso en entornos de terminal, con reduccion reportada del 55-64% en el numero de llamadas a herramientas por tarea frente al modelo base.
- Modo thinking disponible en el modelo base, aunque el adaptador fue entrenado y evaluado con thinking desactivado y el autor recomienda mantenerlo apagado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de codigo local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a pi mediante la configuracion `~/.pi/agent/models.json` para resolver tareas como "encuentra por que fallan los tests en tests/test_parser.py y corrige el bug". Es el caso de uso principal para el que fue entrenado.
- Reparacion de bugs en produccion: el adaptador mejora SWE-bench Pro (hard 51) del 29,4% al 62,7% segun el autor, por lo que es adecuado para pipelines de correccion automatica de issues en repositorios reales.
- Automatizacion de terminal: con Terminal-Bench 2.1 en 55,8% (frente a 39,5% del base), puede encadenar comandos, inspeccionar salidas y corregir errores en sesiones de shell de forma autonoma.
- Asistente de desarrollo integrado en el editor: al exponer un endpoint compatible con OpenAI en localhost, se puede conectar a clientes que hablen Chat Completions y usarlo para autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube.
- Procesamiento de capturas y diagramas: gracias a la torre de vision, puede recibir imagenes junto al texto, por ejemplo capturas de pantalla de errores o diagramas de arquitectura, y razonar sobre ellas en el contexto de una tarea de codigo.
- Entornos con requisitos de privacidad: al ejecutarse integramente en un Mac de 24 GB, permite trabajar con codigo propietario sin salida de datos a servicios externos, algo relevante en sectores regulados.
- Prototipado de agentes en investigación: su licencia Apache 2.0 y su formato MLX facilitan experimentar con tecnicas de RL para agentes sin restricciones de uso comercial.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del adaptador original bajo el harness pi con thinking desactivado, comparados contra el modelo base:

| Benchmark | Modelo base | Adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5% | 55,8% | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4% | 62,7% | +33,3 puntos |
| Llamadas a herramientas por tarea | referencia | 55-64% menos | reduccion significativa |

Fidelidad de la cuantizacion respecto a bf16 en esta build concreta:

| Metrica | Valor |
|---|---|
| Mismo siguiente token que bf16 | 91,4% |
| Divergencia KL vs bf16 | 0,0884 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de la build de 3 bits especifica evaluada en esos benchmarks; los datos de Terminal-Bench y SWE-bench corresponden al adaptador antes de la cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,8 GB de pesos; el autor indica que encaja en Macs de 24 GB dejando espacio para macOS y prompts largos.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). No hay build para CUDA en esta ficha.
- Macs compatibles segun el selector del autor: 24 GB para esta build de 3 bits; 16 GB solo como "stretch" con la build de 2,5 bits; 32 GB para 4 bits; 48 GB para 6 bits; 64 GB o mas para 8 bits; 128 GB para bf16.
- En Macs de 16 GB el autor sugiere `sudo sysctl iogpu.wired_limit_mb=12800` y mantener prompts de pocos miles de tokens.
- Despliegue: `mlx_lm.server` (servidor compatible con OpenAI), mlx-lm para Python, mlx-vlm para la parte de vision y LM Studio en modo MLX. Tambien existen builds GGUF del mismo autor para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-MLX-3bit (esta build) | 28,5B | no disponible | 3 bits mixto, 13,8 GB | Apache 2.0 | Agente de codigo y terminal en Apple Silicon |
| Qwen3.8-27B-pi-adapted-MLX-6bit | 28,5B | no disponible | 6 bits, 23,1 GB | Apache 2.0 | Misma tarea, 99,0% de fidelidad vs bf16 |
| Qwen3.8-27B-pi-adapted-MLX-4bit | 28,5B | no disponible | 4 bits, 16,3 GB | Apache 2.0 | Misma tarea, 95,6% de fidelidad vs bf16 |
| Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit | 28,5B | no disponible | 3 bits por capa (LayerFit) | Apache 2.0 | Build sucesora recomendada por el autor |

La comparacion mas relevante es interna al ecosistema del mismo autor: la build de 6 bits es la recomendada para 48 GB, la de 4 bits para 32 GB y la LayerFit de 3 bits sustituye a esta para 24 GB. No se dispone de datos para comparar con modelos de otros autores de tamano y tarea equivalentes.

## Limitaciones y advertencias

- Build superada: el propio autor indica que `Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit` es la version mas reciente con bits asignados por capa; esta build se mantiene solo por compatibilidad con configuraciones existentes.
- Perdida de fidelidad notable: con 91,4% de coincidencia en el siguiente token y KL de 0,0884, la degradacion frente a bf16 es considerablemente mayor que en las builds de 4, 6 y 8 bits. No se han publicado evaluaciones de esta build en Terminal-Bench o SWE-bench, por lo que no se puede garantizar que conserve las cifras del adaptador original.
- Modo thinking: el adaptador fue entrenado y evaluado con thinking desactivado; usarlo con thinking activado puede degradar el comportamiento esperado.
- API concreta: el adaptador se entreno con la API Chat Completions, no con la Responses API; usar la API equivocada puede romper el formato de las llamadas a herramientas.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue equivalente al del modelo base.
- Longitud de contexto: no disponible en la informacion proporcionada; en Macs de 24 GB conviene limitar los prompts a unos pocos miles de tokens.
- Exclusividad de plataforma: los pesos estan en formato MLX y estan pensados para Apple Silicon; para otras plataformas hay que recurrir a las builds GGUF del mismo autor.
- Sesgos y alucinaciones: no se documentan sesgos especificos ni tasas de alucinacion en la informacion disponible; al ser un modelo de codigo, el riesgo de generar APIs o comandos inexistentes sigue presente.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build sucesora recomendada: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Build de 6 bits (recomendada por el autor): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
