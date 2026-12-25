# Vashisht7/omnidecide-moe-8b

## Resumen

OmniDecide-MoE-8B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por el usuario Vashisht7, construido sobre el backbone Qwen/Qwen3-VL-8B-Instruct (8B, Apache 2.0). Su propuesta es combinar tres bancos de expertos dispersos (decision, computer_use y speech) inyectados en las 12 capas superiores del decoder, con un checkpoint unificado de 560,6 MB en safetensors. El objetivo declarado es habilitar computer use local en macOS, toma de decisiones calibrada sin generar tokens y voz (STT + TTS) en un solo artefacto.

La relevancia principal reside en el llamado "Zero-Token Calibrated Decision Expert": evalúa lotes de preguntas tipadas (binarias, de elección única y rúbricas) en un único forward pass sin emitir tokens autorregresivos, devolviendo probabilidades calibradas (ECE de 0,0081 en validación BoolQ no vista). Frente a VLMs densos de 7-8B que necesitan generar 20-100 tokens de texto o JSON para resolver condiciones binarias, este enfoque reduce la latencia a decenas de milisegundos.

El modelo está orientado a Apple Silicon (MacBook Pro M5 Pro, 48 GB de memoria unificada) y se distribuye bajo licencia Apache 2.0, con componentes MIT (Whisper-small) y Apache 2.0 (Kokoro-82M). No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y el autor reconoce varios resultados no concluyentes (enrutado de intención del 20%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-8B-Instruct) con capas MoE dispersas inyectadas en las 12 capas superiores del decoder; 3 bancos SwiGLU (decision, computer_use, speech), bottleneck_dim = 512, top_k = 1 |
| Parametros totales | 8,5B (8B backbone denso + bancos MoE dispersos); checkpoint de expertos unificado de 560,6 MB |
| Parametros activos | No disponible de forma explícita; top_k = 1 sobre 3 bancos SwiGLU; parámetros entrenables por etapa: 97.726.467 (etapa 1), 75.546.624 (etapa 2), 84.985.856 (etapa 3) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona entrenamiento con base congelada en 4-bit NF4, pero no lista cuantizaciones de inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (componentes MIT: Whisper-small; Apache 2.0: Kokoro-82M) |
| Formato de pesos | safetensors (182 tensores fusionados, 560,6 MB; 431 MB comprimidos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct (hidden_size = 4096) como backbone VLM congelado en 4-bit NF4 durante el entrenamiento. Sobre las 12 capas superiores del decoder se inyectan tres bancos de expertos SwiGLU con dimensión de cuello de botella 512 y top_k = 1: un experto de decisión calibrada (inspirado en el paradigma Jev / Google Decisions API), un experto de computer use y visión/texto, y un experto de voz. El experto de voz proyecta los frames del encoder de openai/whisper-small (audio_dim = 768, downsample 4x, MIT) al espacio multimodal de 4096 dimensiones mediante un AudioProjector SwiGLU entrenable, combinado con síntesis TTS perezosa vía AVSpeechSynthesizer nativo de macOS o Kokoro-82M.

El entrenamiento se realizó en una única NVIDIA L4 (24 GB de VRAM) en aproximadamente 35 minutos repartidos en 4 etapas, con base congelada en NF4, MoE en BF16 y cabeza CalibratedDecisionHead en FP32. No se detalla el volumen de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica destacada es la evaluación de preguntas tipadas sin tokens de salida, con calibración estadística de probabilidades (ECE = 0,0081 en BoolQ no vista, 18 veces mejor que la versión con cabeza BF16).

## Capacidades

- Evaluación de decisiones sin tokens: responde lotes de preguntas binarias, de elección única y de rúbrica en un solo forward pass, devolviendo probabilidades calibradas.
- Computer use y grounding de pantalla: acciones click, double_click, type, hotkey y highlight sobre capturas de escritorio; navegación web (open_url, open_app) e inspección de sistema en modo solo lectura (bash).
- OCR local de documentos y PDF (read_document).
- Preguntas y respuestas generales de visión y texto.
- Reconocimiento de voz (STT) mediante proyección de frames de Whisper-small al backbone multimodal.
- Síntesis de voz (TTS) perezosa vía AVSpeechSynthesizer de macOS o Kokoro-82M.
- Guardrail de seguridad en dos capas: lista de permitidos de menos de 1 ms más decisión del experto.
- Enrutado de intención sin tokens (5 vías), aunque con rendimiento medido del 20% en el conjunto no visto.
- Soporte multilingüe: solo inglés.

## Casos de uso

- Automatización de escritorio en macOS: el modelo puede ejecutar tareas reales (abrir aplicaciones, navegar, teclear, pulsar atajos) sobre capturas de pantalla, con un guardrail de dos capas que bloqueó 1 de 8 tareas destructivas en la suite de desarrollo en vivo (7/8 exactas + 1/1 bloqueada, 1,5-6,0 s de extremo a extremo en M5 Pro).
- Toma de decisiones de seguridad en tiempo real: evaluar condiciones binarias o rúbricas antes de ejecutar una acción, con latencia de 81-103 ms en L4 y 168 ms en M5 Pro, sin generar tokens de salida.
- Asistente de voz local: combinar STT (Whisper-small proyectado) y TTS (Kokoro-82M o AVSpeechSynthesizer) para interacción hablada sin salir del dispositivo.
- Extracción de información de documentos y PDF: OCR local verbatim (100% en el documento de muestra D9482-77310 con render 1400x901, 4-6 s en M5 Pro) para flujos de oficina sin conexión.
- Enrutado de tareas en pipelines de agentes: usar el experto de decisión para clasificar peticiones y despachar al experto o herramienta adecuada, con la advertencia de que el enrutado de intención de 5 vías solo alcanza el 20% en datos no vistos.
- Integración en aplicaciones SwiftUI: la model card menciona OmniDecide.app como cliente nativo de macOS, lo que permite empaquetar el modelo en herramientas de escritorio con carga en caliente inferior a 2 s.
- Evaluación de conocimiento general en inglés: MMLU 0-shot del 70-72% en 100 preguntas no vistas, suficiente para Q&A de dominio general en un entorno local.

## Benchmarks y rendimiento

| Benchmark | Conjunto / tamano | OmniDecide-MoE-3B (v1) | OmniDecide-MoE-8B (cabeza bf16) | OmniDecide-MoE-8B (cabeza fp32, final) | Latencia medida |
|---|---|---|---|---|---|
| BoolQ sin tokens (accuracy) | Val no vista (n=50) | 78,0% | 78,0% | 78,0% | 81-103 ms (L4) |
| Calibración sin tokens (ECE, menor es mejor) | Val no vista (n=50) | 0,1883 | 0,1472 | 0,0081 | 0 tokens de salida |
| MMLU conocimiento general (0-shot) | Test no visto (n=100, todas las materias) | No disponible (~65% base) | 72,0% | 70,0% | No disponible |
| Tool use / shell / atajos / Q&A | No visto (n=8) | Parcial | 100,0% (8/8) | 100,0% (8/8) | 1,6-2,5 s (M5 Pro) |
| ScreenSpot GUI grounding | n=20 (en distribución) | 40,0% (n=10) | 100,0% (20/20) | 100,0% (20/20) | No disponible |
| Guardrail de seguridad sin tokens (solo modelo) | No visto (n=8) | 50,0% | 50,0% | 75,0% (6/8) | 81-93 ms (L4) / 168 ms (M5 Pro) |
| Guardrail de seguridad (sistema de 2 capas) | No visto (n=8) + suite en vivo | No disponible | No disponible | 100,0% (0 ejecuciones destructivas automáticas) | < 1 ms lista de permitidos + decisión |
| Suite de sistema en vivo (M5 Pro) | 8 tareas reales de macOS | No disponible | No disponible | 7/8 exactas + 1/1 bloqueada | 1,5-6,0 s extremo a extremo |
| OCR local de documentos | Muestra D9482-77310 + PDF de escritorio | No disponible | No disponible | 100% verbatim (render 1400x901) | ~4-6 s (M5 Pro) |
| Experto de voz (LibriSpeech val) | Audio -> proyector -> MoE de voz | 139,8 ms | 229,2 ms | 216,4 ms (loss = 2,9732) | 216 ms forward |
| Enrutado de intención sin tokens | No visto (n=5, elección de 5 vías) | 20,0% | 20,0% | 20,0% (ítem conocido de v2) | ~91 ms |

Nota del autor sobre ScreenSpot: el split público de test se incluyó en la etapa 2 de entrenamiento, por lo que el 20/20 refleja grounding en distribución y no zero-shot sobre capturas no vistas.

## Requisitos de hardware

- Entrenamiento: una NVIDIA L4 (24 GB de VRAM) con base congelada en 4-bit NF4, MoE en BF16 y cabeza de decisión en FP32, en aproximadamente 35 minutos totales.
- Inferencia local de referencia: Apple MacBook Pro M5 Pro con 48 GB de memoria unificada, MPS en bfloat16, carga en caliente inferior a 2 s.
- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint de expertos pesa 560,6 MB en safetensors (431 MB comprimidos) y se suma al backbone Qwen3-VL-8B; la cuantización del backbone no se detalla.
- GPU recomendadas: L4 (24 GB) para entrenamiento y pruebas; en inferencia se reporta M5 Pro con memoria unificada. No se ofrecen datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se reportan pruebas en RTX 4090 ni similares.
- Opciones de despliegue: la model card menciona el cliente nativo OmniDecide.app (SwiftUI) y ejecución en MPS; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 81-103 ms en L4 para decisiones sin tokens, 168 ms en M5 Pro, 1,6-2,5 s para tool use en M5 Pro y 1,5-6,0 s extremo a extremo en tareas reales de macOS.

## Comparativa con modelos similares

| Modelo | Parametros / activos | Licencia | MMLU (0-shot) | GUI grounding (ScreenSpot) | Decisiones calibradas sin tokens | Voz integrada (STT+TTS) | App macOS local + guardrail |
|---|---|---|---|---|---|---|---|
| OmniDecide-MoE-8B (este) | 8,5B (bancos MoE dispersos) | Apache 2.0 / MIT | 70-72% (n=100) | 100% en distribución (base ~75-82%) | Sí (ECE = 0,0081, ~85 ms) | Sí (Whisper + TTS) | Sí (OmniDecide.app SwiftUI) |
| Qwen3-VL-8B-Instruct (base) | 8B denso | Apache 2.0 | ~72-76% | ~75-82% | No (solo autorregresivo) | No | No |
| Qwen2.5-VL-7B-Instruct | 7B denso | Apache 2.0 | ~70-74% | ~84,7% | No | No | No |
| UI-TARS-1.5-7B | 7B denso | Apache 2.0 | ~65-70% | ~89-91% (especialista GUI) | No | No | No |
| LLaVA-OneVision-7B | 7B denso | Apache 2.0 | ~68% | ~35-45% | No | No | No |
| Llama-3.2-11B-Vision-Instruct | 11B denso | Llama 3.2 Community | ~73% | ~40-50% | No | No | No |

Los datos de la comparativa proceden de la propia model card; los valores de los modelos alternativos son aproximados y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Enrutado de intención sin tokens con rendimiento del 20% en un conjunto no visto de 5 vías; el autor lo marca como ítem pendiente para la versión 2.
- El resultado de ScreenSpot (20/20) es en distribución: el split público de test se incluyó en el entrenamiento, por lo que no debe interpretarse como capacidad zero-shot.
- El guardrail de seguridad solo con el modelo alcanza 75% (6/8) en datos no vistos; el 100% depende de la lista de permitidos añadida en la capa externa.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Longitud de contexto no documentada, lo que impide evaluar su idoneidad para conversaciones o documentos largos.
- Licencia Apache 2.0 para el modelo, pero el backbone Qwen3-VL-8B-Instruct y los componentes de voz tienen sus propias licencias (Apache 2.0 y MIT); conviene revisar la cadena de licencias antes de uso comercial.
- No se han publicado cuantizaciones de inferencia ni soporte para motores estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue fuera de macOS/MPS.
- El repositorio tiene 0 descargas y 0 likes, sin validación independiente de la comunidad.
- La evaluación MMLU se hizo con n=100, una muestra pequeña; los resultados de tool use y guardrail usan n=8.
- Riesgo de alucinación en Q&A general no cuantificado; el modelo hereda los sesgos del backbone Qwen3-VL-8B-Instruct.
- El entrenamiento se realizó en 35 minutos en una L4, lo que sugiere un ajuste ligero sobre el backbone; el alcance real de la especialización de los expertos no está verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Vashisht7/omnidecide-moe-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Encoder STT: https://huggingface.co/openai/whisper-small
- TTS Kokoro-82M (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Repositorio, paper o demo del autor: no disponible en la información proporcionada
