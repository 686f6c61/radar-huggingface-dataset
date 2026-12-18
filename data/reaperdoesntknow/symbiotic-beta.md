# reaperdoesntknow/Symbiotic-Beta

## Resumen

Symbiotic-Beta (SymLM) es un modelo de lenguaje híbrido simbólico-neural desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) y publicado en Hugging Face. Se construye sobre el backbone congelado Qwen2ForCausalLM de Qwen/Qwen2.5-0.5B, al que se le añaden módulos cognitivos simbólicos propietarios como DTE-HDM (Dynamic Thought Evolution with Helical Encoding and DNA-Inspired Memory), M.A.S.R.M (Multi-Agent Symbiotic Response Mechanisms) y QwenExoCortex, que proyectan los estados ocultos del transformer a un espacio de fusión simbólica.

El modelo está afinado para razonamiento matemático y generación de pruebas, entrenado sobre 25.000 ejemplos de MetaMathQA y con OpenThoughts2-1M como dataset adicional declarado. Su propuesta es experimental: busca combinar la generación token a token del transformer con introspección simbólica y memoria estructurada, orientado a investigación en IA neuro-simbólica y sistemas de cognición adaptativa.

Es relevante como ejemplo de arquitectura híbrida de código abierto bajo licencia AFL-3.0, aunque su escala de entrenamiento es reducida y no cuenta con alineamiento RLHF. Los metadatos del Hub declaran 3.569.725.840 parámetros de pesos completos y un tamaño de repositorio de 35,9 GB, lo que sugiere módulos adicionales de gran tamaño más allá del backbone de 0,5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (Qwen2ForCausalLM congelado) + módulos simbólicos propietarios (DTE-HDM, M.A.S.R.M, QwenExoCortex, ThoughtDynamicsLNN, Graph Reasoning con DNAConv, ThoughtMemory) |
| Parametros totales | 3.569.725.840 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran versiones GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (PyTorch, librería transformers) |

## Arquitectura y entrenamiento

Symbiotic-Beta parte de un backbone Qwen2ForCausalLM congelado (Qwen/Qwen2.5-0.5B) al que se le acoplan varios módulos simbólicos. La model card describe DTE-HDM como una memoria estructurada de codificación helicoidal y espiral de contexto; M.A.S.R.M como un mecanismo multi-agente simbólico-neural coordinado mediante atención con compuertas y capas de respuesta adaptativa; y QwenExoCortex como una proyección de los estados ocultos de Qwen a un espacio de fusión simbólica para razonamiento y replay de memoria. Los procesadores simbólicos incluyen ThoughtDynamicsLNN, procesadores líquidos/cristalinos, razonamiento sobre grafos con DNAConv y una ThoughtMemory rotatoria. La model card cita además el Analytic Foundations Theorem (AFT) como base teórica, un marco de convergencia integral basado en discrepancia como alternativa al cálculo clásico.

El entrenamiento se realizó sobre 25.000 ejemplos de MetaMathQA (con OpenThoughts2-1M declarado como dataset adicional), con learning rate 3e-5, batch total de 1024 (batch 16 × acumulación 64), optimizador AdamW (betas 0.9/0.999, epsilon 1e-8), scheduler coseno, 500 pasos de warmup, 3 épocas y precisión mixta Native AMP. El autor indica que el checkpoint está en fase experimental y que no se aplicó RLHF ni alineamiento de instrucciones. Las versiones de framework declaradas son Transformers 4.51.3, PyTorch 2.7.0+cu126, Datasets 3.5.0 y Tokenizers 0.21.1.

## Capacidades

- Generación de texto en inglés con razonamiento estructurado y simbólico.
- Razonamiento matemático y generación de pruebas, con especialización en preguntas y respuestas simbólicas y lógica de ecuaciones (afinado sobre MetaMathQA).
- Fusión en tiempo real de pensamiento simbólico, generación de tokens y modelado de lenguaje consciente del razonamiento, según la model card.
- Memoria de contexto estructurada mediante DTE-HDM y ThoughtMemory rotatoria.
- Coordinación multi-agente simbólica mediante M.A.S.R.M.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente, orientado a investigación en agentes reflexivos y pipelines de evolución de conocimiento, sin API de agentes declarada.
- Capacidades multilingües: limitado a inglés.
- Capacidades especiales: modo de pensamiento simbólico, replay de memoria y modulación de atención; no se declaran visión ni audio.

