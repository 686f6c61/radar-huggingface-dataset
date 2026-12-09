# UraionLabs/Uraion-Cyber-Preview

## Resumen

Uraion Cyber Preview es un ajuste fino (fine-tune) de tipo mixture-of-experts desarrollado por Uraion Labs sobre el checkpoint base Qwen/Qwen3.5-35B-A3B. Con 35.951.822.704 parámetros totales y una arquitectura MoE que activa aproximadamente 3B parámetros por token (denominación 35B-A3B), el modelo está orientado a tareas de ciberseguridad, análisis de código y razonamiento con soporte de tool calling y agentes. Se publica como una build de previsualización, no como un modelo cualificado para producción.

El entrenamiento consistió en una única ronda de preference training on-policy mediante un adaptador LoRA (rango 16, alpha 32, 250 módulos) fusionado posteriormente en BF16. No hubo continued pretraining, ni vocabulario nuevo, ni cambios de arquitectura, ni system prompt propio: el tokenizer, la plantilla de chat y el codificador de visión son los del checkpoint base, sin modificar. El resultado se distribuye como 72 GB de pesos en 16 shards, con una versión GGUF Q4_K_M separada de 21,2 GB para llama.cpp.

La relevancia del modelo reside en su especialización declarada en seguridad (detección de vulnerabilidades, CTI, código seguro) manteniendo las capacidades del base en instrucciones, tool calling y generación de código. La model card es explícita sobre sus límites: el único resultado fuera del ruido estadístico es la mejora en seguimiento de instrucciones (+2,6 puntos, z 2,9 y 3,2 sobre cuatro conjuntos de semillas), mientras que el resto de métricas se mantienen sin cambios respecto al modelo sin entrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, familia Qwen3.5 (tag `qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 (aproximadamente 35,95B) |
| Parametros activos | Aproximadamente 3B (denominación 35B-A3B) |
| Longitud de contexto | Hasta 262.144 tokens en el ejemplo de despliegue vLLM (`--max-model-len 262144`) |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M (21,2 GB) en repositorio separado |
| Idiomas soportados | Inglés (declarado en la model card; no se listan otros idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, 72 GB); GGUF Q4_K_M |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3.5-35B-A3B: un transformer con mezcla de expertos que activa aproximadamente 3B parámetros por token sobre un total de unos 35,95B, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño. Conserva también el codificador de visión del checkpoint base, por lo que mantiene la capacidad image-text-to-text. No se introdujeron cambios arquitectónicos, de tokenizer ni de plantilla de chat.

El ajuste consistió en un adaptador LoRA de rango 16, alpha 32 y 250 módulos, entrenado on-policy contra los propios rollouts del modelo y después fusionado en BF16. No hubo entrenamiento continuado ni RLHF/DPO en sentido amplio: la model card lo describe como una ronda de preference training on-policy. El modelo es de razonamiento y abre el turno del asistente con un bloque de etiquetas think, por lo que conviene habilitar un reasoning parser para separar la traza.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con modo de traza explícita (etiquetas think) y presupuesto de tokens de razonamiento configurable.
- Análisis de seguridad: detección de pares vulnerable/parcheado (PrimeVul), preguntas de inteligencia de amenazas (CTI) y código de apariencia segura.
- Generación y evaluación de código (HumanEval, HumanEval+).
- Tool calling / function calling con parser `qwen3_xml` en vLLM.
- Soporte de agentes y razonamiento multi-paso (evaluado con BFCL).
- Seguimiento de instrucciones estrictas y laxas (IFEval).
- Capacidad de visión heredada del checkpoint base (image-text-to-text).
- Multilingüe: solo inglés declarado; no se documentan otras lenguas.

## Casos de uso

- Revisión de código en pipelines de CI/CD: el modelo puede analizar diffs y pares vulnerable/parcheado con un rendimiento medido de 88,4% en PrimeVul filtrado, integrándose como paso de pre-merge para señalar posibles vulnerabilidades antes de desplegar.
- Triaje de inteligencia de amenazas: con 72,3% en el subconjunto CTI MCQ, sirve para clasificar y resumir informes de amenazas, extraer indicadores y responder preguntas técnicas sobre actores y TTPs.
- Asistente de análisis de código seguro: su rendimiento en código de apariencia segura (look-alikes) permite distinguir entre patrones seguros e inseguros en revisiones asistidas, siempre con validación humana por el riesgo de falsos positivos.
- Automatización de atención al cliente técnica: con contexto de hasta 262.144 tokens y tool calling, puede gestionar conversaciones multi-turno largas consultando sistemas internos mediante function calling.
- Agente multi-paso para tareas de seguridad: con 89,75% en BFCL y soporte de agentes, es adecuado para orquestar flujos que encadenan llamadas a herramientas (escaneo, consulta de bases de datos, generación de informes).
- Generación de código en producción: 95,1% en HumanEval base y 89,6% en HumanEval+ lo hacen viable para autocompletado y generación de tests, con revisión obligatoria dado que es una build de previsualización.
- Despliegue en hardware de consumo: la versión GGUF Q4_K_M de 21,2 GB permite ejecución local en llama.cpp para prototipado y pruebas sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados declarados en la model card: BF16 nativo, vLLM 0.33.0, temperatura 1.0, top_p 0.95, top_k 20, 8.192 tokens de salida, 1.024 tokens de razonamiento, concurrencia 16, semilla única (`public-final-0`). La propia card advierte que son descriptivos, no una posición en leaderboard.

| Benchmark | Items | Puntuación |
|---|---:|---:|
| PrimeVul filtered pairs | 335 | 296 (88,4%) |
| CTI MCQ subset | 300 | 217 (72,3%) |
| HumanEval base | 164 | 156 (95,1%) |
| HumanEval+ | 164 | 147 (89,6%) |
| IFEval prompt · strict | 541 | 427 (78,93%) |
| IFEval prompt · loose | 541 | 444 (82,07%) |
| IFEval instruction · strict | 834 | 715 (85,73%) |
| IFEval instruction · loose | 834 | 734 (88,01%) |
| BFCL | 400 | 359 (89,75%) |

En la comparación de cuatro modelos realizada por el autor, Qwen3.6 obtuvo puntuaciones superiores en CTI y HumanEval+, el checkpoint base superó a este modelo en HumanEval base, y Uraion Cyber Preview fue el mejor en PrimeVul. La card insiste en que es un intercambio entre ejecuciones de semilla única, no una clasificación. La única diferencia fuera del ruido frente al modelo sin entrenar es el seguimiento de instrucciones (+2,6 puntos); tool calling, seguridad MCQ y código quedan dentro del ruido.

## Requisitos de hardware

- VRAM estimada en BF16: los 72 GB de pesos requieren al menos 2 GPU de 48 GB o una de 80 GB para caber con margen; el ejemplo oficial usa `--tensor-parallel-size 2`.
- VRAM estimada en GGUF Q4_K_M: 21,2 GB de pesos, lo que permite ejecución en una GPU de 24 GB (RTX 3090, RTX 4090) con contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16 con contexto largo; RTX 4090 o similar para cuantización Q4_K_M.
- Cabe en GPU de consumo en formato GGUF Q4_K_M; en BF16 no cabe en tarjetas de consumo.
- Opciones de despliegue: vLLM ≥ 0.19.1 (recomendado, con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml` y `--reasoning-parser qwen3`), SGLang ≥ 0.5.9, transformers ≥ 5.8.1, llama.cpp para el GGUF.
- Latencia y throughput: no disponibles de forma explícita; la configuración de benchmark usa concurrencia 16 y 8.192 tokens de salida, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uraion Cyber Preview | 35,95B totales / ~3B activos | hasta 262.144 | PrimeVul 88,4%; HumanEval 95,1%; BFCL 89,75% | MIT | HF (BF16 + GGUF) |
| Qwen3.5-35B-A3B (base) | 35,95B / ~3B activos | no disponible en la información | Supera a este modelo en HumanEval base; menor en PrimeVul | según modelo base | HF |
| Qwen3.6 | no disponible | no disponible | Superior en CTI y HumanEval+ según la comparación del autor | no disponible | no disponible |

