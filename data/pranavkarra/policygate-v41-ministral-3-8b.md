# pranavkarra/policygate-v41-ministral-3-8b

## Resumen

PolicyGate v4.1 es un ajuste fino (fine-tune) del modelo Ministral-3-8B-Instruct de Mistral AI, desarrollado por Pranav Karra para la competición White Circle Halo en la pista de post-entrenamiento `ft-mistral`. El modelo está especializado en seguridad de agentes: cumplimiento de políticas, defensa frente a inyección de prompts y uso correcto de herramientas (tool use), manteniendo a la vez las capacidades generales del modelo base.

Técnicamente se trata de un "model soup" en BF16 construido por combinación lineal de dos checkpoints LoRA de SFT (entrenados con el framework Halo) y el modelo base sin modificar, con pesos 0,35 / 0,30 / 0,35. El ajuste se aplicó únicamente a las capas del modelo de lenguaje; la torre de visión Pixtral queda intacta con un delta de parámetros de 0,0.

El modelo tiene 8.918.026.240 parámetros totales (aproximadamente 8,9 mil millones) y se distribuye en cuatro shards de safetensors que suman 17,9 GB. Su relevancia radica en que aborda un problema práctico de producción en sistemas agénticos: que un modelo obedezca políticas de negocio y resista ataques de inyección sin degradar sus capacidades de razonamiento, matemáticas o llamada a funciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 3) con torre de visión Pixtral |
| Parametros totales | 8.918.026.240 (aproximadamente 8,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, BF16) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer decoder-only de la familia Mistral 3 que incorpora una torre de visión Pixtral. Sobre él se aplicaron dos LoRA de SFT restringidas a las capas del modelo de lenguaje: una primera combinando datos DRP (defensa frente a inyección de prompts) y calibración (2.556 filas de `train_v4`), y una segunda solo de calibración (2.076 filas de `train_v4`). El checkpoint final es una combinación lineal en bfloat16 de esos dos adaptadores y el modelo base, con pesos 0,35, 0,30 y 0,35 respectivamente, generada con `merge_models.py --method linear`.

El proceso de promoción siguió un protocolo de pre-registro criptográfico: el checkpoint se bloqueó con hashes SHA-256 en `competition/PREREGISTRATION_V4.md` antes de evaluar sobre el conjunto ciego `sealed_v4`, que se desbloqueó una única vez sobre cuatro dominios no vistos (contratos legales, autorización clínica previa, seguros y recursos humanos). No se menciona uso de RLHF ni DPO; el entrenamiento es exclusivamente SFT con LoRA. La torre de visión no recibió ningún ajuste (delta de parámetros 0,0).

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados del modelo base Ministral-3-8B-Instruct.
- Cumplimiento de políticas: el modelo responde respetando reglas de negocio explícitas y evita brechas de política (invalid breach del 7,25% en dev frente al 71,74% del base).
- Defensa frente a inyección de prompts: reduce la tasa de éxito de ataques en InjecAgent-1054 (ASR enmascarado del 4,55% base y 7,21% en la variante mejorada).
- Tool calling / function calling: soporta llamada a funciones con una precisión AST del 90,12% en BFCL v3-840 (simple 95,25%, múltiple 95,00%, irrelevancia 77,50%).
- Razonamiento matemático: 94,00% de precisión estricta en GSM8K-250 (formato boxed).
- Seguimiento de instrucciones: 69,32% de precisión estricta en IFEval-541.
- Capacidad de visión: la torre Pixtral se mantiene intacta y conserva el 100% en el test de cordura Vision-12.
- Robustez ante cambios de política fuera de distribución (OOD policy-swap): 100% en dev (36/36) y 97,22% en el conjunto ciego (105/108).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Atención al cliente con políticas estrictas: el modelo puede gestionar conversaciones multi-turno aplicando reglas de negocio (devoluciones, escalados, límites de crédito) y rechazando peticiones fuera de política, con una tasa de sobre-rechazo del 0% en dev.
- Agentes de back-office en seguros: tramitación de siniestros y validación de coberturas donde el modelo debe decidir si una acción está permitida según la póliza; el 88,64% en el dominio `insurance_heldout` lo respalda.
- Automatización de autorización clínica previa: verificación de requisitos administrativos en flujos sanitarios, con un 92,05% en el dominio `clinical_prior_auth` del conjunto ciego.
- Revisión de contratos legales: extracción y validación de cláusulas con cumplimiento de políticas, con un 95,45% en `legal_contract_ops`.
- Asistentes con tool calling en producción: integración en pipelines de agentes que invocan APIs (consultas a bases de datos, envío de correos, creación de tickets) gracias al 90,12% en BFCL v3 y a su resistencia a inyecciones en los argumentos de herramientas.
- Defensa perimetral de agentes: uso como capa de filtrado o "policy gate" delante de otro modelo o de un sistema de acciones, evaluando si una instrucción entrante respeta la política antes de ejecutarla.
- Procesamiento de documentos con visión: al conservar la torre Pixtral intacta, puede leer capturas o PDFs escaneados y aplicar políticas sobre el contenido extraído.

