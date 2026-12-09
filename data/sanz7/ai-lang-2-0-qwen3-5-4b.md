# sanz7/ai-lang-2.0-qwen3.5-4b

## Resumen

AI-Lang 2.0 es un adaptador de razonamiento "machine-native" construido sobre el modelo base Qwen/Qwen3.5-4B mediante PEFT. Lo desarrolla el proyecto AI-Lang Open Research Project (usuario sanz7) y su objetivo es sustituir el razonamiento en lenguaje natural por un protocolo de primitivas discretas compactas intercaladas con anclas simbólicas exactas, de modo que el modelo genere muchas menos tokens al razonar. La propuesta es relevante porque ataca el coste de test-time compute: según el autor, logra un escalado sublineal de tokens (exponente 0.497) y hasta 9.16x de compresión en problemas de nivel 5 de MATH-500.

El adaptador combina un LoRA ortogonal pre-plegado (OPLoRA, r=32, alpha=64) sobre las 128 capas del decodificador de texto con un "dual-track overlay" que entrena filas de embedding y LM-head para un conjunto de 24 slots discretos (producto Op(16) x Role(8)) en el rango de token IDs [248100..248123]. El modelo base se carga en 4 bits NF4 y el adaptador ocupa unos 0.2 GB en el repositorio.

Es un modelo de nicho y experimental: declara cero olvido de inteligencia general (+7.22 puntos porcentuales de media macro sobre el base en su auditoría) pero también reconoce explícitamente que pierde precisión frente a cadenas de pensamiento en inglés en modo single-pass. La licencia es Apache-2.0 y los idiomas declarados son inglés y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (OPLoRA ortogonal pre-plegado) sobre transformer decoder de Qwen/Qwen3.5-4B, con overlay de embeddings/LM-head para primitivas discretas |
| Parámetros totales | No disponible (adaptador r=32, alpha=64 sobre 128 capas; el base es de 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base Qwen3.5-4B la define; no se especifica en la información) |
| Tipos de cuantización | Base cargado en 4-bit NF4; adaptador en safetensors (FP32 en el overlay) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, dual_track_overlay.safetensors) + JSON de configuración |

## Arquitectura y entrenamiento

El modelo es un adaptador sobre Qwen3.5-4B que introduce dos vías de razonamiento: una vía "text" convencional y una vía "ai_lang" que intercala primitivas discretas de producto (16 operadores x 8 roles = 24 slots, IDs [248100..248123]) dentro de bloques delimitados por etiquetas Z, junto con anclas de registro simbólicas (etiquetas REG). El adaptador LoRA se pliega de forma ortogonal sobre las 128 capas del decodificador de texto con un error máximo de ortogonalidad de 2.20e-15, y el overlay entrena filas específicas de embedding y LM-head de dimensión [28, 2560] en FP32.

El entrenamiento usa GRPO (optimización de política con recompensa) y un mecanismo de evolución de macro-operadores entre generaciones (Gen 0 a Gen 1), con 4 de 4 macro-ops cross-domain promovidas y 8 de 24 átomos activos compartidos entre matemáticas y código (80% de reutilización de primitivas de matemáticas en código). Los datasets citados son GSM8K, MATH-lighteval y MBPP. El autor menciona auditorías causales de 4 vías y un pipeline de evaluación orientado a interpretabilidad mecanicista.

## Capacidades

- Generación de texto y razonamiento aritmético y matemático mediante trazas compactas de primitivas discretas.
- Enrutado automático entre modo "ai_lang" (matemáticas y lógica) y modo "text" (QA general) mediante el parámetro mode="auto".
- Trazas legibles de razonamiento: el objeto de respuesta expone trace_pretty con las primitivas y anclas simbólicas.
- Razonamiento multi-hop (100% en la tarea Task 1B Multi-Hop con N=120 según el autor).
- Generación de código en Python (evaluado en MBPP, con 45.0% de accuracy).
- Compresión de tokens en tiempo de inferencia (hasta 9.16x en MATH-500 nivel 5, exponente de escalado 0.497).
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- No se documenta soporte de tool calling, function calling, visión ni audio.

## Casos de uso

- Evaluación de razonamiento matemático de bajo coste: el adaptador permite resolver problemas de GSM8K y MATH-500 generando entre 54 y 89 tokens de media, lo que reduce el coste por consulta frente a cadenas de pensamiento largas en inglés.
- Investigación en interpretabilidad mecanicista: las trazas con primitivas discretas y anclas de registro permiten auditar qué operaciones usa el modelo, algo útil para estudiar circuitos internos y dependencia causal.
- Prototipado de pipelines de agentes con presupuesto de tokens ajustado: el enrutado automático entre modo simbólico y texto permite integrar el modelo en flujos donde la latencia y el número de tokens son críticos.
- Sistemas de tutoría matemática en inglés o coreano: el modelo puede generar una traza paso a paso legible para el estudiante a partir de un enunciado aritmético.
- Generación de código asistida en entornos con restricciones de VRAM (menos de 8 GB): el adaptador en 4 bits cabe en GPUs de consumo y sirve para autocompletar funciones simples evaluadas con tests.
- Investigación comparativa sobre escalado de test-time compute: sirve como referencia para medir si el razonamiento simbólico compacto supera o no a las cadenas de pensamiento en texto en distintas distribuciones de problemas.
- Experimentos de adaptación sin olvido: el adaptador y su auditoría de no-olvido son un caso de estudio para técnicas de adaptación ortogonal que preservan el rendimiento del modelo base en MMLU, ARC-Challenge y BBH.

