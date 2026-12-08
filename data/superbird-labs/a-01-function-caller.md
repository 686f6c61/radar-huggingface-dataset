# superbird-labs/a-01-function-caller

## Resumen

A-01 Function Caller es un adaptador LoRA publicado por superbird labs sobre el modelo base Qwen3.5-0.8B, un transformer híbrido de 0,8 mil millones de parámetros. Su misión concreta es convertir una petición en lenguaje natural procedente de un teléfono ("enciende la linterna y muéstrame la biblioteca en el mapa") en la secuencia exacta de llamadas a función, con todos los nombres y argumentos en orden. El modelo aborda un problema clásico de los "pequeños callers": ejecutar solo la primera de varias acciones solicitadas o descartar partes del argumento.

La relevancia actual reside en su orientación a despliegue on-device: con 0,8B de parámetros y cuantización adecuada cabe en un teléfono, eliminando el viaje al servidor en flujos de voz a intents. El entrenamiento se realizó con GRPO (20 pasos, una L40S, unos 60 minutos) sobre el dataset google/mobile-actions (8.693 peticiones de entrenamiento) y siete herramientas de teléfono.

El adaptador mejora el exact match del modelo base del 74,2% al 85,3% sobre las 961 peticiones del split de evaluación, con un fallo detectado: el paso 40 puntúa peor (83,8%), por lo que se publica el checkpoint del paso 20. Tanto los pesos como la receta y el prompt exacto son públicos bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (DA-24): 24 capas en ritmo 3:1, 18 gated DeltaNet + 6 de atención completa, ancho 1024 |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B); el adaptador LoRA añadido es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el base Qwen/Qwen3.5-0.8B) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida denominada DA-24 en la model card: 24 capas con un ritmo 3:1, donde 18 capas usan gated DeltaNet (memoria recurrente rápida) y 6 capas mantienen atención completa (la "mirada profunda"), con anchura de 1024. Sobre este base se entrena un adaptador LoRA de rango 16 mediante GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo. La receta: 32 peticiones × 8 rollouts por paso, respuestas de hasta 256 tokens, modo thinking desactivado y 20 pasos de entrenamiento en una única GPU L40S durante aproximadamente 60 minutos.

La recompensa es la regla de exact match de Google: cada nombre de función y cada argumento, en orden, o cero. No hay crédito parcial. El dataset es google/mobile-actions (cc-by-4.0), con 8.693 peticiones de entrenamiento y 961 de evaluación held-out. El entrenamiento se realizó con el motor open source surogate (Apache-2.0) y el kit completo (configuraciones, entorno, recompensa, walkthrough) es público. Un hallazgo relevante del autor: entrenar más no mejora; el paso 40 obtuvo 83,8% frente al 85,3% del paso 20.

## Capacidades

- Generación de llamadas a función (function calling) para siete herramientas de teléfono: `turn_on_flashlight`, `turn_off_flashlight`, `open_wifi_settings`, `create_calendar_event`, `show_map`, `send_email` y `create_contact`.
- Ejecución de comandos multi-paso: completa ambas mitades de peticiones del tipo "haz x y luego y", donde los callers pequeños suelen detenerse tras la primera acción.
- Preservación completa de argumentos: conserva modificadores de localización y detalles del query (por ejemplo, "in Brooklyn") que el base descartaba.
- Salida en formato de llamadas a función secuenciales, con nombres y argumentos en orden.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No se declaran capacidades de visión, audio, tool calling genérico fuera de las siete herramientas, ni modo thinking (se entrena y ejecuta con thinking desactivado).

## Casos de uso

