# omsu-infosec/IaC-Repo-Triage-4B-LoRA

## Resumen

IaC-Repo-Triage-4B-LoRA es un adaptador LoRA de 4B parámetros construido sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el Department of Information Security de la Dostoevsky Omsk State University (organización `omsu-infosec`). Su propósito es realizar triaje de seguridad sobre repositorios Terraform combinando telemetría estructural HCL con hallazgos agregados de analizadores estáticos (Trivy, Checkov, KICS). El modelo predice simultáneamente tres campos estructurados en JSON estricto: veredicto de alcanzabilidad bajo lógica trivalente de Kleene, clasificación de desacuerdo entre escáneres y prioridad de triaje accionable.

El adaptador es extremadamente compacto (30,53 MB en safetensors) y está pensado para integrarse en pipelines DevSecOps donde se necesita reducir el ruido de alertas de SAST y priorizar riesgos reales antes del despliegue. Frente a modelos genéricos de hasta 550B parámetros, el adaptador reporta mejoras sustanciales en exactitud de veredicto (0,7656 frente a 0,3125 del Nemotron-3-Ultra-550B-A55B en 3-shot) y en coincidencia exacta de los tres campos (0,7656 frente a 0,25).

La relevancia actual reside en su enfoque especializado: demuestra que un adaptador de bajo rango sobre un modelo de 4B puede superar a modelos mucho mayores en una tarea de dominio acotada, siempre que se formule como predicción estructurada determinista y no como generación libre. La licencia Apache-2.0 y el formato PEFT facilitan su experimentación, aunque el autor restringe el uso previsto a investigación académica no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base) + adaptador LoRA (r=8, 30,53 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantización estándar de la familia Qwen) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parámetros. La configuración LoRA es `r = 8`, `lora_alpha = 32`, `lora_dropout = 0.0`, `peft_type = LORA`, con un peso de 30,53 MB en safetensors. El entrenamiento se realizó mediante SFT (supervised fine-tuning) sobre telemetría agregada de repositorios Terraform: estadísticas del grafo HCL estructural generadas por TopoGuard v2.3.0 y hallazgos de Trivy, Checkov y KICS.

La innovación técnica principal no está en la arquitectura sino en la formulación de la tarea: el modelo aprende a emitir JSON estricto con tres campos discretos (veredicto de alcanzabilidad bajo lógica trivalente de Kleene, clasificación de desacuerdo entre escáneres y prioridad de triaje) en modo 0-shot. El autor indica que debe usarse con `enable_thinking=False` y `temperature=0.0` para obtener JSON determinista. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el pipeline es SFT.

## Capacidades

- Generación de JSON estricto con tres campos estructurados: veredicto de alcanzabilidad, clasificación de desacuerdo entre escáneres y prioridad de triaje.
- Veredicto de alcanzabilidad bajo lógica trivalente de Kleene: `CONFIRMED_REACHABLE_T`, `KLEENE_UNKNOWN_U`, `EXPOSED_ISOLATED_F`, `ISOLATED_SAFE_F`.
- Clasificación de desacuerdo entre escáneres: `CONVERGENT_CRITICAL`, `UNKNOWN_BOUNDARY_AMBIGUITY`, `STATIC_TRUE_TOPO_ISOLATED`, `CONVERGENT_LOW`.
- Priorización de triaje accionable: `P0_CONFIRMED`, `P1_UNKNOWN_BOUNDARY`, `P2_STATIC_HARDENING`, `P3_LOW`.
- Procesamiento de telemetría HCL estructural agregada y salidas de SAST (Trivy, Checkov, KICS).
- Modo determinista con `temperature=0.0` y `enable_thinking=False` para salida JSON inmediata.
- Capacidad multilingüe: limitada a inglés según la model card.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Triaje automatizado en pipelines CI/CD: el adaptador recibe telemetría HCL y hallazgos de Trivy, Checkov y KICS, y emite un veredicto estructurado para decidir si un pull request debe bloquearse o marcarse para revisión manual.
- Reducción de ruido de alertas SAST: clasifica desacuerdos entre escáneres (`CONVERGENT_CRITICAL`, `UNKNOWN_BOUNDARY_AMBIGUITY`, etc.) para separar hallazgos convergentes de falsos positivos estáticos.
- Priorización pre-despliegue de riesgos cloud: asigna prioridad P0–P3 a cada hallazgo, permitiendo a los equipos de seguridad ordenar la cola de remediación por impacto real.
- Verificación de alcanzabilidad en grafos Terraform: usa la lógica trivalente de Kleene para distinguir recursos expuestos realmente de recursos aislados por topología.
- Enriquecimiento de plataformas DevSecOps: integración como microservicio detrás de un orquestador que agregue telemetría y consuma el JSON de salida para enrutar tickets.
- Investigación académica sobre triaje de alertas: el adaptador sirve como baseline reproducible para estudiar la eficacia de LoRA en tareas de seguridad estructurada frente a modelos de mayor tamaño.
- Evaluación comparativa de escáneres: al clasificar el desacuerdo entre Trivy, Checkov y KICS, permite analizar qué analizador genera más ambigüedad en un repositorio dado.

