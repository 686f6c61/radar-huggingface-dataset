# nerdados/nerbot-sentinel-nano

## Resumen

Nerbot Sentinel Nano es un modelo de lenguaje y visión multimodal de tipo edge, desarrollado por Nerdados a partir de `ibm-granite/granite-vision-4.1-4b` de IBM. Está especializado en ciberseguridad defensiva: triaje autónomo de vulnerabilidades, síntesis de reglas defensivas, evaluación de postura de seguridad en hosts y análisis de seguridad. Se distribuye bajo la licencia comunitaria `nerdados-community-license` y está pensado tanto para su uso dentro de la plataforma Nerbot Security como para investigación en ciberseguridad no comercial.

El modelo cuenta con 3.997.203.904 parámetros (aproximadamente 4B) y una ventana de contexto de 16.384 tokens. Acepta entradas de texto, imagen y documento de forma nativa, con una arquitectura basada en IBM Granite Vision 4.1 que incorpora DeepStack Vision y soporte nativo de tool calling. Está optimizado para generar JSON directo y llamadas a herramientas sin sobrecarga de tokens de razonamiento en cadena, lo que reduce la latencia en despliegues de borde.

Su relevancia actual radica en la combinación de un tamaño compacto (desplegable en GPUs de consumo e incluso en CPU) con capacidades multimodales y de tool calling orientadas a operaciones de seguridad. La disponibilidad de pesos en safetensors BF16 y en GGUF cuantizado (Q4_K_M y Q8_0) con proyector multimodal separado facilita su integración en entornos locales, móviles y en la nube mediante vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IBM Granite Vision 4.1 4B (transformer multimodal con DeepStack Vision y tool calling nativo) |
| Parametros totales | 3.997.203.904 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (4-bit), GGUF Q8_0 (8-bit), Safetensors BF16; FP8 en GPUs Ada/Hopper vía vLLM |
| Idiomas soportados | en, pt, es, fr, he, el (locales declarados: en_US, pt_BR, es_419, fr_CA) |
| Licencia | nerdados-community-license (licencia comunitaria propia; modelo base Apache-2.0) |
| Formato de pesos | safetensors (BF16, raíz del repo), GGUF (Q4_K_M, Q8_0), proyector multimodal mmproj F16 |

## Arquitectura y entrenamiento

El modelo se construye sobre IBM Granite Vision 4.1 4B, un transformer multimodal que combina un codificador visual con un modelo de lenguaje y que incorpora DeepStack Vision para el procesamiento de imágenes. La arquitectura está orientada a despliegues edge y móviles en CPU, con soporte nativo de tool calling y una plantilla Jinja de Granite actualizada que admite contenido tipado multimodal y herramientas compatibles con OpenAI y MCP. El modo de inferencia está diseñado para generar JSON directo y llamadas a herramientas sin los tokens adicionales que introduciría un modo de razonamiento en cadena, lo que se traduce en menor latencia.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo ha sido verificado en régimen de clean-room y que se distribuye junto con avisos de licencia (`NOTICE` y `LICENSE-APACHE-2.0`). El ajuste específico para dominios de ciberseguridad (triaje defensivo, síntesis de reglas, remediación de postura) se presenta como el foco del desarrollo, aunque no se especifican los datos ni el procedimiento de ajuste empleados.

## Capacidades

- Generación de texto y razonamiento orientado a dominios de seguridad.
- Procesamiento multimodal nativo de texto, imagen y documento.
- Generación directa de JSON y de llamadas a herramientas (tool calling), con soporte de plantilla OpenAI/MCP y contenido tipado.
- Soporte de agentes y razonamiento multi-paso para flujos de triaje y remediación.
- Capacidades multilingües en inglés, portugués, español, francés, hebreo y griego (locales declarados: en_US, pt_BR, es_419, fr_CA).
- Modo de inferencia de baja latencia sin sobrecarga de tokens de razonamiento en cadena.
- Integración con la plataforma Nerbot Security mediante sensores deterministas de capa 0, Model Armor, RBAC y reglas de enfrentamiento (RoE) firmadas criptográficamente.
- Pipeline de audio disponible a través de la herramienta externa `nerbot_transcribe_media` (no es una modalidad nativa del modelo).

## Casos de uso

