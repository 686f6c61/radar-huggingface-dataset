# SourinC/omniguard-vl-8b-grpo-GGUF

## Resumen

OmniGuard-VL es un modelo de visión-lenguaje (VLM) de 8.190.735.360 parámetros (~8,2 mil millones) especializado en seguridad defensiva, desarrollado por SourinC. Se construye mediante post-entrenamiento sobre Qwen/Qwen3-VL-8B-Instruct: una primera fase de SFT multimodal seguida de una segunda fase de GRPO multimodal asimétrica y sensible al coste (RLVR). Su propósito es actuar como cortafuegos de seguridad y triaje de amenazas, inspeccionando capturas de pantalla (correos, hilos de SMS, facturas PDF, gráficos, tarjetas de login o códigos QR) junto con texto opcional en una sola pasada, sin OCR externo, y emitiendo JSON estrictamente válido y calibrado.

El modelo aborda un hueco concreto: los guardrails solo de texto no detectan inyecciones de prompt o spam embebidos en píxeles. OmniGuard-VL clasifica la entrada en una taxonomía de amenazas (SAFE, PHISHING, SMISHING, TEXT_INJECTION, VISUAL_INJECTION, BEC_FRAUD, SPAM) y devuelve además la superficie de ataque, una puntuación de riesgo calibrada (Brier), evidencia textual o visual literal, una acción recomendada y una justificación breve.

