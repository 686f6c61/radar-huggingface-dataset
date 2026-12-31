# shashankx86/Qwen4-35B-A3B-EXL3-v3-24GB-FORECASTER

## Resumen

Qwen4-35B-A3B-EXL3-v3-24GB-FORECASTER es un predictor auxiliar de enrutamiento de expertos, no un modelo de lenguaje en si mismo. Lo publica el usuario shashankx86 para el motor de inferencia xxq y sirve especificamente al modelo Qwen4-35B-A3B, un MoE de 35.000 millones de parametros totales y 3.000 millones activos con arquitectura de 40 capas y 256 expertos por capa (top-8). El artefacto predice que expertos se usaran en las siguientes 64 pasos de decodificacion.

La pieza pesa 7,75 MiB en formato XXQF1 v3 (FP32 plano con checksum SHA-256 embebido) y su funcion es alimentar las politicas de admision, expulsion y colocacion de cache en VRAM y RAM de xxq. Es relevante porque permite planificar el movimiento de expertos antes de que se necesiten sin alterar el comportamiento del modelo: los pesos, el enrutamiento y las salidas generadas son identicos bit a bit con o sin el predictor.

La versión recomendada y validada es EXL3-v3-24GB, el checkpoint cuyas trazas se usaron para el entrenamiento. Con otras cuantizaciones soportadas por xxq (GGUF o EXL3 v3) la carga es compatible, pero el autor no garantiza la precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de uso de expertos sobre MoE; red sin detalhar en formato XXQF1 v3 |
| Parametros totales | No disponible (artefacto de 7,75 MiB en FP32, 8.126.553 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica; ventana de prediccion de hasta 64 pasos de decodificacion |
| Tipos de cuantizacion | FP32 plano; compatible en carga con GGUF y EXL3 v3 de Qwen4-35B-A3B, validado solo en EXL3-v3-24GB |
| Idiomas soportados | No disponible (no genera texto; independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | XXQF1 v3 (.xxqf1), checksum SHA-256 embebido |

## Arquitectura y entrenamiento

El artefacto opera sobre la traza de enrutamiento de Qwen4-35B-A3B: 40 capas, 256 expertos por capa, tamano oculto 2048 y seleccion top-8. Predice el uso por capa y experto en cuatro horizontes independientes (1, 2-4, 5-16 y 17-64 tokens) y combina los scores con pesos por defecto de 1,0 / 0,25 / 0,05 / 0,0. Solo acepta formas de tensor coherentes con el modelo objetivo y rechaza cualquier otra configuracion.

Se entrena con `xxq-forecast` sobre trazas de enrutamiento y estados ocultos de la variante EXL3-v3, tomadas del subconjunto EXL3-v3 del dataset publico de trazas de Qwen4-35B-A3B-GSQ-RCO-FORECASTER-DATASET. Los scores de salida no intervienen en el calculo del modelo principal: unicamente guian admision, expulsion y colocacion de cache en VRAM/RAM de xxq, con una politica por defecto de margen de admision 0,05, presupuesto de intercambio 24 y umbral de intercambio 0,015. En CPU el coste es de unos 3,5 ms por ventana con una implementacion AVX2 en segundo plano.

## Capacidades

- Prediccion de uso de expertos por capa para los siguientes 64 pasos de decodificacion.
- Soporte de cuatro horizontes temporales configurables mediante pesos de score.
- Integracion como modulo de planificacion de cache en xxq: admision, expulsion y colocacion en VRAM y RAM.
- Garantia de salida bit-identica: no modifica pesos, enrutamiento ni texto generado.
- Compatibilidad de carga con cuantizaciones GGUF y EXL3 v3 de Qwen4-35B-A3B; validacion completa solo en EXL3-v3-24GB.
- Coste de computo reducido en CPU (aprox. 3,5 ms por ventana con AVX2 en segundo plano).
- No dispone de generacion de texto, tool calling, capacidades de agente ni multimodalidad propias.

## Casos de uso

- Servicio de inferencia MoE con memoria de 24 GB: el predictor identifica los expertos que se usaran en los proximos 64 tokens y permite precargar en VRAM los mas probables antes de que el router los pida, reduciendo fallos de cache en GPUs de 24 GB.
- Despliegue en configuracion offload CPU/RAM con xxq: con el presupuesto de intercambio por defecto de 24 y el umbral de 0,015, el planificador mueve expertos de RAM a VRAM antes de que la capa los solicite en lugar de hacerlo tras el fallo.
- Ajuste de capacidad de servidor: los scores por horizonte permiten dimensionar cuanta VRAM dedicar a cache de expertos frente a memoria de trabajo, ya que se conoce la captura futura estimada (FC@512 y FC@1024).
- Evaluacion de la politica de colocacion: el predictor se puede activar o desactivar y comparar latencia y tasa de fallos de cache sin riesgo de cambiar las salidas, gracias a la equivalencia bit a bit.
- Integracion en pipelines propios con xxq: usando `xxq serve --model ... --forecaster ...` se añade la planificacion predictiva a un despliegue existente sin modificar el resto de la pila.
- Validacion de precision por cuantizacion: si se sirve Qwen4-35B-A3B con GGUF, el predictor carga igualmente y sirve como base para validar o reentrenar el artefacto sobre las trazas de esa cuantizacion concreta.

## Benchmarks y rendimiento

Validacion en 16 prompts retenidos de EXL3-v3-24GB:

| Horizonte | BCE | AUC |
|---|---:|---:|
| +1 token | 0,08303 | 0,94809 |
| +2-4 tokens | 0,10054 | 0,91577 |
| +5-16 tokens | 0,11086 | 0,89204 |
| +17-64 tokens | 0,11860 | 0,88030 |

Metricas agregadas de la validacion retenida:

| Metrica | Valor |
|---|---:|
| BCE ponderado | 0,101067 |
| R1 Top-8 | 0,499812 |
| Top-16 | 0,688801 |
| Future-capture@512 | 0,523584 |
| Future-capture@1024 | 0,697349 |
| Pearson | 0,76347 |

Test a ciegas triple (8 prompts): BCE ponderado 0,100805; Top-8 0,504226; Top-16 0,687610; FC@512 0,526562; FC@1024 0,692995.

No hay comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- El artefacto pesa 7,75 MiB en FP32 y su inferencia se ejecuta en CPU con AVX2 a unos 3,5 ms por ventana, por lo que no exige VRAM propia.
- Requiere, ademas, el modelo Qwen4-35B-A3B servido por xxq: la cuantizacion de referencia es EXL3-v3-24GB, pensada para GPUs de 24 GB de VRAM. No se proporcionan estimaciones de VRAM para otras cuantizaciones.
- GPUs concretas recomendadas no disponibles en la documentacion; el constraint implicito es la cuantizacion EXL3-v3-24GB, compatible con tarjetas de 24 GB.
- Despliegue mediante xxq: `xxq serve --model <ruta> --forecaster <ruta al .xxqf1>`. Requiere soporte de XXQF1 v3 en xxq. Opciones para otros motores (vLLM, llama.cpp, Ollama, TGI) no disponibles; el artefacto depende de xxq.
- Latencia y throughput del modelo principal no disponibles; el coste del predictor es de aprox. 3,5 ms por ventana en CPU.

## Comparativa con modelos similares

No hay artefactos directamente comparables en la informacion disponible. El autor menciona un modelo separado entrenado con datos ampliados:

| Artefacto | Formato | Datos de entrenamiento | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-v3-24GB-FORECASTER | XXQF1 v3 | Subconjunto EXL3-v3 del dataset de trazas | MIT | 7,75 MiB; validado en EXL3-v3-24GB |
| Qwen4-35B-A3B-GSQ-RCO-FORECASTER | No disponible | Dataset ampliado (GSQ-RCO) | No disponible | Modelo separado, no detallado |

## Limitaciones y advertencias

- La precision solo esta garantizada en la cuantizacion EXL3-v3-24GB. Con GGUF u otras variantes EXL3 v3 la carga funciona, pero el autor desaconseja asumir el mismo rendimiento sin validar o reentrenar.
- Rechaza cualquier forma de tensor que no coincida con Qwen4-35B-A3B (40 capas, 256 expertos, hidden 2048, top-8); no es portable a otros MoE.
- Solo funciona dentro de xxq y con soporte de XXQF1 v3; no hay integracion documentada con otros motores.
- Los horizontes largos (17-64 tokens) tienen la precision mas baja del conjunto (AUC 0,88030) y ademas reciben peso 0,0 en la configuracion por defecto.
- El valor Top-8 de aprox. 0,50 implica que, de media, solo la mitad de los expertos mas probables coinciden con el top-8 real del router; la planificacion debe tolerar predicciones parciales.
- La validacion se hizo con conjuntos pequeños (16 prompts retenidos, 8 en el test a ciegas), por lo que la variabilidad estadistica de las metricas es alta.
- La licencia MIT del artefacto es independiente de la licencia del modelo objetivo Qwen4-35B-A3B (Apache-2.0 segun la model card); el proyecto no esta afiliado al equipo Qwen.
- El repositorio no indica idiomas ni descripcion de arquitectura interna de la red predictora.

## Enlaces

- Hugging Face: https://huggingface.co/shashankx86/Qwen4-35B-A3B-EXL3-v3-24GB-FORECASTER
- Repositorio xxq: https://github.com/xxq-dev/xxq
- Herramienta de entrenamiento xxq-forecast: https://github.com/xxq-dev/xxq-forecast
- Dataset de trazas: https://huggingface.co/datasets/shashankx86/Qwen4-35B-A3B-GSQ-RCO-FORECASTER-DATASET
- Modelo GSQ-RCO separado: https://huggingface.co/shashankx86/Qwen4-35B-A3B-Qwen4-35B-A3B-GSQ-RCO-FORECASTER
