# PratikBuilds/cadforge-ministral-3-8b-v3-soup85

## Resumen

CADForge-8B es un ajuste fino (post-entrenamiento) del modelo Ministral 3 8B Instruct de Mistral AI, desarrollado por PratikBuilds para la White Circle Halo Competition. El modelo está especializado en la generación de código CadQuery, una librería de Python para modelado paramétrico de piezas mecánicas en 3D, a partir de especificaciones técnicas redactadas en lenguaje natural. Resuelve el problema de traducir requisitos de ingeniería mecánica (cotas, tolerancias, operaciones de mecanizado) en código ejecutable que produzca geometría válida.

El entrenamiento combinó supervisión fina (SFT) con Halo 1.3.0 y entrenamiento de preferencias verificado geométricamente, seguido de una interpolación de pesos entre el modelo ajustado y el base. La versión publicada es el checkpoint congelado seleccionado antes de que la tercera ronda de preferencias no superase su umbral de promoción. Los resultados son modestos pero medibles: 25,9% de éxito en 108 pruebas retenidas frente al 3,7% del modelo base con el mismo presupuesto de candidatos y reparaciones.

Con 8.918 millones de parámetros y licencia Apache 2.0, es un modelo de tamaño medio orientado a un nicho muy concreto (CAD programático) más que a un uso generalista. Su relevancia radica en demostrar que el ajuste fino dirigido sobre un modelo instruct de 8B puede multiplicar por siete la tasa de éxito en una tarea de dominio específico, aunque el rendimiento absoluto siga siendo bajo para producción sin verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 3, tag `mistral3`) |
| Parametros totales | 8.918.026.240 (8,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16 por el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Ministral 3 8B Instruct (Mistral AI), con atención de tipo Mistral 3 y sin componentes MoE. El ajuste se realizó en tres fases: supervisión fina supervisada con Halo 1.3.0 sobre pares especificación-código CadQuery, entrenamiento de preferencias con verificación geométrica (las respuestas se puntúan ejecutando el código generado contra un verificador de geometría aislado) e interpolación final de pesos entre el checkpoint ajustado y el modelo base para mitigar el olvido catastrófico.

La innovación técnica principal es el bucle de preferencias guiado por verificación geométrica: en lugar de un revisor humano o un modelo juez, el reward se obtiene ejecutando el código CadQuery en un entorno aislado y comprobando si la geometría resultante cumple la especificación (dimensiones, encajes, operaciones). La tercera ronda de preferencias no superó su puerta de promoción, por lo que se publica el checkpoint anterior congelado. No se detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de código CadQuery a partir de especificaciones de piezas mecánicas en lenguaje natural.
- Razonamiento sobre operaciones de modelado paramétrico: extrusiones, revoluciones, taladros, chaflanes, redondeos y ensamblajes simples.
- Generación de texto y conversación general, heredada del modelo base Ministral 3 8B Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en este ajuste).
- Capacidad de reparación iterativa de código dentro de un bucle de verificación (el pipeline medido usa hasta cuatro candidatos y presupuesto de reparación).
- Capacidades multilingües: no verificadas en este ajuste; se desconoce el comportamiento fuera del inglés técnico.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Generación asistida de piezas paramétricas: el modelo produce scripts CadQuery a partir de una descripción textual de la pieza (diámetros, longitudes, taladros), que el ingeniero revisa y ejecuta en su CAD. Adecuado como borrador inicial, no como salida final.
- Prototipado rápido en entornos de diseño mecánico: integrado en un pipeline que ejecuta el código, valida la geometría con un verificador y presenta al usuario solo las variantes que pasan las comprobaciones.
- Automatización de bibliotecas de componentes: generar scripts reutilizables para familias de tornillos, bridas o soportes a partir de una tabla de cotas.
- Docencia y formación en CAD programático: el modelo sirve como generador de ejemplos de código CadQuery comentados para material didáctico, siempre con revisión humana.
- Bucle de reparación automática: usar el modelo dentro de un agente que ejecuta el código, captura el error del verificador geométrico y regenera la pieza, aprovechando el presupuesto de cuatro candidatos documentado.
- Investigación en ajuste fino de dominio: referencia reproducible de cómo el SFT más preferencias verificadas por ejecución mejoran una tarea de código estructurado sobre un modelo instruct de 8B.
- Generación de variantes de diseño: producir múltiples scripts candidatos para una misma especificación y seleccionar el que mejor puntúe en el verificador.

## Benchmarks y rendimiento

| Metrica | CADForge-8B | Ministral 3 8B Instruct (base) |
|---|---|---|
| Pruebas retenidas superadas (4 candidatos + reparación) | 28/108 (25,9%) | 4/108 (3,7%) |
| Pruebas retenidas superadas (1 candidato) | 12,0% | 0,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son las únicas reportadas por el autor y corresponden a un conjunto propio de 108 pruebas de especificación y encaje geométrico.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de KV cache; en la práctica, 20-24 GB.
- Cuantización a 8 bits: unos 9-10 GB de VRAM; a 4 bits: unos 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto moderado; en RTX 3090 (24 GB) y en GPUs de 12-16 GB con cuantización a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como transformers con safetensors.
- Latencia y throughput: no disponibles. Al ser un modelo denso de 8,9B, el throughput en una A100 con vLLM debería situarse en el rango típico de modelos de este tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| CADForge-8B | 8,9B | no disponible | CadQuery / CAD programático | Apache 2.0 |
| Ministral 3 8B Instruct (base) | 8,9B | no disponible | Uso general, instruct | Apache 2.0 |
| Mistral 7B Instruct | 7,2B | 32k (versión estándar) | Uso general, instruct | Apache 2.0 |
| Qwen2.5-Coder 7B | 7,6B | 128k | Generación de código general | Apache 2.0 |

La comparación directa con alternativas de CAD programático no está disponible: no se conocen modelos públicos equivalentes especializados en CadQuery con métricas comparables. Frente a modelos de código general como Qwen2.5-Coder, CADForge-8B está más especializado pero con una tasa de éxito absoluta baja (25,9%) y sin datos de rendimiento en tareas generales.

## Limitaciones y advertencias

- Tasa de éxito limitada: el 74,1% de las pruebas retenidas fallaron incluso con cuatro candidatos y reparación; la geometría generada requiere verificación obligatoria antes de cualquier uso.
- El propio autor advierte que la mayoría de tareas retenidas fallan y que la salida debe validarse con un verificador geométrico aislado.
- Riesgo de alucinación en cotas y operaciones: el modelo puede generar código sintácticamente válido que produzca geometría incorrecta o no ejecutable.
- La tercera ronda de preferencias no superó su puerta de promoción, lo que sugiere que el ajuste no alcanzó la calidad prevista.
- Idiomas soportados no documentados; el comportamiento fuera del inglés técnico es incierto.
- Longitud de contexto no especificada en la información disponible.
- Sesgos conocidos: no documentados; hereda los del modelo base Ministral 3 8B Instruct.
- Licencia Apache 2.0 permite uso comercial, pero la baja fiabilidad hace imprescindible el filtrado humano o automático en producción.
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PratikBuilds/cadforge-ministral-3-8b-v3-soup85
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- CadQuery (librería objetivo): https://cadquery.readthedocs.io/
- White Circle Halo Competition: no disponible (sin URL en la información proporcionada)
- Paper o blog técnico del ajuste: no disponible
