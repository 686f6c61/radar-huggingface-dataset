# neurarank/filmos-theoric-content-v2

## Resumen

FilmOS Theoric & Content Model v2 es un modelo de lenguaje causal de pequeno tamano (7.644.160 parametros) desarrollado por neurarank y entrenado en Apple Silicon mediante el backend MPS de PyTorch. Su proposito declarado es actuar como nodo "Theoric & Content" dentro de un sistema denominado Neuvy FilmOS / Film Short, orientado a estrategia, planificacion de campanas y copywriting en vietnamita.

El modelo se presenta como un transformer causal de 6 capas, con una perdida final de entrenamiento de 0,0380 y una perdida de validacion de 0,0305 (perplejidad de validacion de 1,03). Estos valores, inusualmente bajos para un modelo de este tamano, sugieren un ajuste muy estrecho sobre un corpus reducido y especifico del dominio, mas que una capacidad general de lenguaje.

La relevancia practica del modelo es limitada fuera de su nicho: no hay informacion publica sobre el dataset de entrenamiento, la licencia, los idiomas soportados ni resultados de benchmarks, y el repositorio no contiene pesos publicados (tamano de 0,0 GB). Se trata, por tanto, de un artefacto experimental o interno mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (6 capas) |
| Parametros totales | 7.644.160 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (segun tags de la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,0 GB; libreria pytorch) |

## Arquitectura y entrenamiento

La model card describe un transformer causal de 6 capas con 7.644.160 parametros, entrenado sobre Apple Silicon usando el backend MPS (Metal Performance Shaders) de PyTorch. No se especifica la dimension del modelo (d_model), el numero de cabezas de atencion, la dimension de las capas feed-forward ni la longitud de contexto maxima. Tampoco se detalla la tokenizacion empleada.

En cuanto al entrenamiento, solo se publican las metricas finales: perdida de entrenamiento de 0,0380 y perdida de validacion de 0,0305, con una perplejidad de validacion de 1,03. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, etc.). La perplejidad de 1,03 es indicativa de un sobreajuste extremo a un corpus muy acotado, probablemente plantillas o texto de dominio especifico del sistema FilmOS.

## Capacidades

- Generacion de texto causal en vietnamita, segun los tags del modelo.
- Copywriting y planificacion de campanas dentro del dominio FilmOS / Film Short.
- Generacion de contenido estrategico ("theoric content") como nodo de un sistema mayor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (solo se declara vietnamita).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de copy publicitario en vietnamita: el modelo puede producir variantes de texto promocional para campanas de cortometrajes, dado su entrenamiento orientado a copywriting en ese idioma.
- Planificacion de campanas de marketing: como nodo "Theoric & Content" de FilmOS, puede generar esquemas de estrategia y mensajes clave para una campana.
- Prototipado de pipelines de contenido: util como componente de bajo coste en un sistema mayor que orqueste varios nodos especializados.
- Experimentacion en Apple Silicon: sirve como banco de pruebas para flujos de entrenamiento e inferencia con MPS en equipos Mac.
- Generacion de guiones cortos o fichas de proyecto para cortometrajes, dentro del dominio Film Short.
- Fine-tuning posterior: al ser un modelo pequeno (7,6 M de parametros), puede ajustarse rapidamente sobre nuevos corpus de dominio en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se conocen las metricas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 0,0380 |
| Perdida final de validacion | 0,0305 |
| Perplejidad de validacion | 1,03 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (7,6 M de parametros ocupan aproximadamente 30 MB en fp32 y unos 15 MB en fp16), aunque el dato exacto no esta publicado.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo fue entrenado en Apple Silicon (MPS), por lo que los equipos Mac con chip M-series son el entorno natural.
- Cabe en cualquier GPU de consumo, incluida una GTX 1650 o una iGPU; tambien en CPU.
- Opciones de despliegue: PyTorch nativo con backend MPS o CUDA; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI (no hay pesos publicados en formatos GGUF/safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada, y el modelo no publica pesos ni benchmarks que permitan una comparacion rigurosa con alternativas de su categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos publicados (tamano de 0,0 GB), por lo que el modelo no es descargable ni ejecutable tal cual.
- La licencia no esta declarada: no se puede asumir uso comercial permitido.
- Perplejidad de validacion de 1,03: fuerte indicio de sobreajuste a un corpus muy especifico; la generalizacion fuera del dominio FilmOS es dudosa.
- Riesgo elevado de alucinacion y de generar texto repetitivo o incoherente fuera de su dominio de entrenamiento.
- Solo se declara soporte de vietnamita; el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones multi-turno largas.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Fecha de creacion futura (2026-12-14) en los metadatos: conviene verificar la autenticidad y vigencia del artefacto antes de cualquier uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neurarank/filmos-theoric-content-v2
