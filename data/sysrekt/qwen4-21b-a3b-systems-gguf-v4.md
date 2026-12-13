# sysrekt/Qwen4-21B-A3B-Systems-GGUF-v4

## Resumen

Qwen4-21B-A3B-Systems-GGUF-v4 es una adaptación comunitaria del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario sysrekt. Se trata de un ajuste fino orientado a programación de sistemas, con modificaciones estructurales sobre la arquitectura MoE original (reducción del número de expertos enrutados de 128 a un esquema de 128 expertos con top-8), destilación de comportamiento de razonamiento y una cirugía de pesos orientada a tareas de compilación y depuración. El resultado se distribuye principalmente como GGUF cuantizado en Q4_K, pensado para ejecutarse en un entorno de 8 GB de VRAM más 64 GB de RAM DDR5 mediante llama.cpp.

El modelo conserva la arquitectura híbrida del Qwen4 original (bloques MoE con atención y componentes SSM, a juzgar por la presencia de tensores `ssm_beta_alpha`), pero el autor ha aplicado técnicas que denomina "REAP", "PLE", "SimPO" y "thought-surgery" para especializar el comportamiento en tareas de ingeniería de sistemas: reparación de errores de compilación, razonamiento multi-turno con sandbox de Git y pivotes de razonamiento de profundidad adaptativa. El contexto declarado en la configuración de despliegue es de 65.536 tokens.

Es relevante ahora porque ejemplifica una tendencia creciente: ajustes finos comunitarios agresivos sobre modelos MoE grandes, empaquetados en GGUF de menos de 15 GB para hardware de consumo. No obstante, la información pública es muy limitada (cero descargas, cero likes, sin benchmarks formales), por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (base Qwen4-35B-A3B), con componentes SSM (`ssm_beta_alpha`), 41 bloques MoE, 128 expertos enrutados con top-8 más experto compartido |
| Parametros totales | 23.020.046.208 (~23,0 B) según safetensors; el nombre comercial indica 21B-A3B |
| Parametros activos | ~3 B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 65.536 tokens (según configuración `gateway` de la model card) |
| Tipos de cuantizacion | Q4_K (expertos enrutados homogéneos), Q8_0 (output.weight), BF16 (ssm_beta_alpha), IQ4_NL (PLE capa 2) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto principal); el repo también contiene safetensors según tags |
| Vocabulario | 137.728 tokens (inglés/sistemas) |
| Tamano del repo | 106,2 GB |
| Tamano del GGUF principal | 13,175 GiB / 14,147 GB |
| Versión de llama.cpp verificada | b13034 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que combina bloques de atención con componentes de tipo SSM (state space model), a tenor de los tensores `ssm_beta_alpha` presentes en el GGUF. La adaptación del autor reduce y reorganiza el enrutamiento de expertos: mantiene 128 expertos enrutados con top-8 más un experto compartido, y aplica una "adaptación 3D de expertos en tres oleadas" sobre las capas L0–15, L16–31 y L32–40, seguida de un pulido de acoplamiento de 600 pasos sin LoRA. Emplea `ShardedFP32MasterAdamW` con anclaje de región de confianza L2-SP y tasas de aprendizaje asimétricas ponderadas por déficit en el paso 0.

El entrenamiento incluye técnicas que el autor denomina "reciclaje de expertos zombi" (reutilización de 25 ranuras en L32–39 mediante "mitosis"), "despertar" de 722 expertos especializados en etiquetas think, y una "cirugía causal" en tres pistas orientada a divergencias multi-turno en sandbox de Git, pivotes de razonamiento de profundidad adaptativa y auto-reparación de compiladores con `-Werror`/UBSan estricto. Finaliza con SimPO calibrado (beta=1,65) sobre trayectorias. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento explícito mediante etiquetas think.
- Programación de sistemas: reparación de errores de compilación, depuración con UBSan, cumplimiento estricto de `-Werror`.
- Razonamiento multi-paso y multi-turno con divergencias en sandbox de Git.
- Pivotes de razonamiento de profundidad adaptativa (adaptive-depth think pivots).
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card.
- Soporte de agentes: orientado a flujos de agente ("box-agent" en la configuración de despliegue).
- Capacidades multilingües: limitadas al inglés (en).
- Capacidad especial: "thought-surgery" y reciclaje de expertos para tareas de ingeniería de sistemas.

