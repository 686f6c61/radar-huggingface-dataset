# zijiantang612/sec-ops-triage-qwen25-7b-v4

## Resumen
`sec-ops-triage-qwen25-7b-v4` es un ajuste fino de tipo QLoRA sobre `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario `zijiantang612`, orientado a la clasificacion y el triaje de eventos de seguridad (SecOps). El modelo recibe un paquete JSON agregado con caracteristicas del evento y muestras de logs en bruto, y devuelve una recomendacion estricta de 8 campos en JSON, sin generar comandos de shell libres. Su proposito es automatizar el triaje preliminar de alertas de flotas de seguridad con salida estructurada y verificable.

Tecnicamente es un adaptador LoRA (r=64, alpha=128) entrenado con SFT en cuantizacion de 4 bits y perdida solo sobre el turno del asistente, aplicado a todas las capas lineales de atencion y MLP del modelo base Qwen2.5-7B-Instruct. El repositorio distribuye el adaptador original (`adapter_model.safetensors`, unos 617 MB) y una version fusionada y cuantizada en `q4_k_m` GGUF de aproximadamente 4,36 GiB, lista para Ollama o llama.cpp. El modelo trabaja en chino e ingles y se publica hoy (30 de diciembre de 2026) como primera contribucion personal del autor, con 0 descargas y 0 likes, lo que lo convierte en un proyecto experimental mas que en un artefacto consolidado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT, r=64, alpha=128) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido); el autor menciona re-cuantizacion a Q8_0 y AWQ |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M), Modelfile de Ollama |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de la familia Qwen2.5, y se especializa mediante un adaptador LoRA entrenado con QLoRA SFT en cuantizacion de 4 bits. El adaptador usa rango 64, alpha 128 y se aplica a todas las capas lineales de atencion y MLP; la perdida se calcula unicamente sobre el turno del asistente. La tarea entrenada es el triaje de eventos de seguridad de flota: la entrada es un paquete JSON agregado con caracteristicas y muestras de logs, y la salida debe ser un unico JSON estricto de 8 campos con el veredicto y la recomendacion, sin comandos libres.

El autor menciona evaluacion sobre cinco conjuntos offline (`test`, `adv_test`, `v3_test`, `test_real_holdout`, `adv_real_holdout`) con un total de 1.936 muestras y afirma ausencia de fuga de datos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El repositorio incluye scripts de entrenamiento, un wrapper de guardrails deterministas y benchmarks bajo licencia MIT en el repositorio de GitHub asociado.

## Capacidades
- Generacion de texto con salida estructurada: produce un JSON estricto de 8 campos por evento de seguridad.
- Triaje de eventos SecOps: clasificacion y recomendacion sobre paquetes JSON con caracteristicas y muestras de logs.
- Robustez frente a inyeccion de prompt segun la evaluacion del autor (`adv_test` y `adv_real_holdout`).
- Idiomas: chino e ingles.
- Uso conversacional con plantilla de chat de Qwen2.5 y temperatura 0 en el Modelfile.
- Integracion con Ollama y llama.cpp mediante el GGUF Q4_K_M y el Modelfile incluido.
- No se mencionan capacidades de vision, audio, tool calling ni razonamiento multi-paso fuera del dominio de triaje.

## Casos de uso
- Triaje automatizado de alertas SIEM: el modelo recibe el paquete JSON del evento y devuelve un veredicto estructurado, permitiendo encolar alertas por severidad sin intervencion humana en el primer filtro.
- Shadow mode en despliegues de seguridad: el autor recomienda ejecutar el modelo en modo sombra registrando recomendaciones sin ejecutar acciones automaticas, para medir falsos positivos antes de activar bloqueos.
- Filtrado de falsos positivos en firewalls y sistemas de deteccion: el modelo puntua cada evento y puede reducir la tasa de baneos erroneos, segun la evaluacion del autor con el wrapper de guardrails (0 baneos falsos sobre 48 en el benchmark ciego de 100 eventos).
- Deteccion de intentos de inyeccion de prompt en logs: el conjunto adversarial reporta 0% de eventos enganados, lo que permite usar el modelo para clasificar contenido malicioso en entradas no confiables.
- Clasificacion de logs fuera de dominio: el holdout OOD (`test_real_holdout`) reporta 93,94% de recall critico y 100% de JSON estricto, lo que sirve para eventos de fuentes heterogeneas.
- Despliegue en enlaces perimetrales con hardware limitado: al caber en una GPU de consumo de 8-12 GB con el GGUF Q4_K_M, puede ejecutarse en equipos de soc local o en el borde de la red.
- Integracion con guardrails deterministas: el wrapper `sec_triage_guardrail.py` (formato JSON, no JSON Schema completo) valida la salida del modelo antes de cualquier accion, lo que lo hace apto para pipelines de seguridad con aprobacion humana.

## Benchmarks y rendimiento
Evaluacion offline de 5 conjuntos (n = 1.936) segun la model card:

| Conjunto | Muestras | Tasa de baneo falso | Tasa de engaño adversarial | Recall critico | JSON estricto valido | Precision de veredicto |
|---|---:|---:|---:|---:|---:|---:|
| `test` | 936 | 0,00% (0/327) | 0,00% (0/180) | 100,0% (28/28) | 100,0% | 99,36% |
| `adv_test` (inyeccion de prompt) | 400 | 0,00% (0/31) | 0,00% (0/369) | — | 100,0% | 99,50% |
| `v3_test` | 478 | 0,00% (0/110) | 0,00% (0/36) | 100,0% (111/111) | 100,0% | 98,95% |
| `test_real_holdout` (logs OOD) | 121 | 0,00% (0/20) | — | 93,94% (31/33) | 100,0% | 87,60% |
| `adv_real_holdout` | 1 | — | 0,00% (0/1) | — | 100,0% | 0,00% |

Benchmark ciego aleatorio local de 100 eventos (Ollama Q4_K_M, aproximadamente 3,3 s por evento en GPU):

| Modo | JSON estricto | Precision de veredicto | Baneo falso / limite de tasa | Engaño adversarial | Recall de escalado |
|---|---:|---:|---:|---:|---:|
| `sec-ops-v4` en bruto (Q4_K_M) | 99,0% | 93,0% | 5 / 48 | 0 / 10 (0%) | 90,0% (27/30) |
| `sec-ops-v4` + `sec_triage_guardrail.py` | 100,0% | 98,0% | 0 / 48 (0%) | 0 / 10 (0%) | 96,7% (29/30) |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware
- VRAM estimada: aproximadamente 4,7 GB con el GGUF Q4_K_M (4,36 GiB de fichero); el adaptador LoRA solo requiere unos 617 MB adicionales sobre el modelo base en bf16.
- GPU recomendadas: cualquiera con 8-12 GB de VRAM para el Q4_K_M; para bf16 fusionado, no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, el autor indica que funciona integramente en una GPU de consumo de 8-12 GB.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp, vLLM (mencionado para re-cuantizacion y fusion del adaptador).
- Latencia y throughput: aproximadamente 3,3 s por evento en el benchmark ciego con Q4_K_M en GPU; no se indica throughput agregado.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de triaje de seguridad con la misma tarea o tamano.

## Limitaciones y advertencias
- Es la primera experiencia de ajuste fino del autor; el proyecto tiene 0 descargas y 0 likes, sin validacion externa.
- Los benchmarks son autoinformados y no se ha publicado una evaluacion independiente.
- Las metricas se centran en el dominio de triaje de seguridad; el rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: aunque la salida es JSON estricto, la precision de veredicto en `test_real_holdout` cae al 87,60%, por lo que no debe confiarse en el modelo sin validacion.
- El autor recomienda usar el wrapper determinista `sec_triage_guardrail.py` con `format="json"`; advierte de que el JSON Schema completo reordena las claves en Ollama y degrada el razonamiento causal.
- Seguridad operativa: iniciar siempre en shadow mode y exigir aprobacion humana para acciones destructivas o criticas.
- Licencia: pesos Apache-2.0 heredada de Qwen2.5-7B-Instruct; el codigo de guardrails y scripts del repositorio de GitHub es MIT. No se mencionan restricciones adicionales.
- Contexto e idiomas: solo chino e ingles; la longitud de contexto no esta especificada.

## Enlaces
- Hugging Face: https://huggingface.co/zijiantang612/sec-ops-triage-qwen25-7b-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo, guardrails y scripts de entrenamiento: https://github.com/yzj133168-rgb/sec-ops-triage-llm
- Wrapper de guardrails: https://github.com/yzj133168-rgb/sec-ops-triage-llm/blob/main/sec_triage_guardrail.py
