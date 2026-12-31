# SergioHC95/stellarcoil-v35-micro33k

## Resumen

StellarCoil-V35-Micro33k es un modelo compacto de 32.953 parametros desarrollado por SergioHC95 para el benchmark CoilStellaration, orientado a la generacion y optimizacion de conjuntos de bobinas (coilsets) en reactores de fusion tipo stellarator. Combina un warm-start neuronal con un motor adjunto de fisica Biot-Savart colapsado por simetria dentro del grafo ONNX, lo que le permite resolver tanto la pista `fixed_shape` como `variable_shape` en las 17 celdas `(n_field_periods, n_coils_per_half_period)`.

Su relevancia radica en que ofrece inferencia en CPU a 153,6 ms (fixed_shape) y 231,7 ms (variable_shape) con un fichero ONNX de 589.855 bytes (0,56 MiB), lo que lo hace viable en entornos con recursos muy limitados como Hugging Face Spaces. Con 32.953 parametros top-level (33.302 recursivos), es un modelo extremadamente pequeno comparado con los LLM habituales, disenado especificamente para un dominio cientifico acotado.

El modelo fue entrenado y calibrado exclusivamente sobre particiones internas disjuntas por frontera del split `train` de `proxima-fusion/coilstellaration` (semilla 42), sin exposicion al split `eval` oficial, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: warm-start neuronal equivariante en fisica + motor adjunto Biot-Savart colapsado por simetria y reparacion de restricciones geometricas dentro del grafo ONNX |
| Parametros totales | 32.953 top-level (33.302 recursivos de tipo float) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo opera sobre geometria de bobinas, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible; se distribuye como ONNX en precision nativa |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 589.855 bytes / 0,56 MiB, SHA-256 `7747657ab529090db588df73324cdff99947194c9453add65f994e00933c5cce`) |

## Arquitectura y entrenamiento

La arquitectura acopla un warm-start neuronal compacto y equivariante en fisica con un motor adjunto de Biot-Savart y reparacion de restricciones geometricas que se ejecuta integramente dentro del grafo ONNX. El modelo maneja las variables `coil_x_n`, `coil_y_n`, `coil_z_n` y `currents` para generar y refinar conjuntos de bobinas que satisfagan las restricciones geometricas del benchmark CoilStellaration. Soporta las dos pistas del benchmark (`fixed_shape` y `variable_shape`) y las 17 celdas `(n_field_periods, n_coils_per_half_period)`.

El entrenamiento se realizo estrictamente sobre particiones internas disjuntas por frontera derivadas del split `train` de `proxima-fusion/coilstellaration` con semilla 42 (`m_fit`, `m_cal`, `m_val`), con cero exposicion al split `eval` oficial durante entrenamiento, ajuste de hiperparametros o seleccion de modelo. No se especifica el numero de tokens ni la composicion detallada del dataset en la informacion disponible, ni si hubo RLHF o DPO (no aplica a este dominio).

## Capacidades

- Generacion de conjuntos de bobinas para stellarators en las pistas `fixed_shape` y `variable_shape`.
- Resolucion de las 17 celdas `(n_field_periods, n_coils_per_half_period)` del benchmark CoilStellaration.
- Warm-start neuronal combinado con optimizacion adjunta de fisica Biot-Savart dentro del grafo ONNX.
- Reparacion automatica de restricciones geometricas mediante el motor integrado.
- Ejecucion en CPU sin GPU dedicada (latencia medida en `2vcpu_2T`).
- Salida compatible con las metricas oficiales DESC (`metrics_utils_v2`).
- No soporta generacion de texto, razonamiento general, codigo, vision, tool calling, agentes ni capacidades multilingues: es un modelo especifico de dominio cientifico.

## Casos de uso

