# reaperdoesntknow/Symbiotic-Beta

## Resumen
Symbiotic-Beta (SymLM) es un modelo de lenguaje experimental de tipo híbrido simbólico-neural desarrollado por reaperdoesntknow (Convergent Intelligence LLC, división de investigación). Se construye sobre el backbone congelado Qwen2ForCausalLM de Qwen/Qwen2.5-0.5B y le añade un conjunto de módulos simbólicos propietarios orientados al razonamiento interpretable: DTE-HDM (memoria inspirada en ADN con codificación helicoidal), M.A.S.R.M (mecanismos de respuesta simbiótica multiagente), QwenExoCortex y procesadores simbólicos como ThoughtDynamicsLNN, Graph Reasoning con DNAConv y una memoria rodante ThoughtMemory.

El modelo está ajustado sobre MetaMathQA (25.000 ejemplos) y OpenThoughts2-1M, con foco declarado en razonamiento matemático, generación de pruebas y Q&A simbólico. Es relevante como banco de pruebas para investigación neuro-simbólica y para estudiar modulación de atención y reproducción de memoria, más que como modelo de propósito general en producción. El checkpoint se encuentra en fase experimental y no ha recibido RLHF ni alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM congelado) + módulos simbólicos propietarios (DTE-HDM, M.A.S.R.M, QwenExoCortex, ThoughtDynamicsLNN, DNAConv, ThoughtMemory) |
| Parametros totales | 3.569.725.840 (metadatos del Hub); el backbone base Qwen2.5-0.5B tiene 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (PyTorch, librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de un backbone Qwen2ForCausalLM congelado (Qwen2.5-0.5B) y le superpone una capa de módulos simbólicos que operan sobre los estados ocultos contextuales. QwenExoCortex proyecta dichos estados a un espacio de fusión simbólica; DTE-HDM implementa una memoria estructurada con codificación helicoidal y espiral de contexto; M.A.S.R.M coordina agentes simbólico-neurales mediante atención con compuertas y capas de respuesta adaptativa; y los procesadores simbólicos (ThoughtDynamicsLNN, procesadores líquidos/cristalinos, Graph Reasoning con DNAConv y ThoughtMemory rodante) permiten fusión en tiempo real de pensamiento simbólico y generación de tokens. La model card menciona como base teórica el "Analytic Foundations Theorem (AFT)", descrito como una formulación de teoría de la medida para cálculo con convergencia integral basada en discrepancia.

El ajuste se realizó sobre 25.000 ejemplos de MetaMathQA (y se referencia OpenThoughts2-1M en los metadatos del dataset). Hiperparámetros declarados: learning rate 3e-5, train_batch_size 16, eval_batch_size 16, gradient_accumulation_steps 64 (batch total 1024), optimizador AdamW (betas 0.9/0.999, epsilon 1e-8), scheduler coseno, warmup 500 pasos, 3 épocas y precisión mixta Native AMP. Entorno: Transformers 4.51.3, PyTorch 2.7.0+cu126, Datasets 3.5.0, Tokenizers 0.21.1. No se documenta RLHF, DPO ni técnicas de alineamiento.

## Capacidades
- Generación de texto en inglés con énfasis en razonamiento matemático y Q&A simbólico.
- Generación de pruebas y lógica de ecuaciones (declarado en usos previstos).
- Razonamiento estructurado con memoria a largo plazo simulada mediante DTE-HDM y ThoughtMemory.
- Reproducción de memoria y modulación de atención para investigación neuro-simbólica.
- Adaptación a pocos recursos mediante diseño modular de memoria y proyección.
- Uso como núcleo simbólico para agentes reflexivos y pipelines de evolución de conocimiento.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking explícito con etiquetas think: no disponible.

## Casos de uso
- Investigación en IA neuro-simbólica: el modelo sirve como plataforma para estudiar la interacción entre un backbone transformer congelado y módulos simbólicos, permitiendo experimentar con modulación de atención, reproducción de memoria y dinámica de pensamiento sin reentrenar el backbone.
- Generación de pruebas matemáticas asistida: ajustado sobre MetaMathQA, puede utilizarse para generar borradores de demostraciones y pasos intermedios en entornos de investigación, siempre con verificación posterior por un solver simbólico (por ejemplo, Lean o SymPy).
- Q&A matemático estructurado: adecuado para prototipos de asistentes educativos en dominios acotados de álgebra y aritmética, donde la estructura del razonamiento importa más que la fluidez conversacional.
- Banco de pruebas para agentes reflexivos: ThoughtMemory y M.A.S.R.M permiten experimentar con agentes que mantienen estado interno y revisan sus propias respuestas en tareas de razonamiento multi-paso.
- Evaluación de alineamiento y seguridad: al no incluir RLHF, es útil como línea base para medir cómo se comportan arquitecturas neuro-simbólicas sin alineamiento frente a modelos alineados.
- Prototipado de pipelines de conocimiento evolutivo: la memoria rodante y la codificación helicoidal permiten experimentar con sistemas que acumulan y refinan conocimiento a lo largo de sesiones.
- Estudio de adaptación con datos limitados: con solo 25.000 ejemplos de ajuste, sirve para analizar qué capacidades emergen con presupuestos de datos reducidos en arquitecturas híbridas.

## Benchmarks y rendimiento
El model-index oficial declara una entrada "SymLM" con la lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: en torno a 7-8 GB para los 3.569.725.840 parámetros declarados en los metadatos del Hub; si se ejecuta únicamente el backbone Qwen2.5-0.5B, aproximadamente 1-1,5 GB en FP16.
- El tamaño del repositorio es de 35,9 GB, lo que sugiere pesos adicionales o checkpoints intermedios más allá del backbone; conviene revisar el contenido del repo antes de desplegar.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o inferencia con módulos simbólicos completos; RTX 4090 (24 GB) suficiente para inferencia en FP16 si los pesos efectivos son ~3,6B.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y potencialmente en GPUs de 12-16 GB si se cuantiza (no se publican cuantizaciones oficiales).
- Opciones de despliegue: transformers (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El tag "endpoints_compatible" sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symbiotic-Beta (SymLM) | 3,57B (metadatos Hub) sobre Qwen2.5-0.5B | no disponible | Neuro-simbólico experimental | AFL-3.0 | Hugging Face (2.750 descargas) |
| Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (según documentación de Qwen2.5) | Transformer decoder-only | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B | 1,5B | 4.096 tokens (según documentación de Qwen2.5-Math) | Transformer especializado en matemáticas | Apache 2.0 | Hugging Face |
| Symbiotic-1B (mismo autor) | no disponible | no disponible | Neuro-simbólico | no disponible | Hugging Face (4 descargas) |

La comparativa con modelos de la misma categoría (neuro-simbólicos) no está disponible más allá de los modelos del propio autor, que tienen descargas muy bajas y documentación limitada.

## Limitaciones y advertencias
- Escala de entrenamiento limitada: solo 25.000 ejemplos de MetaMathQA; generalización amplia no garantizada.
- Sin RLHF ni alineamiento: los outputs no están ajustados para seguridad ni para seguir instrucciones, y pueden alucinar.
- Fluidez no implica corrección: la fluidez simbólica no garantiza que las pruebas matemáticas sean válidas; se recomienda verificación externa.
- No optimizado para generación abierta: prioriza lógica y estructura sobre profundidad conversacional.
- Idioma: únicamente inglés; no se documenta soporte multilingüe.
- Longitud de contexto: no disponible; no se especifica ventana máxima.
- Licencia AFL-3.0: permite uso comercial pero con obligaciones de atribución y copyleft sobre obras derivadas según los términos de la AFL; conviene revisar los términos antes de uso en producción.
- Checkpoint en fase experimental: no hay benchmarks publicados, el model-index está vacío y el repositorio ocupa 35,9 GB para un modelo base de 0,5B, lo que sugiere artefactos adicionales no documentados.
- Descargas muy bajas (2.750) y un solo "like": no hay evidencia comunitaria de validación independiente.
- Compatibilidad de despliegue no verificada con motores estándar (vLLM, llama.cpp, etc.).

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelos relacionados del autor:
  - https://huggingface.co/reaperdoesntknow/Symbiotic-1B
  - https://huggingface.co/reaperdoesntknow/Symbiotic-8B
  - https://huggingface.co/reaperdoesntknow/Symiotic-14B
