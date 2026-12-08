# Tonic/halo-kernel-ziburu-large-bit-s731-a0p5

## Resumen

Halo-kernel-ziburu-large-bit-s731-a0p5 es un adaptador LoRA de tipo PEFT desarrollado por el usuario Tonic sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Se ha entrenado con GRPO (Group Relative Policy Optimization) para la generacion de kernels de GPU, en el marco de la competicion White Circle Halo Competition (pista `ft-hf`, fecha limite diciembre de 2026). El adaptador no es un modelo autonomo: requiere cargarse sobre los pesos del modelo base Qwen3-4B-Instruct-2507 para funcionar.

El problema que aborda es la sintesis automatica de kernels CUDA/GPU eficientes para familias de cargas de trabajo concretas (softmax, layernorm, gelu, matmul, attention y reduce). Cada tarea de entrenamiento es una instancia aleatoria generada proceduralmente con el esquema `task.yml` de gpu-mode, lo que permite medir la generalizacion a familias de kernels no vistas durante el entrenamiento en lugar de la memorizacion.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de RL aplicado a la generacion de codigo de bajo nivel con un modelo pequeno (4B parametros); por otro, introduce una innovacion metodologica concreta, el control variate a nivel de secuencia (VCV) con alpha 0.5, que modifica el calculo de ventajas del GRPO estandar. El repositorio ocupa 0.2 GB y la licencia del adaptador es Apache-2.0, aunque los terminos del modelo base tambien aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (adaptador); terminos del base aplican a los pesos originales |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 mil millones de parametros. El entrenamiento utiliza GRPO con una variante denominada VCV (verifier control variate) a nivel de secuencia: se resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, con alpha 0.5. El brazo con alpha=0 corresponde a GRPO plano, por lo que este adaptador representa la configuracion intermedia del barrido.

Los datos de entrenamiento son generados proceduralmente por `competition/kernelgen2.py` con semilla 731; no se empleo ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), lo que evita obligaciones de licencias de reciprocidad. La configuracion concreta fue de 120 pasos, 4 generaciones por prompt y batch de 4. Familias completas de cargas de trabajo se mantuvieron fuera del entrenamiento para que la evaluacion pass@1 en holdout mida generalizacion real.

## Capacidades

- Generacion de kernels de GPU para familias de cargas de trabajo: softmax, layernorm, gelu, matmul, attention y reduce.
- Produccion de codigo en el esquema `task.yml` de gpu-mode, orientado a entornos de evaluacion de kernels.
- Razonamiento de codigo de bajo nivel (GPU/CUDA) derivado del post-entrenamiento con RL sobre tareas de kernel.
- Capacidades generales de texto, razonamiento, codigo y matematicas heredadas del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de kernels CUDA para operaciones de softmax y layernorm en pipelines de inferencia: el adaptador produce implementaciones para instancias aleatorias de estas familias, util para prototipado rapido de kernels personalizados antes de su optimizacion manual.
- Evaluacion de metodos de RL para generacion de codigo: sirve como brazo experimental (seed 731, alpha 0.5) en comparaciones controladas frente a GRPO plano, permitiendo medir el efecto del control variate VCV sobre pass@1 en holdout.
- Investigacion en sintesis de codigo de bajo nivel: al entrenarse solo con datos procedurales, permite estudiar la generalizacion a familias de kernels no vistas sin contaminacion de datasets publicos.
- Benchmarking de infraestructuras de servicio: la evaluacion documentada usa SGLang y un proveedor compatible con OpenAI, por lo que el adaptador es util para validar pipelines de evaluacion de kernels en produccion.
- Docencia y formacion en optimizacion GPU: el modelo puede generar kernels de referencia para familias conocidas (gelu, matmul, reduce) que sirvan como punto de partida en cursos o talleres.
- Reproducibilidad de experimentos de RL: al estar documentados el commit del repositorio, el job id de HF Jobs y el comando de evaluacion, el adaptador permite reproducir el experimento completo con semilla fija.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con pass@1 sobre 8 casos de familias en holdout, servida con SGLang, pero los valores aparecen como "see run logs" tanto para el modelo base como para este adaptador. No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Modelo | pass@1 (holdout) |
|---|---|
| base Qwen/Qwen3-4B-Instruct-2507 | no disponible (remite a run logs) |
| este adaptador (seed 731, alpha 0.5) | no disponible (remite a run logs) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre un base de 4B, el requisito practico es el del modelo base mas el overhead del adaptador (0.2 GB de repo).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: la evaluacion documentada usa SGLang; tambien es compatible con cualquier stack que soporte PEFT sobre el base (por ejemplo, vLLM o TGI con adaptadores), aunque no se detalla en la model card.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para este adaptador ni para alternativas comparables en la informacion proporcionada. La comparacion natural es con el propio modelo base y con el brazo GRPO plano (alpha=0) del mismo barrido experimental, pero los resultados remiten a run logs no incluidos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-ziburu-large-bit-s731-a0p5 | adaptador sobre 4B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | no disponible | terminos del base | Hugging Face |
| Brazo GRPO plano (alpha=0) | adaptador sobre 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargarse sobre Qwen/Qwen3-4B-Instruct-2507; sin el base no funciona.
- Los resultados de evaluacion no estan publicados numericamente; la model card remite a run logs externos, lo que impide verificar el rendimiento de forma independiente.
- El entrenamiento se limita a 120 pasos con 4 generaciones por prompt y batch 4, una configuracion muy corta que puede limitar la robustez del adaptador.
- Idiomas: solo ingles segun la model card; no se declara soporte de castellano.
- Riesgo de alucinacion en la generacion de kernels: el modelo puede producir codigo sintacticamente valido pero semanticamente incorrecto; se recomienda validacion con el verificador de la competicion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los terminos del modelo base Qwen3-4B-Instruct-2507 aplican a los pesos originales y deben revisarse antes de uso comercial.
- Producido para la White Circle Halo Competition con fecha limite diciembre de 2026; su mantenimiento y soporte fuera del contexto de la competicion no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-s731-a0p5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de entrenamiento: `MagellaX/halo-private`, rama `ft-hf-kernel-rl` (referenciado en la model card; no se proporciona URL publica)
- Plan completo de ejecucion: `competition/FULL_RUN_PLAN.md` (referenciado en la model card)
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo; los resultados disponibles corresponden a entidades no relacionadas (Tonic App, agua tonica, ToNIC).
