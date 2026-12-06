# RASMUS/inkling-2-mini-spec-predictor

## Resumen

Inkling 2 Mini Speculative Route Predictors v17 es un conjunto de checkpoints auxiliares desarrollado por RASMUS para acelerar la inferencia del modelo `thinkingmachines/Inkling-2-Mini` mediante el motor Augur. No es un modelo de lenguaje generativo en sí, sino un conjunto de predictores aprendidos que guían la decodificación especulativa, la expulsión de expertos (eviction) y el admission gating en arquitecturas MoE. El modelo base sobre el que opera es Inkling-2-Mini, con 26.4 mil millones de parámetros totales y 3.4 mil millones activos, en precisión NVFP4+MXFP8.

El problema que resuelve es la latencia de decodificación en GPUs de consumo (8 GB a 16 GB de VRAM) cuando se ejecuta un MoE de gran tamaño con expert offloading. Los predictores aprenden qué expertos mantener en memoria y qué borradores especulativos aceptar, reduciendo el tráfico de memoria y aumentando el throughput sin pérdida de calidad (100% lossless según el autor). La relevancia actual radica en que permite ejecutar un modelo de 26.4B parámetros en hardware consumer con velocidades de decodificación de 76 a 90 tok/s.

El repositorio ocupa 0.6 GB y contiene cinco checkpoints en formato PyTorch (`.pt`): cuatro predictores de eviction/admission (entre 122 y 141 MB) y una cabeza de aceptación condicional de 310 KB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictores neuronales auxiliares para MoE con decodificación especulativa (no es un transformer generativo) |
| Parametros totales | No disponible (checkpoints de 122.7 a 141.3 MB; cabeza de aceptación de 0.3 MB) |
| Parametros activos | No aplica (modelo base: 26.4B totales / 3.4B activos) |
| Longitud de contexto | No disponible (el modelo base soporta al menos 64k según los demos) |
| Tipos de cuantizacion | El modelo base opera en NVFP4+MXFP8; los predictores se distribuyen en PyTorch float |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Los checkpoints son predictores entrenados sobre trazas de ejecución del modelo base Inkling-2-Mini. El predictor base (`v17_inkling_base`) se entrenó con 1,633 trazas y 97,260 pasos de verificación, y funciona zero-shot tanto con el drafter DSpark como con DFlash2. Los otros tres perfiles (`opencode`, `pi`, `normal`) son fine-tunes del base para agentes de codificación específicos (OpenCode v1.19.5 y Pi) y para uso general single-turn/multi-turn. La cabeza de aceptación (`accept_head_v17_inkling.pt`) implementa un mecanismo SpecDec++ con umbral tau=0.25 que poda borradores especulativos de forma condicional y sin pérdida.

La innovación técnica principal es la combinación de eviction aprendida de expertos MoE, admission gating y poda de borradores especulativos en un solo pipeline. El modelo base Inkling-2-Mini emplea una arquitectura MoE con 24 visitas físicas que se convierten en 48 visitas en bucle (looped visits), lo que multiplica el coste de memoria y hace crítica la gestión de expertos. Los predictores aprenden patrones de acceso a expertos a partir de trazas reales de inferencia, superando a políticas estáticas como LRU.

## Capacidades

- Aceleración de decodificación especulativa para el modelo base Inkling-2-Mini mediante el motor Augur.
- Eviction aprendida de expertos MoE con admisión condicional (admission gating) para reducir el tráfico de memoria en GPUs de 8-16 GB.
- Poda de borradores especulativos sin pérdida mediante cabeza de aceptación condicional (SpecDec++).
- Transferencia zero-shot del predictor base al drafter DFlash2 sin reentrenamiento.
- Perfiles especializados para agentes de codificación (OpenCode, Pi) y para uso conversacional general.
- Compatibilidad con CUDA graphs y prefetch configurable mediante variables de entorno.
- No genera texto, código ni razonamiento por sí mismo: es un componente de infraestructura de inferencia.

## Casos de uso

