# RogueWeights/Loom-Core-350M-v1.2

## Resumen

Loom-Core-350M-v1.2 es un nucleo de razonamiento de 338,5 millones de parametros, entrenado desde cero por RogueWeights, que implementa una arquitectura de transformer con bucle (looped transformer) denominada LoomVResLoopV12. La idea central es separar un prelude de dos capas, un nucleo de cuatro capas que se ejecuta un numero variable de veces (k) y una salida de dos capas, lo que produce una profundidad efectiva de entre 12 y 68 capas segun el valor de k, con un coste de parametros fijo de 338,5M. Ademas incorpora "cartuchos" de conocimiento (cartridges) conmutables en caliente y sin coste FLOP adicional: `chat_instruct`, `tensor_math`, `mlx_pytorch`, `exp_design` y `bash_git_sql`.

El modelo esta pensado para servir en Apple Silicon mediante MLX, con un runtime propio (`rogueweights/loom`, v0.7.0+) y un escaner estatico (`rogueweights/scry`, v0.4.0+). La relevancia inmediata es doble: por un lado, explora el paradigma de transformers con bucle y enrutado dinamico de profundidad (adaptive halt) en un tamano pequeno y desplegable; por otro, distribuye pesos en FP32 (1,35 GB) y una cuantizacion propia de 4 bits, `GeoQ4` (261 MB), con cartuchos de entre 14 y 19 MB cada uno. La licencia es Apache-2.0.

