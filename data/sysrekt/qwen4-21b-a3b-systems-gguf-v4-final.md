# sysrekt/Qwen4-21B-A3B-Systems-GGUF-v4-final

## Resumen

Qwen4-21B-A3B-Systems-GGUF-v4-final es una cuantización GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B, publicada por el usuario sysrekt bajo licencia Apache 2.0. El autor lo presenta como una adaptación orientada a "systems coding" (programación de sistemas, depuración de compiladores, flujos con Git) construida sobre el modelo base Qwen4-35B-A3B mediante técnicas que la model card denomina "reap", "ple", "simpo" y "thought-surgery". El repositorio contiene 23.020.046.208 parámetros reales según los safetensors y ocupa 106,2 GB, aunque el artefacto GGUF principal declarado pesa unos 14,1 GB.

La propuesta del autor es un artefacto de inferencia híbrida pensado para ejecutarse con llama.cpp (compilación b13034) en un equipo con 8 GB de VRAM más 64 GB de DDR5, manteniendo el artefacto por debajo de un límite de 15 GB. El modelo base es un MoE de Qwen con 35B de parámetros totales y 3B activos (sufijo A3B), del que este build conserva una estructura de 41 bloques MoE con 128 expertos enrutados y top-8, además de un experto compartido.

Es relevante ahora porque ejemplifica una tendencia creciente: builds comunitarios que recomprimen modelos MoE grandes para que quepan en hardware de consumo, con cuantizaciones heterogéneas por tensor y ajustes específicos para agentes de código. Conviene tratarlo con cautela: el repositorio no tiene descargas ni likes, la model card es muy técnica pero poco verificable y no se han publicado benchmarks convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (herencia de Qwen4-35B-A3B), con 41 bloques MoE, 128 expertos enrutados top-8 y experto compartido; incluye componentes tipo SSM (tensor ssm_beta_alpha) |
| Parametros totales | 23.020.046.208 (según safetensors); el modelo base declara 35B |
| Parametros activos | 3B (sufijo A3B del nombre; top-8 de 128 expertos) |
| Longitud de contexto | 65.536 tokens (contextTokens en la configuración de gateway del autor); no confirmado en la model card como spec oficial |
| Tipos de cuantizacion | GGUF Q4_K en expertos enrutados, Q8_0 en output.weight, BF16 en ssm_beta_alpha, IQ4_NL en la capa PLE de 2.0M; repositorio con safetensors y GGUF |
| Idiomas soportados | Inglés (en); vocabulario de 137.728 tokens orientado a inglés/sistemas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen4-sys-128exp-a3b-v4-Q4_K.gguf) y safetensors en el repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B de parámetros totales y 3B activos. Este build conserva 41 bloques MoE con 128 expertos enrutados y selección top-8, más un experto compartido, y un vocabulario de 137.728 tokens. La model card menciona además un tensor ssm_beta_alpha en BF16, lo que sugiere componentes de tipo state space (SSM) en la arquitectura híbrida, aunque no se detalla su función.

El entrenamiento descrito por el autor es poco convencional y difícil de verificar: habla de una "adaptación 3D de expertos en tres oleadas" sobre las capas L0-15, L16-31 y L32-40 con 600 pasos de pulido de acoplamiento y sin LoRA, usando AdamW con máster en FP32 fragmentado y un ancla de región de confianza L2-SP. También menciona "reciclaje de expertos zombi" en las capas L32-39 (25 slots), el "despertar" de 722 expertos especializados en etiquetas think, y un ajuste SimPO calibrado con beta=1,65 sobre trayectorias. No se indican el número de tokens de entrenamiento ni la composición del dataset. La cuantización mezcla Q4_K homogéneo en los expertos, Q8_0 en la capa de salida y IQ4_NL en una capa PLE de 2.0M, lo que explica que el artefacto quepa en unos 14,1 GB.

## Capacidades

