# yhfgyyf/loop-Qwen4-35B-A3B-FP8

## Resumen

Loop-Qwen4-35B-A3B-FP8 es un adaptador de razonamiento latente recurrente en profundidad (denominado LoopUS por su autor) que se aplica sobre el modelo base Qwen4-35B-A3B-FP8, un transformer MoE de 40 capas con cuantizacion FP8 desarrollado por Qwen. El adaptador lo publica el usuario yhfgyyf bajo licencia Apache-2.0 y anade un nucleo de razonamiento recurrente de 16 capas (capas 12 a 27) controlado por compuertas residuales selectivas dependientes de la entrada, embeddings de paso y una LoRA compartida de rango 16.

La propuesta tecnica consiste en reutilizar el mismo bloque de 16 capas varias veces en tiempo de inferencia (profundidad dinamica K de 1 a 4), de modo que el modelo "piensa" iterando sobre representaciones latentes sin generar tokens adicionales de cadena de pensamiento. El adaptador es muy pequeno (unos 126 MB, 32,92 millones de parametros entrenables) y se fusiona en tiempo de carga en las proyecciones BF16 nativas del modelo base, lo que permite servir con SGLang manteniendo weight sharing, Radix Prefix Caching y CUDA Graphs.

Es relevante porque demuestra una via de mejora del razonamiento con un coste de parametros minimo y sin reentrenar el backbone, con ganancias modestas pero medibles en benchmarks de codigo y conocimiento, y con una innovacion de despliegue destacable: mantener la tabla N-gram PLE de 20,48 GB en RAM de CPU fijada, reduciendo la huella de pesos en GPU a 36,80 GB en una unica tarjeta de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 4-stream mHC Hyper-Connections, GatedDeltaNet / Qwen Sparse Attention, PLE N-gram en capa 1 y nucleo recurrente LoopUS de 16 capas (L12-L27) |
| Parametros totales | No disponible (modelo base Qwen4-35B-A3B; adaptador de 32,92 M parametros entrenables, ~126 MB) |
| Parametros activos | No disponible con precision; el backbone es un MoE 256-choose-8 |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (backbone) + adaptador en BF16 fusionado en proyecciones BF16 nativas |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `loopus_adapter.pt` (checkpoint PyTorch con config y 213 tensores) + `adapter_config.json`; el base en formato del repositorio Qwen4-35B-A3B-FP8 |

## Arquitectura y entrenamiento

El backbone es un MoE de 40 capas con 256 expertos y 8 activos por token, combinado con Hyper-Connections de 4 flujos (mHC), atencion dispersa de Qwen y GatedDeltaNet, y una tabla N-gram PLE en FP8 en la primera capa. Sobre ese backbone congelado, el adaptador inserta un nucleo de razonamiento recurrente que abarca las capas 12 a 27 y que se ejecuta K veces en inferencia (K=3 recomendado, con soporte dinamico para K=1, 2, 3 y 4). El control del bucle lo ejercen compuertas residuales selectivas `in_gate` y `out_gate` dependientes de la entrada, un `step_embed` que codifica el indice de iteracion y una LoRA compartida de rango 16 y alpha 32 aplicada a las proyecciones del nucleo.

El entrenamiento del adaptador se describe como SFT (la columna K=1 corresponde a "SFT only, no loop"), sin que la informacion disponible detalle el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO. La innovacion tecnica mas relevante es de despliegue: la tabla N-gram PLE de 20,48 GB reside integramente en RAM de CPU fijada (0 MB de VRAM), y como las proyecciones no expertas del base son BF16 nativas, los 100 adaptadores LoRA del nucleo se fusionan en carga sin sobrecoste, preservando weight-sharing de capas virtuales, Radix Prefix Caching y CUDA Graphs de prefill y decode.

## Capacidades

- Generacion de texto y razonamiento latente iterativo mediante profundidad recurrente configurable (K=1 a 4).
- Razonamiento matematico y resolucion de problemas con modo de pensamiento (etiquetas think), segun los benchmarks BeyondAIME y HLE-Text-MC.
- Generacion de codigo, incluida la resolucion de tareas de codigo de dificultad alta (BigCodeBench-Hard, LiveCodeBench v6).
- Conocimiento general y de dominio cientifico-tecnico (SuperGPQA-Hard, HLE-Text-MC).
- Soporte multilingue limitado a ingles y chino.
- Servido compatible con la API OpenAI a traves de SGLang, lo que habilita integracion en pipelines existentes.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede abordar demostraciones y problemas de competicion con modo de pensamiento activado; el bucle K=3 permite iterar sobre representaciones internas, aunque las ganancias medidas en BeyondAIME son de solo +1,00 pp frente a K=1, por lo que encaja mejor como asistente de exploracion que como oraculo.
- Generacion de codigo en produccion: con K=3 obtiene 26,35% en BigCodeBench-Hard, por encima del base (24,32%), y puede integrarse en pipelines de CI/CD mediante el servidor compatible con OpenAI de SGLang para tareas de sintesis y revision de codigo.
- Investigacion sobre razonamiento latente: el adaptador es un banco de pruebas ideal para estudiar profundidad recurrente, compuertas selectivas y el equilibrio entre coste computacional (K) y calidad, dado su tamano reducido y su naturaleza de adaptador sobre un backbone congelado.
- Despliegue en hardware de gama alta con ahorro de VRAM: la tabla N-gram en RAM de CPU permite servir el modelo en una unica GPU de 96 GB (36,80 GB de pesos en GPU), util para equipos con RTX PRO 6000 o A100/H100 de 80-96 GB.
- Analisis de conocimiento cientifico y tecnico: con SuperGPQA-Hard en 25,90% (K=3) y 26,50% (K=2), puede emplearse en tareas de filtrado y respuesta multiple sobre dominios especializados, siempre con verificacion humana.
- Evaluacion comparativa de estrategias de inferencia: al soportar K dinamico, permite a un equipo medir en su propio dominio si merece la pena pagar el coste de K=3 (636 tok/s) frente a K=1 (1.117 tok/s) en una RTX PRO 6000.

