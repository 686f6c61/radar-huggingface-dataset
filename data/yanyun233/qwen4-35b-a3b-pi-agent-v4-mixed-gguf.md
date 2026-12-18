# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF es un conjunto de cuantizaciones GGUF de precisión mixta del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE de 40 capas con atención híbrida GDN/full-attention) fusionado con el LoRA jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA (v3.0, rev 08c9142) en BF16 antes de cuantizar. Lo publica el usuario Yanyun233 y está orientado a despliegue local con llama.cpp y el runtime Strata, con especial énfasis en function calling y uso como agente.

El interés técnico de esta ficha reside en su metodología de cuantización: asignación no uniforme de bits por capa y por rol de tensor guiada por divergencia KL ponderada en tres dominios (wiki, código y STEM), con tensores estructurales críticos (hyper-connections, parámetros de control GDN, indexadores de atención dispersa y proyecciones PLE) mantenidos en BF16. Los GGUF de texto omiten la tabla PLE y la cabeza MTP (`--no-ple --no-nextn`), por lo que requieren emparejarse con una tabla PLE externa del repositorio strata-engine/Qwen4-35B-A3B-Strata.

Existe además una variante v4.2-Uncensored obtenida mediante una fusión ortogonal de dos caminos en FP32, y builds alternativos en MLX 4-bit para Apple Silicon y en formato Basalt NVFP4 para NVIDIA Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida GDN / full-attention de 40 capas (según la model card) |
| Parámetros totales | No disponible (el recuento del Hub está marcado como no verificado y no debe inferirse de él) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ3_S (15,43 GiB), Q4_K_M (18,22 GiB), Q4_K_L (20,58 GiB), Q6_K (26,15 GiB); además MLX 4-bit mixto (35,22 GB) y NVFP4.basalt (32,02 GiB) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tabla PLE externa), MLX 4-bit, Basalt NVFP4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas que combina capas GDN (atención lineal) con capas de full-attention, e incluye mecanismos auxiliares como hyper-connections, indexadores de atención dispersa, proyecciones PLE y una cabeza MTP para decodificación especulativa. Sobre ese base se fusiona el LoRA Pi-Agent (r=32, alpha=64, 310 tensores densos objetivo) en FP32 y se redondea una sola vez a BF16 antes de cuantizar.

La cuantización se guía por divergencia KL ponderada por dominios (0,25 wiki + 0,35 código + 0,40 STEM) frente al modelo BF16 fusionado, con una matriz `imatrix` que registró conteos no nulos en 10.235 de los 10.240 expertos enrutados. La receta Q4_K_M reduce la KL ponderada de 0,02453 (receta C1, 17,75 GiB) a 0,02041 (P2_p512, 18,22 GiB), una mejora del 16,8 % con 0,47 GiB adicionales. La variante v4.2-Uncensored aplica una fusión ortogonal de dos caminos en FP32 seleccionada mediante un ablation de 7 vías sobre los mismos pesos v4-Standard BF16 → Q4_K_M.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Function calling y tool calling, destacado explícitamente en las etiquetas del repositorio.
- Uso como agente con adaptador de harness (`harness-adapter`) y flujos multi-paso.
- Razonamiento y generación de código (la receta de cuantización pondera código y STEM con un 75 % del peso total de la KL).
- Variante abliterated (v4.2-Uncensored) con menor tasa de rechazos según la evaluación del autor.
- Decodificación especulativa mediante cabeza MTP (opcional, incluida en los builds MLX y Basalt; omitida en los GGUF de texto).
- Capacidades de visión mencionadas en los builds MLX y Basalt; no disponibles en los GGUF de texto descritos.

## Casos de uso

