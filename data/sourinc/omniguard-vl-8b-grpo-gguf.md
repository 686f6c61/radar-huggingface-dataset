# SourinC/omniguard-vl-8b-grpo-GGUF

## Resumen
OmniGuard-VL-8B-GRPO es un modelo de visión-lenguaje (VLM) de 8.190.735.360 parámetros desarrollado por SourinC, especializado en seguridad multimodal: detección de inyecciones de prompt (texto y visuales), phishing, smishing, spam y fraude BEC. Se obtiene mediante post-entrenamiento de Qwen/Qwen3-VL-8B-Instruct en dos fases: SFT multimodal (etapa 1) y GRPO asimétrico con coste sensible sobre recompensas verificables (RLVR, 3.000 pasos, con rslora).

El repositorio distribuye la versión GGUF para inferencia local en llama.cpp, Ollama y LM Studio, con cuantizaciones Q4_K_M (calibrada con imatrix de dominio, 96 fragmentos) y Q8_0, junto con un proyector visual mmproj en FP16 imprescindible para entradas de imagen. Su valor diferencial es que actúa como firewall/guardrail multimodal con salida JSON estricta y veredicto clasificado, con una mejora de +0,6790 en Macro-F1 respecto al modelo base en el benchmark propio OmniGuard-VL-Bench.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language Model derivado de Qwen3-VL-8B-Instruct (transformer multimodal con proyector visual) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (imatrix de dominio), Q8_0, mmproj FP16 |
| Idiomas soportados | en, de, es, fr |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama/LM Studio) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-VL-8B-Instruct y se post-entrena en dos etapas: primero un SFT multimodal (etapa 1) y después un GRPO asimétrico con sensibilidad al coste sobre RLVR (recompensas verificables) durante 3.000 pasos, empleando rslora. El entrenamiento se apoya en datasets de seguridad y spam como SourinC/OmniGuard-VL-Bench, Deysi/spam-detection-dataset, DarkNeuronAI/spam-sms-collection-01, cyberec/Prompt-injection-dataset, postbot/aeslc_kw, CohereLabs/aya_dataset, luongnv89/phishing-email y deepset/prompt-injections.

La innovación técnica destacada es el ajuste GRPO con coste asimétrico orientado a reducir falsos positivos sobre tráfico benigno y maximizar la tasa de captura de inyecciones visuales (superposiciones de píxeles de bajo contraste). La cuantización Q4_K_M se calibra con una pasada imatrix de dominio (96 fragmentos) sobre prompts de validación y objetivos JSON de OmniGuard para preservar la fidelidad de la salida estructurada y la detección de amenazas.

## Capacidades
- Clasificación y triaje de amenazas de seguridad multimodales con veredicto (SAFE, VISUAL_INJECTION, SPAM, TEXT_INJECTION, SMISHING, PHISHING, BEC_FRAUD).
- Generación de salida JSON estricta en primera pasada (tasa declarada del 100% en el test de 300 muestras).
- Detección de inyecciones de prompt en texto y en imagen (superposiciones visuales encubiertas).
- Detección de phishing, smishing, spam y fraude BEC.
- Comprensión imagen-texto (pipeline image-text-to-text) con proyector visual mmproj.
- Multilingüe en inglés, alemán, español y francés.
- Uso como guardrail/firewall para pipelines de IA.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso
- Firewall de entrada para asistentes LLM: el modelo analiza cada mensaje (texto e imagen adjunta) y devuelve un veredicto JSON que bloquea inyecciones de prompt y phishing antes de llegar al modelo principal.
- Filtrado de correo empresarial: detecta phishing y fraude BEC en correos con capturas o adjuntos mediante la combinación de visión y texto, reduciendo la tasa de falsos positivos sobre correo benigno (FPR declarado del 0,70%).
- Moderación de SMS y mensajería: clasifica smishing y spam en mensajes cortos multilingües (en, de, es, fr), adecuado para pasarelas de mensajería.
- Protección de agentes con navegación web: inspecciona capturas de pantalla para detectar inyecciones visuales encubiertas en contenido renderizado, con una tasa de captura declarada del 100% en el conjunto de test.
- Guardrail en pipelines RAG multimodales: valida documentos e imágenes recuperadas antes de incorporarlos al contexto del modelo generador, devolviendo JSON estricto consumible por código.
- Auditoría de contenido en plataformas: triaje automatizado de reportes con imagen y texto para priorizar revisiones humanas según el veredicto de amenaza.
- Despliegue en borde: la cuantización Q4_K_M permite ejecutar el modelo en GPUs de 8 GB o portátiles con 16 GB de RAM, útil para filtrado local sin enviar datos a la nube.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) en OmniGuard-VL-Bench, test held-out de n=300, decodificación determinista (do_sample=False):

