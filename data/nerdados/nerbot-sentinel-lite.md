# nerdados/nerbot-sentinel-lite

## Resumen

Nerbot Sentinel Lite es un modelo multimodal de ciberseguridad desarrollado por Nerdados a partir de `google/gemma-4-E2B-it`. Está orientado a defensa autónoma, triaje de vulnerabilidades y operaciones de seguridad gobernadas dentro de la plataforma Nerbot Security. La variante "Lite" se distribuye en la tier pública comunitaria bajo la licencia `nerdados-community-license`.

La arquitectura es Gemma 4 E2B (Edge Dense Multimodal) con una ventana de contexto de 131.072 tokens y soporte nativo de texto, imagen, vídeo, audio y documento, incluyendo un codificador de audio nativo (`native_audio_encoder`). Integra un control binario de razonamiento (`off`/`on`) mediante etiquetas think en la plantilla de chat, con modo `off` por defecto para respuestas de baja latencia y ejecución estricta de JSON y tool calls.

El modelo es relevante porque combina multimodalidad, contexto largo y un diseño de seguridad "fail-closed" con compuerta de evaluación aprobada (99,47 %, 0 % de falsos positivos sobre tráfico benigno, 0 brechas de inyección de prompt OWASP ASI01) y verificación clean-room. Se distribuye en doble formato (safetensors BF16 en la raíz y GGUF cuantizado con `mmproj` para visión/audio), lo que permite tanto despliegue en servidor con vLLM como en edge con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B (Edge Dense Multimodal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF `Q4_K_M`, GGUF `Q8_0`, Safetensors `BF16`, opcional `fp8` en vLLM |
| Idiomas soportados | en, pt, es, fr, he, el (locales declarados: en_US, pt_BR, es_419, fr_CA) |
| Licencia | nerdados-community-license (other, ver LICENSE) |
| Formato de pesos | Safetensors (BF16) y GGUF (`Q4_K_M`, `Q8_0` + `mmproj-F16`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` (licencia Apache-2.0) y se adapta al dominio de ciberseguridad defensiva. La arquitectura base es un transformer denso multimodal de la familia Gemma 4, con codificador de audio nativo y proyector multimodal `mmproj-F16` para visión y audio en los formatos GGUF. El control de razonamiento es binario (`off`/`on`) y se gestiona mediante etiquetas think en la plantilla de chat, expuestas como `enable_thinking` o `reasoning_effort="none"`. No se especifican en la ficha el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La ficha declara verificación clean-room (`Clean-Room Verified: True`), con un `NOTICE` y `LICENSE-APACHE-2.0` separados, y una compuerta de evaluación fail-closed aprobada con 99,47 %, 0 % de falsos positivos sobre tráfico benigno y 0 brechas de inyección de prompt OWASP ASI01. El modelo está diseñado para operar bajo sensores deterministas de capa 0, Model Armor, RBAC y reglas de compromiso (RoE) firmadas criptográficamente dentro de Nerbot Security. No se detalla si hubo entrenamiento específico de seguridad o solo ajuste de prompt y plantilla.

## Capacidades

- Generación de texto y razonamiento con modo thinking binario (`off`/`on`).
- Multimodalidad nativa: texto, imagen, vídeo, audio y documento.
- Soporte de tool calling y function calling compatible con el esquema OpenAI (`tools`/`tool_calls`) y con clientes MCP.
- Ejecución estricta de JSON y tool calls en modo `off`, orientado a agentes automatizados de baja latencia.
- Razonamiento multi-paso en modo `on` para triaje profundo de incidentes y análisis de seguridad.
- Capacidades multilingües en inglés, portugués, español, francés, hebreo y griego; locales declarados en_US, pt_BR, es_419 y fr_CA.
- Enfoque de seguridad gobernada: triaje de defensa autónoma, síntesis de reglas defensivas, remediación de postura de seguridad en hosts, analítica de seguridad y evaluación blue/purple/red autorizada bajo RoE firmadas.
- Compatible con endpoints OpenAI y despliegue en vLLM, GPUStack, SGLang, Vertex AI, llama.cpp, LM Studio, Ollama y Open WebUI.

## Casos de uso

- Triaje de alertas de seguridad en SOC: el modelo procesa tickets y logs en modo `off` para clasificar severidad y emitir JSON estructurado con baja latencia, aprovechando su contexto de 131.072 tokens para incluir trazas largas de incidentes sin truncar.
- Generación de reglas defensivas: síntesis de reglas de detección (Sigma, YARA, Suricata) a partir de descripciones textuales o capturas de tráfico, con salida JSON validada mediante tool calling.
- Remediación de postura de seguridad en hosts: análisis de configuraciones y salidas de auditoría (texto y documentos) para proponer cambios concretos y verificables en endpoints Linux y Windows.
- Análisis multimodal de evidencia: inspección de capturas de pantalla, vídeos de sesión o grabaciones de audio de incidentes gracias a los codificadores de imagen, vídeo y audio nativos.
- Atención y soporte de seguridad en múltiples idiomas: gestión de conversaciones multi-turno en inglés, portugués, español y francés con contexto largo para equipos distribuidos.
- Agentes de validación autorizada (blue/purple/red): ejecución de evaluaciones dentro de reglas de compromiso firmadas, con razonamiento en modo `on` para análisis complejo y trazas auditables.
- Despliegue edge en defensa perimetral: inferencia local en GPUs de 6-8 GB o CPU con 8 GB de RAM usando GGUF `Q4_K_M`, adecuado para entornos con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la compuerta de evaluación fail-closed: 99,47 % de aprobación, 0 % de falsos positivos sobre tráfico benigno y 0 brechas de inyección de prompt OWASP ASI01.

## Requisitos de hardware

- VRAM estimada (según la ficha del autor):
  - GGUF `Q4_K_M`: 3,42 GB de pesos + 0,98 GB de `mmproj-F16`; mínimo 6 GB de VRAM con `ctx=8192`, recomendado 8 GB con `ctx=32768+` multimodal.
  - GGUF `Q8_0`: 4,95 GB de pesos + 0,98 GB de `mmproj-F16`; mínimo 8 GB de VRAM con `ctx=8192`, recomendado 12 GB con `ctx=32768+`.
  - Safetensors `BF16`: 10,3 GB; mínimo 16 GB de VRAM, recomendado 24 GB para fine-tuning o contexto largo.
- CPU-only: mínimo 8 GB de RAM (`Q4_K_M`, `ctx=8192`), recomendado 12-16 GB según cuantización.
- GPU recomendadas: L4, L40S y H100 en servidor (con opción `--quantization fp8` para reducir VRAM a la mitad); en consumer, GPUs de 8-12 GB (RTX 3060/4060/4070) para GGUF cuantizado.
- Opciones de despliegue: vLLM (con `--tool-call-parser gemma4` y `--reasoning-parser gemma4`), GPUStack, SGLang, Vertex AI/Cloud Run GPU con contenedor vLLM, llama.cpp, LM Studio, Ollama y Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nerbot Sentinel Lite | no disponible (base Gemma 4 E2B) | 131.072 | Sí (texto, imagen, vídeo, audio, documento) | nerdados-community-license | Hugging Face, GGUF + Safetensors |
| Nerbot Sentinel Nano | no disponible | no disponible | Sí (VLM) | nerdados-community-license | Hugging Face, ~500 MB-1,7 GB Q4 + mmproj |
| google/gemma-4-E2B-it | no disponible | no disponible en la información | Sí (base multimodal) | Apache-2.0 | Hugging Face |
| Alternativas generalistas de ~2B densas | no disponible | no disponible | Parcial | Variable | No disponible en la información |

La única comparativa explícita en la ficha del autor es con Nerbot Sentinel Nano (misma familia, tier público comunitario, orientado a CPU/edge/móvil con ~500 MB-1,7 GB en Q4 + mmproj y foco en Sentinel Layer 1 Brain y operaciones blue/red/purple). El modelo base `google/gemma-4-E2B-it` es la referencia directa con licencia Apache-2.0. No se dispone de datos de rendimiento comparado frente a alternativas generalistas.

## Limitaciones y advertencias

- Licencia `nerdados-community-license` (categoría "other"): las condiciones de uso comercial no están detalladas en la información disponible; es necesario revisar el archivo `LICENSE` antes de uso en producción.
- Modelo especializado en ciberseguridad defensiva y validación autorizada: el uso ofensivo o fuera de reglas de compromiso firmadas queda fuera del diseño declarado.
- El control de razonamiento es binario (`off`/`on`), sin niveles graduados; no permite ajuste fino de esfuerzo de cómputo.
- Riesgo de alucinación no cuantificado en la información disponible; los resultados de seguridad deben validarse con sensores deterministas de capa 0 y Model Armor, tal como propone el diseño.
- Idiomas soportados limitados a en, pt, es, fr, he y el; no se declara cobertura de otros idiomas.
- Los tamaños de parámetros no están disponibles y la ficha advierte explícitamente que el recuento de parámetros de Hugging Face no debe usarse para inferir tamaño de pesos ni VRAM.
- El tamaño del repositorio (115,3 GB) incluye múltiples formatos y artefactos; no debe confundirse con el tamaño de los pesos individuales.
- Compuerta de evaluación declarada por el autor (99,47 %, 0 % FP, 0 brechas OWASP ASI01): no se aportan detalles del conjunto de evaluación ni del protocolo, por lo que debe interpretarse como dato del autor y no como validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/nerdados/nerbot-sentinel-lite
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo hermano (Nerbot Sentinel Nano): https://huggingface.co/nerdados/nerbot-sentinel-nano
- Miniatura: https://huggingface.co/nerdados/nerbot-sentinel-lite/resolve/main/assets/nerbot-sentinel-lite.png
- Licencia: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/LICENSE
- Aviso legal: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/NOTICE
- Licencia Apache 2.0 del modelo base: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/LICENSE-APACHE-2.0
