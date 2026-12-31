# SergioHC95/stellarcoil-physstep-v3-fast

## Resumen

StellarCoil-PhysStep-v3-Fast es un modelo neuronal acoplado a un solver de fisica diferenciable (SQP con actualizaciones Dual-Woodbury) para la generacion de conjuntos de bobinas de estellaradores, orientado al benchmark CoilStellaration en su pista `fixed_shape` (`NFP=3`, `Nc=5`). Lo desarrolla el usuario SergioHC95 y se distribuye como un unico `model.onnx` de 6,95 MiB con 5.095.836 parametros.

El modelo aborda el problema de la generacion de bobinas compatibles con la fisica del plasma en estellaradores, un paso critico en el diseno de reactores de fusion compactos. Su interes radica en que combina una red de warm-start cuantizada a INT8 con pasos de reparacion fisica diferenciables, lo que permite obtener soluciones factibles en ~1,46 ms (proyeccion en HF Spaces), un orden de magnitud por debajo de los pipelines de optimizacion clasicos.

La relevancia actual viene dada por su participacion en el benchmark CoilStellaration asociado a los articulos arXiv:2611.12689 y arXiv:2506.19583, y por su licencia Apache 2.0, que facilita su reutilizacion en investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal gated (backbone con warm-start INT8 per-channel) + solver de fisica diferenciable Dual-Woodbury SQP; `S0-Exit` sin sobrecoste, Biot-Savart en dos niveles (`far_stride=2`), `d_cc` por segmentos de cuerda y `d_cp` en plano tangente |
| Parametros totales | 5.095.836 (`official == recursive == 5.095.836`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de optimizacion, no de lenguaje) |
| Tipos de cuantizacion | INT8 per-channel en el backbone de warm-start |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 7.288.257 bytes / 6,95 MiB; SHA-256 `24e1414f44058f49f961bc65f4d3a1b5738ead42aeb38053b490904d4eb6d9c9`) |

## Arquitectura y entrenamiento

El modelo es un hibrido de red neuronal y solver fisico. La red actua como warm-start del problema de optimizacion, cuantizada a INT8 por canal para reducir latencia y tamano. Sobre esa salida se aplican pasos de reparacion mediante programacion cuadratica secuencial (SQP) con actualizaciones Dual-Woodbury, que son diferenciables y permiten escalar el coste computacional. Los calculos fisicos incluyen campos Biot-Savart en dos niveles de precision (`far_stride=2`) y distancias geometricas continuas (`d_cc` por segmentos de cuerda y `d_cp` en plano tangente), junto con una salida temprana `S0-Exit` sin coste adicional.

El entrenamiento se realizo estrictamente sobre fronteras disjuntas de `train_fit` del dataset `proxima-fusion/coilstellaration` (`split="train"`), aumentado con fronteras limpias y deduplicadas fuera de `eval` de `proxima-fusion/constellaration`. Segun la model card, el modelo no tuvo exposicion alguna a `eval` oficial (`no_eval_training`). No se detalla el numero de tokens ni se mencionan fases de RLHF o DPO.

## Capacidades

- Generacion de conjuntos de bobinas para estellaradores en la pista `fixed_shape` del benchmark CoilStellaration, con configuracion `NFP=3` y `Nc=5`.
- Resolucion de problemas de optimizacion con restricciones fisicas (Biot-Savart, distancias entre bobinas y al plasma) en un unico paso de inferencia.
- Reparacion de soluciones no factibles mediante pasos SQP escalonados con Dual-Woodbury.
- Inferencia de baja latencia (~1,46 ms proyectada en HF Spaces; 1,700 ms en x86_64 con 8 hilos).
- Ejecucion en ONNX Runtime sin dependencia de GPUs dedicadas.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento simbolico, codigo, tool calling ni agentes.
- Capacidades multilingues no aplicables.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Optimizacion de bobinas en pipelines de diseno de estellaradores: el modelo sirve como inicializador rapido (warm-start) que entrega una configuracion cercana a la factible antes de lanzar un optimizador de alta fidelidad, reduciendo drasticamente el numero de iteraciones.
- Evaluacion comparativa en el benchmark CoilStellaration: al ejecutarse como ONNX de ~1,5 ms, permite evaluar cientos de fronteras plasmaticas por segundo en un servidor CPU, lo que acelera la seleccion de arquitecturas candidatas.
- Integracion en entornos HF Spaces o servicios web de bajo coste: la latencia de 1,461 ms proyectada en Spaces y 6,95 MiB de peso permiten desplegarlo en contenedores pequenos sin GPU.
- Filtrado previo en conjuntos de datos de fusion: al combinarse con las distancias `d_cc` y `d_cp`, sirve para descartar fronteras plasmaticas que no admiten un conjunto de bobinas factible antes de invertir computo en simulaciones MHD.
- Prototipado en investigacion academica: la combinacion de red neuronal y solver fisico diferenciable permite estudiar gradientes con respecto a parametros de frontera, util para analisis de sensibilidad de configuraciones estellarator.
- Generacion de configuraciones base para `fixed_shape` en disenos variantes: aunque la pista esta fijada a `NFP=3` y `Nc=5`, el modelo sirve como referencia de factibilidad para comparar arquitecturas alternativas generadas por otros metodos.
- Educacion y demostraciones interactivas: al ser un ONNX pequeno y con latencia de milisegundos, es viable mostrar en vivo como varia la factibilidad de un conjunto de bobinas al modificar la frontera plasmatica.

