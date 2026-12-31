# victorqueiroz/chemi-gaba

## Resumen

Chemi GABA es un simulador en C++23 de una única liberación de GABA en una hendidura sináptica modelada, que predice la trayectoria de conductancia bajo voltage clamp. Lo desarrolla victorqueiroz como proyecto de investigación independiente y se distribuye en Hugging Face como espacio de modelo con código fuente en lugar de pesos neuronales. No es una red neuronal, no contiene tensores entrenados y no es un predictor clínico: es un modelo mecanístico de cinco estados con competición entre dos fenotipos de receptor por el mismo pool molecular.

La relevancia del artefacto es su reproducibilidad: el repositorio incluye configuración, código de modulación de tasas, pruebas nativas y scripts de transferencia que regeneran curvas de predicción sin usar registros experimentales. El modelo se calibró con resúmenes publicados de corrientes miniatura humanas en condiciones de cloruro intracelular alto y se compara, únicamente como evaluación, contra grabaciones pareadas de corrientes inhibitorias evocadas. Los ficheros no incluyen binarios ejecutables, datos de pacientes ni imágenes.

El contexto técnico es limitado y especializado: simulación estocástica de un evento de 16 ms con 3.000 moléculas, 112 receptores y salida en float32 a intervalos de 5 µs (3.201 muestras). El proyecto no proporciona pipeline declarado, licencia explícita ni resultados de benchmarks de modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo mecanístico estocástico en C++23 (simulador de hendidura sináptica), no es una red neuronal |
| Parametros totales | No aplica: sin tensores entrenados. Configuración nominal: 3.000 moléculas y 112 receptores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica. Ventana temporal simulada de 16 ms con paso de tiempo de 5 µs |
| Tipos de cuantizacion | No aplica (no hay pesos) |
| Idiomas soportados | Inglés (código, documentación y salida numérica) |
| Licencia | No disponible |
| Formato de pesos | No disponible (código C++ fuente, configuración JSON y dependencias de Python; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El simulador implementa un esquema de "mixed" para benchmark y "subtypes" para grafos detallados de inspiración recombinante. La configuración nominal usa 3.000 moléculas, 112 receptores, tasa de disociación rápida de 2,5 ms⁻¹ y constante de tiempo del filtro de observación de 2,25 ms. El modelo de cinco estados se calibra con resúmenes publicados de corrientes miniatura humanas en condiciones de cloruro alto. Los dos fenotipos compiten por el mismo pool: el fenotipo lento usa 28/99 de la tasa de disociación rápida, inspirado en Dixon et al., y una fracción lenta del 25 % como suposición declarada, no como medición de subtipos humanos.

La modulación por cloruro aplica una interpolación acotada que acelera todas las transiciones no asociativas a cloruro bajo, saturando por debajo de 10 mM y siendo neutra a partir de 130 mM. Los protocolos de transferencia (`legacy`, `clock`, `mixture`, `both`, `half`, `slow`) usan semillas 401-464 o 401-424 según el caso, con filtro efectivo de medida previo a suavizado gaussiano (σ = 0,15 ms). No hay entrenamiento por descenso de gradiente ni RLHF. La comparación con corrientes evocadas evalúa solo la caída temprana normalizada al pico y no establece amplitud absoluta, composición de subtipos ni mecanismo humano causal de cloruro.

## Capacidades

- Simulación estocástica de una única liberación de GABA en una hendidura sináptica modelada con salida de conductancia en nS a 5 µs.
- Predicción de trayectorias de conductancia bajo voltage clamp con voltaje de mantenimiento configurable (por ejemplo, -55 mV).
- Modulación opcional de tasas de transición por cloruro intracelular (activado/desactivado mediante parámetro 0/1).
- Dos esquemas de simulación: "mixed" para benchmark y "subtypes" para grafos detallados inspirados en datos recombinantes.
- Generación de curvas de transferencia normalizadas, muestreadas desde el pico hasta 6 ms después con espaciado de 0,1 ms, incluyendo tiempo de subida 10-90 %.
- Pruebas nativas automáticas de unión, conductancia, escalado de tasas y washout (sin validación biológica).
- Reproducción offline mediante Python 3.13 y script `tools/ephys/transfer.py`, con salida JSON comparable.
- No soporta tool calling, agentes, visión, audio, razonamiento multilingüe ni generación de texto.

## Casos de uso

- Validación de modelos de neurofisiología: ejecutar `chemi_event` con distintos recuentos de receptores y fracciones lentas para estudiar cómo cambia la caída de conductancia normalizada y compararla con resúmenes publicados de corrientes miniatura.
- Evaluación frente a datos públicos: usar las semillas 401-464 y los protocolos de `transfer.py` para regenerar predicciones y contrastarlas con el benchmark de corrientes evocadas en Hugging Face, sin usar las grabaciones para ajustar parámetros.
- Docencia sobre cinética de receptores: modificar el número de moléculas, la duración o el cloruro intracelular para mostrar el efecto de la tasa de disociación rápida (2,5 ms⁻¹) y de la fracción lenta del 25 % en una hendidura sintética.
- Análisis de sensibilidad a semillas: repetir eventos con el mismo protocolo y distintas semillas (401-424 o 401-464) para cuantificar la variabilidad estocástica de las trayectorias de conductancia.
- Integración en pipelines científicos reproducibles: compilar con CMake ≥3.24 y Clang con C++23 en Linux little-endian, ejecutar `ctest` y guardar `event.f32` como artefacto de trazabilidad junto a `SHA256SUMS`.
- Estudio comparativo de esquemas: alternar entre `mixed` y `subtypes` para observar diferencias entre el benchmark y los grafos detallados inspirados en datos recombinantes de rata.
- Pruebas de ingeniería de simulación: validar binding, conductancia, escalado de tasas y washout mediante las pruebas nativas antes de modificar la configuración `science/quantal.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia un benchmark independiente de corrientes evocadas (Chemi evoked-current benchmark) y compara solo la caída temprana normalizada al pico; los errores medidos y la sensibilidad a semillas deben consultarse en dicho benchmark.

## Requisitos de hardware

- Sin GPU: la ejecución nativa del simulador y sus pruebas no requiere GPU ni Python.
- CPU: Linux sobre CPU little-endian; compilador Clang con soporte C++23 y CMake ≥3.24.
- Memoria y cómputo: no se publican requisitos de VRAM ni de RAM porque no hay inferencia sobre pesos. La salida del evento de ejemplo son 3.201 muestras float32 (16 ms a 5 µs).
- Reproducción opcional: Python 3.13 en entorno virtual aislado con `requirements.txt`; la transferencia permite `CHEMI_JOBS=4`.
- Despliegue: compilación nativa con CMake (`RelWithDebInfo`) y `ctest`; no procede vLLM, llama.cpp, Ollama ni TGI al no existir pesos GGUF ni safetensors.
- Latencia y throughput: no disponibles. La documentación advierte de que semillas fijas no garantizan redondeo idéntico entre plataformas.

## Comparativa con modelos similares

| Sistema | Tipo | Parámetros o escala | Contexto o ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chemi GABA | Simulador mecanístico estocástico en C++23 | 3.000 moléculas, 112 receptores (configuración nominal) | Evento de 16 ms, paso de 5 µs | No disponible | Repositorio en Hugging Face |
| Modelos LLM de Hugging Face | Red neuronal generativa | Miles de millones de parámetros | Miles o cientos de miles de tokens | Variable | Pesos safetensors o GGUF |
| Simuladores sinápticos genéricos | Numéricos o estocásticos | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No hay modelos comparables de la misma categoría descritos en la información proporcionada. Chemi GABA no compite con modelos de lenguaje: es un simulador mecanístico sin pesos entrenados.

## Limitaciones y advertencias

- No es una red neuronal ni un predictor clínico; sus corrientes simuladas son salidas de modelo, no registros de personas.
- La fracción lenta del 25 % es una suposición declarada, no una medición de subtipos humanos.
- La modulación por cloruro usa una interpolación acotada inspirada en datos recombinantes de rata; no establece un mecanismo humano causal.
- La comparación con corrientes evocadas evalúa solo la caída temprana normalizada al pico; las respuestas evocadas pueden incluir múltiples sitios de liberación, jitter y artefactos de registro.
- No se establecen amplitud absoluta, respuesta individual, composición de subtipos ni validez biológica; las pruebas nativas verifican binding, conductancia, escalado de tasas y washout, no biología.
- Licencia del código del simulador no disponible. Los términos de datos de origen tienen condiciones propias: los datos de Allen Institute permiten uso no comercial bajo su política de citación y exigen permiso escrito para redistribución comercial de su contenido o mejoras; los datos de Wilbers (DataverseNL) son CC0 1.0.
- La atribución de geometría y limitaciones (coeficientes derivados de H01 y coordenadas de unión de PDB 9CRS) aplica a esos datos de origen, no como licencia general del código.
- Requisitos de plataforma estrictos: Linux, CPU little-endian, Clang con C++23 y CMake ≥3.24; sin binarios ejecutables incluidos.
- Semillas fijas no garantizan redondeo idéntico entre plataformas.
- Salida en crudo: float32 de conductancia en nS a intervalos de 5 µs, incluyendo ceros; no es corriente filtrada en pA.

## Enlaces

- Hugging Face: https://huggingface.co/victorqueiroz/chemi-gaba
- Benchmark de corrientes evocadas: https://huggingface.co/datasets/victorqueiroz/chemi-gaba-evoked
- Martinello et al. (resúmenes de corrientes miniatura humanas): https://doi.org/10.1111/epi.13991
- Dixon et al.: https://pmc.ncbi.nlm.nih.gov/articles/PMC3937617/
- Moroni et al.: https://pmc.ncbi.nlm.nih.gov/articles/PMC3204932/
- Allen Institute – Synaptic Physiology (Registry of Open Data on AWS): https://registry.opendata.aws/allen-synphys/
- Synaptic Physiology project: https://brain-map.org/our-research/connectivity/synaptic-physiology
- Metadatos de la release 2.1: https://allen-synphys.s3-us-west-2.amazonaws.com/synphys_r2.1_small.sqlite
- Campagnola et al., Science (2022): https://doi.org/10.1126/science.abj5861
- Términos de uso de Allen Institute: https://alleninstitute.org/legal/terms-of-use
- Política de citación de Allen Institute: https://alleninstitute.org/legal/citation-policy
- Wilbers (2023), DataverseNL: https://doi.org/10.34894/TONOHA
- Metadatos del archivo de Wilbers: https://dataverse.nl/api/datasets/:persistentId?persistentId=doi:10.34894/TONOHA
- CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
- Wilbers et al., Science Advances (2023): https://pmc.ncbi.nlm.nih.gov/articles/
