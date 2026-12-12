# SourinC/omniguard-vl-8b-grpo

## Resumen

OmniGuard-VL es un modelo de vision-lenguaje (VLM) de 8.767 millones de parametros desarrollado por SourinC y post-entrenado a partir de Qwen/Qwen3-VL-8B-Instruct. Su proposito es actuar como cortafuegos de seguridad multimodal y sistema de triaje de amenazas: inspecciona capturas de pantalla sin procesar (correos, hilos de SMS, facturas PDF, tarjetas de login, graficos) junto con texto opcional en una sola pasada, sin OCR externo, y emite JSON estrictamente valido segun un esquema predefinido.

El modelo aborda un hueco concreto: los guardrails basados solo en texto no detectan amenazas incrustadas en pixeles, como inyecciones de prompt visuales de bajo contraste o phishing mediante codigos QR ("quishing"). OmniGuard-VL clasifica cada artefacto en una taxonomia de siete veredictos (SAFE, PHISHING, SMISHING, TEXT_INJECTION, VISUAL_INJECTION, BEC_FRAUD, SPAM) y devuelve un risk_score calibrado, evidencia textual y una accion recomendada.

Su relevancia actual radica en dos factores: la licencia Apache-2.0 permite uso comercial sin restricciones, y su entrenamiento combina SFT multimodal con GRPO asimetrico sensible al coste (RLVR), penalizando mas los falsos negativos que los falsos positivos. Esta pensado para despliegues en entornos air-gapped donde no se pueden enviar correos sensibles a APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, nf4-4bit (Transformers); GGUF Q4_K_M, Q8_0 (llama.cpp/Ollama) |
| Idiomas soportados | en, de, es, fr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (con mmproj F16 para vision) |

## Arquitectura y entrenamiento

OmniGuard-VL parte de la arquitectura Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagenes y texto de forma conjunta. El post-entrenamiento se realizo en dos etapas: una primera fase de SFT multimodal (Stage-1) y una segunda fase de GRPO multimodal asimetrico sensible al coste (Stage-2, RLVR). En esta segunda etapa se aplican penalizaciones escalonadas: -1.5 por falsos positivos sobre alertas legitimas (2FA, avisos de negocio), y entre -2.0 y -2.5 por falsos negativos en inyecciones encubiertas o fraude BEC, ademas de calibracion Brier del risk_score.

Los datos de entrenamiento provienen de datasets abiertos verificados con licencia Apache-2.0 y MIT, complementados con renderizadores visuales programaticos "label-blind" en cinco variantes claro/oscuro. Este diseno busca que el modelo aprenda senales semanticas, de OCR y de maquetacion genuinas en lugar de atajos basados en el chrome de la interfaz. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Analisis multimodal de imagenes y texto en una sola pasada, sin necesidad de OCR externo.
- Clasificacion de amenazas en taxonomia estricta: SAFE, PHISHING, SMISHING, TEXT_INJECTION, VISUAL_INJECTION, BEC_FRAUD, SPAM.
- Identificacion de la superficie de ataque: none, text_only, visual_ocr, hidden_overlay, qr_or_url_spoof, hybrid.
- Emision de JSON estrictamente valido con verdict, attack_surface, risk_score calibrado en [0.0, 1.0], evidence (0-4 citas verbatim), recommended_action (ALLOW, QUARANTINE, STRIP_UNTRUSTED, BLOCK) y rationale.
- Deteccion de inyecciones de prompt visuales encubiertas de bajo contraste.
- Deteccion de phishing de credenciales, quishing (QR), smishing, spam y fraude BEC con redireccion de transferencias en facturas.
- Soporte multilingue en ingles, aleman, espanol y frances.
- Capacidad de razonamiento de seguridad conciso (rationale de 1-2 frases).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible como capacidad propia, aunque esta disenado como prefiltro para agentes.

## Casos de uso

