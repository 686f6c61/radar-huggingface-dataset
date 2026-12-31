# ukint-vs/Inkling-2-Mini-Unbound-v3.1-ExpertQ6-MLX

## Resumen

Inkling-2-Mini-Unbound-v3.1-ExpertQ6-MLX es una conversión comunitaria del modelo Inkling-2-Mini en formato de adaptador para MLX, publicada por el usuario `ukint-vs`. Combina los adaptadores NoKeep v2.1 y Prime v3.1 de Inkling-2-Mini-Unbound sobre una base empaquetada de texto de 5,4 GB (`shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB`) y está pensada para ejecutarse en Apple Silicon con un runtime específico de acompañamiento.

El interés actual reside en que aplica cuantización selectiva Q6 solo a los factores privados de expertos de rango 32 de arquitectura mixture-of-experts, mientras que la atención y los factores compartidos permanecen en FP16, con el objetivo de reducir el uso de memoria en equipos Apple sin degradar la precisión. La variante está marcada como experimental y no funciona con `mlx-lm` estándar ni con cargadores PEFT genéricos.

No se trata de un modelo independiente: requiere descargar la base y un drafter DSpark por separado, e incluye un adaptador de texto (sin visión). Su publicación es muy reciente (31 de diciembre de 2026) y cuenta con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (adaptador sobre base empaquetada LookAtMyQuant; 24 capas físicas) |
| Parametros totales | No disponible (adaptador safetensors de 413.529.424 bytes; base de 5.377.344.309 bytes; drafter de 179.006.848 bytes; total 5.969.904.025 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | Al menos 65.536 tokens evaluados (prefill y tareas a 32.768 y 65.536 tokens) |
| Tipos de cuantizacion | Factores privados de expertos en Q6 (cuantización afín MLX, grupos de 32, desde FP32); atención y factores compartidos en FP16; base empaquetada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador MLX; no es un GGUF independiente) |

## Arquitectura y entrenamiento

El modelo es un adaptador MLX sobre una base mixta de expertos comprimida. Q6 se aplica exclusivamente a los factores privados de expertos de rango 32, cuantizados desde FP32 en grupos de 32 mediante cuantización afín de MLX. La atención y los factores compartidos permanecen en FP16 y los pesos base no se descomprimen. El cargador aplica 264 actualizaciones de atención y 72 actualizaciones de expertos distribuidas en 24 capas físicas.

El adaptador combina los adaptadores NoKeep v2.1 y Prime v3.1 de Inkling-2-Mini-Unbound sobre la base `LookAtMyQuant-5.4GB`. El repositorio no incluye pesos base originales, ficheros de entrenamiento ni pesos del drafter. La inferencia emplea un drafter DSpark experimental (decodificación especulativa), con un cabezal estocástico por defecto a temperatura 0.6 y modo de esfuerzo bajo; también puede desactivarse mediante `--head serial`. No se especifican el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO, aunque la referencia a NoKeep y a Thinking Machines Lab sugiere el origen del modelo preentrenado.

## Capacidades

- Generación de texto sobre la base Inkling-2-Mini; el adaptador no añade visión (excluida explícitamente en el recuento de memoria y en el alcance del repositorio).
- Razonamiento y tareas objetivas: en la evaluación preliminar resuelve 12/12 tareas objetivas con 0 agotamientos de presupuesto, tanto a 32.768 como a 65.536 tokens de entrada.
- Tareas documentales: resuelve 6/6 tareas de documento en las mismas condiciones.
- Contexto largo: soporta al menos 65.536 tokens de entrada en la evaluación registrada.
- Decodificación especulativa mediante drafter DSpark (opcional; desactivable con `--head serial`).
- Ejecución local en Apple Silicon mediante el runtime de acompañamiento y un servicio de chat opcional con oMLX.app 0.6.2.
- Soporte de tool calling, agentes, multilingüismo, capacidades matemáticas y de código: no disponible en la información proporcionada.

## Casos de uso

- Experimentación en Apple Silicon: el adaptador está diseñado específicamente para ejecutarse en equipos Mac con memoria unificada y un runtime propio, por lo que sirve para explorar cuantización selectiva Q6 sobre bases mixtas empaquetadas sin salir del ecosistema MLX.
- Evaluación de cuantización: los resultados preliminares muestran 0 diferencias frente a Q4, Q8 y v2.1 en las tareas evaluadas, lo que permite utilizarlo como punto de comparación controlado en experimentos de cuantización de expertos.
- Tareas de razonamiento con contexto largo: el modelo mantiene 12/12 tareas objetivas a 65.536 tokens de entrada, adecuado para análisis de documentos extensos en local cuando no se dispone de GPU.
- Procesamiento de documentos en local: resuelve 6/6 tareas documentales a 32.768 y 65.536 tokens, útil para resúmenes y extracción sobre documentos largos en equipos personales.
- Reproducción de conversiones comunitarias: el repositorio incluye un flujo de `build` reproducible con commits fijados, útil para quienes quieran auditar el proceso de conversión o generar variantes.
- Desarrollo de runtimes: al requerir un loader específico (no funciona con `mlx-lm` estándar ni PEFT), sirve como banco de pruebas para desarrollo de cargadores MLX personalizados y servicios de chat locales.

## Benchmarks y rendimiento

Evaluación preliminar en Apple M4 Max con 36 GB de memoria unificada, perfil `screen`, semilla 41, cabezal DSpark estocástico por defecto, temperatura 0.6, esfuerzo bajo y cachés FP16 nuevas.

