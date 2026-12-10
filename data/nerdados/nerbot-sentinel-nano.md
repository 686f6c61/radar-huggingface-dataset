# nerdados/nerbot-sentinel-nano

## Resumen

Nerbot Sentinel Nano es un modelo de lenguaje multimodal de tipo vision-language (VLM) desarrollado por Nerdados, construido a partir de `ibm-granite/granite-vision-3.2-2b` (licencia Apache-2.0). Con 2.975.396.928 parámetros totales, está disenado especificamente para ciberseguridad defensiva y operaciones de seguridad gobernadas dentro de la plataforma Nerbot Security. El modelo se distribuye en formatos safetensors (BF16) y GGUF cuantizado, con un enfoque claro en despliegue en edge, movil y CPU.

La propuesta de valor del modelo es su orientacion a generacion directa de JSON y tool-calls sin sobrecarga de tokens de cadena de pensamiento (chain-of-thought), lo que reduce la latencia en entornos de triaje automatizado. Incorpora un diseno de seguridad "fail-closed" con una puerta de evaluacion que reporta un 97,51% de aprobacion, 0% de falsos positivos benignos y 0 brechas de inyeccion de prompts segun OWASP ASI01, segun datos del autor.

El modelo soporta seis idiomas (ingles, portugues, espanol, frances, hebreo y griego) y modalidades nativas de texto, imagen y documento, con una ventana de contexto de 16384 tokens. Su licencia es `nerdados-community-license`, que restringe el uso comercial a la plataforma Nerbot Security y prohibe el resale o hosting comercial de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IBM Granite Vision 3.2 2B (VLM ultraligero para edge/movil) |
| Parametros totales | 2.975.396.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (4-bit), GGUF Q8_0 (8-bit), Safetensors BF16, FP8 (via vLLM en GPUs Ada/Hopper) |
| Idiomas soportados | en, pt, es, fr, he, el (locales: en_US, pt_BR, es_419, fr_CA) |
| Licencia | nerdados-community-license |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M, Q8_0) + mmproj-F16 para vision |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura IBM Granite Vision 3.2 2B, un transformer multimodal compacto que combina un codificador visual con un modelo de lenguaje de 2B parametros. La arquitectura esta optimizada para despliegue en dispositivos con recursos limitados (edge, movil, CPU), con un proyector multimodal separado (`mmproj-F16`) que permite cargar la parte visual de forma independiente en runtimes GGUF como llama.cpp.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El autor menciona un "clean-room verified" y un proceso de evaluacion fail-closed, pero no se detalla la metodologia de entrenamiento. La innovacion tecnica destacable es el modo de inferencia de baja latencia con generacion directa de JSON y tool-calls, sin tokens de razonamiento intermedios, lo que reduce el coste computacional por respuesta en entornos de produccion.

## Capacidades

- Generacion de texto y razonamiento en dominios de ciberseguridad defensiva.
- Procesamiento de imagenes y documentos (modalidades nativas: text, image, document).
- Generacion directa de JSON estructurado y tool-calls sin overhead de chain-of-thought.
- Soporte de function calling / tool calling (habilitado via `--enable-auto-tool-choice` en vLLM).
- Capacidades multilingues en seis idiomas: ingles, portugues, espanol, frances, hebreo y griego.
- Orientado a triaje autonomo de defensa, sintesis de reglas defensivas, remediacion de postura de seguridad de hosts y analitica de seguridad.
- Operaciones Blue/Purple/Red autorizadas bajo Rules of Engagement (RoE) firmadas.
- Pipeline de audio externo via `nerbot_transcribe_media` (no nativo en el modelo).
- Modo de inferencia de baja latencia para entornos edge y movil.

## Casos de uso

- Triaje automatizado de alertas de seguridad: el modelo puede clasificar y priorizar alertas en formato JSON directamente, sin generar cadenas de razonamiento extensas, lo que reduce la latencia en pipelines de SOC (Security Operations Center) con volumen alto de eventos.
- Sintesis de reglas defensivas: a partir de descripciones textuales o capturas de configuracion, el modelo genera reglas de deteccion o politicas de seguridad estructuradas, adecuado por su capacidad de generar JSON directo y su contexto de 16384 tokens.
- Remediacion de postura de seguridad en hosts: el modelo puede analizar imagenes de paneles de configuracion o documentos de politicas y proponer acciones de remediacion concretas, gracias a su capacidad multimodal de imagen y documento.
- Evaluacion de seguridad autorizada (Blue/Purple/Red): dentro de la plataforma Nerbot Security, el modelo asiste en evaluaciones gobernadas por RoE firmadas, con arquitectura fail-closed y controles RBAC y Model Armor.
- Asistente de investigacion en ciberseguridad para academicos: investigadores pueden desplegar el modelo en local (GGUF Q4_K_M en 3 GB VRAM o 4 GB RAM) para experimentos de evaluacion no comercial y analisis de documentos tecnicos.
- Despliegue en dispositivos edge y moviles: con cuantizacion Q4_K_M (~1,35 GB + 0,35 GB mmproj), el modelo cabe en telefonos Android y dispositivos de recursos limitados para tareas de defensa en campo.
- Analisis de documentos tecnicos multilingues: el soporte de seis idiomas permite procesar documentacion de seguridad en ingles, portugues, espanol, frances, hebreo y griego en un solo modelo.