## Benchmarks y rendimiento

Evaluación determinista (`temperature=0.0`, `enable_thinking=False`) sobre repositorios reales reservados (`N = 64`):

| Modelo | Configuración | JSON válido | Exactitud de veredicto | Macro-F1 de veredicto | Coincidencia exacta de los 3 campos |
|---|---|---:|---:|---:|---:|
| Llama-3.1-8B-Instruct | 3-shot | 1,0000 | 0,2656 | 0,1748 | 0,0469 |
| Qwen3.8-27B | Esquema 0-shot | 0,3594 | 0,1562 | 0,1067 | 0,1406 |
| Qwen3.6-35B-A3B | 3-shot | 1,0000 | 0,2969 | 0,2329 | 0,2031 |
| Nemotron-3-Ultra-550B-A55B | 3-shot | 0,9219 | 0,3125 | 0,2560 | 0,2500 |
| omsu-infosec/IaC-Repo-Triage-4B-LoRA | 0-shot (SFT) | 1,0000 | 0,7656 | 0,4915 | 0,7656 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade solo 30,53 MB; el modelo base de 4B en bfloat16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits puede reducirse a unos 3–4 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM en producción; RTX 4090 o RTX 3090 suficientes para el base en bfloat16.
- Cabe en GPU de consumo: sí, el base de 4B en bfloat16 cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) e incluso en GPUs de 8–12 GB con cuantización.
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=16` (ejemplo oficial), transformers + peft (ejemplo oficial). No se documentan integraciones con llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud de veredicto (N=64) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| IaC-Repo-Triage-4B-LoRA | 4B + LoRA | 8192 | 0,7656 | Apache-2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | no disponible | 0,2656 | Llama 3.1 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | 0,2969 | no disponible | Hugging Face |
| Nemotron-3-Ultra-550B-A55B | 550B (MoE, 55B activos) | no disponible | 0,3125 | no disponible | Hugging Face |

La comparativa se limita a los datos publicados por el autor en la model card; los modelos de referencia son genéricos y no están especializados en triaje de Terraform, por lo que la ventaja del adaptador refleja principalmente la especialización de dominio y no una superioridad general.

## Limitaciones y advertencias

- Uso previsto restringido a investigación académica no comercial y experimentación educativa, pese a la licencia Apache-2.0 del adaptador y del base.
- Las clases de frontera poco frecuentes (`CONFIRMED_REACHABLE_T`, `EXPOSED_ISOLATED_F`) están infrarrepresentadas en benchmarks desequilibrados; el autor recomienda verificación determinista del grafo para la aplicación final de políticas.
- Macro-F1 de veredicto de 0,4915 indica rendimiento moderado en clases minoritarias pese a la alta exactitud global.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación inherente a modelos generativos: aunque el JSON sea válido, los valores pueden no corresponder a la telemetría real; se recomienda validación posterior.
- No debe usarse como único mecanismo de enforcement en producción sin verificación determinista adicional.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a telemetría malformada o adversarial.
- El modelo base Qwen3.5-4B y el adaptador deben cargarse juntos; el adaptador por sí solo no es funcional.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/omsu-infosec/IaC-Repo-Triage-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- ORCID del autor: https://orcid.org/0000-0002-7348-9287
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
