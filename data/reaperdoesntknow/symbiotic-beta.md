# reaperdoesntknow/Symbiotic-Beta

## Resumen

Symbiotic-Beta (denominado SymLM en la model card) es un modelo de lenguaje híbrido simbólico-neural publicado por el usuario de Hugging Face reaperdoesntknow, asociado en la documentación a Convergent Intelligence LLC: Research Division. Parte del backbone congelado Qwen/Qwen2.5-0.5B (`Qwen2ForCausalLM`) y le añade un conjunto de módulos cognitivos simbólicos propietarios orientados al razonamiento interpretable: DTE-HDM (memoria inspirada en ADN con codificación helicoidal), M.A.S.R.M (mecanismos de respuesta simbiótica multiagente) y QwenExoCortex, que proyecta los estados ocultos del transformer a un espacio de fusión simbólica.

El modelo está ajustado sobre MetaMathQA (25.000 ejemplos, según la model card) y declara también el dataset OpenThoughts2-1M en sus metadatos. Su propósito declarado es el razonamiento matemático simbólico, la investigación en IA neuro-simbólica y la construcción de agentes reflexivos, no la generación abierta conversacional.

Es relevante ahora por su enfoque experimental de acoplar módulos simbólicos externos a un transformer pequeño (0,5B), una línea de trabajo activa en IA neuro-simbólica. Conviene señalar, no obstante, que los metadatos del Hub declaran 3.569.725.840 parámetros de pesos completos y un repositorio de 35,9 GB, cifras inconsistentes con un backbone de 0,5B, lo que sugiere que los módulos adicionales o artefactos del repositorio dominan el tamaño. El checkpoint se declara explícitamente en fase experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM congelado) con módulos simbólicos acoplados (DTE-HDM, M.A.S.R.M, QwenExoCortex, ThoughtDynamicsLNN, procesadores líquidos/cristalinos, Graph Reasoning con DNAConv, ThoughtMemory) |
| Parametros totales | 3.569.725.840 según metadatos del Hub (el backbone base Qwen2.5-0.5B tiene ~0,5B; la cifra declarada incluye los módulos añadidos) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado en la información disponible) |
| Idiomas soportados | Inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (PyTorch), librería transformers |

## Arquitectura y entrenamiento

La arquitectura combina un backbone transformer Qwen2 congelado con una capa de módulos simbólicos que operan sobre los estados ocultos. QwenExoCortex proyecta dichos estados a un espacio de fusión simbólica; DTE-HDM aporta una memoria de largo plazo con codificación helicoidal y replay normalizado; M.A.S.R.M coordina agentes simbólicos y neuronales mediante atención con compuertas y capas de respuesta adaptativa; y los procesadores simbólicos (ThoughtDynamicsLNN, procesadores líquidos/cristalinos, razonamiento sobre grafos con DNAConv y una ThoughtMemory rotatoria) gestionan la evolución del "pensamiento" entre tokens. La model card menciona además un fundamento teórico propio, el Analytic Foundations Theorem, sin detalles verificables en la información disponible.

El ajuste se realizó con `Trainer` de transformers sobre 25.000 ejemplos de MetaMathQA, con learning rate 3e-5, batch total de 1024 (batch 16 × acumulación 64), optimizador AdamW (betas 0,9/0,999, epsilon 1e-8), scheduler coseno, 500 pasos de warmup, 3 épocas y precisión mixta Native AMP. No se aplicó RLHF ni DPO, según la propia model card. El entorno declarado es Transformers 4.51.3, PyTorch 2.7.0+cu126, Datasets 3.5.0 y Tokenizers 0.21.1.

## Capacidades

- Generación de texto autoregresiva en inglés sobre el backbone Qwen2.
- Razonamiento matemático simbólico y generación de pruebas estructuradas, ajustado específicamente sobre MetaMathQA.
- Q&A simbólico y lógica de ecuaciones orientada a inferencia estructurada.
- Memoria de largo plazo y replay de contexto mediante DTE-HDM y ThoughtMemory.
- Coordinación multiagente simbólico-neural mediante M.A.S.R.M.
- Investigación en dinámicas de atención, modulación de memoria e interfaces neuro-simbólicas.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: parcial, mediante los módulos simbólicos internos; no hay API de agentes declarada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo de pensamiento simbólico interno (no etiquetas think estándar), visión y audio no disponibles.

## Casos de uso