## Benchmarks y rendimiento

| Benchmark (n) | Base Qwen4-35B-A3B-FP8 | K=1 (solo SFT) | Loop K=3 |
|---|---:|---:|---:|
| BigCodeBench-Hard (148) | 24,32% | 22,30% | 26,35% |
| LiveCodeBench v6 Medium (52, think=True, 4k) | 42,31% | 42,31% | 44,23% |
| LiveCodeBench v6 Hard (80, think=False) | 6,25% | 5,00% | 6,25% |
| BeyondAIME (100, think=True, 4k) | 23,00% | 14,00% | 15,00% |
| Subtotal 4 suites generativas (475) | 31,58% | 28,00% | 29,47% |
| HLE-Text-MC (513, OOD directo) | 13,65% | 11,31% | 11,70% (K4: 12,87%) |
| SuperGPQA-Hard (1.000, held-out directo) | 23,60% | 26,00% | 25,90% (K2: 26,50%) |
| Total 6 benchmarks (1.988) | 22,94% | 22,69% | 23,09% |

Lectura de los datos: el bucle K=3 mejora al base en el total agregado (+0,40 pp, 8 aciertos netos) y en BigCodeBench-Hard (+4,05 pp), pero retrocede frente al base en BeyondAIME (-8,00 pp) y en HLE-Text-MC (-1,95 pp), y queda por debajo de K=1 en el subtotal generativo. La mejora frente al base en SuperGPQA-Hard se produce ya en K=1 y K=2, no en K=3. El autor reporta un p-valor de 0,031 para la mejora de K=2 sobre el base en SuperGPQA-Hard.

## Requisitos de hardware

- VRAM en GPU: 36,80 GB de pesos con la tabla N-gram PLE de 20,48 GB en RAM de CPU fijada (0 MB de VRAM para esa tabla).
- GPU recomendadas: una unica GPU de 96 GB (RTX PRO 6000 96 GB es la plataforma de referencia del autor); encaja tambien en H100 80 GB y A100 80 GB, con margen menor para cache KV.
- GPU de consumo: no cabe en tarjetas de 24 GB ni 48 GB en esta configuracion FP8; requeriria cuantizaciones adicionales no documentadas.
- Despliegue: SGLang con el parche LoopUS del repositorio del autor, servidor compatible con OpenAI en el puerto configurable; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento reportado: aproximadamente 1.117 tok/s con K=1 y 636 tok/s con K=3 en 1x RTX PRO 6000 96 GB.
- RAM de sistema: al menos 20,48 GB fijados para la tabla N-gram, mas el margen del sistema operativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-Qwen4-35B-A3B-FP8 (este) | Adaptador 32,92 M sobre MoE 35B-A3B | No disponible | Razonamiento latente recurrente (K=1-4) | Apache-2.0 | Hugging Face y ModelScope |
| Qwen4-35B-A3B-FP8 (base) | MoE 35B-A3B, 40 capas | No disponible | MoE estandar con PLE N-gram | Apache-2.0 | Hugging Face (Qwen) |
| Alternativas de razonamiento latente de codigo abierto | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa mas informativa es contra el propio base: el adaptador anade 32,92 M parametros (menos del 0,1% del backbone) y mejora el agregado en +0,40 pp, con un perfil de ganancias concentrado en codigo y perdidas en matemticas de competicion. No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo practicamente sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados reportados.
- Ganancias marginales y no uniformes: el total agregado mejora solo +0,40 pp y hay retrocesos claros frente al base en BeyondAIME (-8,00 pp) y HLE-Text-MC (-1,95 pp).
- Dependencia de un parche propietario de SGLang: el despliegue exige aplicar `apply_sglang_patch.sh` sobre una instalacion concreta de SGLang, lo que complica la reproducibilidad y el mantenimiento.
- Requisito de RAM de CPU de mas de 20 GB fijados para la tabla N-gram; en entornos contenedorizados o con memoria limitada puede degradar el rendimiento o impedir el arranque.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- No se documentan capacidades de tool calling, agentes, vision ni audio, lo que limita su uso en pipelines agenticos.
- Riesgo de alucinacion inherente a los modelos generativos; los benchmarks de conocimiento (HLE-Text-MC en torno al 12-13%) indican una fiabilidad baja en preguntas de alta dificultad.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 debe verificarse por separado en cuanto a sus terminos.
- Fecha de creacion del repositorio (2026-12-04) y tamano de repo de 0,1 GB coherentes con un adaptador, pero sin historial de versiones ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/yhfgyyf/loop-Qwen4-35B-A3B-FP8
- Repositorio de codigo y runtime SGLang: https://github.com/yhfgyyf/looped-Qwen3.8-Qwen4
- Espejo en ModelScope: https://modelscope.cn/models/yhfgyyf/loop-Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