- Agentes de código en local: el modelo puede integrarse en un harness de agente que invoque herramientas de edición de ficheros y ejecución de tests, aprovechando el soporte de function calling y el adaptador de harness incluido en el LoRA.
- Automatización de tareas STEM con razonamiento multi-paso: la receta de cuantización prioriza STEM (40 % de la KL), lo que lo hace adecuado para pipelines de resolución de problemas técnicos donde la fidelidad numérica importa.
- Despliegue en portátil con GPU de 8 GB: la guía para Windows con RTX 4060 Laptop y 32 GB de RAM mantiene los expertos residentes en CPU mediante el runtime Strata, permitiendo inferencia local con el tier IQ3_S o Q4_K_M.
- Servidor de inferencia con llama.cpp o ROCm: en Linux con GPU de mayor capacidad se puede servir el tier Q6_K con MTP activado tras validar una primera respuesta de texto.
- Asistente conversacional bilingüe zh/en: el modelo cubre conversación multi-turno en chino e inglés, útil para atención al cliente o soporte técnico en esos dos idiomas.
- Evaluación de cuantizaciones: los ficheros de receta (`recipes/v4/`) y los registros de evaluación permiten reproducir barridos de KL por capa para estudiar el impacto de la precisión mixta en MoE.
- Integración en Apple Silicon: el build MLX 4-bit (35,22 GB) permite ejecutar el modelo en Mac con memoria unificada suficiente, incluyendo visión y MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos son métricas internas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| KL ponderada Q4_K_M (receta C1, 17,75 GiB) | 0,02453 |
| KL ponderada Q4_K_M (receta P2_p512, 18,22 GiB) | 0,02041 |
| Reducción de KL | 16,8 % |
| Expertos con conteo no nulo en imatrix | 10.235 / 10.240 |

## Requisitos de hardware

- Tamaños en disco de los GGUF: IQ3_S 15,43 GiB, Q4_K_M 18,22 GiB, Q4_K_L 20,58 GiB, Q6_K 26,15 GiB. A estos hay que sumar la tabla PLE externa (11,52 GB en Q4), lo que da unos 31,1 GB de descarga para la configuración Q4_K_M recomendada.
- El autor advierte explícitamente que esos tamaños son de disco y no requisitos de VRAM.
- Configuración mínima documentada: Windows con RTX 4060 Laptop de 8 GB y 32 GB de RAM, usando Strata con expertos residentes en CPU.
- GPU recomendadas: no se especifican modelos concretos más allá del ejemplo de la RTX 4060 Laptop; para Linux se mencionan builds de llama.cpp y ROCm.
- Opciones de despliegue: llama.cpp, Strata (CPU/GPU MoE), `mlx-lm` en Apple Silicon y el runtime Basalt para NVIDIA Blackwell.
- Latencia y throughput: no disponibles. La model card menciona un barrido de velocidad para configuraciones concretas de v4.2, pero no publica cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF | No disponible | No disponible | Sin benchmarks publicados; KL 0,02041 en Q4_K_M | apache-2.0 | GGUF, MLX, Basalt |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | No disponible | No disponible | Pesos originales en BF16 |
| Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit | No disponible | No disponible | No disponible | No disponible | MLX 4-bit, 35,22 GB |
| Qwen4-35B-A3B-Pi-Agent-v4-Basalt | No disponible | No disponible | No disponible | No disponible | NVFP4.basalt, 32,02 GiB |

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación de capacidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los GGUF de texto omiten la tabla PLE y la cabeza MTP: sin emparejar la tabla PLE externa el modelo no funciona correctamente.
- Los fragmentos automáticos del Hub con `:Q4_K_M` no distinguen entre Standard y v4.2 ni descargan la tabla PLE; hay que elegir el nombre de fichero exacto.
- Solo se declaran los idiomas zh y en; el rendimiento en castellano no está documentado.
- La variante v4.2-Uncensored está abliterated, con lo que se reduce el filtrado de contenidos: requiere controles adicionales en producción.
- El recuento de parámetros del Hub está marcado como no verificado; no debe usarse para estimar VRAM.
- Las métricas KL son comparaciones frente al BF16 fusionado del propio autor y no equivalen a resultados de capacidad frente a cuantizaciones de terceros.
- No hay benchmarks públicos de capacidad, por lo que la calidad real en tareas downstream no está acreditada en la información disponible.
- La licencia apache-2.0 se declara en el repositorio, pero conviene verificar las condiciones del modelo base y del LoRA de origen antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA de origen: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Tabla PLE externa (strata-engine): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Demo ZeroGPU v4 Standard: https://huggingface.co/spaces/Yanyun233/qwen4-pi-agent-zerogpu-test
- Demo ZeroGPU v4.2 Uncensored: https://huggingface.co/spaces/Yanyun233/qwen4-pi-agent-v42-zerogpu-test
- Build MLX 4-bit Standard: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- Build MLX 4-bit Uncensored: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit
- Build Basalt NVFP4: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt
- Repositorio GitHub con documentación y recetas: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Guía Windows/Strata: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/WINDOWS.md
- Guía Linux/llama.cpp/ROCm: https://github.com/YanYunCY/qwen4-ultra-pi-agent/blob/main/docs/RUNTIME.md
