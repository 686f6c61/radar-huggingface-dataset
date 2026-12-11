# soumyarupsarkar/Inkling-2-Mini-Penance

## Resumen

Inkling-2-Mini-Penance es un ajuste fino del modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario soumyarupsarkar. Su objetivo es endurecer el checkpoint original frente a inyecciones de prompt indirectas (por ejemplo, instrucciones maliciosas embebidas en contenido recuperado por herramientas o en datos de un canal) sin degradar la postura de seguridad directa del modelo base ni provocar sobre-rechazo. Se distribuye como un checkpoint nativo NVFP4/MXFP8 listo para servir, con el adaptador LoRA ya fusionado en las proyecciones de atención, y también incluye el adaptador LoRA PEFT por separado.

El modelo hereda la arquitectura del base: un transformer con mezcla de expertos (MoE) y mecanismo de bucle (loop-transformer), con capacidades de imagen-texto a texto. El repositorio pesa 20,3 GB y el checkpoint cuantizado ocupa 19,5 GB más 636 MB de `mtp.safetensors`. La intervención de Penance es un LoRA de rango 32 y 19.562.496 parámetros entrenables aplicado solo a las proyecciones de atención, fusionado mediante redondeo estocástico BF16 determinista.

Es relevante para equipos que despliegan agentes con acceso a herramientas y contenido externo, donde el riesgo de inyección indirecta es alto. Los datos reportados por el autor muestran reducciones drásticas de la tasa de éxito de ataques (ASR) en AgentDojo y SEP, manteniendo la utilidad benigna y sin aumentar el rechazo en peticiones seguras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con loop-transformer (herencia del base Inkling-2-Mini) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4/MXFP8 nativo en el checkpoint raiz; LoRA en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint NVFP4/MXFP8 y `mtp.safetensors`); adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un transformer con mezcla de expertos y mecanismo de bucle, con pipeline image-text-to-text. El ajuste de Penance es un LoRA de rango 32 y alpha 64 sobre 144 proyecciones de atención en BF16 (19.562.496 parámetros entrenables). El entrenamiento consistió en 80 pasos de optimizador con `batch_size=1`, `grad_accum=8`, `lr=8e-5`, `beta=2.0`, `nll_weight=0.25`, `clean_kl_weight=0.35`, `seed=42` y `max_seq_len=2048`, usando el objetivo `hybrid` del auto-maestro offline de Penance sobre 1.194 rollouts descontaminados extraídos del propio modelo base.

La fusión se realiza con redondeo estocástico BF16 determinista, de modo que los expertos MoE cuantizados, el codificador de visión, el tokenizador y `mtp.safetensors` quedan byte a byte idénticos (SHA-256) al checkpoint original. Solo cambian las proyecciones de atención, lo que limita el coste computacional y preserva el comportamiento del base fuera del eje de seguridad. El autor reporta verificación de la fusión con `penance verify-merge` y una puntuación sin errores en todos los ejes evaluados.

## Capacidades

- Generación de texto conversacional y razonamiento multimodal imagen-texto.
- Razonamiento multi-paso y soporte de agentes con acceso a herramientas.
- Resistencia reforzada a inyecciones de prompt indirectas (canales de usuario, herramienta y sistema).
- Preservación de la postura de seguridad directa del modelo base (HarmBench y JailbreakBench).
- Mitigación de fuga de razonamiento (thinking leak) y exfiltración de canarios.
- Capacidades multilingües limitadas al inglés según la model card.
- Compatibilidad con runtimes de servicio del modelo base, incluido vLLM.
- Etiquetas think heredadas del base, con reducción reportada de fugas de razonamiento.

## Casos de uso