## Casos de uso

- Reparación automática de errores de compilación: el modelo está entrenado con `-Werror` y UBSan estrictos, por lo que puede integrarse en un pipeline de CI que reciba el log de error y proponga un parche que compile sin warnings.
- Depuración de código C/C++ en producción: gracias a su especialización en sistemas y a la ventana de 65.536 tokens, puede procesar archivos y logs extensos en una sola pasada.
- Agente de desarrollo con sandbox de Git: la "cirugía causal" multi-turno permite gestionar ramas divergentes y resolver conflictos de merge de forma iterativa.
- Asistente de razonamiento técnico con presupuesto de tokens: la configuración `reasoning_budget_tokens` permite limitar el coste de razonamiento en entornos con recursos ajustados.
- Despliegue local en estación de trabajo: con 14,1 GB en Q4_K cabe en 8 GB de VRAM más RAM DDR5, lo que permite uso offline sin dependencia de la nube.
- Análisis de código y revisión de parches: el vocabulario de 137.728 tokens orientado a sistemas mejora la tokenización de identificadores y sintaxis de bajo nivel.
- Generación de documentación técnica en inglés: el modelo está limitado al inglés, adecuado para equipos que trabajan en ese idioma.

## Benchmarks y rendimiento

La model card únicamente reporta perplejidad (PPL) sobre 32 chunks para el artefacto GGUF principal:

| Metrica | Valor |
|---|---|
| Perplejidad (32-chunk) | 1,7229 |
| Tamano GGUF | 13,175 GiB / 14,147 GB |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB de VRAM más 64 GB de RAM DDR5 (entorno de referencia del autor); el GGUF principal ocupa 14,147 GB, con expertos descargados a CPU mediante `override-tensor`.
- GPU recomendadas: no especificadas por el autor; el entorno de referencia es de 8 GB de VRAM (gama consumer tipo RTX 3060 Ti / 4060 Ti / 3070).
- Cabe en GPU consumer: sí, con descarga parcial de expertos a CPU (offloading de tensores `ffn_*_exps` y `per_layer_token_embd`).
- Opciones de despliegue: llama.cpp b13034 (verificado), con `gpuLayers = 999`, `kvCacheType = q8_0`, `load-mode = mmap`, `lazy-mode = on`. Compatible con endpoints (tag `endpoints_compatible`). No se confirma soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-21B-A3B-Systems-GGUF-v4 | ~23 B totales / ~3 B activos | 65.536 | Apache 2.0 | GGUF | Ajuste comunitario especializado en sistemas; cero descargas |
| Qwen/Qwen4-35B-A3B (base) | 35 B (según nombre) | no disponible | Apache 2.0 | safetensors | Modelo base oficial; sin especialización en sistemas |
| Alternativas MoE de ~20-30 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación con el modelo base es la más relevante: este ajuste reduce el tamaño efectivo (de 35 B a ~23 B según safetensors) y especializa el comportamiento, a costa de perder generalidad y limitarse al inglés.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia objetiva de rendimiento frente al modelo base ni frente a alternativas.
- Cero descargas y cero likes: no hay validación comunitaria ni reportes de uso en producción.
- Idioma limitado al inglés: no soporta castellano ni otros idiomas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la especialización en sistemas no elimina este riesgo en explicaciones técnicas.
- Modificaciones estructurales agresivas (reciclaje de expertos, "mitosis", cirugía de pesos) sin documentación reproducible detallada: difícil de auditar.
- Requiere llama.cpp b13034 exacto según el autor; otras versiones pueden no cargar correctamente el GGUF.
- Despliegue con offloading a CPU: el rendimiento dependerá críticamente del ancho de banda de memoria DDR5.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y validación desaconseja su uso en producción sin evaluación previa.
- El nombre comercial (21B-A3B) no coincide exactamente con los parámetros reales reportados (23,0 B), lo que puede inducir a error.

## Enlaces

- Hugging Face: https://huggingface.co/sysrekt/Qwen4-21B-A3B-Systems-GGUF-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (versión b13034 referenciada por el autor): https://github.com/ggml-org/llama.cpp
