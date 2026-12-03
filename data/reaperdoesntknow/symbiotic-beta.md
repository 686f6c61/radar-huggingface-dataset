# reaperdoesntknow/Symbiotic-Beta

## Resumen

Symbiotic-Beta (publicado internamente como SymLM) es un modelo de lenguaje experimental desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se presenta como un modelo híbrido simbólico-neural que combina un backbone transformer congelado (Qwen2ForCausalLM) con una serie de módulos simbólicos propios orientados al razonamiento interpretable y la memoria estructurada. El objetivo declarado es explorar la fusión en tiempo real de pensamiento simbólico, generación de tokens y modelado del lenguaje consciente del razonamiento, con especial énfasis en matemáticas y prueba simbólica.

El modelo parte de Qwen2.5-0.5B como base y ha sido ajustado sobre 25.000 ejemplos de MetaMathQA, con arquitectura transformer decoder-only de 3.569.725.840 parámetros totales según los pesos en safetensors (cifra que no coincide con los 0,5B del modelo base, lo que sugiere la inclusión de módulos adicionales o pesos auxiliares en el checkpoint). El repositorio ocupa 35,9 GB y está pensado como una pieza de investigación en neuro-simbólico más que como un modelo de producción.

Su relevancia actual es limitada pero específica: sirve como banco de pruebas para estudiar mecanismos de memoria tipo DTE-HDM, coordinación multiagente simbólica (M.A.S.R.M) y proyección de estados ocultos hacia un espacio de fusión simbólica. No obstante, carece de benchmarks publicados, de alineamiento por RLHF y de validación independiente, por lo que debe tratarse como un artefacto de investigación en fase experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM) congelado + módulos simbólicos (DTE-HDM, M.A.S.R.M, QwenExoCortex, ThoughtDynamicsLNN, procesadores Liquid/Crystalline, Graph Reasoning con DNAConv, ThoughtMemory rodante) |
| Parametros totales | 3.569.725.840 (según safetensors); modelo base Qwen2.5-0.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen2.5-0.5B, sin confirmar) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | afl-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (librería transformers, PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de Qwen2 (Qwen2ForCausalLM) mantenido congelado, sobre el que se acoplan módulos simbólicos propietarios. El autor describe cuatro bloques principales: Dynamic Thought Evolution with Helical Encoding and DNA-Inspired Memory (DTE-HDM), que introduce codificación espiral del contexto y memoria de largo plazo inspirada en hélices biológicas; Multi-Agent Symbiotic Response Mechanisms (M.A.S.R.M), que coordina agentes simbólicos y neuronales mediante atención con compuertas y capas de respuesta adaptativa; QwenExoCortex, que proyecta los estados ocultos del backbone hacia un espacio de fusión simbólica para razonamiento y replay de memoria; y un conjunto de procesadores simbólicos (ThoughtDynamicsLNN, procesadores Liquid y Crystalline, Graph Reasoning con DNAConv y una ThoughtMemory rodante). El autor vincula el diseño a un marco teórico propio, el Analytic Foundations Theorem (AFT), que propone una formulación medida-teórica basada en convergencia integral de discrepancias en lugar de derivadas puntuales.

El entrenamiento se realizó sobre 25.000 ejemplos de MetaMathQA (y el autor cita OpenThoughts2-1M como dataset asociado en los metadatos, aunque no detalla su uso efectivo). Los hiperparámetros declarados son: learning rate 3e-5, batch total 1024 (16 × 64 pasos de acumulación), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con 500 pasos de warmup, 3 épocas y precisión mixta Native AMP. No se menciona RLHF, DPO ni ninguna fase de alineamiento. El checkpoint se declara explícitamente en fase experimental.

## Capacidades

- Generación de texto en inglés con sesgo hacia estructuras lógico-matemáticas y simbólicas.
- Razonamiento matemático y generación de pruebas, ajustado sobre MetaMathQA para Q&A simbólico y lógica de ecuaciones.
- Razonamiento simbólico-interpretable mediante módulos de introspección y memoria (DTE-HDM, ThoughtMemory).
- Investigación en interfaces neuro-simbólicas: modulación de atención, replay de memoria y dinámicas de agentes simbólicos.
- Adaptación de bajo recurso: el diseño modular de memoria y proyección está pensado para rendir con datasets pequeños.
- Servir como núcleo simbólico para agentes reflexivos y pipelines de evolución de conocimiento.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en razonamiento neuro-simbólico: el modelo permite estudiar cómo interactúan los estados ocultos de un transformer congelado con módulos simbólicos de memoria y atención con compuertas, gracias a la proyección QwenExoCortex y a la ThoughtMemory rodante.
- Experimentos de memoria de largo plazo: la codificación helicoidal de DTE-HDM sirve para probar mecanismos de persistencia y replay de contexto en tareas de razonamiento encadenado, sin necesidad de reentrenar el backbone.
- Generación asistida de pruebas matemáticas en entornos de investigación: útil para prototipar asistentes de lógica de ecuaciones sobre MetaMathQA, siempre con verificación humana posterior dado que el autor advierte que la fluidez simbólica no implica corrección.
- Banco de pruebas para coordinación multiagente: M.A.S.R.M permite experimentar con agentes simbólicos especializados y feedback con compuertas en tareas de Q&A estructurado.
- Estudio de adaptación de bajo recurso: con solo 25.000 ejemplos de ajuste, sirve para medir cuánto rinde un diseño modular de memoria frente a un fine-tuning convencional del mismo backbone.
- Docencia y divulgación sobre arquitecturas híbridas: al estar construido sobre Qwen2.5-0.5B, es ligero y didáctico para explicar cómo se acoplan módulos simbólicos a un transformer estándar.
- Prototipado de kernels simbólicos para agentes reflexivos: puede integrarse como componente de razonamiento en pipelines de evolución de conocimiento, aunque sin garantías de producción.

## Benchmarks y rendimiento

El model-index oficial declara un único entry ("SymLM") con la lista de resultados vacía. El autor no publica métricas numéricas (MMLU, GSM8K, HumanEval ni equivalentes) en la información disponible.

| Benchmark | SymLM | Modelos comparables |
|---|---|---|
| MMLU | no disponible | no disponible |
| GSM8K | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| MetaMathQA (exact match) | no disponible | no disponible |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo para los pesos (3,57B parámetros × 2 bytes), más overhead de activaciones y de los módulos simbólicos; presupuestar 10-12 GB en la práctica.
- En cuantización de 8 bits: aproximadamente 3,6 GB de pesos; en 4 bits, alrededor de 1,8 GB, aunque el repo no distribuye pesos cuantizados y habría que generarlos.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para experimentación cómoda; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) e incluso 4070 Ti Super (16 GB) en fp16; en 8 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: transformers (versión declarada 4.51.3) es la vía natural; llama.cpp, Ollama y vLLM requerirían conversión a GGUF o compatibilidad con los módulos simbólicos, no garantizada.
- Latencia y throughput: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Symbiotic-Beta (SymLM) | 3,57B (base 0,5B + módulos) | no disponible | afl-3.0 | Híbrido simbólico-neural, matemáticas | Hugging Face, 2.451 descargas |
| Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (según ficha oficial de Qwen) | Apache 2.0 | Transformer denso generalista | Hugging Face, ampliamente adoptado |
| Qwen2.5-Math-1.5B | 1,5B | 4.096 tokens (según ficha oficial) | Apache 2.0 | Especializado en matemáticas | Hugging Face |
| MetaMath-7B | 7B | 4.096 tokens (según ficha oficial) | Apache 2.0 | Fine-tuning sobre MetaMathQA | Hugging Face |