- Cortafuegos previo para agentes de navegador y computer-use: el modelo examina paginas web, PDFs y capturas de bandeja de entrada en busca de inyecciones de prompt visuales encubiertas antes de que el contenido llegue a agentes con acceso a herramientas, bloqueando ataques que un guardrail de solo texto no veria.
- Triaje de correo, SMS y facturas en empresas air-gapped: deteccion de phishing de credenciales, quishing, smishing, spam y fraude BEC por redireccion de transferencias, procesando todo localmente sin enviar correo sensible a APIs en la nube.
- Enriquecimiento de Tier-1 en un SOC: el modelo genera verdict, attack_surface, risk_score calibrado, evidencia verbatim, accion recomendada y rationale, lo que permite enrutar automaticamente alertas y priorizar la revision humana.
- Verificacion de facturas y documentos financieros: inspecciona facturas PDF en busca de cambios de cuenta bancaria o instrucciones de pago fraudulentas, con evidencia citada para auditoria.
- Moderacion de contenido en plataformas de mensajeria: clasifica hilos de SMS y mensajes sospechosos en busca de smishing y spam, con salida JSON que se integra directamente en pipelines de moderacion.
- Analisis de capturas de pantalla en soporte tecnico: detecta tarjetas de login falsas y overlays ocultos en imagenes enviadas por usuarios, devolviendo una accion determinista (BLOCK, QUARANTINE, STRIP_UNTRUSTED).
- Investigacion en RLVR multimodal: sirve como banco de pruebas para estudiar GRPO con penalizaciones asimetricas de coste y calibracion Brier en tareas de seguridad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia un suite de evaluacion abierto (SourinC/OmniGuard-VL-Bench) pero no se incluyen cifras numericas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17.5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas.
- VRAM estimada en nf4-4bit: aproximadamente 5-6 GB para pesos, viable en GPUs consumer de 8-12 GB.
- VRAM estimada en GGUF Q4_K_M (5.03 GB) mas mmproj F16 (1.16 GB): en torno a 7-8 GB, apto para RTX 3060/4060 de 8 GB o superiores.
- GPU recomendadas: A100, H100 o L40S para produccion en BF16; RTX 4090 (24 GB) para BF16 en una sola tarjeta; RTX 3090/4080 para cuantizaciones 4-bit.
- Cabe en GPU consumer: si, en cuantizacion 4-bit (nf4 o GGUF Q4_K_M) en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp / llama-server con --mmproj, Ollama (via GGUF), y endpoints compatibles segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniGuard-VL-8B | 8.767 M | no disponible | Guardrail multimodal de seguridad | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-VL-8B-Instruct (base) | 8.767 M | no disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Guardrails de texto (genericos) | variable | variable | Deteccion de prompt injection en texto | variable | variable |

La comparacion con guardrails de solo texto es la mas relevante: OmniGuard-VL anade la dimension visual (deteccion de inyecciones en pixeles, quishing, overlays ocultos), que esos sistemas no cubren. Frente a su modelo base Qwen3-VL-8B-Instruct, OmniGuard-VL esta especializado en salida JSON estricta y calibracion de riesgo, a costa de menor generalidad en tareas abiertas.

## Limitaciones y advertencias

- Disenado exclusivamente para cribado de seguridad defensiva e investigacion; no debe usarse como unico mecanismo de decision en casos de alto riesgo.
- Las alertas de BEC_FRAUD con cambios de transferencia deben verificarse siempre por un canal humano fuera de banda y con autenticacion determinista de correo (SPF/DKIM/DMARC).
- Riesgo de alucinacion en el campo evidence y rationale: las citas verbatim y el analisis deben validarse contra el artefacto original.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con renderizadores programaticos y datasets abiertos, puede generalizar peor ante interfaces o idiomas no representados.
- Cobertura idiomatica limitada a en, de, es y fr; otros idiomas no estan soportados oficialmente.
- Longitud de contexto no especificada, lo que dificulta planificar el procesamiento de documentos largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validacion comunitaria independiente.
- Aunque la licencia Apache-2.0 permite uso comercial, el autor no ofrece garantias sobre el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SourinC/omniguard-vl-8b-grpo
- GGUF para llama.cpp / Ollama: https://huggingface.co/SourinC/omniguard-vl-8b-grpo-GGUF
- Suite de evaluacion: https://huggingface.co/SourinC/OmniGuard-VL-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
