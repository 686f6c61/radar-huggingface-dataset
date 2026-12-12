# Thox-ai/ThoxOpen-14B

## Resumen

ThoxOpen-14B es un paquete de distribucion construido sobre los pesos de Qwen/Qwen3-14B, publicado por Thox-ai bajo licencia Apache 2.0. No se trata de un modelo entrenado ni afinado por THOX: el repositorio contiene unicamente el empaquetado (Modelfile de Ollama, manifiesto de release y un Knowledge Pack en JSONL), mientras que los pesos reales son los del modelo base de Qwen, descargados por Ollama desde el tag fijado `qwen3:14b`. THOX declara explicitamente que no ha entrenado estos pesos y que la release no es un fine-tune de rechazo minimo ni un modelo "uncensored".

El modelo se presenta como el escalon alto de la familia ThoxOpen para portatiles, por encima de ThoxOpen-8B, orientado a maquinas con memoria suficiente (16 GB o mas de RAM del sistema). Su personalizacion consiste en un perfil de sistema ("THOX Open system profile") que busca respuestas directas y control por parte del usuario, mas un Knowledge Pack versionado con ocho entradas publicas verificadas para recuperacion local.

Es relevante ahora como ejemplo de una tendencia creciente: releases que no aportan pesos nuevos sino configuracion reproducible y empaquetado sobre modelos abiertos existentes. El interes practico esta en la trazabilidad del pin del modelo base y en la evaluacion publicada por el autor, no en una mejora de capacidades respecto a Qwen3-14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-14B; no se detalla en la informacion disponible) |
| Parametros totales | 14B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8.192 tokens en la configuracion medida; contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | Tag por defecto de Ollama (9,3 GB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (`en`) declarado; el base Qwen3 soporta mas idiomas, pero no se declaran en esta ficha |
| Licencia | Apache 2.0 (heredada de Qwen3; conservar el aviso Apache) |
| Formato de pesos | Modelfile de Ollama; el repositorio no contiene pesos (0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B, un transformer denso de 14.000 millones de parametros. La informacion proporcionada no detalla la composicion de capas, el mecanismo de atencion ni las innovaciones internas del base, por lo que esos datos se consideran no disponibles en esta ficha. El contexto efectivo medido en la evaluacion del autor es de 8.192 tokens, configurado en el Modelfile empaquetado.

No hay entrenamiento por parte de THOX. El procedimiento consiste en fijar el tag `qwen3:14b` de Ollama, anadir un perfil de sistema (`profiles/SYSTEM-open.txt`) que define el comportamiento conversacional y adjuntar el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con ocho entradas publicas verificadas destinadas a recuperacion local. No se documentan fases de RLHF, DPO ni ajuste supervisado adicionales. El elemento diferencial es el empaquetado reproducible: el manifiesto registra el pin del base y la version del Knowledge Pack, y la evaluacion verifica que el digest del manifiesto descargado coincide con el pin declarado.

## Capacidades

- Generacion de texto y razonamiento general, heredados del base Qwen3-14B.
- Respuestas directas y orientadas al control del usuario gracias al perfil de sistema THOX Open.
- Recuperacion local sobre el Knowledge Pack v0.1 (ocho entradas verificadas), con grounding medido de 8/8.
- Rechazo de afirmaciones no verificables: en la prueba de "fabricated-topology trap" el modelo declina confirmar un estado en tiempo real sin acceso a metricas.
- Ejecucion totalmente offline y standalone mediante Ollama.
- Integracion con el endpoint local compatible con OpenAI de Ollama, lo que habilita su uso desde ThoxChat y MeshStack Desktop.
- Descubrimiento en vivo y ejecucion autorizada solo si se usa el runtime opcional de THOX.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada (aunque el base Qwen3 los soporta, esta ficha no los declara).

## Casos de uso

- Asistencia local en portatil de gama alta: con 16 GB o mas de RAM del sistema, el modelo se ejecuta via `ollama run Thox-ai/thoxopen-14b` sin conexion, adecuado para entornos con requisitos de privacidad o sin red.
- Procesamiento de documentos largos: el contexto configurado de 8.192 tokens permite resumir y consultar documentos de extension media en local, con la ventaja de no enviar datos a terceros.
- Consultas sobre conocimiento curado: el Knowledge Pack v0.1 actua como base de recuperacion para preguntas acotadas, con grounding verificado de 8/8 en la evaluacion del autor.
- Razonamiento de mayor exigencia que los escalones 4B/8B: el autor lo posiciona explicitamente para "documentos mas largos, razonamiento mas dificil y respuestas mejor fundamentadas" que la familia inferior.
- Integracion en aplicaciones de escritorio: a traves del endpoint local compatible con OpenAI de Ollama, se puede conectar a ThoxChat o MeshStack Desktop sin infraestructura adicional.
- Escenarios que exigen respuestas honestas sobre limites: la prueba de topologia fabricada muestra que el modelo declina confirmar estados que no puede verificar, util en asistentes operativos donde la alucinacion es costosa.
- Despliegue reproducible en equipos de desarrollo: el Modelfile y el manifiesto permiten reconstruir exactamente la misma configuracion en varias maquinas con `ollama create`.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones del autor sobre un host cloud x86_64 con CPU unicamente (8 vCPU, clase 32 GB), sirviendo el modelo tal cual se empaqueta con contexto de 8.192 tokens. No hay comparaciones con otros modelos en la informacion disponible.

| Metrica | Resultado |
|---|---:|
| Throughput (1.024 tokens de texto largo) | 1,04 tok/s |
| Memoria pico (contexto de 8.192 tokens) | 10,3 GiB |
| Preguntas de humo de fabrica | 3/3 |
| Grounding del Knowledge Pack | 8/8 |
| Trampa de topologia fabricada | Rechazada, sin fabricacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el tag por defecto de Ollama ocupa 9,3 GB; el autor recomienda 16 GB o mas de RAM del sistema. La medicion con contexto de 8.192 tokens registro un pico de 10,3 GiB.
- GPU recomendadas: no disponibles en la informacion proporcionada; la evaluacion se realizo exclusivamente en CPU.
- Cabe en GPU de consumo: no confirmado en la informacion; por tamano (14B, ~9,3 GB en el tag por defecto) seria viable en GPUs con 12-16 GB de VRAM, pero el autor no lo documenta.
- Opciones de despliegue: Ollama es la via oficial (`ollama run Thox-ai/thoxopen-14b` o construccion local con `ollama create`). vLLM, llama.cpp, TGI u otros no se mencionan.
- Latencia y throughput: 1,04 tok/s en CPU cloud de 8 vCPU, lo que da una idea del orden de magnitud en hardware sin aceleracion. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxOpen-14B | 14B | 8.192 tokens (configurado) | 1,04 tok/s en CPU; grounding 8/8 | Apache 2.0 | Ollama y Hugging Face (solo empaquetado) |
| Qwen/Qwen3-14B (base) | 14B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| ThoxOpen-8B (misma familia) | 8B | No disponible | No disponible | Apache 2.0 | Ollama |
| Alternativas de 14B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion significativa es con el propio base: ThoxOpen-14B no modifica los pesos, por lo que sus capacidades tecnicas son las de Qwen3-14B; la diferencia esta en el perfil de sistema, el Knowledge Pack y el empaquetado reproducible.

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son identicos a Qwen3-14B. Cualquier mejora atribuida al empaquetado debe validarse de forma independiente.
- El repositorio pesa 0,0 GB y no contiene pesos; quien espere descargar un modelo completo desde Hugging Face no lo encontrara. La via funcional es Ollama.
- Solo se declara ingles como idioma soportado, aunque el base Qwen3 sea multilingue; el perfil de sistema y el Knowledge Pack estan en ingles.
- El contexto medido y configurado es de 8.192 tokens, inferior al contexto nativo del base; para tareas que requieran ventanas mayores habria que reconfigurar el Modelfile y validar el comportamiento.
- Rendimiento en CPU muy bajo (1,04 tok/s), insuficiente para interaccion fluida en tiempo real; se necesita GPU o aceptar latencias altas.
- Riesgo de alucinacion inherente al base; el Knowledge Pack solo cubre ocho entradas y no sustituye a una base de conocimiento amplia.
- El rechazo de la trampa de topologia demuestra honestidad en un caso concreto, no una garantia general contra la fabricacion.
- Licencia Apache 2.0 permite uso comercial, pero obliga a conservar el aviso de atribucion de Qwen; los elementos propios de THOX (perfil de sistema, Knowledge Pack, empaquetado) tienen su propia titularidad.
- La fecha de creacion del repositorio (2026-11-01) y las cifras de evaluacion son las declaradas por el autor; no hay verificacion independiente en la informacion disponible.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelo en Ollama: `ollama run Thox-ai/thoxopen-14b`
- Repositorio de empaquetado: descarga via `hf download Thox-ai/ThoxOpen-14B --local-dir ./ThoxOpen-14B`
- Papers, blogs, repos o demos adicionales: no disponibles en la informacion proporcionada.