- Evaluacion en el benchmark CoilStellaration: el modelo puede ejecutarse directamente sobre las instancias del benchmark en la pista `fixed_shape` y `variable_shape` gracias a su soporte completo de las 72 combinaciones `(stratum, NFP, Nc, q±)` verificadas en `m_val`.
- Generacion rapida de warm-starts para optimizadores clasicos: los 153,6–231,7 ms de latencia en CPU permiten usar el modelo como inicializador de optimizadores de bobinas en pipelines cientificos, reduciendo el coste de convergencia.
- Ejecucion en Hugging Face Spaces con recursos limitados: su tamano de 0,56 MiB y su ejecucion en CPU (sin GPU) lo hacen adecuado para demos publicas, con un wall-clock total proyectado de ~8.486 s frente al limite de 14.400 s.
- Prototipado de disenos de bobinas en reactores stellarator: el motor de reparacion de restricciones geometricas permite obtener configuraciones factibles sin postprocesado externo.
- Validacion y reproducibilidad cientifica: al entrenarse sin acceso al split `eval` y liberar la arquitectura en ONNX con SHA-256 publicado, sirve como referencia reproducible para comparar metodos en el benchmark.
- Integracion en pipelines de optimizacion multiobjetivo: el modelo puede actuar como componente dentro de bucles de optimizacion que requieran generar candidatos factibles a alta velocidad, dado su caracter de warm-start acoplado a un motor adjunto.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con 2 vCPU, es adecuado para laboratorios o servidores sin aceleradores dedicados.

## Benchmarks y rendimiento

Verificacion held-out sobre `m_val` (1.000 instancias estratificadas proporcionalmente, cubriendo 72/72 celdas `(stratum, NFP, Nc, q±)`, 0 fallos, 0 NaNs), con metricas oficiales DESC `metrics_utils_v2`:

| Pista (n) | Factibilidad estricta | Score medio | Tight (estricta / media) | Medium (estricta / media) | Loose (estricta / media) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `fixed_shape` (333) | 0,9790 | 0,9929 | 0,9661 / 0,9962 | 0,9714 / 0,9819 | 1,0000 / 1,0000 |
| `variable_shape` (1.000) | 0,9450 | 0,9783 | 0,9218 / 0,9699 | 0,9335 / 0,9731 | 0,9839 / 0,9935 |

Latencia en CPU x86_64 (`2vcpu_2T`, procesos alternantes frescos): 153,6 ms en `fixed_shape` y 231,7 ms en `variable_shape`. Wall-clock total proyectado en Hugging Face Spaces: ~8.486 s frente al limite de 14.400 s. No se han publicado comparativas numericas con otros modelos del benchmark en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; ejecucion en CPU x86_64 comprobada con `2vcpu_2T`.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU.
- Cabida en GPU consumer: irrelevante por su tamano de 0,56 MiB; puede ejecutarse tambien en cualquier GPU o incluso en CPU.
- Opciones de despliegue: runtime ONNX (`model.onnx`), integrable en Hugging Face Spaces; no se documentan soportes especificos de vLLM, llama.cpp, Ollama o TGI (no aplican a este formato ni dominio).
- Latencia y throughput: 153,6 ms (`fixed_shape`) y 231,7 ms (`variable_shape`) en CPU `2vcpu_2T` con procesos frescos alternantes; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | ---: | --- | --- | --- | --- |
| StellarCoil-V35-Micro33k | 32.953 top-level | no aplica | Estricta 0,9790 (fixed) / 0,9450 (variable) en `m_val` | Apache 2.0 | Hugging Face (`SergioHC95/stellarcoil-v35-micro33k`) |
| coillean-nano | no disponible en la informacion proporcionada; la model card indica que tiene mas parametros que Micro33k | no disponible | no disponible | no disponible | no disponible |
| Alternativas del CoilStellaration Benchmark | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la generacion y optimizacion de bobinas para stellarators; no es un modelo de proposito general y no sirve para texto, codigo, vision ni razonamiento general.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las soluciones generadas pueden incumplir restricciones geometricas; aunque el motor integrado repara restricciones, la factibilidad estricta no es perfecta (0,9790 en `fixed_shape`, 0,9450 en `variable_shape`).
- Idiomas: no se soporta ningun idioma; el modelo procesa geometria y variables fisicas, no texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se anaden restricciones adicionales en la informacion disponible.
- Caveat de produccion: los resultados de rendimiento se limitan al split `m_val` interno; no se dispone de resultados sobre el split `eval` oficial, por lo que el rendimiento real en la competicion podria diferir.
- Repositorio sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), por lo que la validacion por la comunidad es limitada.
- La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de pasos ni los hiperparametros expuestos, lo que dificulta la reproducibilidad completa mas alla de la semilla 42 y la identificacion de particiones.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-v35-micro33k
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset `proxima-fusion/coilstellaration`: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Paper CoilStellaration (Ewers et al.): https://arxiv.org/abs/2611.12689
- Paper ConStellaration (Cadena et al.): https://arxiv.org/abs/2506.19583