- Generación de texto conversacional en inglés, con soporte declarado de modo de razonamiento mediante etiquetas think.
- Programación de sistemas: la model card cita reparación automática de compilación con -Werror y UBSan, y flujos de Git en sandbox.
- Razonamiento multi-paso orientado a agentes, con "pivotes" de profundidad adaptativa en el modo think.
- Soporte de tool calling y function calling heredado del modelo base Qwen (no detallado explícitamente en la model card, pero coherente con el perfil de agente "box-agent").
- Integración con un gateway propio del autor que gestiona reasoning_content, reasoning_budget_tokens y muestreo DRY.
- Capacidades multilingües limitadas: solo inglés declarado.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente de depuración de compilación: el modelo está ajustado para ciclos de compilación con -Werror y UBSan, por lo que puede integrarse en un bucle que lea errores del compilador, proponga parches y vuelva a compilar, usando las etiquetas think para razonar entre intentos.
- Agente de operaciones Git en sandbox: la model card describe bifurcaciones de divergencia multi-turno en un sandbox Git, útil para resolver conflictos de merge o preparar ramas de corrección de forma controlada.
- Copiloto de código en local para equipos con hardware modesto: al caber en 8 GB de VRAM más RAM DDR5, permite desplegar un agente de código sin depender de la nube, con contexto de hasta 65.536 tokens según la configuración del autor.
- Automatización de revisiones de parches de sistemas: con Q4_K en los expertos y Q8_0 en la salida, puede ejecutarse en pipelines de CI para revisar diffs de C/C++ y señalar problemas de memoria o de tipos.
- Servidor de agente conversacional interno: el gateway del autor expone el modelo con aliases, límites de tokens (8.192 por defecto, 16.384 máximo) y muestreo configurado, lo que facilita montar un endpoint compatible con clientes tipo OpenAI.
- Experimentación e investigación en compresión de MoE: el artefacto sirve como caso de estudio de cuantización heterogénea por tensor (Q4_K, Q8_0, IQ4_NL, BF16) y de reciclaje de expertos, útil para quienes investigan despliegue eficiente.
- Prototipado de asistentes de razonamiento con presupuesto acotado: los parámetros reasoning_budget_tokens y DRY del gateway permiten controlar la latencia y la verbosidad en tareas de análisis técnico.

## Benchmarks y rendimiento

La model card solo publica una métrica de perplejidad sobre 32 fragmentos para el artefacto GGUF principal. No hay resultados de MMLU, HumanEval, GSM8K ni comparativas estándar.

| Metrica | Valor |
|---|---|
| Perplejidad (32-chunk) del GGUF Q4_K | 1,7229 |
| Tamano del artefacto | 13,175 GiB (14,147 GB) |
| SHA-256 | 34c0125cac1ad4bac20188943b57287e992f82991e431e7d905933d387b9055e |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor valida el build en 8 GB de VRAM más 64 GB de DDR5, con los expertos enrutados en CPU (override-tensor para ffn_*_exps y per_layer_token_embd) y el tronco denso en GPU.
- GPU recomendadas: no especificadas por el autor; por el perfil de 8 GB encaja en RTX 3060 Ti, RTX 4060 Ti, RTX 3070 o RTX 4060. Para ejecución íntegra en GPU harían falta tarjetas con bastante más memoria (A100, H100 o RTX 4090), aunque no hay datos confirmados.
- Cabe en GPU de consumo: sí, en el modo híbrido descrito (8 GB VRAM + 64 GB RAM), con llama.cpp b13034.
- Opciones de despliegue: llama.cpp b13034 (verificado por el autor), gateway propio con aliases.toml y modo mmap/lazy; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El uso de mmap y lazy-mode sugiere carga diferida y dependencia del ancho de banda de DDR5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-21B-A3B-Systems (este) | 23B totales, 3B activos | 65.536 (según config del autor) | Apache 2.0 | Repo Hugging Face, 0 descargas | Build comunitario, sin benchmarks estándar |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache 2.0 | Repo oficial de Qwen | Modelo de referencia sin recomprimir |
| Alternativas MoE de ~20-30B | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay evidencia de uso ni validación por terceros.
- La model card mezcla terminología técnica con afirmaciones no verificables (reciclaje de expertos, "despertar" de 722 expertos, cirugía causal); no se aportan detalles de dataset ni de tokens de entrenamiento.
- Solo inglés declarado; el vocabulario está orientado a inglés/sistemas y el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación no evaluado: no hay benchmarks de fidelidad ni de código.
- La ventana de 65.536 tokens aparece en la configuración del gateway del autor, no como spec oficial del modelo base; conviene verificarla.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia y condiciones de atribución.
- El despliegue validado exige llama.cpp b13034 y una configuración concreta (override-tensor, mmap, lazy-mode); otras versiones o backends pueden no funcionar.
- El rendimiento en producción dependerá fuertemente del ancho de banda de memoria DDR5, ya que los expertos se ejecutan en CPU.
- No se han publicado evaluaciones de sesgos ni de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sysrekt/Qwen4-21B-A3B-Systems-GGUF-v4-final
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (build b13034 citada por el autor): no disponible en la información proporcionada
- Paper, blog o demo del build: no disponible en la información proporcionada