La comparación es orientativa: el autor no publica métricas que permitan contrastar rendimiento real frente a estos modelos, y la licencia AFL-3.0 es menos permisiva para uso comercial que Apache 2.0.

## Limitaciones y advertencias

- Escala de entrenamiento limitada: solo 25.000 ejemplos de MetaMathQA, insuficiente para generalización amplia según el propio autor.
- Sin RLHF ni alineamiento: las salidas no están ajustadas para seguridad ni para seguir instrucciones, y pueden alucinar.
- Fluidez no equivale a corrección: el autor advierte explícitamente que la fluidez simbólica no garantiza pruebas matemáticamente válidas; se recomienda verificación.
- No optimizado para generación abierta: prioriza lógica y estructura sobre profundidad conversacional.
- Solo inglés declarado; sin soporte multilingüe documentado.
- Licencia AFL-3.0: conviene revisar sus condiciones antes de cualquier uso comercial; no es tan permisiva como Apache 2.0 o MIT.
- Checkpoint en fase experimental: sin benchmarks publicados, sin validación independiente y con una discrepancia notable entre los 0,5B del modelo base y los 3,57B de parámetros en safetensors, lo que conviene auditar antes de desplegar.
- La terminología de la model card (DTE-HDM, M.A.S.R.M, AFT) carece de publicaciones revisadas por pares que la respalden en la información disponible.
- Riesgo de sesgos: no se documenta ninguna evaluación de sesgo, toxicidad o robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelos relacionados del autor: https://huggingface.co/reaperdoesntknow/Symbiotic-1B , https://huggingface.co/reaperdoesntknow/Symbiotic-8B , https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Paper, blog o demo oficial: no disponible