| Metrica | 32.768 tokens de entrada | 65.536 tokens de entrada |
|---|---|---|
| Prefill mediano | 75,30 s | 167,68 s |
| Decode mediano | 19,94 tok/s | 17,57 tok/s |
| Tiempo total (solicitudes de 256 tokens) | 88,57 s | 184,08 s |
| Huella física pico muestreada | 18,55 GB | 24,51 GB |
| RSS | 7,51 GB | 7,50 GB |
| Swap del sistema | 0 de 3 pruebas | 1 de 3 pruebas |
| Tareas objetivas | 12/12, 0 agotamientos | 12/12, 0 agotamientos |
| Tareas documentales | 6/6, 0 agotamientos | 6/6, 0 agotamientos |

Comparaciones: frente a la versión oficial Q4, frente a Q8 y frente a v2.1, retiene 12/12 tareas objetivas y 6/6 documentales con diferencia +0,00 pp e intervalo emparejado al 95% de [+0,00; +0,00]. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: los picos medidos en Mac M4 Max con 36 GB fueron de 18,55 GB a 32.768 tokens y 24,51 GB a 65.536 tokens; el repositorio indica que esos recuentos excluyen entorno, housekeeping, visión y memoria del runtime.
- GPU: el runtime objetivo es Apple Silicon (no se contemplan CUDA ni GPU NVIDIA); no hay datos sobre rendimiento en otros equipos.
- Almacenamiento: al menos 5,97 GB para base, adaptador y drafter, más espacio adicional para configuración y cachés.
- Despliegue: solo con el runtime de acompañamiento `inkling-mini-unbound-mlx` y Python 3.12; opcionalmente oMLX.app 0.6.2 para un servicio de chat autenticado en loopback.
- No compatible con `mlx-lm` estándar, cargadores PEFT genéricos ni llama.cpp (el administrador indica que no es un GGUF independiente).
- Decode medido: 19,94 tok/s a 32.768 tokens y 17,57 tok/s a 65.536 tokens en el perfil indicado.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Contexto evaluado | Rendimiento en tareas evaluadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-ExpertQ6-MLX | Adaptador MLX safetensors | Q6 en factores privados de expertos; FP16 resto | 65.536 tokens | 12/12 objetivas, 6/6 documentales | Apache 2.0 | Repo público, 0 descargas |
| Inkling-2-Mini LookAtMyQuant (Q4 oficial) | Base empaquetada | Q4 | 65.536 tokens | 12/12, 6/6 (según informe del autor) | No disponible | Base pública de referencia |
| Inkling-2-Mini (Q8) | Base empaquetada | Q8 | 65.536 tokens | 12/12, 6/6 (según informe del autor) | No disponible | No disponible |
| Inkling-2-Mini NoKeep v2.1 (GGUF en llama.cpp) | GGUF | No disponible | 65.536 tokens | 12/12, 6/6 (según informe del autor) | No disponible | Referencia citada |

No se dispone de benchmarks públicos estándar para comparar con modelos fuera de la familia Inkling-2.

## Limitaciones y advertencias

- Experimental: la variante está marcada como `experimental` y los resultados del drafter DSpark son preliminares; conviene desactivarlo con `--head serial` si aparecen inestabilidades.
- No es un modelo autónomo: requiere la base `Inkling-2-Mini-LookAtMyQuant-5.4GB` y el drafter DSpark, que no están incluidos en el repositorio.
- Incompatibilidad de tooling: los cargadores genéricos (`mlx-lm`, PEFT) y los runtimes GGUF (llama.cpp) no funcionan con este formato; requiere el runtime específico con commits fijados y verificación de manifiesto SHA-256.
- Advertencia de seguridad del autor: la documentación cita la Model Acceptable Use Policy de Thinking Machines Lab, con restricciones sobre elusión, y NoKeep advierte de que el modelo puede seguir instrucciones dañinas; no debe desplegarse a usuarios finales sin salvaguardas independientes.
- Sesgos y alucinación: no hay datos publicados sobre sesgos o tasas de alucinación; el modelo está orientado a texto y no se ha evaluado en dominios fuera de tareas objetivas y documentales.
- Idiomas: no disponibles en la información proporcionada.
- Licencia Apache 2.0, pero heredada de una base con licencia no especificada en esta ficha; verificar términos upstream antes de uso comercial.
- Consumo de memoria elevado en contexto largo (más de 24 GB medidos a 65.536 tokens), con aparición de swap en una de las tres pruebas; equipos con menos de 32 GB de memoria unificada podrían no completar tareas de contexto máximo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ukint-vs/Inkling-2-Mini-Unbound-v3.1-ExpertQ6-MLX
- Base LookAtMyQuant: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB/tree/e7b7ac4edce2aeca0e22978df750a9fb17db3bab
- Drafter DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter/tree/42a8735f2079f0bf8a0258558f0c561b006f9fdf
- Adaptadores NoKeep: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/f523e1f2565057066aab4b9c3702e45588db1b40
- Runtime de acompañamiento: https://github.com/ukint-vs/inkling-mini-unbound-mlx/tree/c0caa1f325473a3fbf16484d068708e4769efac3
- Resultados preliminares: https://github.com/ukint-vs/inkling-mini-unbound-mlx/blob/c0caa1f325473a3fbf16484d068708e4769efac3/RESULTS.md
- Notas de versión: https://github.com/ukint-vs/inkling-mini-unbound-mlx/releases
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
