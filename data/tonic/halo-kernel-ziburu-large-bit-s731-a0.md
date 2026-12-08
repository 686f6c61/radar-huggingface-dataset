# Tonic/halo-kernel-ziburu-large-bit-s731-a0

## Resumen

Halo-kernel-ziburu-large-bit-s731-a0 es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Tonic para la competicion White Circle Halo Competition (pista `ft-hf`, fecha limite el 10 de diciembre de 2026). El adaptador esta especializado en la generacion de kernels de GPU: se entreno con GRPO (Group Relative Policy Optimization) sobre tareas de escritura de kernels generadas de forma procedural, cubriendo familias de cargas de trabajo reales como softmax, layernorm, gelu, matmul, attention y reduce.

El modelo resuelve un problema muy concreto: mejorar la capacidad de un LLM pequeno (4B parametros) para escribir codigo de kernel GPU correcto y eficiente, evaluado mediante pass@1 sobre familias de tareas no vistas durante el entrenamiento. La relevancia actual radica en que demuestra que el ajuste fino con RL sobre tareas sinteticas puede especializar modelos compactos en dominios tecnicos de nicho sin depender de datasets de terceros.

El repositorio es minimo (0,2 GB, solo pesos del adaptador en safetensors), no tiene descargas ni likes, y la model card no publica los resultados numericos de la evaluacion (remite a "run logs" externos). Se distribuye bajo licencia Apache-2.0, aunque los pesos base de Qwen3-4B-Instruct-2507 conservan sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (adaptador); los terminos del modelo base Qwen3-4B-Instruct-2507 aplican a los pesos base |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realizo con PEFT (LoRA) y GRPO sobre tareas de escritura de kernels GPU generadas proceduralmente por el script `competition/kernelgen2.py` con semilla fija 731. Cada tarea es una instancia aleatoria fresca de una familia de cargas de trabajo real (softmax, layernorm, gelu, matmul, attention, reduce) en el esquema `task.yml` de gpu-mode.

La configuracion de entrenamiento reportada es: 120 pasos, 4 generaciones por prompt, batch de 4, brazo de entrenamiento con semilla 731 y alpha VCV igual a 0 (GRPO plano, sin control variate de verificador a nivel de secuencia). Familias completas de cargas de trabajo se mantuvieron fuera del entrenamiento para que la metrica pass@1 mida generalizacion a problemas de kernel no vistos y no memorizacion. No se utilizaron datasets de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no aplica arrastre de licencias de reciprocidad.

## Capacidades

- Generacion de codigo de kernel GPU para familias de cargas de trabajo como softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento tecnico orientado a la implementacion de kernels en el esquema `task.yml` de gpu-mode.
- Generacion de codigo condicionada por tareas procedurales con semilla fija.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de kernels de softmax para pipelines de inferencia: el adaptador puede producir implementaciones de softmax optimizadas a partir de una especificacion `task.yml`, util como punto de partida para ingenieros que trabajan en capas de atencion.
- Prototipado de kernels de layernorm en modelos transformer: se usaria para generar variantes de normalizacion por capa que luego se validan contra el verificador de la competicion antes de integrarlas en un framework propio.
- Generacion de kernels de activacion (gelu): adecuado para experimentar con implementaciones de funciones de activacion en entornos de entrenamiento, dado que el modelo fue entrenado sobre esta familia concreta.
- Implementacion de kernels de matmul: el modelo puede proponer versiones de multiplicacion de matrices para tareas de benchmark, sirviendo como borrador inicial que un ingeniero revisa y optimiza.
- Kernels de atencion para modelos generativos: entrenado sobre la familia attention, puede generar implementaciones base de mecanismos de atencion que se comparan contra referencias en pruebas de correctitud.
- Kernels de reduccion (reduce): util para generar operaciones de reduccion (sumas, maximos) en tareas de preprocesamiento o postprocesado dentro de pipelines de GPU.
- Evaluacion comparativa de tecnicas de RL para codigo: el adaptador sirve como artefacto reproducible (semilla, commit y job id documentados) para estudiar el efecto de GRPO sobre tareas de kernel.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con pass@1 sobre 8 casos de familias reservadas (holdout), servida con SGLang, pero los valores de las filas remiten a "see run logs" en lugar de cifras publicadas.

| Modelo | pass@1 (holdout) |
|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | no disponible (remite a run logs) |
| Este adaptador (seed 731, alpha 0) | no disponible (remite a run logs) |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, los requisitos son los del modelo base (orientativamente entre 8 y 10 GB en FP16, menos con cuantizacion, aunque este dato no se confirma en la informacion).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: la model card menciona servicio con SGLang; al ser un adaptador PEFT, es compatible en principio con stacks que soporten LoRA sobre el base (vLLM, TGI, etc.), aunque no se detalla en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados de este adaptador ni de adaptadores comparables de la misma competicion en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-kernel-ziburu-large-bit-s731-a0 | LoRA sobre base de 4B | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | terminos propios de Qwen | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles; su rendimiento en castellano u otros idiomas no esta documentado.
- Especializacion muy estrecha: solo cubre generacion de kernels GPU en las familias de tareas del entrenamiento; fuera de ese dominio su comportamiento equivale al del modelo base.
- No se publican cifras de pass@1 ni de benchmarks; la evaluacion remite a run logs externos no enlazados, lo que impide verificar el rendimiento de forma independiente.
- Riesgo de alucinacion en codigo de kernel: puede generar implementaciones sintacticamente plausibles pero incorrectas; requiere validacion con el verificador correspondiente.
- El repositorio tiene 0 descargas y 0 likes, sin senales de uso comunitario ni validacion externa.
- La licencia Apache-2.0 cubre el adaptador, pero los pesos base de Qwen3-4B-Instruct-2507 conservan sus propios terminos, que deben revisarse antes de uso comercial.
- El modelo se creo para una competicion con fecha limite (10 de diciembre de 2026); su mantenimiento y soporte no estan garantizados.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-s731-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de entrenamiento mencionado: `MagellaX/halo-private` (rama `ft-hf-kernel-rl`), sin URL publica en la informacion disponible
- No se han encontrado papers, blogs, repos ni demos adicionales en la busqueda web proporcionada.
