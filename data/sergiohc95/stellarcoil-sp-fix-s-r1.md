# SergioHC95/stellarcoil-sp-fix-s-r1

## Resumen

StellarCoil-SP-Fix-S-R1 (`fixed_shape`) es un modelo ONNX de generación de bobinas (coilsets) para el benchmark CoilStellaration, orientado al diseño de stellarators en el ámbito de la fusión nuclear. Lo desarrolla el usuario SergioHC95 y se publica bajo licencia Apache 2.0. Resuelve un problema muy específico: dado un contorno de plasma, predecir de forma directa y en una sola pasada la geometría de las bobinas que lo confinan, sustituyendo optimizaciones iterativas por una inferencia rápida.

El modelo es un ResMLP con simetría física (physics-equivariant) que incorpora un marco toroidal local rotado por bobina y un salto analítico del eje del plasma. Con 1.830.667 parámetros y un fichero de 3,61 MiB, está diseñado para ejecutarse en milisegundos: la model card reporta 0,23 ms proyectados en HF Spaces y 0,2513 ms en x86_64 con 8 hilos. Su relevancia radica en que demuestra que una red pequeña y equivariante puede generar coilsets factibles con una tasa de factibilidad estricta de 0,6380 en el conjunto de validación `val_test`.

La pista soportada es `fixed_shape` con `n_field_periods=3` y `n_coils_per_half_period=5`. No es un modelo de lenguaje: no procesa texto ni tiene capacidades conversacionales, de código o multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP de una sola pasada, equivariante en física, con marco toroidal local rotado y salto analítico del eje del plasma; FP16 con plegado de constantes y cast a FP32 al iniciar la sesión |
| Parametros totales | 1.830.667 (oficial == recursivo == 1.830.667) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada y salida son tensores geométricos) |
| Tipos de cuantizacion | no disponible; el fichero se distribuye en FP16 con plegado de constantes |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 3.786.791 bytes / 3,61 MiB, SHA-256 `61eade21a6aab7ec68b9f5f4427c0d079f68b8fc92c444a9acaf51db9986bf1e`) |

## Arquitectura y entrenamiento

La arquitectura es un ResMLP de una sola pasada con equivariancia física explícita: un marco toroidal local rotado por bobina y un salto analítico del eje del plasma. El grafo se exporta a ONNX en FP16 con plegado de constantes y se convierte a FP32 al inicializar la sesión, de modo que aprovecha GEMM FP32 con AVX-512 manteniendo la mitad del tamaño de fichero. La pista soportada es `fixed_shape` con `NFP=3` y `Nc=5`.

El entrenamiento sigue una política declarada de `no_eval_training`: se usó exclusivamente `train_fit` de `proxima-fusion/coilstellaration` (`split="train"`) con contornos de plasma disjuntos por frontera, aumentado con contornos limpios y deduplicados no pertenecientes a `eval` extraídos de `proxima-fusion/constellaration` (verificados con `8-gauge L_inf > 1e-3` y sin solapamiento frente a `eval`, `val_dev` y `val_test`). La model card afirma exposición cero al conjunto `eval` oficial durante entrenamiento, ajuste y selección. No se reportan datos sobre número de tokens, composición del dataset más allá de lo anterior, ni uso de RLHF o DPO.

## Capacidades

- Generación directa de coilsets para stellarators en la pista `fixed_shape` (`NFP=3`, `Nc=5`) a partir de un contorno de plasma.
- Inferencia en una sola pasada con latencia sub-milisegundo (0,2513 ms en x86_64 con 8 hilos; 0,2313 ms proyectados en HF Spaces).
- Equivariancia física incorporada mediante marco toroidal local rotado y salto analítico del eje del plasma.
- Ejecución en ONNX Runtime con precisión FP16 en disco y FP32 en cómputo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Exploración rápida de espacio de diseño en fusión: dado un contorno de plasma candidato, el modelo genera un coilset factible en menos de un milisegundo, lo que permite filtrar miles de contornos antes de lanzar optimizaciones costosas con DESC.
- Inicialización de optimizadores: usar la salida del modelo como punto de partida para optimizadores de coilsets basados en gradiente, reduciendo el número de iteraciones necesarias para converger.
- Evaluación de benchmarks CoilStellaration: ejecutar el modelo sobre filas de `val_test` y calcular factibilidad estricta y puntuación con `metrics_utils_v2` de DESC, tal como reporta la model card (0,6380 de factibilidad estricta y 0,8668 de puntuación media sobre 1.000 filas).
- Integración en HF Spaces: el modelo está pensado para el Space `coilstellaration-bench`, donde su latencia proyectada de 0,23 ms permite respuesta interactiva al usuario.
- Generación de datasets sintéticos: producir coilsets etiquetados para entrenar o validar modelos mayores de diseño de bobinas, aprovechando el bajo coste por inferencia.
- Prototipado en entornos con recursos limitados: al ocupar 3,61 MiB y ejecutarse en CPU con AVX-512, puede desplegarse en contenedores pequeños o portátiles sin GPU.

## Benchmarks y rendimiento

Verificación en `val_test` retenido con `metrics_utils_v2` oficial de DESC (`desc-opt==0.17.1`, 0 fallos), sobre 1.000 filas estratificadas proporcionalmente de la pista `fixed_shape`:

| Track (n) | Factibilidad estricta | Puntuación media | x86_64 8T | Proyección HF Spaces |
|---|---:|---:|---:|---:|
| `fixed_shape` (1.000) | 0,6380 | 0,8668 | 0,2513 ms | 0,2313 ms |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo ocupa 3,61 MiB en disco y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en cualquier GPU consumer e incluso en CPU: la model card reporta 0,2513 ms en x86_64 con 8 hilos y AVX-512.
- Opciones de despliegue: ONNX Runtime (formato nativo `model.onnx`); compatible con el Space `coilstellaration-bench` de Hugging Face.
- Latencia y throughput estimados: 0,2513 ms por inferencia en x86_64 8T; 0,2313 ms proyectados en HF Spaces.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo pertenece a una categoría muy específica (generadores de coilsets para stellarators en el benchmark CoilStellaration) y no se dispone de alternativas documentadas con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo soporta la pista `fixed_shape` con `NFP=3` y `Nc=5`; no se declara soporte para otras configuraciones.
- La factibilidad estricta reportada es 0,6380, lo que implica que aproximadamente un 36 % de las salidas no cumplen los criterios estrictos de factibilidad en `val_test`.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, razonamiento conversacional ni multilingües.
- La model card declara `no_eval_training`, pero la verificación se limita a 1.000 filas de `val_test`; no se reportan resultados en otros conjuntos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- No se documentan sesgos, riesgos de alucinación en el sentido habitual (no genera texto) ni limitaciones de idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-sp-fix-s-r1
- Space del benchmark CoilStellaration: https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset `proxima-fusion/coilstellaration`: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Dataset `proxima-fusion/constellaration`: https://huggingface.co/datasets/proxima-fusion/constellaration
- Paper CoilStellaration (Ewers et al.): https://arxiv.org/abs/2611.12689
- Paper ConStellaration (Cadena et al.): https://arxiv.org/abs/2506.19583
