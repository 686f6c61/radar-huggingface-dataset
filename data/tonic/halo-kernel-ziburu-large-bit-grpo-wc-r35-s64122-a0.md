# Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0

## Resumen

`halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0` es un adaptador LoRA de tipo PEFT desarrollado por el usuario Tonic sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) orientado especificamente a la generacion de kernels de GPU, es decir, codigo de bajo nivel para cargas de trabajo como softmax, layernorm, gelu, matmul, attention y reduce. El adaptador fue producido en el marco de la White Circle Halo Competition (pista `ft-hf`, fecha limite el 10 de diciembre de 2026).

El modelo no es un modelo generalista, sino un artefacto de investigacion muy especializado: parte de un transformer denso de 4.000 millones de parametros (Qwen3-4B-Instruct-2507) y anade un adaptador de bajo rango entrenado durante solo 30 pasos con 2 generaciones por prompt y un tamano de lote de 2. La innovacion principal es el uso de tareas de kernel generadas proceduralmente por `competition/kernelgen2.py` con una semilla fija (64122), lo que permite medir la generalizacion a familias de cargas de trabajo no vistas durante el entrenamiento en lugar de la memorizacion.

Su relevancia es acotada pero clara para la comunidad de investigacion en RL aplicado a codigo: demuestra un pipeline reproducible de entrenamiento GRPO sobre tareas de kernel con verificacion a nivel de secuencia, y publica la configuracion exacta (commit `e07e458`, job de HF `6b173e98ee3e16bc21b22ae2`) para que terceros puedan reevaluar el adaptador. No obstante, no se han publicado resultados numericos de benchmarks en la informacion disponible: la model card remite a los registros de ejecucion ("see run logs") para las metricas de pass@1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (adaptador); se aplican los terminos del modelo base Qwen3-4B-Instruct-2507 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un transformer denso Qwen3 de 4.000 millones de parametros en su variante Instruct-2507. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization), una variante de RL sin modelo critico que estima ventajas relativas dentro de un grupo de generaciones por prompt. En esta ejecucion concreta se usaron 30 pasos, 2 generaciones por prompt y un tamano de lote de 2. La variante se denomina VCV (verificador de control variate a nivel de secuencia) con alpha 0, lo que equivale a GRPO plano: el termino de control variate resta `alpha * (proxy_q - mean(proxy_q))` de la ventaja leave-one-out, y con alpha=0 ese termino se anula.

