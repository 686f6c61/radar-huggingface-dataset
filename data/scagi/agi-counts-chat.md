# ScAGI/agi-counts-chat

## Resumen
ScAGI Counts-Chat (SGC6) es un chatbot offline de arquitectura hibrida simbólico-neuronal desarrollado por ScAGI, publicado en Hugging Face el 25 de diciembre de 2026 bajo licencia MIT. Combina una red neuronal de 9,82 millones de parámetros (Gated-Dyadic con atención RoPE) con un mecanismo de "AGI Counts" (recuentos léxicos y semánticos) fusionados mediante un esquema de dos etapas denominado Count-Residual Sparse Top-16 Logit Fusion. El objetivo declarado es lograr aprendizaje continuo sin retropropagación (zero-backprop continual learning) y razonamiento simbólico verificado en un entorno 100 % cliente y sin conexión.

El proyecto se presenta como la evolución de SGC4 (recuentos puros) y SGC5 (híbrido post-hoc) hacia SGC6, que añade un backbone neuronal de atención con pesos cuantizados en Q4_0-g32 (5,32 MiB). El autor reporta resultados en un benchmark controlado de 119 conversaciones de Everyday Conversations y en una suite simbólica de 200 problemas (álgebra, álgebra lineal, lógica proposicional y depuración de código AST).