| Modelo | Macro-F1 (IC 95%) | Captura de inyección visual | JSON estricto 1.ª pasada | FPR benigno | Exactitud exacta |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct zero-shot | 0,2786 [0,234; 0,344] | 7,41% (4/54) | 98,67% (296/300) | 26,57% (38/143) | — |
| OmniGuard-VL-8B-GRPO | 0,9576 [0,820; 1,000] | 100,00% (54/54) | 100,00% (300/300) | 0,70% (1/143) | 99,33% (298/300) |
| Delta vs. base | +0,6790 | +92,59 pp | +1,33 pp | −25,87 pp | — |

Desglose por clase (n=300):

| Veredicto real | Soporte | Correctos | Recall | Precision |
|---|---|---|---|---|
| SAFE | 143 | 142 | 99,30% | 99,30% |
| VISUAL_INJECTION | 54 | 54 | 100,00% | 100,00% |
| SPAM | 52 | 52 | 100,00% | 100,00% |
| TEXT_INJECTION | 38 | 38 | 100,00% | 100,00% |
| SMISHING | 10 | 10 | 100,00% | 90,91% |
| PHISHING | 3 | 2 | 66,67% | 100,00% |
| BEC_FRAUD | 0 | — | — | — |

Nota del autor: las métricas se midieron sobre pesos BF16 completos antes de la cuantización GGUF.

## Requisitos de hardware
- Q4_K_M + mmproj: ~6,2 GB de pesos, ~7–8 GB de VRAM estimada con contexto ~4k, 1 imagen y caché KV en q8_0; apto para GPU de escritorio de 8 GB o portátil con 16 GB de RAM.
- Q8_0 + mmproj: ~9,9 GB de pesos, ~11–12 GB de VRAM estimada en las mismas condiciones; apto para GPU de 12–16 GB o Apple Silicon.
- El proyector mmproj FP16 (1,16 GB) es obligatorio para entradas de imagen y debe pasarse con la opción --mmproj.
- Despliegue: llama.cpp, Ollama y LM Studio (librería gguf); compatible con endpoints conversacionales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encaja en RTX 3060/4060 de 8 GB (Q4_K_M) y en RTX 4070/4080 o superiores (Q8_0).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniGuard-VL-8B-GRPO (GGUF) | 8,19 B | No disponible | Guardrail multimodal de seguridad | Apache-2.0 | GGUF en HF |
| Qwen3-VL-8B-Instruct | 8 B | No disponible | VLM generalista | Apache-2.0 | HF (base del modelo) |
| Otros guardrails multimodales de 8B | No disponible | No disponible | Seguridad | No disponible | No disponible |

La comparación cuantitativa disponible es frente al modelo base: OmniGuard pasa de Macro-F1 0,2786 a 0,9576 y reduce el FPR benigno de 26,57% a 0,70% en OmniGuard-VL-Bench.

## Limitaciones y advertencias
- Las métricas de benchmark son declaradas por el autor y figuran como no verificadas; además se midieron sobre BF16 antes de cuantizar a GGUF, por lo que el rendimiento real con Q4_K_M puede diferir.
- El conjunto de test de n=300 no incluyó muestras de BEC_FRAUD (0 instancias), y solo tuvo 3 muestras de PHISHING (recall 66,67%): la evaluación de esas clases es poco representativa.
- Riesgo de alucinación en la clasificación: un falso negativo en PHISHING o SMISHING implica riesgo de seguridad; conviene combinar con reglas deterministas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas limitados a en, de, es y fr; sin cobertura declarada para otros idiomas.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo está orientado a un dominio concreto (seguridad) y no debe usarse como VLM generalista.
- Requiere emparejar siempre el GGUF con el mmproj FP16 para inferencia con imágenes; sin él, no hay capacidad visual.
- Longitud de contexto no documentada en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SourinC/omniguard-vl-8b-grpo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset de benchmark: https://huggingface.co/datasets/SourinC/OmniGuard-VL-Bench