Los datos de entrenamiento son tareas de kernel de GPU generadas proceduralmente por `competition/kernelgen2.py` con semilla 64122, siguiendo el esquema `task.yml` de gpu-mode. Cada tarea es una instancia aleatorizada de una familia de cargas de trabajo real (softmax, layernorm, gelu, matmul, attention, reduce). No se utilizo ningun dataset de kernels de terceros (gpu-mode/reference-kernels, KernelBench, KernelBook), por lo que no aplica ninguna licencia de reciprocidad. Familias completas de cargas de trabajo se reservaron fuera del entrenamiento para evaluar la generalizacion. No se menciona el uso de RLHF o DPO adicionales, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo de kernel de GPU para familias de cargas de trabajo concretas: softmax, layernorm, gelu, matmul, attention y reduce.
- Razonamiento orientado a la implementacion de bajo nivel, guiado por el esquema `task.yml` de gpu-mode.
- Generacion de texto en ingles (unico idioma declarado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del propio ciclo de generacion de kernel.
- No se documenta modo thinking, vision ni audio.
- Capacidad de generalizacion a familias de kernels no vistas, segun el diseno del holdout del autor.

## Casos de uso

- Generacion de kernels de softmax para pipelines de inferencia: el adaptador puede producir implementaciones de softmax a partir de una especificacion `task.yml`, utiles como punto de partida para optimizacion manual en entornos de investigacion.
- Prototipado de kernels de layernorm en flujos de entrenamiento: dado que layernorm es una de las familias cubiertas, se puede emplear para generar variantes y compararlas con implementaciones de referencia.
- Generacion de kernels de matmul para experimentacion con operaciones densas: el modelo puede servir como generador de candidatos en un bucle de evaluacion automatica con verificador.
- Exploracion de kernels de attention: util para generar implementaciones base de atencion que luego se validan y ajustan en un entorno controlado.
- Investigacion en RL aplicado a codigo: el adaptador y su configuracion reproducible (semilla, commit, job id) permiten replicar experimentos de GRPO sobre tareas de kernel y estudiar el efecto de hiperparametros como alpha.
- Evaluacion de generalizacion con holdout: el diseno de familias reservadas permite usar el adaptador como banco de pruebas para medir si el ajuste fino mejora la resolucion de problemas de kernel no vistos.
- Docencia y formacion en programacion de GPU: como ejemplo de pipeline completo de generacion, verificacion y evaluacion de kernels con modelos de lenguaje.

## Benchmarks y rendimiento

La model card declara una evaluacion de pass@1 sobre 8 casos de familias reservadas (no entrenadas), servida con SGLang, comparando el modelo base con este adaptador. Sin embargo, los valores no se publican: ambos aparecen como "see run logs" y marcados como no verificados en el model-index.

| Modelo | Metrica | Valor |
|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | pass@1 (holdout, 8 casos) | see run logs (no verificado) |
| Este adaptador (seed 64122, alpha 0) | pass@1 (holdout, 8 casos) | see run logs (no verificado) |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo denso de 4.000 millones de parametros en precision completa requiere del orden de 8 GB solo para pesos, cantidad que se reduce con cuantizacion, pero no se confirma ningun valor para este adaptador.
- GPU recomendadas: no disponible. El autor menciona servicio con SGLang, lo que sugiere despliegue en GPU, pero no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: SGLang (mencionado en la evaluacion); el adaptador es PEFT sobre safetensors, por lo que en principio podria cargarse con frameworks compatibles con PEFT, aunque no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados de este adaptador, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-4B-Instruct-2507) | 4.000 M (base) + LoRA | No disponible | GRPO sobre tareas de kernel de GPU | Apache-2.0 (adaptador) | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | No disponible | Modelo generalista instruct | Terminos de Qwen | Hugging Face |
| Alternativas de generacion de kernels | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la informacion proporcionada otros adaptadores comparables de la misma competicion con resultados publicados.

## Limitaciones y advertencias

- Entrenamiento muy corto: solo 30 pasos con lote de 2, lo que limita la magnitud del ajuste y hace probable que el adaptador tenga un efecto modesto sobre el modelo base.
- Ausencia de metricas publicadas: los resultados de pass@1 no se incluyen en la model card ("see run logs"), por lo que no es posible verificar la mejora frente al modelo base sin ejecutar la evaluacion.
- Dominio muy restringido: el adaptador esta especializado en familias concretas de kernels de GPU (softmax, layernorm, gelu, matmul, attention, reduce) y no debe esperarse un comportamiento generalista.
- Idioma: solo se declara ingles, lo que limita su uso en otros idiomas.
- Riesgo de alucinacion: como todo modelo de codigo, puede generar kernels sintacticamente plausibles pero incorrectos o ineficientes; requiere verificacion automatica antes de cualquier uso.
- Licencia: el adaptador es Apache-2.0, pero los pesos base de Qwen3-4B-Instruct-2507 mantienen sus propios terminos, que deben respetarse en uso comercial.
- Contexto: no se documenta la longitud de contexto efectiva del adaptador ni posibles degradaciones al montar el LoRA.
- Procedencia: el autor es un usuario individual (Tonic) y el modelo tiene 0 descargas y 0 likes, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-ziburu-large-bit-grpo-wc-r35-s64122-a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio del pipeline (mencionado en la model card): `Josephrp/halo-1`, rama `submission`, fichero `competition/FULL_RUN_PLAN.md`
- No se han encontrado en la busqueda web papers, blogs ni demos adicionales relevantes para este modelo.