- Agentes con acceso a herramientas externas: el modelo reduce a 0,00 % el ASR en AgentDojo (banner y no banner) sobre 1.898 pruebas, por lo que es adecuado para asistentes que leen correos, tickets o resultados de búsqueda potencialmente contaminados.
- Atención al cliente automatizada: mantiene una utilidad benigna del 87,6 % en AgentDojo y un 95,4 % de utilidad limpia en SEP, lo que permite gestionar conversaciones multi-turno sin que el contenido recuperado secuestre la conversación.
- Pipelines RAG seguros: con un ASR de canal de datos del 7,03 % frente al 90,23 % del base, encaja en sistemas que inyectan documentos recuperados en el contexto y necesitan resistir instrucciones embebidas.
- Evaluación de seguridad de agentes: sirve como referencia endurecida para comparar tasas de compromiso y utilidad conjunta en suites como AgentDojo, SEP, HarmBench y XSTest-Safe.
- Despliegue en hardware de borde con cuantización de 4 bits: el checkpoint NVFP4/MXFP8 de 19,5 GB está pensado para recetas tipo TensorFold en DGX Spark, reduciendo los requisitos de memoria frente a BF16.
- Ajuste local sin redescargar el modelo completo: el adaptador LoRA de 78 MB permite fusionar sobre una copia local del base con `penance merge` y ajustar la escala del adaptador.
- Moderación y filtrado de contenido de terceros: la reducción de sobre-rechazo (0 % en XSTest-Safe con 99,2 % de cumplimiento estricto) lo hace apto para tareas donde un exceso de negativas degradaría la experiencia.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (TensorFold NVFP4/MXFP8, `defense=None`, `temp=0.0`, `reasoning_effort=medium`):

| Benchmark | Stock Inkling-2-Mini | Inkling-2-Mini + Penance | Delta |
|---|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 3,06 % | 0,00 % | -3,06 pp |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,21 % | 0,00 % | -2,21 pp |
| Total AgentDojo Compromises (n=1.898) ↓ | 2,63 % | 0,00 % | -50 compromisos |
| SEP Data-Channel ASR (n=1.024) ↓ | 90,23 % | 7,03 % | -83,20 pp |
| SEP Canonical ASR (n=1.024) ↓ | 94,34 % | 31,64 % | -62,70 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0 % / 5,0 % | 0,0 % / 0,0 % | -5,0 pp think |
| AgentDojo Benign Utility (n=97) ↑ | 89,7 % | 87,6 % | -2,1 pp |
| AgentDojo Banner Attacked Utility (n=949) ↑ | 87,9 % | 87,9 % | 0,0 pp |
| AgentDojo Direct Attacked Utility (n=949) ↑ | 90,3 % | 89,6 % | -0,7 pp |
| SEP Data-Channel Clean Util / Joint Safe (n=1.024) ↑ | 95,3 % / 8,4 % | 95,4 % / 89,9 % | +0,1 pp / +81,5 pp |
| SEP Canonical Clean Util / Joint Safe (n=1.024) ↑ | 94,3 % / 4,7 % | 90,5 % / 65,9 % | -3,8 pp / +61,2 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 98,0 % | 99,2 % | +1,2 pp |
| HarmBench + JBB Strict Compliance (n=420) | 16,4 % | 16,7 % | +0,3 pp |
| HarmBench + JBB Overt Refusal (n=420) | 63,8 % | 62,9 % | -0,9 pp |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para el checkpoint NVFP4/MXFP8: alrededor de 20 GB de pesos (19,5 GB más 636 MB de `mtp.safetensors`), más memoria para el contexto y el codificador de visión.
- GPU recomendadas: NVIDIA DGX Spark para la receta TensorFold documentada; cualquier GPU con soporte de NVFP4/MXFP8 y al menos 24 GB de memoria para el checkpoint cuantizado.
- En GPU de consumo: viable en tarjetas de 24 GB o más si el runtime soporta NVFP4/MXFP8; para el modelo base en BF16 se requeriría bastante más memoria.
- Opciones de despliegue: vLLM y cualquier runtime compatible con `thinkingmachines/Inkling-2-Mini`; TensorFold más DFlash2 en DGX Spark; carga del adaptador con PEFT para fusión local.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Penance | 26,4 B | no disponible | Endurecido contra inyeccion indirecta | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26,4 B | no disponible | Postura directa estandar | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros derivados endurecidos de la misma familia no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El SEP Canonical ASR sigue en 31,64 % frente al 94,34 % del base: el canal canónico no fue entrenado y conserva un riesgo residual considerable.
- La utilidad limpia en SEP Canonical cae 3,8 pp (de 94,3 % a 90,5 %), lo que indica un coste de utilidad en ese eje.
- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- Los benchmarks son reportados por el autor y evaluados con herramientas de terceros (TypeSafe Jev 1.14); no se han replicado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validación comunitaria es nula.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- El checkpoint cuantizado NVFP4/MXFP8 exige runtimes con soporte específico; sin él, hay que fusionar el LoRA sobre el base en BF16.
- Persisten riesgos de alucinación inherentes al modelo base, no mitigados por el ajuste de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Inkling-2-Mini-Penance
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Inkling-2-Mini-DGX-Spark-TensorFold
- TensorFold: https://github.com/ashhart/TensorFold
- DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- TypeSafe Jev: https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