- Investigación en IA neuro-simbólica: usar el modelo como banco de pruebas para estudiar cómo los módulos simbólicos acoplados a un transformer de 0,5B modulan la atención y la memoria entre tokens, comparando activaciones con y sin los módulos activos.
- Generación de demostraciones matemáticas estructuradas: aprovechar el ajuste sobre MetaMathQA para producir pasos intermedios y ecuaciones en formato simbólico, con verificación posterior obligatoria del resultado.
- Prototipado de agentes reflexivos: emplear ThoughtMemory y DTE-HDM como núcleo de memoria de un agente que necesita persistencia de contexto entre turnos en tareas de lógica acotadas.
- Evaluación de adaptación con pocos recursos: por su diseño modular, sirve para experimentar con ajuste fino sobre datasets pequeños (decenas de miles de ejemplos) y medir el efecto de los módulos simbólicos en la generalización.
- Educación matemática asistida en inglés: generar explicaciones paso a paso de problemas aritméticos y algebraicos, siempre con revisión humana dado el riesgo de alucinación.
- Análisis de razonamiento sobre grafos: utilizar el componente DNAConv para tareas de inferencia sobre relaciones y estructuras, integrado en pipelines de investigación.
- Base para destilación o comparación arquitectónica: al ser un checkpoint experimental de 0,5B con extensiones simbólicas, permite comparar curvas de aprendizaje frente al Qwen2.5-0.5B original en tareas de matemáticas.

## Benchmarks y rendimiento

La model card declara un `model-index` con la entrada `SymLM` y una lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El backbone Qwen2.5-0.5B requiere aproximadamente 1-2 GB en fp16, pero los metadatos declaran 3.569.725.840 parámetros totales, lo que implicaría del orden de 7 GB en fp16 y 14 GB en fp32 para el conjunto completo; no se especifica qué módulos se cargan en inferencia.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría en GPUs consumer con 8-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) si los módulos simbólicos se ejecutan en la misma GPU; para entrenamiento o carga completa en fp32 se recomendarían A100/H100.
- Cabe en consumer GPU: previsiblemente sí, en GPUs con 8 GB o más, sujeto a verificación empírica del consumo real de los módulos simbólicos.
- Opciones de despliegue: transformers con PyTorch (único formato publicado, safetensors). No hay conversiones GGUF, Ollama, vLLM ni TGI disponibles en la información proporcionada; los endpoints son compatibles según los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symbiotic-Beta (SymLM) | 3,57B declarados (backbone 0,5B) | No disponible | Neuro-simbólico experimental, matemáticas | AFL-3.0 | Hugging Face, 2.781 descargas |
| Qwen2.5-0.5B (modelo base) | 0,5B | 32.768 tokens (según documentación pública de Qwen, no en la información de esta ficha) | Transformer decoder-only generalista | Apache 2.0 | Hugging Face |
| Symbiotic-1B (mismo autor) | No disponible | No disponible | Serie simbiótica del mismo autor | No disponible | Hugging Face, 4 descargas |
| Symbiotic-8B (mismo autor) | No disponible | No disponible | Serie simbiótica del mismo autor | No disponible | Hugging Face, 4 descargas |

No se dispone de comparativas de rendimiento con modelos de la misma categoría porque no hay benchmarks publicados.

## Limitaciones y advertencias

- Escala de entrenamiento limitada: solo 25.000 ejemplos de MetaMathQA, según la model card; la generalización fuera de ese dominio no está demostrada.
- Sin RLHF ni alineación: las salidas no están ajustadas para seguridad ni para seguir instrucciones, y pueden alucinar.
- Fluidez no equivale a corrección: la model card advierte que la fluidez simbólica no implica pruebas matemáticamente válidas; se recomienda verificación.
- No optimizado para generación abierta: prioriza lógica y estructura sobre profundidad conversacional.
- Solo inglés: no hay soporte multilingüe declarado.
- Inconsistencia de metadatos: los 3.569.725.840 parámetros declarados y los 35,9 GB de repositorio no concuerdan con un backbone de 0,5B; antes de desplegar conviene inspeccionar los tensores reales del checkpoint.
- Estado experimental: la propia model card indica que el checkpoint está en fase experimental, con 1 like y sin benchmarks; no es apto para producción sin evaluación propia.
- Licencia AFL-3.0: es una licencia permisiva de tipo académico, pero conviene revisar sus términos (incluidas las cláusulas de patentes y atribución) antes de uso comercial.
- Longitud de contexto no documentada: no se puede asumir la ventana de 32.768 tokens del Qwen2.5 original sin verificar la configuración del checkpoint.
- Módulos simbólicos propietarios: el código de los módulos (DTE-HDM, M.A.S.R.M, QwenExoCortex) no se detalla en la información disponible, lo que dificulta auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symbiotic-8B, https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Paper, blog o demo: no disponible en la información proporcionada.
