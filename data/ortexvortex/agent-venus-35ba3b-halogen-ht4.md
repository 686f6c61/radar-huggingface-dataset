# ortexvortex/Agent-Venus-35BA3B-Halogen-HT4

## Resumen

Agent-Venus-35BA3B-Halogen-HT4 es una cuantizacion de 4 bits en formato Halogen HT4 del modelo inclusionAI/Agent-Venus-35BA3B, un finetune post-entrenado de Qwen4-35B-A3B orientado a agentes y uso de herramientas, desarrollado por Inclusion AI (Ant Group). El modelo base es una arquitectura Mixture of Experts de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenada para generacion de texto con soporte de tool calling y razonamiento en varios pasos, con idiomas ingles y chino.

Este repositorio concreto, publicado por el usuario ortexvortex, no contiene pesos entrenables nuevos: es un empaquetado de inferencia especifico para aceleradores AMD Strix Halo (gfx1151), pensado para ejecutar el modelo en local sobre mini PC con Ryzen AI Max+ 395 y 128 GB de memoria unificada. Los pesos estan en el formato propietario `.hgn` de Halogen y, segun la propia model card, no cargan en transformers, vLLM ni llama.cpp: requieren el servidor `halogen-flash-server 0.25.0`, que expone una API compatible con OpenAI en el puerto 8731.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo agente de 35B-A3B a 4 bits (4,0824 bits por peso) en hardware AMD integrado con velocidades declaradas de 152,9 tok/s de decodificacion y 427,0 tok/s de prefill, un caso de despliegue que hoy no cubren las cadenas de herramientas convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (nombre de modelo: 35BA3B) |
| Parametros activos | A3B, aproximadamente 3B por token (no se detalla cifra exacta en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Halogen HT4, 4 bits, `pk16` en trunk y expertos, 4,0824 bits por peso |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.hgn` (formato propietario de Halogen; no compatible con GGUF ni safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un Mixture of Experts del tipo Qwen4-35B-A3B, con 35B parametros totales de los que unos 3B estan activos por token. Sobre ese modelo base, Inclusion AI aplico un post-entrenamiento para conversion en modelo agente (Agent-Venus), orientado a uso de herramientas y flujos multi-paso. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre si se emplearon tecnicas de RLHF, DPO u otras.

La capa anadida por este repositorio es la cuantizacion. El proceso HT4 afecto a 976 de las 1.687 tensores del modelo y se calibro con 104 documentos y 382.001 tokens usando 161 lideres de Hessian (3,80 GiB), con un tiempo de encode de 110 minutos sobre AMD Strix Halo (gfx1151, 80 SIMDs). Incluye tres ficheros auxiliares sin modificar respecto a Qwen4-35B-A3B: un drafter de decodificacion especulativa v2 (510.166.272 bytes, con 2 de 6 tokens aceptados en la prueba de humo), un n-gram lookup table (20.480.459.136 bytes) y la torre de vision (893.196.800 bytes). La verificacion del contenedor pasa con `halogen verify 1.0`, pero la perdida KL frente a los pesos BF16 no se ha medido: la tarjeta declara veredicto `STATIC-ONLY` y la constante de referencia 0,0677 corresponde al modelo stock, no a este finetune.

## Capacidades

- Generacion de texto en ingles y chino con una plantilla de chat incluida (`chat_template.jinja`) y `generation_config.json`.
- Uso de herramientas y function calling, rasgo central del finetune Agent-Venus.
- Razonamiento multi-paso orientado a agentes; la model card menciona modos de esfuerzo de razonamiento (Off, High, Extra-High) y recomienda probar ambos porque en tareas 3D el modo Off rindio mejor.
- Decodificacion especulativa mediante drafter MTP v2 (2 de 6 tokens aceptados en la prueba reportada).
- Capacidad de vision por medio de la torre de vision incluida, heredada de Qwen4-35B-A3B.
- Aceleracion de repeticiones mediante tabla n-gram cacheada en disco.
- API compatible con OpenAI a traves de halogen-flash-server.

## Casos de uso

- Agentes locales de codigo en mini PC AMD Strix Halo: el modelo puede atender tool calling sobre una API compatible con OpenAI sin depender de la nube, con 18,4 GB de checkpoint HT4 mas 19,1 GB de tabla n-gram, dentro de los 128 GB de memoria unificada del Ryzen AI Max+ 395.
- Automatizacion de generacion 3D en Blender o Three.js: la model card reporta pruebas del autor sobre voxels y geometria; es un escenario donde el razonamiento desactivado da mejor resultado que los niveles altos, util si se integra en un pipeline generativo.
- Asistentes conversacionales bilingues ingles-chino: el uppercase del finetune y del base cubre ambos idiomas; su ventaja practica es el despliegue en local sin salida a red, relevante para datos sensibles.
- Orquestacion multi-paso de herramientas en un servidor propio: el motor halogen-flash-server expone el puerto 8731 con API compatible con OpenAI, de modo que frameworks cliente habituales pueden apuntar a `http://localhost:8731`.
- Prototipado de agentes con vision: la torre de vision stock permite tareas combinadas texto-imagen sin cambiar de repositorio.
- Experimentacion y evaluacion de cuantizacion: el repositorio incluye la tarjeta de verificacion `halogen verify 1.0` y SHA-256 del checkpoint, util para reproducir procesos de calibracion o comparar con los pesos BF16 mediante `halogen verify --measure`.
- Demo o test de rendimiento en hardware AMD: los numeros de 152,9 tok/s de decodificacion y 427,0 tok/s de prefill sirven para validar el rendimiento de un mini PC concreto antes de comprar o desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni mediciones de perplejidad o KL frente a los pesos BF16. Los unicos datos de rendimiento son las metricas del motor:

| Metrica | Valor |
|---|---|
| Decodificacion (prueba de humo) | 152,9 tok/s |
| Prefill (prueba de humo, 38 tokens de prompt) | 427,0 tok/s |
| Drafter MTP v2 | 2/6 tokens aceptados |
| Rango declarado en ejecucion real 3D/agente | 160-200 tok/s |
| Constante de referencia KL stock (no de este modelo) | 0,0677 |

## Requisitos de hardware

- VRAM o memoria unificada minima estimada: 18,4 GB para el checkpoint HT4, mas 19,1 GB de tabla n-gram y 0,5 GB de drafter, mas 0,9 GB de torre de vision; en total unos 39 GB en disco y aproximadamente esa misma cifra en memoria si se cargan todos los componentes.
- Hardware objetivo: AMD Strix Halo (gfx1151), validado en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- No soportado de forma nativa: GPU NVIDIA (A100, H100, RTX 4090) no estan cubiertas por este repositorio; el formato `.hgn` exige halogen-flash-server.
- Opciones de despliegue: halogen-flash-server 0.25.0 en contenedor Podman o Docker (`ghcr.io/peonist-ai/halogen-flash-server:0.25.0`), con `--device /dev/kfd --device /dev/dri`, `--ipc=host` y `--ulimit memlock=-1:-1`; en Docker, cambiar `--group-add keep-groups` por `--group-add video --group-add render`.
- Descarga directa soportada mediante `HALOGEN_DOWNLOAD=ortexvortex/Agent-Venus-35BA3B-Halogen-HT4`.
- Latencia y throughput: 152,9 tok/s de decodificacion y 427,0 tok/s de prefill en la prueba de humo; 160-200 tok/s en ejecuciones 3D y de agente reales.
- No es desplegable en vLLM, llama.cpp, Ollama ni TGI segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato y portabilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Halogen-HT4 (este) | 35B MoE | ~3B | no disponible | Apache-2.0 | `.hgn`, solo halogen-flash-server en AMD Strix Halo |
| inclusionAI/Agent-Venus-35BA3B | 35B MoE | ~3B | no disponible | Apache-2.0 | pesos upstream; sistema de inferencia no detallado en la informacion disponible |
| Qwen/Qwen4-35B-A3B | 35B MoE | ~3B | no disponible | Apache-2.0 | modelo base; drafter v2 y torre de vision stock |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B MoE | ~3B | no disponible | Apache-2.0 | HT4 del modelo stock, referencia de cuantizacion para este build |

No hay datos de benchmarks que permitan comparar rendimiento entre estas variantes; la unica referencia cuantitativa es la constante stock `stock_constant_kl_p32` de 0,0677, que no es una medicion de este modelo.

## Limitaciones y advertencias

- Pesos en formato `.hgn`: no cargan en transformers, vLLM ni llama.cpp. El repositorio es inutilizable fuera de halogen-flash-server.
- El motor `halogen-flash-server` es un binario de codigo cerrado de peonist-ai con su propia licencia y condiciones de marca; la licencia Apache-2.0 del repositorio cubre los pesos, no el motor.
- No se ha medido divergencia KL ni perplejidad frente a los pesos BF16 de Agent-Venus; el veredicto de calidad de la tarjeta es `STATIC-ONLY`, por lo que la fidelidad de la cuantizacion no esta cuantificada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 35B-A3B; no se aportan evaluaciones de fiabilidad.
- Idiomas limitados a ingles y chino; no se documenta el comportamiento fuera de esos idiomas.
- Longitud de contexto no especificada en la informacion disponible.
- Sesgos: no documentados en la model card; conviene asumir los del modelo base Qwen4-35B-A3B y el finetune posterior.
- Hardware objetivo unico: AMD gfx1151 (Strix Halo). No hay garantia de funcionamiento en otras GPU ni en CPU.
- El autor indica que, en sus pruebas de modelado 3D, desactivar el razonamiento mejora la calidad; es un caveat de configuracion para tareas geometricas.
- El repositorio tiene 0 descargas y 0 likes y el tamano reportado es 0,0 GB pese a declarar ficheros de 18 a 20 GB; comprobar la integridad con el SHA-256 del checkpoint (`fb5c600a3229f0feecb110263f0717d6286d47ad7295423984ef7b087791ac0a`) tras la descarga.
- Licencia Apache-2.0 permitida para uso comercial, pero sujeta a los terminos separados del motor de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ortexvortex/Agent-Venus-35BA3B-Halogen-HT4
- Modelo base del finetune: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Halogen: https://github.com/peonist-ai/halogen-flash-server
- Repositorio de referencia HT4 stock: peonist-ai/halogen-qwen4-35b-a3b-ht4
- Demo en video: https://youtu.be/1kw9xFwG4Vc
