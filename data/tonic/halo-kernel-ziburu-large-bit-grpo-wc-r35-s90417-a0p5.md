# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0p5

## Resumen

`halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0p5` es un adaptador LoRA (PEFT) entrenado sobre `Qwen/Qwen3-4B-Instruct-2507` para la generacion de kernels de GPU. Lo desarrolla el usuario Tonic en el marco de la White Circle Halo Competition (pista `ft-hf`, cierre el 10 de diciembre de 2026). El modelo no es un LLM generalista: es un ajuste fino orientado a una tarea muy concreta, escribir kernels CUDA/Triton correctos y eficientes para familias de workloads como softmax, layernorm, gelu, matmul, attention y reduce.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) sobre tareas de kernel generadas proceduralmente por `competition/kernelgen2.py` con semilla fija 90417. La innovacion principal es el uso de una "control variate" a nivel de secuencia (VCV) con alpha 0.5, que corrige la ventaja leave-one-out restando `alpha * (proxy_q - mean(proxy_q))`. Esto busca reducir la varianza del estimador de recompensa durante el RL.

El modelo base Qwen3-4B-Instruct-2507 aporta 4.000 millones de parametros y una ventana de contexto amplia (262.144 tokens nativos en la familia Qwen3, aunque la model card no lo explicita para este adaptador). El adaptador pesa 0.1 GB y se distribuye bajo Apache-2.0. Es relevante ahora porque ejemplifica una tendencia: adaptadores pequenos y baratos de entrenar que especializan modelos abiertos en dominios tecnicos de nicho mediante RL con verificacion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507); adaptador LoRA de ~0.1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen3-4B-Instruct-2507 soporta hasta 262.144 tokens nativos) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (adaptador); se aplican los terminos del modelo base Qwen3-4B-Instruct-2507 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realiza mediante LoRA, por lo que solo se entrenan matrices de baja dimension insertadas en las capas del base, lo que explica el tamano de 0.1 GB del repositorio.

El entrenamiento usa GRPO con las siguientes caracteristicas declaradas en la model card: semilla 90417, VCV alpha 0.5, 30 pasos, 2 generaciones por prompt y batch de 2. Las tareas son instancias aleatorias frescas de familias de workloads reales (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode, generadas por `competition/kernelgen2.py`. Familias enteras de workloads se reservan fuera del entrenamiento (held-out) para medir generalizacion y no memorizacion. No se uso ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay licencias de reciprocidad implicadas.

La innovacion tecnica destacable es la control variate a nivel de secuencia (VCV): se resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, con alpha 0.5. Con alpha 0 el esquema se reduce a GRPO plano. El objetivo es reducir la varianza del estimador de recompensa en un dominio donde la verificacion (compilar y ejecutar el kernel) es costosa y ruidosa.

## Capacidades

- Generacion de kernels de GPU en el esquema `task.yml` de gpu-mode para familias softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento tecnico orientado a codigo de bajo nivel (CUDA/Triton) y a la correccion funcional del kernel generado.
- Generalizacion a familias de workloads no vistas durante el entrenamiento (evaluacion held-out).
- Generacion de texto en ingles (unico idioma declarado).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso mas alla del propio ciclo de generacion-verificacion del entrenamiento.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Generacion de kernels para benchmarks internos: el adaptador puede producir candidatos de kernel para familias conocidas (softmax, layernorm, matmul) que luego se compilan y verifican en un pipeline propio, acelerando la exploracion de implementaciones.
- Investigacion en RL para codigo: sirve como punto de partida reproducible (semilla, comando y job id documentados) para estudiar el efecto de la control variate VCV frente a GRPO plano en tareas de kernel.
- Evaluacion de generalizacion: util para medir pass@1 en familias held-out y comparar contra el base Qwen3-4B-Instruct-2507, tal como propone la model card.
- Prototipado de kernels en educacion: permite generar ejemplos de kernels para familias clasicas y usarlos como material de estudio o punto de partida para optimizacion manual.
- Ajuste de rendimiento en pipelines de inferencia: los kernels generados para attention o reduce pueden servir como borradores para optimizar rutas concretas antes de una revision manual.
- Baseline en competiciones de kernel: el adaptador y su protocolo de evaluacion (pass@1 sobre 8 casos held-out con SGLang) sirven como referencia para otras submissions de la White Circle Halo Competition.

## Benchmarks y rendimiento

La model card declara una evaluacion de pass@1 sobre 8 casos held-out servidos con SGLang, pero los valores aparecen como "see run logs" tanto para el modelo base como para este adaptador. No se han publicado cifras numericas en la informacion disponible.

| Modelo | pass@1 (holdout) |
|---|---|
| base Qwen/Qwen3-4B-Instruct-2507 | see run logs |
| este adaptador (seed 90417, alpha 0.5) | see run logs |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un base de 4.000 millones de parametros, los requisitos son los del base. En fp16 se estiman en torno a 8-9 GB; en cuantizacion de 4 bits, en torno a 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para servir con SGLang o vLLM en produccion; RTX 4090 o RTX 3090 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: SGLang (usado en la evaluacion declarada), vLLM, TGI y llama.cpp/Ollama para el base cuantizado. El adaptador PEFT requiere cargarlo junto al base o fusionarlo previamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este adaptador (sobre Qwen3-4B-Instruct-2507) | 4.000 M (base) + LoRA | no disponible | Kernel RL con GRPO + VCV | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | 262.144 tokens nativos | LLM generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en generacion de kernels | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado para generar kernels en el esquema `task.yml` de gpu-mode; su utilidad fuera de ese formato o de las familias de workloads cubiertas es limitada.
- Idioma: solo se declara ingles, lo que restringe su uso en otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir kernels sintacticamente plausibles pero funcionalmente incorrectos; la verificacion por compilacion y ejecucion es imprescindible.
- Datos de evaluacion incompletos: los valores de pass@1 aparecen como "see run logs", por lo que no hay cifras publicas que permitan validar la mejora frente al base.
- Entrenamiento muy corto: 30 pasos con batch 2 y 2 generaciones por prompt es un regimen ligero; el adaptador puede tener una capacidad de generalizacion limitada fuera de las familias y semillas cubiertas.
- Licencia: el adaptador es Apache-2.0, pero el uso comercial esta sujeto tambien a los terminos del modelo base Qwen3-4B-Instruct-2507, que deben revisarse por separado.
- Sin soporte declarado de tool calling ni agentes, lo que limita su integracion en pipelines que requieran esas capacidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- [Hugging Face: Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0p5](https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s90417-a0p5)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Dataset: Tonic/halo-kernel-mt-data](https://huggingface.co/datasets/Tonic/halo-kernel-mt-data)
- [Repositorio de la competicion: Josephrp/halo-1 (rama submission)](https://github.com/Josephrp/halo-1)