Esta ficha cubre la variante GGUF del modelo (con fichero mmproj para el codificador visual), pensada para despliegue local con llama.cpp u Ollama, incluida la operación en entornos aislados. La licencia Apache-2.0 permite uso comercial. El modelo es relevante ahora por la proliferación de agentes que navegan y ejecutan herramientas sobre contenido no confiable, donde una pre-inspección visual de las capturas reduce el riesgo de inyecciones encubiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model basado en Qwen3-VL (transformer multimodal imagen-texto); post-entrenamiento SFT + GRPO |
| Parametros totales | 8.190.735.360 (~8,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (5,03 GB), Q8_0 (8,71 GB); mmproj F16 (1,16 GB); tambien BF16 y nf4-4bit en el repo transformers |
| Idiomas soportados | en, de, es, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (+ mmproj GGUF para vision); safetensors BF16 y nf4-4bit en repo companion |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, una arquitectura transformer multimodal que procesa imágenes y texto de forma conjunta. Sobre esa base se aplica un post-entrenamiento en dos etapas: Stage-1 Multimodal SFT y Stage-2 Asymmetric Cost-Sensitive Multimodal GRPO (RLVR). La segunda etapa emplea penalizaciones asimétricas: penalización fuerte a falsos positivos (-1,5) sobre alertas legítimas de doble factor (2FA) y avisos de negocio, y penalización aún mayor a falsos negativos (-2,0 a -2,5) sobre inyecciones encubiertas y fraude BEC, además de calibración Brier de la puntuación de riesgo.

Los datos de entrenamiento combinan datasets abiertos verificados estrictamente como Apache-2.0 y MIT junto con renderizadores visuales programáticos ciegos a etiquetas, en cinco variantes de render claro/oscuro. Este diseño busca evitar atajos (shortcuts) de UI y forzar al modelo a aprender señales semánticas, de OCR y de maquetación reales en lugar de depender del cromo de la interfaz. La salida se restringe a un esquema JSON estricto con campos verdict, attack_surface, risk_score, evidence (0-4 citas literales), recommended_action y rationale.

## Capacidades

- Comprensión de imágenes y texto en una sola pasada (image-text-to-text) sin OCR externo.
- Clasificación de amenazas según taxonomía: SAFE, PHISHING, SMISHING, TEXT_INJECTION, VISUAL_INJECTION, BEC_FRAUD, SPAM.
- Identificación de la superficie de ataque: none, text_only, visual_ocr, hidden_overlay, qr_or_url_spoof, hybrid.
- Emisión de puntuación de riesgo calibrada (Brier) en el rango [0,0, 1,0].
- Extracción de evidencia literal (0-4 citas textuales o señales visuales observadas).
- Recomendación de acción operativa: ALLOW, QUARANTINE, STRIP_UNTRUSTED, BLOCK.
- Generación de justificación breve (1-2 frases) del análisis de seguridad.
- Salida JSON estrictamente válida y compatible con esquema (structured-json), apta para pipelines automatizados.
- Detección de inyecciones de prompt visuales de bajo contraste, quishing (QR), smishing, spam y fraude de redirección de facturas (BEC).
- Capacidades multilingües en inglés, alemán, español y francés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Pre-cortafuegos para agentes de navegador y computer-use: antes de entregar una captura de página web, PDF o bandeja de entrada a un agente que usa herramientas, se pasa la imagen por OmniGuard-VL para detectar inyecciones visuales encubiertas (VISUAL_INJECTION) y bloquear o cuarentenar la entrada según la acción recomendada.
- Triaje de correo, SMS y facturas en empresas con red aislada (air-gapped): el modelo inspecciona capturas de correos y facturas de forma totalmente offline, sin enviar correo sensible a APIs en la nube, detectando phishing de credenciales, quishing y smishing.
- Detección de fraude BEC con redirección de transferencias: al analizar capturas de facturas e hilos de correo, el modelo marca BEC_FRAUD y recomienda verificación fuera de banda, apoyándose en la evidencia literal extraída.
- Enriquecimiento de Tier-1 en un SOC: el JSON estructurado (verdict, attack_surface, risk_score, evidence, recommended_action, rationale) se ingesta directamente en el sistema de tickets o SIEM para priorizar alertas y automatizar el triaje inicial.
- Filtrado de contenido no confiable en pipelines de CI/CD o ingesta documental: se usa como etapa de validación que emite JSON parseable, permitiendo descartar documentos o capturas sospechosas antes de procesarlos con otros modelos.
- Investigación en RLVR multimodal: sirve como referencia para estudiar GRPO con penalizaciones asimétricas de coste, calibración Brier y auditoría libre de atajos mediante los renderizadores ciegos a etiquetas.
- Despliegue en estaciones de trabajo locales: la variante Q4_K_M (5,03 GB) más mmproj F16 (1,16 GB) permite ejecutar el guardrail con llama.cpp u Ollama en hardware de consumo, útil para prototipos y pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una suite de evaluación abierta (SourinC/OmniGuard-VL-Bench) pero no incluye cifras de MMLU, HumanEval, GSM8K ni métricas de detección en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,03 GB de pesos en Q4_K_M más 1,16 GB del mmproj F16, con overhead adicional de contexto y caché KV (los pesos Q8_0 ocupan 8,71 GB más mmproj).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU de 8-12 GB de VRAM debería alojar la variante Q4_K_M con mmproj; para Q8_0 se requiere más margen. Modelos como A100, H100 o RTX 4090 son sobradamente suficientes pero no se han validado explícitamente.
- Cabe en GPU de consumo: sí, la variante Q4_K_M más mmproj F16 es compatible con GPUs de consumo con al menos ~8 GB de VRAM, aunque el dato exacto no está confirmado.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj`), Ollama, y transformers con BF16 o nf4-4bit (repo companion). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniGuard-VL-8B (este) | ~8,2 B | no disponible | Guardrail multimodal de seguridad (JSON estructurado) | Apache-2.0 | GGUF, BF16, nf4-4bit |
| Qwen/Qwen3-VL-8B-Instruct (base) | ~8,2 B | no disponible | VLM generalista instruido | Apache-2.0 | safetensors |
| Guardrails solo texto | no disponible | no disponible | Detección de inyección/spam en texto | variable | variable |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada; el modelo base Qwen3-VL-8B-Instruct es el referente directo por arquitectura y tamaño, mientras que los guardrails solo de texto cubren una superficie de ataque distinta (sin visión).

## Limitaciones y advertencias

- Destinado a seguridad defensiva y a investigación; no debe usarse como única barrera de decisión.
- Las alertas de alto riesgo, especialmente BEC_FRAUD con cambios de transferencia, deben acompañarse de verificación humana fuera de banda y de autenticación determinista de correo (SPF/DKIM/DMARC).
- Riesgo de alucinación en la evidencia extraída: las citas deben tratarse como indicios y validarse contra el artefacto original.
- Sesgos conocidos: no documentados en la información disponible.
- Cobertura de idiomas limitada a inglés, alemán, español y francés; el rendimiento fuera de esos idiomas no está caracterizado.
- Longitud de contexto no especificada, lo que dificulta planificar entradas con capturas o documentos extensos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la atribución de la arquitectura base (Qwen3-VL) y de los datasets de entrenamiento.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación externa es todavía escasa.
- La cuantización Q4_K_M puede degradar la precisión de la calibración del risk_score frente a BF16; no se han publicado métricas comparativas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/SourinC/omniguard-vl-8b-grpo-GGUF
- Repo transformers (BF16 + nf4-4bit): https://huggingface.co/SourinC/omniguard-vl-8b-grpo
- Suite de evaluación abierta: https://huggingface.co/SourinC/OmniGuard-VL-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
