# roe-ai/kyb-decision-9b

## Resumen

`roe-ai/kyb-decision-9b` es un modelo de pesos abiertos de 9.000 millones de parametros, publicado por Roe AI, especializado en responder preguntas de onboarding KYB (know-your-business) sobre empresas. No genera texto libre: recibe un expediente de caso y una pregunta con opciones codificadas y devuelve la respuesta leyendo los logits de los codigos de opcion en la ultima posicion. Un codigo de politica fijo combina las respuestas en una decision (aprobar, revisar o rechazar) con una puntuacion de riesgo.

El modelo es un fine-tune mediante LoRA (rango 16, fusionado en los pesos) de `Kingsoft-Office/wps-decision-1` v1.1, que a su vez deriva de `vllm-sr/d3-flash` y de `Qwen/Qwen3.5-9B`, todos con licencia Apache-2.0. Se entreno con 276 casos etiquetados del split de validacion de KYB-Bench, el unico dato etiquetado que el benchmark permite para entrenamiento.

Su relevancia radica en que ofrece un formato de decision determinista y evaluable (18 pases hacia delante por caso, sin generacion de texto) que alcanza 0,927 PR-AUC en validacion cruzada de 5 pliegues sobre el split de validacion de KYB-Bench, frente a 0,847 del modelo base sin ajuste. La cifra no ha sido evaluada en el conjunto de test oculto del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (capas de atencion completa bidireccional en bloques de estado y pregunta, capas Gated DeltaNet causales) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint `Qwen3_5ForCausalLM`, solo texto, sin encoder de vision) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de `wps-decision-1`, un transformer hibrido basado en Qwen3.5 con ocho capas de atencion completa que leen el bloque de estado en ambas direcciones y permiten que el bloque de pregunta vea tanto el estado como a si mismo de forma bidireccional; las capas Gated DeltaNet permanecen causales. El checkpoint descarta el encoder de vision del modelo base y se guarda como un `Qwen3_5ForCausalLM` estandar. El script `inference.py` reproduce ese patron de atencion sobre transformers estandar.

El entrenamiento consistio en un LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales (43 millones de parametros entrenables, sin dropout), fusionado despues en los pesos. Se uso el split de validacion de KYB-Bench: 276 casos etiquetados que generaron 3.483 filas (una por pregunta resuelta por la clave de respuestas). Las filas de la pregunta sobre empresa fantasma, shell o front se repitieron cuatro veces porque solo 38 casos corresponden a empresas reales cerradas posteriormente por la Insolvency Service y era la pregunta mas debil. La perdida fue entropia cruzada sobre el codigo de respuesta en la ultima posicion, con AdamW, tasa de aprendizaje 1e-4, 50 pasos de calentamiento seguidos de coseno, 2 epocas, lotes de hasta 8.192 tokens y semilla 42. El coste computacional fue de unos 50 minutos en una H100.

## Capacidades

- Clasificacion de decisiones KYB: responde 18 preguntas fijas por caso (16 de si/no y 2 de opcion multiple: industria de politica entre 30 opciones y actividad regulada).
- Formato de decision sin generacion de texto: la respuesta es el softmax sobre los logits de los codigos de opcion en la ultima posicion.
- Combinacion con codigo de politica fijo de KYB-Bench para producir decision (approve, review, decline) y puntuacion de riesgo P(should not onboard).
- Evaluacion de senales de riesgo: propietarios ausentes del registro de titularidad real, directores coincidentes con listas de sanciones, empresas fantasma o shell.
- Procesamiento por lotes de ficheros de casos en formato JSONL mediante `inference.py`.
- Capacidad multilingue: no disponible; solo ingles.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Onboarding automatizado de comercios para proveedores de pagos: el modelo responde las 18 preguntas de KYB-Bench sobre cada solicitud y el codigo de politica convierte las respuestas en una decision y una puntuacion de riesgo, reduciendo la revision manual a los casos marcados como review.
- Triaje de solicitudes de cuentas de pago: al coste de 18 pases hacia delante por caso y sin generacion de texto, permite puntuar lotes completos de solicitudes y priorizar las de mayor riesgo antes de la revision humana.
- Deteccion de empresas fantasma o shell: la pregunta especifica sobre fake, shell o front company fue reforzada con repeticion x4 durante el entrenamiento, lo que la hace util como senal temprana en pipelines de cumplimiento.
- Monitorizacion de directores y propietarios frente a sanciones: las preguntas sobre coincidencias con listas de sanciones y propietarios ausentes del registro de titularidad real permiten generar alertas estructuradas por caso.
- Clasificacion de actividad regulada e industria de politica: las dos preguntas de opcion multiple (30 industrias y actividad regulada) alimentan reglas de politica especificas por jurisdiccion o tipo de negocio.
- Evaluacion comparativa de sistemas de decision: al seguir el formato y las reglas de puntuacion de KYB-Bench, sirve como linea base reproducible para comparar otros modelos o politicas en el mismo benchmark.
- Formacion de modelos de decision propios: Roe AI ofrece Sous para entrenar modelos de decision con las decisiones del propio equipo, y este modelo sirve como referencia del enfoque y del formato de datos.