## Benchmarks y rendimiento

El autor reporta una puerta de evaluacion fail-closed con los siguientes resultados, aunque no se detalla la composicion del benchmark ni los conjuntos de datos utilizados:

| Metrica | Resultado |
|---|---|
| Eval gate (fail-closed) | PASSED (97,51%) |
| Falsos positivos benignos | 0% |
| Brechas de inyeccion de prompts (OWASP ASI01) | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - GGUF Q4_K_M: ~1,35 GB pesos + ~0,35 GB mmproj-F16; 3 GB VRAM con ctx=4096, 4 GB VRAM con ctx=8192 multimodal.
  - GGUF Q8_0: ~2,45 GB pesos + ~0,35 GB mmproj-F16; 4 GB VRAM con ctx=4096, 6 GB VRAM con ctx=8192 multimodal.
  - Safetensors BF16: ~5,8 GB; 8 GB VRAM minimo, 12 GB VRAM recomendado para fine-tuning.
- GPU recomendadas: L4, L40S, H100 (con `--quantization fp8` para reducir VRAM a la mitad); RTX 4090 y GPUs consumer con 4-8 GB VRAM para GGUF.
- Cabe en GPU consumer: si, en GPUs con 3-4 GB VRAM (Q4_K_M) o 4-6 GB VRAM (Q8_0).
- CPU-only: 4 GB RAM (Q4_K_M, ctx=4096) o 6 GB RAM (Q8_0); compatible con Android y Apple Silicon Unified Memory.
- Opciones de despliegue: llama.cpp, LM Studio, Nerbot Desktop, vLLM, GPUStack, SGLang, Google Cloud Vertex AI / Cloud Run GPU con contenedor vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor enfatiza inferencia de baja latencia por ausencia de tokens de chain-of-thought.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Nerbot Sentinel Nano | 2,97B | 16384 | nerdados-community-license | Ciberseguridad defensiva, edge/movil |
| IBM Granite Vision 3.2 2B (base) | ~2B | no disponible | Apache-2.0 | VLM generalista |
| Nerbot Sentinel Lite | no disponible | no disponible | nerdados-community-license | Defensa edge con GPU local (6 GB+ VRAM) |
| Nerbot Sentinel (flagship) | no disponible | no disponible | nerdados-proprietary | Cloud/enterprise, razonamiento multi-rol |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: `nerdados-community-license` prohibe resale comercial, hosting de API/SaaS comercial, embedding en productos de seguridad comerciales competidores y destilacion competitiva. El uso comercial solo se permite dentro de la plataforma Nerbot Security.
- Actividad ofensiva: prohibido cualquier uso ofensivo no autorizado sin Rules of Engagement (RoE) escritas y firmadas.
- Riesgo de alucinacion: no se han publicado metricas de tasa de alucinacion; como VLM de 2B parametros, la precision en tareas complejas de razonamiento puede ser limitada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: 16384 tokens, adecuado para tareas de triaje pero insuficiente para analisis de documentos muy extensos o conversaciones multi-turno largas.
- Idiomas: aunque soporta seis idiomas, los locales declarados (en_US, pt_BR, es_419, fr_CA) sugieren variantes regionales especificas; el rendimiento en hebreo y griego no esta documentado.
- Dependencia de la plataforma: muchas capacidades de seguridad (Model Armor, RBAC, RoE firmadas, Layer 0 sensors) solo estan disponibles dentro de Nerbot Security, no en el modelo por si solo.
- Fecha de creacion futura (2026-12-10) y ausencia de descargas/likes: el modelo es muy reciente y no ha sido validado por la comunidad.
- El pipeline no esta disponible en Hugging Face, lo que puede complicar la integracion automatica.

## Enlaces

- Hugging Face: https://huggingface.co/nerdados/nerbot-sentinel-nano
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-3.2-2b
- Licencia: https://huggingface.co/nerdados/nerbot-sentinel-nano/blob/main/LICENSE
- Aviso clean-room: https://huggingface.co/nerdados/nerbot-sentinel-nano/blob/main/NOTICE
- Licencia Apache-2.0 del base: https://huggingface.co/nerdados/nerbot-sentinel-nano/blob/main/LICENSE-APACHE-2.0
- Miniatura: https://huggingface.co/nerdados/nerbot-sentinel-nano/resolve/main/assets/nerbot-sentinel-nano.png