## Benchmarks y rendimiento

Resultados declarados por el autor (single-pass, RTX 5080, VRAM pico 6.89 GB):

| Benchmark | Accuracy | Tokens medios | Latencia (ms) | Aceleración vs baseline | Caída cross-swap |
|---|---:|---:|---:|---|---:|
| Task 1B Multi-Hop (N=120) | 100.0% | 41.5 | 432.7 | 3.30x vs EN-CoT | +97.5 pp |
| GSM8K (N=100) | 75.0% | 53.9 | 659.7 | 4.68x vs EN-1024 (2.20x vs Text-CoT) | +72.0 pp |
| MATH-500 (N=100, 0/500 leak) | 48.0% | 89.2 | 1153.5 | 4.23x vs EN-1024 (1.50x vs Text-CoT) | +42.0 pp |
| v1 P3 Mix (N=60) | 78.3% | 63.0 | 665.2 | 3.70x vs EN-1024 (1.77x vs Text-CoT) | +76.7 pp |
| MBPP Code (N=100, 0 leak) | 45.0% | 118.4 | 1333.6 | 1.60x vs MBPP EN-CoT | +4.0 pp |

Auditoría de no-olvido (modo sin restricciones):

| Benchmark | Resultado | Diferencia vs base | Notas |
|---|---:|---:|---|
| MMLU (200) | 70.0% | +1.5 pp | 0.48% de etiquetas Z sueltas |
| ARC-Challenge (200) | 94.5% | +3.5 pp | 0.00% de etiquetas Z sueltas |
| BBH (150) | 64.7% | +16.7 pp | 1.89x más rápido (535.4 ms vs 1013.7 ms) |

## Requisitos de hardware

- VRAM estimada: el autor indica un mínimo de 8 GB de VRAM con el base en 4 bits; el pico medido en su evaluación es de 6.89 GB.
- GPU recomendadas: RTX 5080 (usada en la evaluación); cualquier GPU consumer con 8 GB o más debería poder cargar el modelo en 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB (serie RTX 30/40/50 de gama media-alta).
- Opciones de despliegue: el autor proporciona un paquete Python propio (v2_hangul.infer.AILangReasoner) con carga vía PEFT y load_in_4bit. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencias medidas entre 432.7 ms (multi-hop) y 1333.6 ms (MBPP) por consulta en RTX 5080, según la tabla del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | MBPP | Licencia |
|---|---|---:|---:|---:|---:|---|
| AI-Lang 2.0 (Qwen3.5-4B) | 4B + adaptador | No disponible | 75.0% | 48.0% | 45.0% | Apache-2.0 |
| Base Qwen3.5-4B (EN-CoT) | 4B | No disponible | 93.0% (EN-1024) | 69.0% (EN-1024) | 60.0% | Apache-2.0 |
| Text-CoT LoRA sobre el mismo base | 4B + LoRA | No disponible | 80.0% | 52.0% | No disponible | No disponible |

El adaptador prioriza velocidad y compresión de tokens sobre precisión bruta: es entre 1.5x y 4.68x más rápido que las cadenas de pensamiento en inglés, pero pierde entre 4 y 18 puntos porcentuales de accuracy según el benchmark.

## Limitaciones y advertencias

- Precisión inferior a las cadenas de pensamiento en inglés en modo single-pass: 75.0% vs 93.0% en GSM8K y 48.0% vs 69.0% en MATH-500.
- Validez de ecuaciones SymPy en matemáticas de competición de nivel 4-5 limitada al 21.1%.
- En MBPP la dependencia causal de las primitivas es débil (ablation_drop de -5.0 pp y cross_swap_drop de +4.0 pp), lo que sugiere que el modelo se apoya en la estructura superficial del enunciado.
- Idiomas limitados a inglés y coreano; no se declara soporte de castellano.
- Riesgo de alucinación no cuantificado en la información disponible; las trazas simbólicas no garantizan corrección.
- Modelo de nicho y experimental, con 30 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Requiere el paquete Python propio del autor (v2_hangul) para la inferencia; no se documenta compatibilidad con servidores de inferencia estándar.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propias condiciones que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/sanz7/ai-lang-2.0-qwen3.5-4b
- Repositorio GitHub: https://github.com/SYLforge/ai-lang
- Release v2.2.0: https://github.com/SYLforge/ai-lang/releases/tag/v2.2.0
- Adaptador complementario HSRM probe: https://huggingface.co/sanz7/ai-lang-2.2-hsrm-probe
- Adaptador complementario Gemma 4 E4B: https://huggingface.co/sanz7/ai-lang-2.2-gemma4-e4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