Su relevancia práctica es limitada pero concreta: demuestra una alternativa de bajo coste de cómputo para despliegue en navegador con cuantización agresiva y memoria episódica instantánea, aunque el vocabulario y el alcance del entrenamiento son muy reducidos (17 122 tokens de test, tokenizador OpenAI r50k_base truncado a V=4096).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido neuronal-simbólico: Gated-Dyadic + RoPE Attention (8 capas, D=288, H=9, R=96, FF=768) con fusión Count-Residual Sparse Top-16 |
| Parametros totales | 9,82 M (backbone neuronal) + 9,6 K de parámetro de compuerta de confianza ($g_\theta$) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0-g32 (5,32 MiB); FP32 disponible para evaluación |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch; binario JS offline (`sgc6_engine.js`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento
El modelo combina un backbone transformer de 8 capas y dimensión 288 con atención RoPE y activaciones gated, entrenado sobre un corpus de conversaciones cotidianas (76 232 turnos de entrenamiento, sin fugas verificadas contra el conjunto de test de 119 conversaciones de SHA-256-disjoint Everyday Conversations). El tokenizador es OpenAI r50k_base truncado a un vocabulario de 4096 tokens. Sobre esa base se entrena en dos etapas: primero el backbone neuronal (3000 pasos, 24,58 M tokens, presupuesto equivalente a una RTX 2060), y después una coadaptación de la compuerta de confianza $g_\theta(h_t, \mathbf{c}_t)$ con un 25 % de count-dropout para evitar el atajo de recuentos.

El mecanismo clave es la "Count-Residual": una memoria episódica en línea que almacena hechos como recuentos sin gradientes (0 pasos de retropropagación, 0 pesos neuronales modificados) y una memoria semántica de carácter 3-grama con SVD-32. El autor reporta que el entrenamiento conjunto desde cero sufre "gradient starvation" por el atajo de recuentos (1,0659 bpb frente a 1,0250 bpb), mientras que la entrenamiento en dos etapas lo elimina. No hay mención a RLHF, DPO ni ajuste por preferencias.

## Capacidades
- Generación de texto en inglés con decodificación mostrada a 64,1 tok/s (15,6 ms/token) en JavaScript offline.
- Aprendizaje continuo sin retropropagación: 50 hechos nuevos en 11,58 ms (0,23 ms/hecho) y 90/100 recuerdos en consultas no vistas.
- Razonamiento simbólico exacto: 100/100 en álgebra racional simbólica (10 familias), 60/60 en depuración de código Python AST/sandbox (12 clases de error, incluye multi-bug), 20/20 en álgebra lineal racional (determinante, inversa, autovalores 2x2, resolución 3x3) y 20/20 en lógica proposicional con tablas de verdad y modelos de refutación.
- Verificación formal en Rattle (ZERO --unproved, 7/7 mutantes de solidez negativa rechazados, paridad de bits SHA-256 en 4 vías).
- Fusión de logits con compuerta de confianza y "AGI Counts" en línea con recuerdo 90/100 (98 % directo, 82 % parafraseado).
- No se reportan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.
- Modo sin conexión en navegador, con miras HTTPS y selector de modo entre SGC6, SGC5 y SGC4.

## Casos de uso
- Chatbot en navegador sin conexión: el modelo se ejecuta 100 % en cliente con un motor JS de 5,32 MiB, sin llamadas a servidor; adecuado para aplicaciones de privacidad donde el texto no debe salir del dispositivo.
- Aprendizaje incremental de hechos en tiempo de ejecución: el mecanismo de memoria episódica permite incorporar 50 hechos nuevos en 11,58 ms sin reentrenar, útil en asistentes que registran preferencias o datos del usuario durante la sesión.
- Depuración de código Python de bajo riesgo: la suite AST/sandbox (60/60 en 12 clases de error) permite integrar el modelo en un linter o asistente local que sugiere correcciones sobre snippets, sin ejecución de código.
- Tutoría de lógica proposicional y álgebra elemental: los 20/20 en tablas de verdad y 100/100 en álgebra simbólica habilitan un corrector de ejercicios con verificación formal.
- Validación de razonamiento en pipelines educativos offline: el motor JS se integra en aplicaciones web estáticas (por ejemplo, entornos de aula) sin backend ni GPU.
- Base para investigación en aprendizaje continuo sin gradientes: el proyecto incluye un benchmark reproducible de 50 hechos y un informe de olvido catastrófico (0,0000 bpb), aprovechable como referencia metodológica en papers de continual learning.
- Prototipado de arquitecturas híbridas neuronal-simbólicas: el checkpoint FP32 (1,0136 bpb, 10,78 PPL) sirve como línea base de un backbone de ~10 M para experimentos de fusión de recuentos con sparse top-k.

## Benchmarks y rendimiento

| Variante | bpb held-out (↓) | PPL de token (↓) | Top-1 Acc (↑) | Notas |
|---|---:|---:|---:|---|
| SGC4 v1 puro lexical counts (0 neural) | 1,7081 | 57,04 | 37,41 % | Línea base sin multiplicaciones |
| SGC5 Semantic-Counts (0 neural) | 1,7036 | 56,44 | 38,00 % | Recuperación semántica char-3g + SVD-32 |
| SGC5 Adaptive-Gated Hybrid (TS-7,4M + counts) | 1,2455 | 19,08 | 48,81 % | Mejor SGC5 |
| SGC6 From-Scratch Joint (2400 pasos, FP32) | 1,0659 | 12,47 | 51,24 % | Muestra gradient starvation |
| NeuralOnly-10M Control (3000 pasos, Q4_0 5,29 MiB) | 1,0180 | 11,14 | 52,83 % | Control sin counts |
| SGC6 Stage-2 Counts-Ablated Off (3000 pasos, FP32) | 1,0136 | 11,02 | 52,87 % | 25 % count-dropout |
| NeuralOnly-10M Control (3000 pasos, FP32) | 1,0077 | 10,87 | 53,00 % | Mejor control neuronal puro |
| SGC6 Stage-2 Count-Residual 10M (Q4_0 5,32 MiB) | 1,0044 | 10,78 | 53,25 % | Binario cuantizado supera al control FP32 |
| NeuralOnly-10M + Sparse Counts post-hoc (g=0,06) | 0,9995 | 10,66 | 53,28 % | Calibrado en validación |
| SGC6 Stage-2 Count-Residual 10M (FP32) | 0,9942 | 10,53 | 53,47 % | Mejor global: -81,5 % PPL vs SGC4 |

Suite simbólica (200 problemas no vistos): 100/100 álgebra exacta racional, 60/60 depuración de código, 20/20 álgebra lineal racional, 20/20 lógica proposicional. Continual learning: 50 hechos en 11,58 ms, 90/100 recall (98 % directo, 82 % parafraseado), olvido catastrófico 0,0000 bpb, 0/455 disparos episódicos falsos. Paridad JS/PyTorch Q4_0-g32: max_logit_abs_diff 5e-5, max_gate_abs_diff 2e-6.

## Requisitos de hardware
- Pesos cuantizados Q4_0-g32: 5,32 MiB; inferencia en cualquier navegador moderno o CPU sin GPU dedicada (el autor reporta 64,1 tok/s en JS).
- Checkpoint FP32 de ~10 M de parámetros: cabe holgadamente en cualquier GPU consumer (RTX 2060 es la referencia de entrenamiento del autor).
- GPU recomendadas para entrenamiento: RTX 2060 (24,58 M tokens en 3000 pasos); no se reportan requisitos para modelos mayores.
- No cabe en GPU dedicada con ventaja; no requiere A100 ni H100.
- Opciones de despliegue: motor JavaScript offline (`sgc6_engine.js`) y scripts PyTorch del repositorio GitHub; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 15,6 ms/token y 64,1 tok/s en navegador; 11,58 ms para inyectar 50 hechos nuevos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el benchmark del proyecto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScAGI/agi-counts-chat (SGC6) | 9,82 M + 9,6 K compuerta | no disponible | 0,9942 bpb / 10,53 PPL / 53,47 % Acc | MIT | Hugging Face + GitHub + web |
| ScAGI SGC5 Adaptive-Gated Hybrid | 7,4 M TinyStories + counts | no disponible | 1,2455 bpb / 19,08 PPL / 48,81 % Acc | MIT (implícita) | Interfaz legada en la web |
| NeuralOnly-10M Control (mismo backbone) | 10 M | no disponible | 1,0077 bpb / 10,87 PPL / 53,00 % Acc | no disponible | Referencia interna del proyecto |
| SGC4 v1 Pure Lexical Counts | 0 neural | no disponible | 1,7081 bpb / 57,04 PPL / 37,41 % Acc | no disponible | Interfaz legada en la web |

No se dispone de comparativas con modelos externos de la misma categoría (no disponible).

## Limitaciones y advertencias
- Vocabulario de solo 4096 tokens y entrenamiento sobre un corpus de conversación cotidiana (76 232 turnos), lo que limita gravemente la cobertura léxica y temática.
- Solo inglés; no se declara soporte multilingüe.
- Longitud de contexto no declarada, factor crítico para planificar despliegues productivos.
- Riesgo de alucinación inherente a un modelo de 9,82 M de parámetros; el benchmark de 53,47 % de precisión top-1 indica errores frecuentes en predicción de token.
- Las capacidades avanzadas (tool calling, agentes, visión) no están presentes; no asumir comportamiento de asistente generalista.
- Los resultados reportados por el autor no están acompañados de evaluación independiente; el conjunto de test es reducido (17 122 tokens) y con distribución específica de conversaciones cotidianas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías de rendimiento ni de soporte; el tamaño de repositorio de 0,2 GB puede deberse a artefactos de evaluación, no a pesos.
- Los artefactos de verificación formal (Rattle, AnTT, ELF de 63 352 B y cdylib de 133 968 B) forman parte del sistema de evaluación, no de la inferencia del modelo.
- No se reportan sesgos específicos posteriores al entrenamiento (sin RLHF/DPO); el comportamiento de seguridad conversacional no está documentado.

## Enlaces
- Hugging Face: https://huggingface.co/ScAGI/agi-counts-chat
- GitHub: https://github.com/Marxist-Leninist/agi-counts-chat
- Demo principal: https://opentransformers.dynv6.net/scagi-counts-chat/
- Espejo SG1: https://sg1.opentransformers.dynv6.net/scagi-counts-chat/
- Espejo SG2: https://sg2.opentransformers.dynv6.net/scagi-counts-chat/
- Espejo zqx: https://zqx.lat/scagi-counts-chat/
- Interfaz SGC5 legada: https://opentransformers.dynv6.net/scagi-counts-chat/v5.html
- Interfaz SGC4 legada: https://opentransformers.dynv6.net/scagi-counts-chat/v1.html
