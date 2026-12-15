# Walkowicz/kairos-phronesis-2.0-mini

## Resumen

Kairos Phronesis 2.0 Mini es un modelo de decisión multimodal de 1,92B parámetros desarrollado por Walkowicz, obtenido mediante fine-tuning de LiquidAI/d1-2B. Está diseñado específicamente para tareas de decisión de "sistema uno" (respuestas rápidas y calibradas), con capacidad de abstención activa cuando la confianza es baja. Emplea la arquitectura set-attention de LiquidAI con 128K tokens de contexto y se distribuye en formato GGUF para su uso con llama.cpp.

El modelo es bilingüe inglés y portugués de Brasil (50/50 en entrenamiento, sin fugas entre idiomas según el autor) y se ha ajustado mediante SFT con `slot_logits`, GRPO RLVR (refuerzo con recompensa verificable) y calibración de temperatura por bucket. Su relevancia actual radica en que propone un enfoque distinto al de los LLM generativos convencionales: en lugar de producir texto libre, emite decisiones estructuradas con probabilidades calibradas, lo que lo hace adecuado para sistemas de enrutamiento, clasificación y toma de decisiones automatizada donde la fiabilidad y la abstención son críticas.

El modelo se publica bajo licencia Apache 2.0 y acumula 2.185 descargas en el Hub de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Set-attention System One (base LiquidAI/d1-2B), multimodal image-text-to-text |
| Parametros totales | 1.728.801.600 (1,92B según el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GGUF (el repo incluye variantes GGUF; no se detallan los niveles exactos en la información disponible) |
| Idiomas soportados | Inglés (EN) y portugués de Brasil (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,1 GB; también compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, un transformer con mecanismo de atención tipo "set-attention" y arquitectura denominada System One por el autor, orientada a inferencia rápida de decisión. El fine-tuning se realizó en tres fases: primero SFT con `slot_logits` (un mecanismo de cabecera de decisión que produce logits sobre opciones discretas en lugar de texto libre), después GRPO RLVR (Group Relative Policy Optimization con recompensas verificables) para optimizar la política de decisión, y finalmente una calibración de temperatura por bucket sobre un conjunto held-out para mejorar la calibración probabilística (ECE de 0,0175 según el autor).

El entrenamiento bilingüe se realizó con una proporción 50% inglés y 50% portugués de Brasil, con "zero-leakage" entre idiomas según la model card. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset en la información disponible. El modelo incorpora capacidades multimodales (image-text-to-text) heredadas del modelo base.

## Capacidades

- Decisión estructurada con probabilidades calibradas (decision index, decisionbench).
- Abstención activa: el modelo puede declinar responder cuando la confianza es insuficiente (14/14 en pruebas de abstención, FP=0 según el autor).
- Razonamiento de "sistema uno": respuestas rápidas de un solo paso (p50 de 75,9 ms según el autor).
- Procesamiento multimodal image-text-to-text.
- Bilingüe EN + PT-BR con separación estricta de idiomas.
- Calibración de confianza por bucket (ECE 0,0175).
- Compatible con endpoints y llama.cpp.
- No se menciona soporte explícito de tool calling, function calling ni modo agente multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo clasifica y decide la acción adecuada (derivar a humano, responder, escalar) con probabilidades calibradas, lo que permite fijar umbrales de confianza y activar la abstención cuando el caso es ambiguo.
- Moderación de contenido multimodal: al aceptar imagen y texto, puede evaluar publicaciones con imagen y pie de texto y emitir una decisión binaria o multiclase con nivel de confianza, integrándose en pipelines de moderación automatizada.
- Triage en soporte técnico: con 128K tokens de contexto, puede procesar hilos largos de conversación e historiales de tickets para decidir la categoría y prioridad del incidente en una sola pasada.
- Sistemas de decisión en tiempo real: la latencia mediana de 75,9 ms (según el autor) lo hace apto para aplicaciones interactivas donde se requiere una decisión inmediata, como filtrado de spam o clasificación de intenciones en un chatbot.
- Evaluación de riesgo en flujos financieros o de seguros: el modelo puede emitir decisiones de aceptación/rechazo con probabilidad calibrada, permitiendo auditoría de umbrales y abstención en casos límite.
- Procesamiento bilingüe EN/PT-BR para mercados latinoamericanos: útil en clasificación de documentos o consultas en portugués de Brasil e inglés dentro de la misma infraestructura, sin necesidad de dos modelos separados.
- Investigación en calibración y abstención: el modelo sirve como referencia para estudiar políticas de decisión con abstención activa y comparar métricas de calibración (ECE) en entornos controlados.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes:

| Benchmark | Resultado | Referencia / base |
|---|---|---|
| 14-Task DI Public Probe | 71,41 | Base 71,73 |
| 5-Task DI | 61,68 | — |
| Unseen DI | 59,31 | — |
| Hanno DecisionBench (23.900) | 76,92% | — |
| 43-Task Macro | 70,16% | Frozen 68,91% |
| Gauntlet 2.0 (80 casos) | 97,50% | Base 75,00% |
| Twins | 7/7 | — |
| Abstain | 14/14 (FP=0) | — |
| Holdout | 91,67% | — |
| Calibración ECE | 0,0175 | — |
| Latencia p50 | 75,9 ms | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores provienen exclusivamente de la model card del autor y corresponden a benchmarks propios del proyecto (Decision Index, DecisionBench, Gauntlet).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1,92B parámetros en GGUF, las cuantizaciones de 4 bits rondan los 1,2-1,5 GB de VRAM; en FP16 serían aproximadamente 3,8 GB. No se especifican niveles exactos de cuantización en la información disponible.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar cuantizaciones Q4; para FP16 se recomienda una GPU con 6 GB o más (RTX 3060, RTX 4060, etc.). En entornos de servidor, A100/H100 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles (según tags del Hub), y presumiblemente Ollama y vLLM aunque no se confirman en la información disponible.
- Latencia y throughput: latencia p50 de 75,9 ms según el autor; no se especifica throughput ni el hardware empleado en la medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Mini | 1,92B | 128K | Decisión multimodal calibrada (EN/PT-BR) | Apache 2.0 | Hugging Face (GGUF) |
| LiquidAI/d1-2B (base) | 1,92B | 128K | LLM multimodal generativo | No disponible en la información | Hugging Face |
| Modelos de clasificación tipo DeBERTa | ~0,4B | 512 | Clasificación de texto | MIT/Apache | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos de decisión con abstención calibrada) no está disponible en la información proporcionada. El modelo base LiquidAI/d1-2B es el referente directo más cercano, pero no se dispone de sus especificaciones de licencia ni de benchmarks comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un fine-tuning bilingüe EN/PT-BR, el rendimiento fuera de esos idiomas no está garantizado.
- Riesgo de alucinación: el modelo está diseñado para emitir decisiones con abstención, pero no se documenta su comportamiento ante entradas fuera de distribución.
- Limitaciones de contexto o idioma: solo inglés y portugués de Brasil; no se menciona soporte para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base LiquidAI/d1-2B, cuya licencia no se detalla en la información disponible.
- Caveats para producción: los benchmarks son propios del autor (Decision Index, DecisionBench, Gauntlet) y no estándar; la latencia de 75,9 ms no especifica el hardware de medición; el modelo está orientado a decisión estructurada, no a generación de texto libre, por lo que no debe usarse como chatbot generativo convencional.
- El repositorio tiene 5,1 GB, lo que sugiere múltiples variantes GGUF; verificar el archivo concreto antes de desplegar.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini
- BENCHMARK.md: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini/blob/main/BENCHMARK.md
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