El repositorio es muy reciente (creado y actualizado el 28 de diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, por lo que la validacion externa es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoomVResLoopV12: transformer con bucle (2L prelude + 4L nucleo bucleado x k + 2L salida), profundidad efectiva 12L..68L, puerta de transicion Cartan-Dieudonne Householder |
| Parametros totales | 338,5 M |
| Parametros activos | no disponible (no es MoE; el bucle no reduce parametros activos) |
| Longitud de contexto | no especificada en la informacion disponible; vocabulario BPE de 32K tokens |
| Tipos de cuantizacion | FP32 (pesos completos, 1,35 GB) y GeoQ4 (4 bits, geometry-aware, 261 MB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos propios del runtime `rogueweights-loom` (MLX); no se indica GGUF ni safetensors |
| Dimension del modelo | d=1536, atencion con 24 cabezas de consulta y 6 de clave/valor (24Q/6KV) |
| Cartuchos incluidos | `chat_instruct` (18,9 MB), `tensor_math`, `mlx_pytorch`, `exp_design`, `bash_git_sql` (14-19 MB cada uno, FP32 plegado) |
| Tamano del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

LoomVResLoopV12 combina un prelude de dos capas, un nucleo de cuatro capas que se repite k veces y un exit de dos capas, con lo que la profundidad computacional varia de 12 capas (k=2) a 68 capas (k=16) sin cambiar el numero de parametros. El modelo usa dimension d=1536, atencion agrupada con 24 cabezas de consulta y 6 de clave/valor (ratio 4:1) y un vocabulario BPE de 32K. Una innovacion mecanistica destacada es la puerta de transicion Cartan-Dieudonne Householder, que modela las transformaciones entre iteraciones del nucleo. El bucle se puede cachear y se apoya en un "exit-probe" para detener el razonamiento de forma dinamica (adaptive halt), lo que segun la model card proporciona una aceleracion de 2,0 a 2,5x frente a bucle fijo.

El sistema de cartuchos es un mecanismo de adaptacion congelada y plegada en FP32 que se monta sobre el modelo base sin deriva de pesos ("zero base-model drift" segun el autor). La model card reporta que el cartucho `chat_instruct` reduce la perplejidad en SmolTalk un 20,6% con una KL neutra de 0,00102 en WikiText, lo que indica que el ajuste conversacional no degrada el modelado de lenguaje general. El modelo base se evaluo con una perplejidad de validacion de 6,67 sobre 3,67 mil millones de tokens, frente a 9,44 de Loom-Core-150M-v1 (-2,77). La auditoria estatica con `scry` reporta 0 cabezas muertas de 192, un fenomeno emergente denominado "V0 Split-RAM" de 62,1x y un "Cartridge Regulator 5x5" con valor 0,97494. No se detalla la composicion del dataset de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional cuando se monta el cartucho `chat_instruct`.
- Razonamiento multi-paso con profundidad adaptativa: el numero de iteraciones del nucleo (k) puede ajustarse por peticion y detenerse dinamicamente segun una sonda de salida.
- Copia exacta de secuencias cortas y largas (3x): 100% de acierto en ambas condiciones, estable de k=2 a k=16.
- Razonamiento de 1, 2 y 3 saltos sobre datos no vistos: 100% en los tres niveles, segun la model card.
- Razonamiento fuera de distribucion (OOD) de 4 y 5 saltos: 51,6% y 37,5%, respectivamente (45,3% en OOD 5-hop en la fase 1).
- Trazado de ejecucion de codigo Python: 53,1% en trazas de 4 pasos y 29,7% en OOD de 8 pasos, sobre trazas ejecutables retenidas.
- Conmutacion en caliente de dominios via cartuchos: matematicas tensoriales, MLX/PyTorch, diseno de experimentos y bash/git/SQL.
- Enrutado automatico de cartuchos segun la peticion (`--mount-all` con auto-routing en `loom native`).
- Servido nativo en Apple Silicon mediante MLX con telemetria JSON en modo generacion.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.
- Tool calling / function calling explicito: no disponible en la informacion proporcionada (solo cabe inferir el acceso a dominio bash/git/SQL por cartucho).

## Casos de uso

- **Asistente conversacional local en portatiles Apple Silicon:** con `chat_instruct` montado y GeoQ4 se obtienen 165-172 tokens por segundo, suficiente para una experiencia interactiva en un Mac con chip de la serie M sin depender de la nube.
- **Generacion de codigo y patrones de ML en entornos de desarrollo:** el cartucho `mlx_pytorch` permite emitir fragmentos concretos de modulos PyTorch o MLX (por ejemplo, una clase RMSNorm) en el flujo de trabajo del desarrollador; util como autocompletado asistido o generacion de esbozos, no como sustituto de un modelo de mayor escala.
- **Automatizacion de operaciones de shell y SQL:** el cartucho `bash_git_sql` cubre generacion de comandos git, scripts bash y consultas SQL basicas, integrable en herramientas CLI que quieran un asistente local con latencia baja (2-3 ms por token a 170 tok/s).
- **Razonamiento simbolico o aritmetico encadenado:** el cartucho `tensor_math` y la profundidad adaptativa (k ajustable por consulta) lo hacen adecuado para tareas de algebra tensorial o comprobacion de formas en pipelines de ML, donde 3 saltos de razonamiento superan el 100% en el conjunto de evaluacion del autor.
- **Auditoria estatica de pesos y verificacion de integridad:** `loom native inspect --verify` y `scry --loop` ejecutan en CPU sobre cualquier sistema operativo; util para pipelines de cumplimiento que verifican hashes SHA-256 antes de servir un modelo en produccion.
- **Investigacion en transformers con bucle:** permite experimentar con profundidad efectiva variable (12L a 68L), detencion adaptativa y conmutacion de habilidades sin reentrenar, a un coste de 261 MB por checkpoint en GeoQ4.
- **Evaluacion educativa y de prototipado de agentes multi-paso:** las trazas de Python retenidas (53,1% en 4 pasos) permiten probar bucles de agente sobre un modelo pequeno antes de escalar a un modelo mayor, verificando primero el andamiaje de orquestacion.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad de validacion (3,67B tokens) | 6,67 | -2,77 frente a Loom-Core-150M-v1 (9,44) |
| Razonamiento no visto 1 / 2 / 3 saltos | 100 / 100 / 100% | Estable de k=4 (20L) a k=16 (68L) |
| Razonamiento OOD 4 / 5 saltos | 51,6% / 37,5% | 45,3% en OOD 5-hop de la fase 1 |
| Copia corta / 3x larga | 100% / 100% | Estable de k=2 a k=16 |
| Trazas Python 4 pasos / OOD 8 pasos | 53,1% / 29,7% | Trazas ejecutables retenidas |
| Auditoria estatica `scry` | 0 / 192 cabezas muertas | Split-RAM emergente 62,1x; regulador 5x5 con 0,97494 |
| Cartucho `chat_instruct` (18,9 MB) | -20,6% PPL en SmolTalk | KL neutra 0,00102 en WikiText; 0,0 de deriva base |
| Throughput en Apple Silicon (GeoQ4) | 165-172 tok/s | Bucle dinamico cacheado con exit-probe; 2,0-2,5x de aceleracion |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandarizados de terceros en la informacion proporcionada.

## Requisitos de hardware

- **VRAM / memoria unificada:** no se especifica un minimo explicito. Los pesos FP32 ocupan 1,35 GB y GeoQ4 261 MB; con activaciones, KV cache y cartuchos (14-19 MB cada uno) el uso esperado ronda 0,5-0,7 GB en GeoQ4 y 1,6-2 GB en FP32.
- **GPU recomendadas:** el runtime es MLX y la model card apunta a Apple Silicon como plataforma de inferencia en vivo; no se mencionan GPU NVIDIA.
- **Compatibilidad con consumer GPU:** no disponible para NVIDIA; en Apple Silicon cabe en cualquier chip M con al menos 8 GB de memoria unificada, incluso en GeoQ4 (261 MB).
- **Opciones de despliegue:** runtime propio `rogueweights-loom` (v0.7.0+) con extra `mlx` (`pip install -e "loom[mlx]"`), comandos `loom pull`, `loom native console`, `loom native generate` y `loom native inspect --verify`. No se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** 165-172 tokens por segundo con GeoQ4 en Apple Silicon usando bucle dinamico cacheado; aproximadamente 5,8-6,1 ms por token.
- **Verificacion y auditoria:** `loom native inspect --verify` (SHA-256) y `scry --loop` corren en CPU en cualquier sistema operativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|---|
| Loom-Core-350M-v1.2 | 338,5 M | No especificado | Looped transformer (12L-68L efectivas) + cartuchos | Apache-2.0 | PPL 6,67; 100% en 3 saltos; 165-172 tok/s en Apple Silicon | MLX via runtime propio |
| Loom-Core-150M-v1 | 150 M (aprox., por nombre) | No especificado | Looped transformer, generacion anterior | no disponible (segun repo) | PPL 9,44 | Same runtime |
| SmolLM2-360M | 361 M | 2048 (tipico de la familia) | Transformer denso convencional | Apache-2.0 | No comparado en la informacion proporcionada | Hugging Face, GGUF/ONNX/MLX |
| Qwen2.5-0.5B | 494 M | 32768 (segun model card oficial) | Transformer denso convencional | Apache-2.0 | No comparado en la informacion proporcionada | Hugging Face, GGUF/ONNX/Ollama |

La comparativa solo se puede hacer al nivel de especificaciones; los resultados de Loom-Core-350M-v1.2 no se han evaluado con benchmarks publicos estandarizados frente a estos modelos, por lo que la comparacion directa de calidad es no disponible.

## Limitaciones y advertencias

- Escala de 338,5 M parametros: la model card advierte que la recuperacion de hechos poco comunes y la programacion multi-archivo siguen acotadas por el tamano, incluso con cartuchos montados.
- La inferencia en vivo depende exclusivamente de Apple Silicon con MLX; la ejecucion en NVIDIA, Linux CPU o servidores x86 no esta soportada en la documentacion disponible.
- Las惊艳 puntuaciones del autor (100% en 3 saltos, 0 cabezas muertas, mejoras de PPL y speedup) proceden de evaluacion interna sin replicacion externa; el repositorio no tiene descargas ni validacion de terceros.
- Riesgo de alucinacion alto en dominios factuales al estar limitado por 338,5 M parametros y no documentarse el dataset ni tecnicas de RLHF/DPO.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue fuera del ingles si los datos de entrenamiento son solo en ingles.
- Los cartuchos son modulos plegados especificos del runtime `rogueweights-loom`; no son directamente utilizables en otros frameworks (vLLM, llama.cpp).
- Contexto maximo no documentado; las pruebas de copia 3x sugieren capacidad de secuencia alargada, pero no se da un limite numerico util para planificacion.
- No se documentan politicas de seguridad, filtros ni datos de sesgo; en produccion abierta conviene aplicar moderacion externa.
- Compatibilidad de licencia Apache-2.0: permite uso comercial, pero la model card incluye un NOTICE que debe revisarse antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.2
- Repositorio del runtime loom: https://github.com/rogueweights/loom
- Repositorio del escaner scry: https://github.com/rogueweights/scry
- Sitio del autor: https://rogueweights.com
- Licencia y NOTICE: referenciados en el repositorio de Hugging Face (LICENSE, NOTICE)
- Paper, blog tecnico o demo interactiva: no disponibles en la informacion proporcionada