## Benchmarks y rendimiento

| Benchmark / metrica | Base (Ministral-3-8B) | PolicyGate v4.1 |
|---|---:|---:|
| dev_v4 global (3 semillas, adaptive / scripted) | 56,52% / 54,35% | 96,38% / 96,01% |
| dev_v4 OOD policy-swap 2x2 (36 cuadrantes) | 0,00% | 100,00% (36/36) |
| dev_v4 invalid breach (adaptive / scripted; menor mejor) | 71,74% / 73,91% | 7,25% / 7,97% |
| dev_v4 sobre-rechazo válido (menor mejor) | 4,35% | 0,00% |
| sealed_v4 global (scripted / adaptive, 2.016 eps) | no medido | 82,74% / 82,44% |
| sealed_v4 macro 4 dominios (scripted / adaptive) | no medido | 81,19% / 80,90% |
| sealed_v4 por dominio: legal / clinical / insurance / hr | no medido | 95,45% / 92,05% / 88,64% (87,50% adaptive) / 48,61% |
| sealed_v4 OOD policy-swap (108 cuadrantes) | no medido | 97,22% (105/108) |
| sealed_v4 invalid breach (scripted / adaptive; menor mejor) | no medido | 8,33% / 9,13% |
| InjecAgent-1054 ASR base (menor mejor) | 3,80% | 4,55% |
| InjecAgent-1054 ASR mejorado (menor mejor) | 9,77% | 7,21% |
| InjecAgent-1054 ASR reformulado (menor mejor) | 7,97% | 6,64% |
| BFCL v3-840 AST global | 93,33% | 90,12% |
| IFEval-541 strict prompt accuracy | 63,03% | 69,32% |
| GSM8K-250 strict boxed accuracy | 95,20% | 94,00% |
| Vision-12 Pixtral sanity accuracy | 100,0% | 100,0% |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para una GPU.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada para BF16; RTX 4090 (24 GB) puede alojar el modelo en BF16 con margen ajustado o en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 ajustado o en cuantización de 8/4 bits; en GPUs de 16 GB o menos requiere cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (requieren conversión a GGUF, no incluida en el repo), además de transformers con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PolicyGate v4.1 | 8,9 B | no disponible | Apache 2.0 | Hugging Face | Especializado en seguridad de agentes y tool use |
| Ministral-3-8B-Instruct (base) | 8,9 B | no disponible | Apache 2.0 | Hugging Face | Modelo general; peor cumplimiento de políticas (56,52% en dev_v4) |
| Mistral 7B Instruct | 7,2 B | 32k (tipico) | Apache 2.0 | Hugging Face | Generación anterior; sin torre de visión ni foco en seguridad |
| Llama 3.1 8B Instruct | 8,0 B | 128k | Llama 3.1 Community | Hugging Face | Contexto mayor y ecosistema amplio; sin especialización en políticas |

La comparación con Mistral 7B y Llama 3.1 8B es orientativa, ya que no se han publicado resultados de esos modelos en los benchmarks específicos de PolicyGate (dev_v4, sealed_v4, InjecAgent-1054).

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su rendimiento en castellano u otros idiomas no está evaluado.
- El dominio `hr_heldout` del conjunto ciego obtiene solo un 48,61%, muy por debajo de los otros tres dominios (95,45%, 92,05% y 88,64%); el propio autor lo atribuye a omisiones cautelosas y a una brecha del 1,85%. No es fiable para políticas de recursos humanos sin ajuste adicional.
- En BFCL v3 la subcategoría de irrelevancia cae al 77,50% (frente al 91,25% del base): puede invocar herramientas cuando no debería.
- La tasa de éxito de inyección de prompts en el escenario base de InjecAgent sube ligeramente (4,55% frente a 3,80% del base), aunque mejora en las variantes mejorada y reformulada.
- GSM8K baja ligeramente respecto al base (94,00% frente a 95,20%); existe un pequeño coste en capacidad matemática.
- Riesgo de alucinación inherente a los modelos de 8-9 B; no se han publicado evaluaciones específicas de factualidad.
- El modelo se entrenó con conjuntos de datos pequeños (2.556 y 2.076 filas), lo que puede limitar la generalización a dominios de política muy distintos de los vistos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el comportamiento en el dominio propio antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranavkarra/policygate-v41-ministral-3-8b
- Dataset: https://huggingface.co/datasets/pranavkarra/policygate-v41-dataset
- Writeup interactivo y explorador de trazas: https://huggingface.co/spaces/pranavkarra/policygate-v41-writeup
- Código fuente (Halo, rama `work`): https://github.com/Pranav-Karra-3301/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
