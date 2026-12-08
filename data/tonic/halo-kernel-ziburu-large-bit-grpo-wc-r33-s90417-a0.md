# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s90417-a0

## Resumen

Halo-kernel-ziburu-large-bit-grpo-wc-r33-s90417-a0 es un adaptador LoRA de tipo PEFT publicado por el usuario Tonic sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo de lenguaje de propósito general, sino de un ajuste fino orientado a una tarea muy concreta: la generación de kernels de GPU (softmax, layernorm, gelu, matmul, attention, reduce) para la competición White Circle Halo Competition, en la pista `ft-hf` con fecha de cierre el 10 de diciembre de 2026.

El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization) sobre tareas generadas proceduralmente mediante el script `competition/kernelgen2.py` con semilla fija 90417. La innovación metodológica declarada es el uso de una variable de control a nivel de secuencia ("sequence-level verifier control variate", VCV) con alpha 0, lo que en la práctica equivale a GRPO estándar. El entrenamiento es muy corto: 30 pasos, 2 generaciones por prompt y batch de 2.

Su relevancia es acotada y experimental: sirve como artefacto de competición y como ejemplo reproducible de post-entrenamiento con RL sobre tareas de escritura de kernels, no como modelo listo para producción general. El adaptador se distribuye bajo Apache-2.0, mientras que los pesos base de Qwen3-4B-Instruct-2507 conservan su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador); licencia del base Qwen3-4B-Instruct-2507 aplicable a los pesos base |
| Formato de pesos | PEFT / LoRA (libreria `peft`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El ajuste se realiza mediante LoRA, por lo que solo se entrenan los pesos de bajo rango y no el modelo completo. El algoritmo de optimizacion es GRPO con 30 pasos, 2 generaciones por prompt y batch de 2, una configuracion extremadamente ligera que sugiere un experimento de competicion mas que un entrenamiento exhaustivo.

Los datos de entrenamiento son instancias aleatorizadas de familias de workloads reales (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode, generadas proceduralmente con semilla 90417. No se empleo ningun dataset de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no hay flow-down de licencias de reciprocidad. La innovacion declarada es la variable de control VCV a nivel de secuencia, que resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out; con alpha 0 el efecto es nulo y el entrenamiento equivale a GRPO plano. Las familias de workloads se mantienen fuera del conjunto de entrenamiento para que la evaluacion mida generalizacion a problemas de kernel no vistos.

## Capacidades

- Generacion de codigo de kernels de GPU para familias de workloads concretas: softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento de tipo RL orientado a la resolucion de tareas de escritura de kernels en el esquema `task.yml`.
- Generacion de texto en ingles (unico idioma declarado).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso mas alla del flujo de generacion de un kernel.
- No se declara vision, audio ni modo thinking explicito.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en RL para generacion de codigo: el adaptador sirve como punto de partida reproducible para estudiar GRPO sobre tareas de kernels, con semilla, commit y job id documentados.
- Evaluacion de generalizacion a workloads no vistos: permite medir pass@1 sobre familias retenidas y comparar con el modelo base usando el comando de evaluacion incluido.
- Reproduccion de experimentos de competicion: util para replicar la pista `ft-hf` de la White Circle Halo Competition y verificar los resultados declarados.
- Generacion asistida de kernels en prototipado: puede proponer implementaciones de softmax, layernorm o matmul para iterar rapidamente antes de optimizar a mano.
- Docencia y formacion en optimizacion de GPU: sirve para mostrar como un modelo pequeno ajustado con RL aborda la escritura de kernels y donde falla.
- Benchmarking de infraestructura de servicio: al evaluarse con SGLang y con proveedores compatibles con OpenAI, permite probar pipelines de inferencia con adaptadores LoRA.
- No se recomienda su uso en atencion al cliente, generacion de codigo general en produccion ni tareas fuera del dominio de kernels.

## Benchmarks y rendimiento

Los resultados oficiales declarados por el autor no incluyen valores numericos: la model card remite a los logs de ejecucion ("see run logs") y marca las metricas como no verificadas.

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| Base Qwen/Qwen3-4B-Instruct-2507 | Held-out kernel pass@1 (SGLang) | kernelgen2 holdout (familias no entrenadas) | pass@1 | see run logs (no verificado) |
| Este adaptador (seed 90417, alpha 0) | Held-out kernel pass@1 (SGLang) | kernelgen2 holdout (familias no entrenadas) | pass@1 | see run logs (no verificado) |

No se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; al montarse sobre Qwen3-4B-Instruct-2507, los requisitos son los del modelo base (aproximadamente 8-10 GB en FP16, menos con cuantizacion, aunque no se documentan cuantizaciones para este adaptador).
- GPU recomendadas: no especificadas por el autor. El modelo base de 4B es viable en GPU de consumo modernas; no se confirma compatibilidad con el adaptador en todas ellas.
- Cabe en GPU de consumo: probablemente si, al ser un base de 4B, pero no hay datos oficiales del adaptador.
- Opciones de despliegue: SGLang (usado en la evaluacion oficial) y proveedores compatibles con OpenAI mediante `competition.eval_kernel_api` con `--provider openrouter`. No se documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-4B-Instruct-2507) | 4B (base) + LoRA | No disponible | RL (GRPO) para kernels de GPU | Apache-2.0 (adaptador) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la informacion | Modelo de instrucciones general | Licencia Qwen | Hugging Face |
| Alternativas de generacion de kernels | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenamiento muy corto (30 pasos, batch 2): la senal de RL es limitada y el adaptador puede no superar de forma fiable al modelo base.
- Resultados de evaluacion no verificados y sin valores numericos publicados ("see run logs"); no es posible confirmar la mejora sobre el base.
- Dominio restringido a familias de kernels concretas; fuera de ese ambito el adaptador no aporta ventaja y puede degradar el comportamiento del base.
- Solo ingles declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion en la generacion de codigo: puede producir kernels sintacticamente plausibles pero incorrectos o no compilables.
- Licencia del adaptador Apache-2.0, pero los pesos base Qwen3-4B-Instruct-2507 conservan sus propios terminos, que deben respetarse en uso comercial.
- Sin soporte declarado de tool calling, agentes ni vision; no apto para pipelines de agentes generales.
- Artefacto experimental de competicion con fecha de cierre (10 de diciembre de 2026); su mantenimiento y soporte no estan garantizados.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r33-s90417-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset declarado: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio de la competicion (referenciado en la model card): `Josephrp/halo-1`, rama `submission` (archivo `competition/FULL_RUN_PLAN.md`)
- No se han encontrado en la busqueda web papers, blogs ni demos adicionales relevantes sobre este modelo.