- Capa de comandos de voz on-device: reconocimiento de voz a texto en el dispositivo y salida directa de llamadas a función, sin viaje al servidor. El tamaño de 0,8B lo hace viable en un teléfono.
- Domótica y app intents con herramientas propias: reentrenar el adaptador sobre una lista de funciones y unos miles de peticiones para adaptarlo a un catálogo de acciones específico.
- Comandos multi-paso que se completan: peticiones compuestas como "apaga el wifi y crea un evento en el calendario" que requieren ejecutar todas las acciones solicitadas, no solo la primera.
- Asistentes de mapas y localización: extracción de queries de mapa con modificadores de lugar completos, útil en apps de navegación y búsqueda de puntos de interés.
- Automatización de correo y contactos: generación de llamadas `send_email` y `create_contact` a partir de instrucciones en lenguaje natural para flujos de productividad móvil.
- Despliegue offline en entornos sin conectividad: el adaptador se ejecuta con `transformers` + `peft` o con `surogate serve`, permitiendo inferencia local en escenarios de privacidad o conectividad intermitente.
- Base para fine-tuning de callers especializados: al ser Apache-2.0 con receta pública, sirve como punto de partida para equipos que necesiten un caller pequeño y determinista sobre su propio conjunto de herramientas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo / checkpoint | Exact match (961 held-out) |
|---|---|
| Base Qwen3.5-0.8B | 74,2% |
| A-01 (paso 20, publicado) | 85,3% |
| Paso 40 (entrenamiento más largo) | 83,8% |

Comprobación externa con `transformers` + `peft` sobre las primeras 48 peticiones held-out: base 72,9% → 89,6% (8 corregidas, 0 rotas). Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución y una sola semilla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo base de 0,8B en bfloat16 se sitúa en torno a 1,6 GB de pesos más overhead de activaciones y KV cache (estimación orientativa, no declarada por el autor).
- GPU de entrenamiento: una única L40S, ~60 minutos para 20 pasos de GRPO.
- GPU recomendadas para inferencia: cualquier GPU consumer moderna con suficiente VRAM para el base en bfloat16 o cuantizado; cabe en GPUs de gama media y en telefonos con cuantización agresiva (según el autor, "small enough for a phone").
- Opciones de despliegue: `transformers` + `peft` (cargando el base y el adaptador), o `surogate serve Qwen/Qwen3.5-0.8B` con el adaptador cargado en runtime. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A-01 Function Caller | 0,8B (base) + LoRA r16 | no disponible | 85,3% exact match en mobile-actions | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | 74,2% exact match en mobile-actions | Apache-2.0 | Hugging Face |
| l-01-document-extractor (misma flota) | base no especificado | no disponible | 87,8% en su tarea | no disponible | Hugging Face |
| l-02-policy-guard (misma flota) | base no especificado | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de terceros para establecer comparaciones con callers pequeños de otros autores.

## Limitaciones y advertencias

- Cobertura de herramientas limitada: solo las siete del dataset. Una herramienta nueva requiere filas nuevas de entrenamiento.
- Fechas relativas: las fechas se interpretan respecto a la fecha fija del system prompt del dataset (2024-09-15T17:35:19, domingo). En producción hay que mantener ese formato y coherencia temporal.
- Exact match estricto: una palabra extra en un argumento cuenta como error, lo que puede penalizar variaciones legítimas en la salida.
- Evaluación limitada: una sola ejecución, una sola semilla; el autor no reporta intervalos de confianza ni repeticiones.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado.
- Sesgos: no se documentan sesgos específicos, pero al entrenar sobre google/mobile-actions hereda la distribución y posibles sesgos del dataset.
- Riesgo de alucinación: el modelo puede generar nombres de función o argumentos no presentes en el catálogo; conviene validar la salida contra el esquema de herramientas antes de ejecutarla.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Prompt sensible: los modelos pequeños son "quisquillosos"; hay que usar el system prompt exacto y pasar las herramientas con `tools=` en el chat template, con thinking desactivado.

## Enlaces

- Hugging Face: https://huggingface.co/superbird-labs/a-01-function-caller
- Demos (real runs): https://huggingface.co/spaces/cetusian/model-hangar
- Documentación y receta: https://docs.superbirdlabs.com/models/a-01/
- Ejecución offline: https://docs.superbirdlabs.com/models/a-01/#run-it
- Catálogo de modelos: https://superbirdlabs.com/units
- Modelos personalizados: https://superbirdlabs.com/business
- Dataset: https://huggingface.co/datasets/google/mobile-actions
- Motor surogate: https://github.com/invergent-ai/surogate
- Kit de ejemplo (phone): https://docs.surogate.ai/engine/examples/kits/phone/
- Publicación alternativa: https://huggingface.co/cetusian/mantix-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Unidad relacionada l-01: https://huggingface.co/superbird-labs/l-01-document-extractor
- Unidad relacionada l-02: https://huggingface.co/superbird-labs/l-02-policy-guard
