# reaperdoesntknow/Symbiotic-Beta

## Resumen

Symbiotic-Beta (también referido como SymLM) es un modelo de lenguaje experimental de tipo híbrido simbólico-neural publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division). Parte del checkpoint Qwen/Qwen2.5-0.5B, que congela como backbone transformer, y le acopla módulos simbólicos propietarios orientados al razonamiento: memoria de inspiración biológica, evolución dinámica del pensamiento, mecanismos multiagente con atención con compuertas y procesadores gráficos con convoluciones basadas en ADN, entre otros.

El modelo está ajustado sobre MetaMathQA (25.000 ejemplos según la model card) y declara también OpenThoughts2-1M como conjunto de datos, con el objetivo de especializarse en razonamiento matemático simbólico y generación de demostraciones. Se publica en formato transformers con pesos safetensors y licencia AFL-3.0, solo en inglés.

Su relevancia es limitada pero interesante para investigación: se trata de un experimento de neuro-simbiosis sobre un backbone pequeño (0,5B), sin RLHF ni alineamiento, y con un repositorio de 35,9 GB que contrasta con el tamaño real de los parámetros declarados por el Hub (3.569.725.840), una discrepancia que conviene verificar antes de desplegarlo. Los benchmarks declarados están vacíos (el model-index no contiene resultados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2ForCausalLM congelado) más módulos simbólicos acoplados (DTE-HDM, M.A.S.R.M, QwenExoCortex, ThoughtDynamicsLNN, procesadores líquidos/cristalinos, Graph Reasoning con DNAConv, ThoughtMemory rodante) |
| Parametros totales | 3.569.725.840 según metadatos del Hub; el modelo base Qwen2.5-0.5B tiene ~0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran versiones GGUF ni cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (librería transformers, PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es híbrida simbólico-neural. El backbone es un transformer causal Qwen2ForCausalLM de 0,5B que se mantiene congelado y se combina con una batería de módulos simbólicos: DTE-HDM (Dynamic Thought Evolution with Helical Encoding and DNA-Inspired Memory) para memoria de largo plazo y codificación contextual en espiral; M.A.S.R.M (Multi-Agent Symbiotic Response Mechanisms) para coordinar agentes simbólico-neurales mediante atención con compuertas y capas de respuesta adaptativa; QwenExoCortex, que proyecta los estados ocultos contextuales del modelo Qwen a un espacio de fusión simbólica para razonamiento y repetición de memoria; ThoughtDynamicsLNN, procesadores líquidos y cristalinos, razonamiento gráfico con DNAConv y una ThoughtMemory rodante. La model card menciona además el Analytic Foundations Theorem (AFT) como fundamento teórico, sin detalles verificables en la información disponible.

El ajuste se realizó sobre MetaMathQA (25.000 ejemplos, según la model card) con hiperparámetros declarados: learning rate 3e-5, batch de entrenamiento 16 con acumulación de gradientes 64 (batch efectivo total de 1024), optimizador AdamW (beta 0,9 y 0,999, epsilon 1e-08), planificador coseno con 500 pasos de calentamiento, 3 épocas y precisión mixta en AMP nativo. No se declara RLHF ni DPO ni ningún otro método de alineamiento. Entorno: Transformers 4.51.3, PyTorch 2.7.0+cu126, Datasets 3.5.0, Tokenizers 0.21.1. No se detalla la composición exacta del dataset ni el número total de tokens de entrenamiento.

## Capacidades

- Razonamiento matemático simbólico y generación de demostraciones, orientado a preguntas y respuestas estructuradas y lógica de ecuaciones (ajuste principal sobre MetaMathQA).
- Generación de texto autoregresiva en inglés a partir del backbone Qwen2.5-0.5B.
- Investigación en IA simbólico-cognitiva: modulación de la atención, repetición de memoria y dinámica de interfaz neuro-simbólica.
- Mecanismos de memoria y evolución del pensamiento a través de DTE-HDM y ThoughtMemory rodante (según la model card).
- Coordinación multiagente simbólico-neural mediante M.A.S.R.M.
- Procesamiento de razonamiento gráfico con DNAConv y procesadores líquidos/cristalinos.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: declarado de forma cualitativa como "agentes simbólicos", sin detalles de implementación.
- Capacidades multilingües: no disponibles; solo inglés.
- Capacidades especiales: no se declara modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre neuro-simbiosis: usar el checkpoint como banco de pruebas para estudiar cómo interactúan los módulos simbólicos con el backbone Qwen2.5-0.5B congelado, midiendo el efecto de DTE-HDM o M.A.S.R.M sobre la perplejidad y la precisión en tareas matemáticas.
- Experimentos de razonamiento matemático controlado: alimentar el modelo con problemas de MetaMathQA para evaluar la calidad de la forma simbólica de sus respuestas antes de aplicarle verificación formal con un comprobador externo (SymPy, Lean).
- Generación de datos sintéticos matemáticos: usar el modelo para producir borradores de soluciones y demostraciones que luego se filtran y validan automáticamente, aprovechando su ajuste en formato de lógica de ecuaciones.
- Base para aprendizaje de memoria y adaptación con pocos recursos: su diseño modular de memoria y proyección permite experimentar con adaptación a dominios pequeños (por ejemplo, física o lógica elemental) sin reentrenar el backbone completo.
- Núcleo simbólico de prototipos de agentes reflexivos: integrar el modelo como módulo de razonamiento simbólico dentro de pipelines de agentes donde la generación de texto libre no es el objetivo principal.
- Docencia y demostración de arquitecturas híbridas: servir como ejemplo ejecutable de cómo acoplar módulos simbólicos personalizados a un modelo Hugging Face mediante código propio, útil en cursos y seminarios de IA neuro-simbólica.

## Benchmarks y rendimiento

El model-index declarado por el autor contiene la entrada "SymLM" con una lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. Los metadatos del Hub declaran 3.569.725.840 parámetros (≈3,6B), lo que en fp16 supondría unos 7-8 GB de VRAM, mientras que el modelo base Qwen2.5-0.5B en fp16 ronda 1 GB y en 4 bits menos de 0,5 GB. Dado el tamaño del repositorio (35,9 GB), es imprescindible inspeccionar los archivos safetensors antes de planificar el despliegue.
- GPU recomendadas: no declaradas. Con la estimación de ~3,6B parámetros en fp16, cabría en una RTX 4090 (24 GB) o en GPU de servidor A100/H100; las cuantizaciones no están disponibles oficialmente.
- En GPU de consumo: probablemente sí en RTX 4090, RTX 3090 o superiores si el recuento real ronda los 3,6B; no se recomienda asumir compatibilidad con GPU de 8-12 GB sin verificar los pesos reales.
- Opciones de despliegue: transformers (librería declarada), con posibles alternativas vLLM o TGI solo si la arquitectura híbrida es compatible; llama.cpp/Ollama no están disponibles porque no se publican versión GGUF. Los módulos simbólicos propietarios implican que casi con seguridad se necesita el código personalizado del autor y no el pipeline genérico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symbiotic-Beta (SymLM) | 3,57B declarados en Hub (~0,5B de base Qwen2.5) | no disponible | Híbrido simbólico-neural, matemáticas | AFL-3.0 | Hugging Face, safetensors |
| Qwen/Qwen2.5-0.5B | ~0,5B | 32.768 tokens en la familia Qwen2.5 | Transformer causal generalista | Apache 2.0 | Hugging Face, amplia compatibilidad (GGUF, vLLM, Ollama) |
| Qwen/Qwen2.5-Math-1.5B | ~1,5B | 32.768 tokens | Especializado en matemáticas | Apache 2.0 | Hugging Face, compatible con ecosistemas estándar |

Nota: las especificaciones de Qwen2.5 se incluyen como referencia de la familia base; no se dispone de comparativas de rendimiento entre Symbiotic-Beta y estos modelos porque el autor no publica resultados de benchmarks.

## Limitaciones y advertencias

- Escala de entrenamiento limitada: solo 25.000 ejemplos de MetaMathQA según la model card; la generalización amplia no está contrastada.
- Sin RLHF ni alineamiento: los outputs no están ajustados para seguridad ni para seguir instrucciones; riesgo alto de respuestas alucinadas.
- Fluidez no implica corrección: la forma simbólica convincente no garantiza demostraciones matemáticamente válidas; se recomienda verificación externa.
- No optimizado para generación abierta: prioriza lógica y estructura sobre profundidad conversacional.
- Solo inglés; sin capacidades multilingües declaradas.
- Discrepancia de tamaño: los metadatos del Hub declaran 3,57B parámetros y el repositorio ocupa 35,9 GB, frente a un backbone base de 0,5B; hay que auditar los pesos antes de cualquier despliegue productivo o de estimar el hardware.
- Licencia AFL-3.0: permite uso comercial pero impone condiciones de atribución y redistribución que conviene revisar con el texto completo de la licencia.
- Checkpoint en fase experimental según el propio autor, con solo 1 lik y un ecosistema de herramientas no declarado; no apto para producción sin validación propia.
- Los módulos simbólicos no forman parte de la arquitectura estándar de transformers, por lo que la carga puede requerir código personalizado no publicado o disponible solo en el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelos relacionados del autor: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symbiotic-8B, https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Repositorios, papers o demos adicionales: no disponibles en la información proporcionada.