- Triaje autónomo de vulnerabilidades: el modelo recibe informes y capturas de pantalla de hallazgos de seguridad y genera una clasificación estructurada en JSON con severidad, vector de ataque y recomendación, aprovechando su capacidad multimodal y su contexto de 16.384 tokens para procesar varios hallazgos en una sola pasada.
- Síntesis de reglas defensivas: a partir de descripciones textuales o imágenes de configuraciones, el modelo genera reglas de detección y políticas de remediación en formato estructurado, adecuado para pipelines automatizados de respuesta.
- Evaluación de postura de seguridad en hosts: el modelo analiza capturas de configuración y salidas de herramientas y propone pasos de remediación concretos, integrándose en flujos de agentes multi-paso dentro de la plataforma Nerbot Security.
- Análisis de seguridad asistido en el borde: al caber en GPUs de 4-6 GB de VRAM o en CPU con 6-8 GB de RAM, permite desplegar asistencia de seguridad local en portátiles, dispositivos móviles o Raspberry Pi 5 sin enviar datos sensibles a la nube.
- Asistencia en evaluaciones autorizadas blue/red/purple: el modelo puede apoyar la validación de seguridad bajo reglas de enfrentamiento firmadas, generando hipótesis de prueba y resúmenes de resultados en un entorno gobernado.
- Automatización de atención y documentación de seguridad: con su plantilla de tool calling compatible con OpenAI y MCP, puede integrarse en clientes como LM Studio, Open WebUI, Cline o Continue para consultar herramientas internas y redactar informes de incidentes.
- Procesamiento de documentos e imágenes en flujos de cumplimiento: la entrada nativa de documentos e imágenes permite extraer y clasificar información de políticas y evidencias en idiomas como inglés, portugués, español o francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - GGUF Q4_K_M: ~1,96 GB de pesos más ~1,08 GB del proyector multimodal F16; mínimo 4 GB de VRAM con contexto de 4096 y recomendado 6 GB con contexto de 8192 multimodal.
  - GGUF Q8_0: ~3,37 GB de pesos más ~1,08 GB del proyector multimodal F16; mínimo 6 GB de VRAM con contexto de 4096 y recomendado 8 GB con contexto de 8192 multimodal.
  - Safetensors BF16: ~7,6 GB; mínimo 10 GB de VRAM y recomendado 16 GB para ajuste fino.
- GPU recomendadas: NVIDIA L4, L40S y H100 para despliegue en vLLM (con `--quantization fp8` en Ada/Hopper para reducir VRAM); GPUs de consumo con 4-8 GB de VRAM para GGUF.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M o Q8_0 en GPUs de 4-8 GB de VRAM.
- CPU-only: mínimo 6 GB de RAM en modo solo texto y 8 GB de RAM con visión (CPU, Android, iOS, Raspberry Pi 5); 16 GB de RAM para BF16.
- Opciones de despliegue: llama.cpp / llama-server con `--jinja`, LM Studio, Ollama, Open WebUI, Cline, Continue, OpenCode, vLLM, GPUStack, SGLang y Google Cloud Vertex AI / Cloud Run GPU con contenedor vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nerbot Sentinel Nano | ~4B | 16.384 | texto, imagen, documento | nerdados-community-license | pública (Hugging Face) |
| IBM Granite Vision 4.1 4B (modelo base) | ~4B | no disponible | texto, imagen | Apache-2.0 | pública (Hugging Face) |
| Nerbot Sentinel Lite | no disponible | no disponible | no disponible | nerdados-community-license | pública (Hugging Face) |
| Nerbot Sentinel Pro | 26B-A4B (MoE) | no disponible | no disponible | nerdados-proprietary | privada (Nerdados Cloud) |

## Limitaciones y advertencias

- La licencia `nerdados-community-license` es una licencia comunitaria propia; el uso comercial fuera de la plataforma Nerbot Security puede estar restringido. Es necesario revisar el archivo `LICENSE` antes de cualquier despliegue en producción.
- El modelo está diseñado para operaciones defensivas y validación de seguridad autorizada; su uso en actividades ofensivas no autorizadas queda fuera del ámbito previsto.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluaciones de robustez, por lo que el riesgo de alucinación en dominios de seguridad no está cuantificado.
- El contexto está limitado a 16.384 tokens, inferior al de modelos de mayor tamaño; los flujos que requieran documentos muy extensos deberán fragmentarse.
- Aunque la model card declara soporte de hebreo y griego en los tags de idioma, los locales de despliegue declarados se limitan a en_US, pt_BR, es_419 y fr_CA; el rendimiento en otros idiomas no está documentado.
- La información sobre datos de entrenamiento, ajuste y evaluación es escasa, lo que dificulta auditar el comportamiento del modelo en producción.
- El pipeline de audio no es nativo: depende de la herramienta externa `nerbot_transcribe_media`.
- La fecha de creación del repositorio (2026-12-10) y la versión declarada (`1.3-2026.12`) deben verificarse contra el estado real del repositorio antes de fijar una versión en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdados/nerbot-sentinel-nano
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Modelo de la familia (Lite): https://huggingface.co/nerdados/nerbot-sentinel-lite
- Licencia del modelo: https://huggingface.co/nerdados/nerbot-sentinel-nano/blob/main/LICENSE
- Aviso de clean-room: https://huggingface.co/nerdados/nerbot-sentinel-nano/blob/main/NOTICE
- Licencia Apache-2.0 del modelo base: https://huggingface.co/nerdados/nerbot-sentinel-nano/blob/main/LICENSE-APACHE-2.0