## Benchmarks y rendimiento

Resultados en validacion cruzada de 5 pliegues sobre el split de validacion de KYB-Bench, con las reglas de puntuacion del leaderboard (PR-AUC de la puntuacion de riesgo, casos rechazados por la clave como positivos; 244 de 276 casos puntuados, 88 malos):

| Sistema (validacion, 5-fold CV) | PR-AUC | Intervalo 95% |
|---|---|---|
| Qwen3.5-9B, zero-shot | 0,593 | 0,484–0,708 |
| wps-decision-1 v1.1, zero-shot, su propio formato | 0,847 | 0,785–0,898 |
| roe-ai/kyb-decision-9b (fine-tune) | 0,927 | 0,886–0,960 |

Los intervalos provienen de 2.000 remuestreos bootstrap de los casos puntuados. El split piloto (100 casos, 83 puntuados, 36 malos) no se uso para entrenamiento ni para elegir nada y se puntuo una sola vez tras tomar la decision. La cifra de 0,927 no ha sido evaluada en el conjunto de test oculto de KYB-Bench.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 18 GB, por lo que se necesita una GPU con al menos 20 GB de VRAM para cargar el modelo completo en bf16.
- GPU recomendadas: el autor probo el modelo en una NVIDIA H100 de 80 GB; cualquier GPU con 24 GB o mas (por ejemplo, RTX 4090 o A6000) deberia poder cargar los pesos en bf16, aunque no se han publicado mediciones en esas tarjetas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM en bf16; no hay datos publicados sobre cuantizacion a 8 o 4 bits.
- Opciones de despliegue: `inference.py` incluido en el repositorio con transformers 5.17.0, flash-linear-attention 0.6.0 y accelerate. La interfaz `system_one` y el plugin de vLLM de wps-decision-1 esperan su checkpoint multimodal y no son aplicables a este checkpoint solo de texto. Instalar `causal-conv1d` deberia acelerar las capas de atencion lineal, aunque el autor no ha probado esa configuracion.
- Latencia y throughput estimados: no disponibles; cada caso requiere 18 pases hacia delante sobre su expediente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PR-AUC (validacion KYB-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roe-ai/kyb-decision-9b | 9B | No disponible | 0,927 (5-fold CV) | Apache-2.0 | Hugging Face |
| Kingsoft-Office/wps-decision-1 v1.1 | No disponible | No disponible | 0,847 (zero-shot) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | No disponible | 0,593 (zero-shot) | Apache-2.0 | Hugging Face |

La comparativa se limita a la cadena de modelos base del propio checkpoint, ya que no hay datos publicados de otros modelos de decision KYB en la informacion disponible.

## Limitaciones y advertencias

- La cifra de 0,927 PR-AUC procede de validacion cruzada sobre el split de validacion de KYB-Bench y no ha sido evaluada en el conjunto de test oculto; el rendimiento real en produccion puede diferir.
- El entrenamiento uso solo 276 casos etiquetados, con 38 casos de empresas cerradas por la Insolvency Service, por lo que la cobertura de patrones de fraude es limitada.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El checkpoint es solo de texto: no incluye el encoder de vision del modelo base, y las interfaces `system_one` y el plugin de vLLM de wps-decision-1 no funcionan con el.
- Las respuestas se limitan a las 18 preguntas fijas del flujo de referencia de KYB-Bench; no es un modelo de proposito general ni genera texto.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al tratarse de clasificacion por logits de opciones, el modo de fallo es una eleccion de opcion incorrecta, no texto inventado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Para produccion, la decision final depende del codigo de politica de KYB-Bench (MIT, Copyright (c) 2026 Finic) incluido en `workflow/`, que debe revisarse y adaptarse a la politica de la organizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roe-ai/kyb-decision-9b
- Modelo base: https://huggingface.co/Kingsoft-Office/wps-decision-1
- Modelo intermedio: https://huggingface.co/vllm-sr/d3-flash
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- KYB-Bench: https://github.com/finic-ai/kyb-bench
- Roe AI: https://roe-ai.com
- Sous (entrenamiento de modelos de decision propios): https://www.roe-ai.com/build
