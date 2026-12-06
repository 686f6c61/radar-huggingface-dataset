# vishwasp007/apim-planner-triage-0.5b-v3-orpo-full

## Resumen

`apim-planner-triage-0.5b-v3-orpo-full` es un ajuste fino de tipo full-parameter (más un adaptador LoRA publicado aparte) sobre Qwen2.5-Coder-0.5B-Instruct, orientado a tareas de planificación de seguridad y triaje en el contexto de Azure API Management (APIM). Lo desarrolla el usuario independiente vishwasp007 y su propósito es doble: por un lado, generar planes de endurecimiento y modelado de amenazas siguiendo la metodología STRIDE; por otro, clasificar y priorizar (triaje) hallazgos y pares de auditoría de seguridad de APIs.

El modelo es una continuación de la familia `apim-*` del mismo autor: se inicializa por transferencia de pesos desde `apim-auditor-0.5b-v6-orpo2k-full` en lugar de partir del base frío, y reequilibra las clases del conjunto de datos añadiendo todos los pares de triaje (700 pares × 2 épocas) junto a los ejemplos de planificación endurecidos. El entrenamiento usa ORPO (odds ratio preference optimization) con un esquema de generación restringido por gramática GBNF que fuerza un razonamiento previo a la respuesta, y publica tanto pesos PEFT en safetensors como una cuantización GGUF Q5_K_M generada con `llama-imatrix`.

Con 494 millones de parámetros y un repositorio de solo 0,4 GB, el interés práctico está en su despliegue en CPU o en GPUs de gama baja para tareas muy acotadas de seguridad de APIs, no en capacidades generales de razonamiento o código. Es un modelo de nicho, en inglés y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento (`MAX_SEQ_LEN=1024`); contexto nativo del base no confirmado en la informacion disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (publicada con `llama-imatrix`); pesos PEFT en safetensors sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF (Q5_K_M) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-0.5B-Instruct. El ajuste se hace con ORPO, una técnica de alineación que combina el ajuste supervisado y la preferencia en un único paso sin modelo de referencia separado. Antes del entrenamiento se aplica un warm-start: los pesos iniciales no son los del base frío, sino los del modelo `apim-auditor-0.5b-v6-orpo2k-full`, ya especializado en seguridad de APIM, lo que transfiere representaciones del dominio antes de introducir las tareas nuevas.

El conjunto de datos combina ejemplos de planificación con prefijo `[TASK:PLAN]` (con una proporción de casos `hardened_*` de aproximadamente el 15 %) y los 700 pares de triaje con prefijo `[TASK:TRIAGE]`, repetidos durante 2 épocas y con longitud máxima de secuencia de 1024 tokens. La generación se restringe mediante un esquema GBNF de "razonamiento primero", de modo que el modelo produce un bloque de razonamiento antes de la respuesta final. Se aplica WiSE-FT con `alpha=0.95` para mezclar los pesos ajustados con los del punto de partida y preservar capacidades previas, y la cuantización GGUF Q5_K_M se calibra con `llama-imatrix` para mejorar la fidelidad en CPU.

## Capacidades

- Generación de planes de modelado de amenazas con la metodología STRIDE para APIs gestionadas en Azure APIM.
- Triaje y priorización de hallazgos de auditoría de seguridad de APIs (pares `[TASK:TRIAGE]`).
- Verificación de cumplimiento (compliance) en el contexto de seguridad de APIs.
- Razonamiento estructurado previo a la respuesta mediante esquema GBNF de razonamiento primero.
- Generación de texto en inglés; sin capacidades multilingües declaradas.
- No se declara soporte de tool calling ni function calling en la informacion disponible.
- No se declara soporte de agentes multi-paso ni modo de pensamiento extendido más allá del esquema GBNF.
- Sin capacidades de visión ni audio.
- Inferencia en CPU viable gracias a la cuantización GGUF Q5_K_M.

## Casos de uso

- Triaje automatizado de hallazgos de seguridad de APIs: el modelo recibe pares de auditoría y devuelve una clasificación priorizada, adecuado porque fue entrenado específicamente sobre 700 pares de triaje repetidos dos épocas.
- Generación de planes de endurecimiento para Azure APIM: produce planes con estructura STRIDE a partir de una descripción de API, lo que encaja con la tarea `[TASK:PLAN]` del entrenamiento.
- Pre-revisión en pipelines de CI/CD de políticas de APIM: al ser un modelo de 0,5B y con GGUF Q5_K_M, puede ejecutarse en CPU dentro de un job de integración continua para señalar riesgos antes de la revisión humana.
- Asistente interno de cumplimiento: verifica si una configuración de API cumple políticas de seguridad definidas, aprovechando el warm-start desde el modelo auditor.
- Filtrado y enriquecimiento de alertas de seguridad: reduce el volumen de hallazgos que llegan a un analista, clasificando y resumiendo cada uno con el formato de razonamiento primero.
- Despliegue en entornos con recursos limitados: sirve como modelo de demostración o prototipo en portátiles o contenedores sin GPU para validar flujos de seguridad de APIs antes de escalar a modelos mayores.
- Etiquetado asistido de datos de seguridad: genera borradores de planes y triajes que un experto revisa y corrige, útil para ampliar el corpus de entrenamiento del propio dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (494 M parámetros, ~1 GB de pesos); aproximadamente 0,4 GB en GGUF Q5_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1050 Ti en adelante, RTX 3060, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF; vLLM o TGI para los pesos PEFT/safetensors si se fusionan; el autor destaca la inferencia en CPU con `llama-imatrix`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apim-planner-triage-0.5b-v3-orpo-full | 494 M | 1024 (entrenamiento) | Seguridad de APIs (APIM, STRIDE, triaje) | Apache 2.0 | Hugging Face, GGUF + LoRA |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494 M | 32 768 (nativo del base) | Código general | Apache 2.0 | Hugging Face |
| apim-auditor-0.5b-v6-orpo2k-full (modelo de partida) | ~494 M | no disponible | Auditoría de seguridad de APIM | Apache 2.0 | Hugging Face |

La comparación con el base es la más reveladora: el ajuste gana especialización en seguridad de APIs a costa de contexto efectivo (1024 tokens de entrenamiento frente a los 32 768 del base) y de generalidad. Frente a `apim-auditor-0.5b-v6-orpo2k-full`, este modelo añade la tarea de planificación y triaje sobre el warm-start del auditor.

## Limitaciones y advertencias

- Modelo de nicho: su rendimiento fuera de seguridad de APIs y Azure APIM no está garantizado y probablemente sea inferior al del base.
- Ventana de contexto efectiva limitada a 1024 tokens por el entrenamiento, aunque el base soporte más; entradas largas pueden degradar la calidad.
- Solo inglés; no se declara soporte de otros idiomas.
- Riesgo de alucinación en planes de seguridad y clasificaciones de triaje; requiere validación por un experto antes de usarse en producción.
- Sesgos potenciales derivados de un corpus pequeño y específico del autor; no se documentan evaluaciones de sesgo.
- Sin benchmarks publicados que permitan verificar la calidad frente a alternativas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con 0 descargas y 0 likes en el momento de la consulta, lo que indica falta de validación por la comunidad.
- El adaptador LoRA publicado requiere fusionarse con el base para su uso con safetensors; el GGUF ya está listo para llama.cpp/Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/vishwasp007/apim-planner-triage-0.5b-v3-orpo-full
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Modelo de partida (warm-start): https://huggingface.co/vishwasp007/apim-auditor-0.5b-v6-orpo2k-full
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