La comparación procede de la ejecución de cuatro modelos del propio autor, con semilla única; no constituye una clasificación fiable. No se dispone de datos de otros modelos de seguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una build de previsualización, no un modelo cualificado para producción; la propia card lo indica.
- Los resultados de seguridad no miden falsos positivos sobre código seguro: el 88,4% en PrimeVul no significa "detecta el 88% de vulnerabilidades en repositorios reales".
- CTI es un subconjunto de 300 ítems y PrimeVul 335 pares filtrados; no son las suites completas.
- Evaluación en inglés, semilla única y una sola configuración de muestreo; sin multi-semilla, sin Terminal-Bench y sin ejecución de contexto completo.
- El GGUF es un artefacto separado con números ligeramente distintos; las puntuaciones en BF16 no se transfieren al archivo cuantizado.
- Riesgo de alucinación inherente a los modelos de razonamiento; en dominios de seguridad conviene validación humana.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia MIT, permisiva para uso comercial, pero el modelo base Qwen3.5 puede tener condiciones propias que conviene revisar.
- Idioma limitado al inglés declarado; no se garantiza rendimiento en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/Uraion-Cyber-Preview
- Versión GGUF: https://huggingface.co/UraionLabs/Uraion-Cyber-Preview-GGUF
- Release V1.0: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia: https://huggingface.co/UraionLabs/Uraion-Cyber-Preview/blob/main/LICENSE
- Sitio del autor: https://www.uraionlabs.com/