## Casos de uso

- Investigación en IA neuro-simbólica: el modelo sirve como banco de pruebas para estudiar dinámicas de interfaz neural-simbólica, modulación de atención y replay de memoria, gracias a sus módulos DTE-HDM y M.A.S.R.M documentados en la model card.
- Generación de pruebas y razonamiento matemático asistido: uso como asistente de ecuaciones y lógica simbólica en entornos de investigación, dado su afinado sobre 25.000 ejemplos de MetaMathQA; requiere verificación humana por la advertencia de que la fluidez simbólica no implica corrección.
- Prototipado de agentes reflexivos: como kernel simbólico para pipelines de evolución de conocimiento y agentes que revisan su propio estado, aprovechando ThoughtMemory y QwenExoCortex.
- Adaptación de bajo recurso: experimentos de ajuste fino con datasets pequeños, ya que el diseño modular de memoria y proyección permite obtener señales de rendimiento con volúmenes de datos reducidos.
- Evaluación comparativa de arquitecturas híbridas: uso como referencia frente a transformers puros de 0,5B en estudios de ablation sobre memoria y razonamiento simbólico.
- Educación e investigación académica en matemáticas: generación de explicaciones estructuradas de problemas tipo MetaMath, siempre con revisión posterior por las limitaciones de alucinación declaradas.
- Experimentos de despliegue con transformers: al ser compatible con endpoints y la librería transformers, puede integrarse en notebooks de investigación y demos de Hugging Face Spaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index declara una entrada "SymLM" con la lista de resultados vacía, y la model card no incluye métricas numéricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.569.725.840 parámetros declarados, en FP16 se necesitarían aproximadamente 7,1 GB solo de pesos, más overhead de activaciones y módulos simbólicos; en cuantización de 8 bits, alrededor de 3,6 GB; en 4 bits, alrededor de 1,8 GB. No se ofrecen pesos cuantizados oficiales.
- GPU recomendadas: no disponible en la documentación; por tamaño, una GPU con 16 GB o más (RTX 4080/4090, A10, L4) sería suficiente en FP16, y GPUs de 24-80 GB (A100, H100) para entrenamiento o lotes grandes.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización, aunque no hay GGUF oficial publicado.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según tags del Hub; vLLM, llama.cpp, Ollama o TGI no están confirmados por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symbiotic-Beta (SymLM) | 3,57B declarados (backbone 0,5B) | no disponible | sin resultados en model-index | AFL-3.0 | Hugging Face, 2.651 descargas |
| Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (según documentación de Qwen) | benchmarks públicos de Qwen | Apache 2.0 | Hugging Face |
| Symbiotic-1B (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 4 descargas |
| Symbiotic-8B (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 4 descargas |

La comparativa con alternativas de la misma categoría (modelos neuro-simbólicos de código abierto) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Escala de entrenamiento limitada: solo 25.000 ejemplos de MetaMathQA; el autor reconoce que es eficaz en forma simbólica pero sin generalización amplia.
- Sin RLHF ni alineamiento: las salidas no están ajustadas para seguridad ni para seguir instrucciones, y pueden alucinar.
- Fluidez no equivale a corrección: la fluidez simbólica no garantiza pruebas matemáticamente válidas; se recomienda verificación.
- No optimizado para generación abierta: prioriza lógica y estructura sobre profundidad conversacional.
- Idioma: únicamente inglés.
- Licencia AFL-3.0: conviene revisar los términos de uso comercial y las obligaciones de la Academic Free License antes de desplegar en producción.
- Checkpoint en fase experimental: el autor lo declara explícitamente; no hay benchmarks ni pesos cuantizados publicados.
- Discrepancia de tamaño: los metadatos declaran 3,57B parámetros y 35,9 GB de repositorio frente a un backbone de 0,5B, lo que sugiere módulos adicionales de gran tamaño cuyo impacto real en inferencia no está documentado.
- Riesgo de sobreajuste a formato simbólico y a dominios matemáticos; no se recomienda su uso en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor (Convergent Intelligence LLC, Research Division): https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelos relacionados citados en la model card: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symbiotic-8B, https://huggingface.co/reaperdoesntknow/Symiotic-14B