## Benchmarks y rendimiento

Resultados en `val_test` estratificado (`n = 1.000`), evaluados con la utilidad oficial DESC `metrics_utils_v2`:

| Pista | Factibilidad estricta | Puntuacion media | Estricto Tight / Med / Loose | Latencia x86_64 8 hilos -> proyeccion HF |
| --- | ---: | ---: | --- | --- |
| `fixed_shape` (`n = 1.000`) | 0,8580 | 0,9703 | 76,66% / 82,64% / 98,81% | 1,700 ms -> 1,461 ms |

No se han publicado resultados de benchmarks en la informacion disponible frente a otros modelos comparables.

## Requisitos de hardware

- VRAM estimada: el modelo es un ONNX de 6,95 MiB (5.095.836 parametros en INT8); la inferencia es viable en CPU, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no aplica. En caso de usar GPU, cualquier tarjeta con soporte ONNX Runtime (RTX 4090, A100, H100) aceleraria la ejecucion, pero no es necesaria.
- Cabe ampliamente en consumer GPU y tambien en CPU de portatil; la referencia de 1,700 ms se midio en x86_64 con 8 hilos y la proyeccion en HF Spaces es de 1,461 ms.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), `onnxruntime-web` para navegador, y servicios tipo HF Spaces. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: latencia unitaria de ~1,46 ms proyectada; throughput proporcional, del orden de cientos de evaluaciones por segundo en un core moderno, aunque no se proporciona cifra oficial de throughput.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de generacion de bobinas estellarator con neuronales + solver fisico diferenciable. Por tanto, la comparativa detallada no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| StellarCoil-PhysStep-v3-Fast | 5.095.836 | no aplica | 0,8580 factibilidad estricta; 0,9703 puntuacion media | Apache 2.0 | Hugging Face, ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance restringido: solo cubre la pista `fixed_shape` con `NFP=3` y `Nc=5`; no se ha verificado su rendimiento en otras configuraciones geometricas.
- Sesgos conocidos: no disponibles. Al estar entrenado sobre los datasets `proxima-fusion/coilstellaration` y `proxima-fusion/constellaration`, hereda las distribuciones y sesgos de dichos conjuntos.
- Riesgo de alucinacion: el modelo es un generador de configuraciones fisicas, no de texto; el riesgo se traduce en soluciones infactibles. La factibilidad estricta reportada es 0,8580, aproximadamente un 14% de casos no cumplen restricciones estrictas.
- Limitaciones de idioma: no aplica (modelo fisico).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las licencias de los datasets subyacentes (`proxima-fusion/coilstellaration` y `proxima-fusion/constellaration`), cuya informacion no esta disponible en el repositorio.
- Caveat de produccion: la model card aclara que el modelo no ha visto datos de `eval`, pero la evaluacion corresponde a `val_test` y no a un conjunto de test independiente; cualquier uso fuera de la pista `fixed_shape` deberia revalidarse.
- Repositorio sin descargas ni likes: el modelo fue creado y actualizado el mismo dia (2026-12-31), por lo que no existe validacion externa de la comunidad.
- La cuantizacion INT8 per-channel del backbone puede introducir errores de aproximacion respecto a un warm-start en FP32; el impacto exacto no se cuantifica en la informacion disponible.
- No se detallan requisitos de version de ONNX Runtime ni de dependencias para reproducir la latencia reportada.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-physstep-v3-fast
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Dataset ConStellaration: https://huggingface.co/datasets/proxima-fusion/constellaration
- Benchmark CoilStellaration (HF Spaces): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Paper arXiv:2611.12689: Ewers et al., CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation
- Paper arXiv:2506.19583: Cadena et al., ConStellaration: A dataset of QI-like stellarator plasma boundaries and optimization benchmarks