- Despliegue de Inkling-2-Mini en GPUs consumer: el predictor permite ejecutar un MoE de 26.4B parámetros en una RTX 4080 de 16 GB con decodificación de 76-90 tok/s, frente a velocidades inferiores con políticas estáticas de eviction.
- Agentes de codificación en producción: el perfil `opencode` está fine-tuneado sobre trazas del agente OpenCode v1.19.5 y ofrece hasta un 15% de ganancia en decodificación sobre LRU en contextos de 64k, adecuado para pipelines de generación de código multi-turno.
- Asistentes conversacionales de contexto largo: el perfil `normal` está optimizado para interacciones single-turn y multi-turn, útil en atención al cliente automatizada donde la latencia de decodificación es crítica.
- Investigación en decodificación especulativa: los checkpoints y la cabeza de aceptación sirven como referencia reproducible para estudiar políticas de eviction aprendidas frente a LRU en arquitecturas MoE.
- Inferencia en entornos con VRAM limitada: con 8 GB de VRAM, el offloading de expertos guiado por el predictor permite mantener el modelo operativo sin degradación de calidad (100% lossless).
- Evaluación comparativa de drafters: el predictor base funciona zero-shot sobre DFlash2, lo que permite comparar DSpark y DFlash2 bajo la misma política de eviction en un mismo hardware.

## Benchmarks y rendimiento

| Escenario | Metrica | Resultado | Referencia |
|---|---|---|---|
| OpenCode + Pi, 6 demos 24k/64k, RTX 4080 16 GB | Decodificacion | 76.3 a 89.8 tok/s (1.47x a 2.02x) | Strata 0.1.72 SQ-20 |
| OpenCode + Pi, 6 demos | E2E | 1.42x a 1.75x mas rapido | Strata 0.1.72 SQ-20 |
| OpenCode 64k, 1,100 slots | Ganancia pura ML | +15.04% (33/36 victorias) | Plain LRU |
| Pi 64k, `v17_pi` + LoRA | Ganancia total | +21.9% (-33.1 s wall) | Plain LRU |
| DFlash2 zero-shot | Decodificacion | +35.9% | DFlash2 Plain LRU |
| DFlash2 zero-shot | E2E | +75.2% | DFlash2 Plain LRU |

## Requisitos de hardware

- VRAM: 8 GB a 16 GB para el modelo base con expert offloading; los predictores ocupan entre 122 y 141 MB adicionales en memoria.
- GPU recomendadas: RTX 4080 16 GB (hardware de referencia de los benchmarks); compatible con GPUs de 8 GB según el autor.
- Cabe en GPU consumer: sí, en el rango de 8 GB a 16 GB de VRAM.
- RAM del sistema: 64 GB en la configuración de referencia.
- Opciones de despliegue: motor Augur (repositorio GitHub R4ZZ3/Augur) con variables de entorno `FREETOKEN_SPEC_*`; requiere CUDA graphs (`FREETOKEN_DSPARK_CUDAGRAPH=1`).
- Throughput: 76.3 a 89.8 tok/s en RTX 4080 16 GB con los perfiles OpenCode y Pi.
- Latencia: mejora E2E de 1.42x a 1.75x frente a Strata en los demos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Spec Predictors v17 | Predictores de eviction/especulacion | 122-141 MB por checkpoint | No disponible | Apache 2.0 | Hugging Face |
| Plain LRU (politica estatica) | Baseline de eviction | No aplica | No aplica | No aplica | Integrado en Augur |
| Strata 0.1.72 SQ-20 | Motor de inferencia comparable | No disponible | No disponible | No disponible | Referencia de benchmark |

No se dispone de datos de benchmarks de terceros ni de otros predictores publicados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo acelera la inferencia del modelo base Inkling-2-Mini.
- Dependencia estricta del motor Augur y de las variables de entorno `FREETOKEN_SPEC_*`; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Los benchmarks se limitan a una RTX 4080 16 GB con 64 GB de RAM; el rendimiento en otras GPUs no está documentado.
- Los perfiles `opencode` y `pi` están especializados en agentes concretos y pueden no generalizar a otros flujos de trabajo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- No se han publicado datos sobre sesgos, alucinación o limitaciones idiomáticas de los predictores (el modelo base podría tenerlos, pero no se documentan aquí).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia que debe verificarse por separado.
- El autor declara 100% lossless, pero no se aportan métricas de calidad independientes que lo verifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/RASMUS/inkling-2-mini-spec-predictor
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Augur: https://github.com/R4ZZ3/Augur
