# xdrafale/Nova-BlueTeam-32B

## Resumen

Nova-BlueTeam-32B es un adaptador LoRA de tipo QLoRA (4 bits) entrenado sobre el modelo base Qwen/Qwen3-32B por el autor xdrafale (Eren Erdogan). Su especialidad es la ciberseguridad defensiva (Blue Team): triaje de incidentes SOC a partir de JSON de tipo IncidentBundle, auditoría de código y endurecimiento de servidores Linux con salida en formato AuditFinding JSON, y gestión de telemetría resistente a inyección de prompts. El adaptador se publica bajo licencia Apache 2.0 y está orientado a operaciones defensivas autorizadas.

El entrenamiento se realizó con Unsloth en QLoRA de 4 bits (r=16, alpha=32, 134M de parámetros entrenables) sobre una NVIDIA A100-SXM4-40GB, con 95 pasos y 1.600 muestras balanceadas de Blue Team, alcanzando una pérdida de validación final de 0,3411 en el paso 95. El repositorio pesa 0,5 GB y contiene únicamente los pesos del adaptador, no el modelo base completo.

Su relevancia radica en que ofrece un ajuste específico para tareas SOC y AppSec con soporte bilingüe turco-inglés, dentro de una familia de modelos Nova con variantes de 1.7B a 35B-A3B para distintos presupuestos de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA 4 bits, r=16, alpha=32) sobre Qwen/Qwen3-32B (transformer decoder-only) |
| Parametros totales | 32B en el modelo base; 134M entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso fija max_seq_length=2048) |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento; el adaptador se carga con load_in_4bit=True en el ejemplo de uso |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); librería peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=16, alpha=32) con 134M de parámetros entrenables, aplicado sobre Qwen/Qwen3-32B mediante QLoRA de 4 bits con Unsloth. El entrenamiento se ejecutó en una NVIDIA A100-SXM4-40GB durante 13,03 minutos, con 95 pasos sobre 1.600 muestras balanceadas de Blue Team, y alcanzó una pérdida de validación final de 0,3411 en el paso 95. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal es el dominio de ajuste: el adaptador está especializado en triaje de incidentes SOC a partir de JSON multi-fuente (IncidentBundle), auditorías de AppSec y endurecimiento de servidores Linux con salida estructurada AuditFinding JSON, y manejo de telemetría resistente a inyección de prompts. El formato de salida estructurado y la resistencia a inyección son características destacadas por el autor para entornos SOC.

## Capacidades

- Triaje de incidentes SOC a partir de JSON multi-fuente (IncidentBundle).
- Auditoría de seguridad de aplicaciones (AppSec) y de configuración de servidores Linux, con salida en formato AuditFinding JSON.
- Manejo de telemetría resistente a inyección de prompts.
- Inteligencia de amenazas (CTI) en turco e inglés.
- Generación de texto y razonamiento heredados del modelo base Qwen3-32B.
- Capacidades de código y matemáticas heredadas del modelo base (no verificadas específicamente en el adaptador).
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido (etiquetas think) para este adaptador.

## Casos de uso

- Triaje automatizado en un SOC: el modelo recibe un IncidentBundle JSON con alertas de múltiples fuentes y devuelve una clasificación y priorización del incidente, aprovechando el ajuste específico sobre este formato.
- Auditoría de código en pipelines de CI/CD: el adaptador analiza fragmentos de código y configuración y emite hallazgos en formato AuditFinding JSON, integrable en revisiones automáticas de seguridad.
- Endurecimiento de servidores Linux: revisión de configuraciones (por ejemplo, permisos, servicios expuestos, políticas de acceso) y generación de recomendaciones estructuradas de hardening.
- Análisis de inteligencia de amenazas bilingüe: resumen y correlación de informes CTI en turco e inglés para equipos de respuesta a incidentes.
- Formación y laboratorios autorizados: apoyo a ejercicios de Blue Team en entornos de laboratorio con datos de telemetría simulados.
- Detección de intentos de inyección de prompts en telemetría: el ajuste resistente a inyección permite procesar entradas no confiables (logs, alertas) reduciendo el riesgo de manipulación del modelo.
- Asistencia a analistas de nivel 1: generación de borradores de informes de incidente y resúmenes de hallazgos a partir de datos estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la pérdida de validación final de 0,3411 en el paso 95 durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se carga sobre Qwen3-32B; en el ejemplo de uso se emplea carga en 4 bits (load_in_4bit=True) con max_seq_length=2048. No se proporciona una estimación explícita de VRAM.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA A100-SXM4-40GB. Para inferencia con el modelo base de 32B en 4 bits se requiere una GPU de gama alta; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el ejemplo de uso emplea Unsloth (FastLanguageModel) y PEFT. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Formato | Licencia |
|---|---|---|---|---|
| Nova-BlueTeam-32B | 32B (adaptador 134M entrenables) | Blue Team SOC y AppSec empresarial | QLoRA Adapter | Apache 2.0 |
| Nova-BlueTeam-14B | 14B | Blue Team SOC y auditoría de código/configuración | GGUF Q4_K_M + LoRA | No disponible en la información |
| Nova-CTI-CTF-8B | 8B | Inteligencia de amenazas y laboratorio CTF | GGUF Q4_K_M + LoRA | No disponible en la información |
| Nova-Pentest-8B | 8B | Metodología de pentest local (8 GB VRAM) | GGUF Q4_K_M + LoRA | No disponible en la información |

Los modelos comparables pertenecen a la misma familia Nova del mismo autor; no se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Uso defensivo y autorizado únicamente: el autor restringe el modelo a operaciones Blue Team, triaje SOC, auditoría de código/configuración y educación en laboratorios autorizados.
- El repositorio contiene solo el adaptador LoRA (0,5 GB); es necesario descargar el modelo base Qwen/Qwen3-32B para su uso.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; al ser un modelo de lenguaje, existe riesgo inherente en la generación de hallazgos y clasificaciones.
- Limitaciones de contexto o idioma: el ejemplo de uso fija max_seq_length=2048; los idiomas declarados son turco e inglés, sin garantía para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor impone la restricción de uso defensivo y autorizado como advertencia.
- Caveat para producción: el entrenamiento fue corto (95 pasos, 13,03 minutos) sobre 1.600 muestras, lo que puede limitar la generalización; no se han publicado benchmarks que validen su rendimiento en producción.
- No se documenta soporte explícito de tool calling ni de modo de razonamiento extendido para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/xdrafale/Nova-BlueTeam-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio GitHub complementario: https://github.com/dRafaleD/Nova-BlueTeam-32B
- Ecosistema LogTriage AI: https://github.com/dRafaleD/logtriage-ai
- Perfil GitHub del autor: https://github.com/dRafaleD
- Perfil Hugging Face del autor: https://huggingface.co/xdrafale
- LogTriage-Qwen3-1.7B-TR-SOC-GGUF: https://huggingface.co/xdrafale/LogTriage-Qwen3-1.7B-TR-SOC-GGUF
- Nova-CTI-CTF-8B: https://huggingface.co/xdrafale/Nova-CTI-CTF-8B
- Nova-Pentest-8B: https://huggingface.co/xdrafale/Nova-Pentest-8B
- Nova-BlueTeam-14B: https://huggingface.co/xdrafale/Nova-BlueTeam-14B
- Nova-RE-Coder-14B: https://huggingface.co/xdrafale/Nova-RE-Coder-14B
- Nova-Pentest-Qwen4-35B-A3B: https://huggingface.co/xdrafale/Nova-Pentest-Qwen4-35B-A3B
