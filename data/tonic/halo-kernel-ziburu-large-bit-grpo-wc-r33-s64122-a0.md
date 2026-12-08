# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0

## Resumen

Halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0 es un adaptador LoRA de tipo PEFT publicado por el usuario Tonic sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Ha sido entrenado mediante GRPO (Group Relative Policy Optimization) para la generacion de kernels de GPU, en el marco de la competicion White Circle Halo (pista `ft-hf`, con fecha de cierre el 10 de diciembre de 2026). El adaptador no es un modelo completo: requiere cargar los pesos base de Qwen3-4B-Instruct-2507 para funcionar.

El objetivo del entrenamiento es resolver tareas de escritura de kernels CUDA/Triton sobre familias de workloads reales (softmax, layernorm, gelu, matmul, attention y reduce), generadas de forma procedural mediante el script `competition/kernelgen2.py` con semilla fija 64122. La evaluacion se realiza sobre familias de workloads completamente excluidas del entrenamiento, de modo que la metrica pass@1 mide generalizacion a problemas de kernel no vistos y no memorizacion.

El modelo es relevante como ejemplo de aplicacion de RL con verificador a tareas de codigo de bajo nivel (GPU kernels) y de un pipeline de evaluacion reproducible mediante API compatible con OpenAI. Su tamano efectivo es el del modelo base (4B parametros) mas el adaptador LoRA, y su licencia es Apache-2.0 para el adaptador, con las condiciones del modelo base aplicandose a los pesos de Qwen3-4B-Instruct-2507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base (adaptador LoRA adicional, tamano no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (adaptador); condiciones del modelo base aplicables a los pesos Qwen3-4B-Instruct-2507 |
| Formato de pesos | PEFT (adaptador LoRA); pesos base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros. El entrenamiento utiliza GRPO con un brazo concreto: semilla 64122, alpha VCV igual a 0 (lo que equivale a GRPO plano, ya que la variable de control a nivel de secuencia resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out y con alpha=0 ese termino se anula). La configuracion fue de 30 pasos, 2 generaciones por prompt y batch de 2.

Los datos de entrenamiento son tareas de escritura de kernels generadas proceduralmente por `competition/kernelgen2.py` con semilla 64122, en el esquema `task.yml` de gpu-mode. No se utilizo ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no aplica arrastre de licencias de reciprocidad. Las familias de workloads se dividen en entrenamiento y holdout, y la evaluacion se hace exclusivamente sobre las familias no vistas. El commit del repositorio es `446fd58a09609c6891786f80dd7f2be333bdf24c` y el job de HF Jobs es `6b173a0bd4e4160c761d78b6`.

## Capacidades

- Generacion de codigo de kernels de GPU para familias de workloads concretas: softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento de bajo nivel sobre implementacion de kernels en el esquema `task.yml` de gpu-mode.
- Generacion de texto en ingles (unico idioma declarado).
- Entrenamiento orientado a generalizacion: el holdout usa familias de workloads no presentes en entrenamiento.
- Evaluacion reproducible mediante API compatible con OpenAI (`competition.eval_kernel_api`).
- No se declaran capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.
- No se declara modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Generacion asistida de kernels CUDA/Triton para familias de workloads conocidas: el adaptador puede proponer implementaciones para softmax, layernorm, gelu, matmul, attention o reduce, partiendo de la especificacion en `task.yml`, y el verificador secuencial permite validar la correccion antes de integrar el kernel.
- Evaluacion comparativa de estrategias de RL para codigo: sirve como brazo de referencia (GRPO plano, alpha=0) frente a variantes con variable de control, usando el mismo holdout y el mismo pipeline de evaluacion.
- Investigacion en RL con verificador para tareas de bajo nivel: el par (modelo base, adaptador) permite reproducir el entrenamiento con semilla 64122 y comparar curvas de pass@1 sobre familias no vistas.
- Generacion de candidatos de kernel en pipelines de optimizacion: el adaptador puede producir varias implementaciones por prompt (hasta 2 generaciones por prompt en entrenamiento) que luego se filtran por verificador y tiempos de ejecucion.
- Docencia y experimentacion con PEFT: al ser un adaptador LoRA sobre un modelo de 4B, se puede cargar y evaluar con recursos modestos, lo que facilita demostraciones de RL aplicado a codigo.
- Benchmarking de infraestructura de serving: la evaluacion via SGLang y via API compatible con OpenAI permite medir latencia y throughput del adaptador en entornos de inferencia reales.

## Benchmarks y rendimiento

Los resultados declarados en el model-index no incluyen valores numericos: tanto el pass@1 del brazo como el del modelo base aparecen como "see run logs" y con `verified: false`. La model card indica que la evaluacion se hace sobre 8 casos de familias holdout servidas con SGLang.

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| base Qwen/Qwen3-4B-Instruct-2507 | Held-out kernel pass@1 | kernelgen2 holdout (familias no vistas) | pass@1 | see run logs |
| este adaptador (seed 64122, alpha 0) | Held-out kernel pass@1 | kernelgen2 holdout (familias no vistas) | pass@1 | see run logs |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 4B, la VRAM depende de la cuantizacion elegida para el modelo base, que no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantizacion, no documentadas.
- Opciones de despliegue: SGLang (usado en la evaluacion declarada) y proveedores compatibles con la API de OpenAI (la evaluacion se ejecuta con `--provider openrouter`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numericos de este adaptador ni de alternativas comparables en la informacion proporcionada. La unica comparacion posible es estructural:

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-4B-Instruct-2507) | 4B (base) + LoRA | no disponible | GRPO sobre tareas de kernel generadas proceduralmente | apache-2.0 (adaptador) | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | no disponible | instruccion + post-entrenamiento de Qwen | condiciones del modelo base | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 y aplicar los pesos LoRA; no puede desplegarse como modelo independiente.
- Los resultados de benchmarks declarados no contienen valores numericos ("see run logs") y no estan verificados (`verified: false`), por lo que no es posible afirmar mejoras de rendimiento sobre el modelo base.
- El entrenamiento es muy corto (30 pasos, 2 generaciones por prompt, batch 2), lo que limita la magnitud del ajuste y su robustez fuera del dominio de kernels.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- El dominio esta restringido a familias de workloads concretas (softmax, layernorm, gelu, matmul, attention, reduce); el rendimiento en otras familias no esta documentado.
- Riesgo de alucinacion en la generacion de kernels: el codigo puede compilar pero ser incorrecto, por lo que es imprescindible validarlo con el verificador secuencial y con tests.
- La licencia Apache-2.0 cubre el adaptador, pero los pesos base de Qwen3-4B-Instruct-2507 conservan sus propias condiciones, que deben revisarse antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion independiente por parte de la comunidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s64122-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset declarado: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio del proyecto (referenciado en la model card): `Josephrp/halo-1`, rama `submission`, fichero `competition/FULL_RUN_PLAN.md`
- Script de generacion de tareas: `competition/kernelgen2.py` (referenciado en la model card)
- Script de evaluacion: `competition.eval_kernel_api` (referenciado en la model card)
