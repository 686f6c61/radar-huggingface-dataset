# siqi00/DRTriton-SFT

## Resumen

DRTriton-SFT es un checkpoint de ajuste fino supervisado (SFT) publicado por el usuario siqi00 (Guo, Lin y Yang, segun la cita del articulo asociado) que sirve como punto de partida para el entrenamiento por refuerzo del modelo DRTriton-7B. Se construye sobre Qwen2.5-Coder-7B-Instruct, un modelo transformer decoder-only especializado en codigo, y se entrena durante 10 epocas sobre 2.932 pares de codigo PyTorch–Triton del dataset siqi00/DRTriton-Data.

El objetivo del modelo es la generacion de kernels Triton, es decir, la traduccion de implementaciones de referencia en PyTorch a kernels de GPU escritos en Triton, un lenguaje de programacion de kernels de alto nivel sobre GPU. Este checkpoint no esta pensado para uso directo en produccion: el propio autor indica que debe emplearse DRTriton-7B para generar kernels y que este SFT existe para reproducir o extender el entrenamiento por refuerzo posterior.

Es relevante ahora porque forma parte de una linea de investigacion sobre datos sinteticos a gran escala combinados con RL para la generacion de kernels de GPU, un nicho donde los modelos de codigo generalistas tienen dificultades. La ficha recoge los datos disponibles en la model card y en los metadatos de Hugging Face; cualquier dato no publicado se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), ajuste fino de Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 951.952.064 segun safetensors (el nombre del modelo indica 7B; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-Coder-7B-Instruct, pero no confirmada en la model card) |
| Tipos de cuantizacion | pesos almacenados en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal y tokenizador BPE de la familia Qwen2. El ajuste fino supervisado se realiza durante 10 epocas sobre 2.932 pares de codigo PyTorch–Triton del dataset siqi00/DRTriton-Data (fichero train_sft.parquet). Los pesos se guardan en float32 tal como los produjo el entrenamiento, lo que explica el tamano del repositorio (30,5 GB) para un modelo nominal de 7B.

No se documenta en la model card la composicion completa del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO en esta fase; el RL se aplica en la fase posterior (DRTriton-7B). Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La contribucion metodologica principal, segun el articulo citado, es el uso de datos sinteticos a gran escala combinados con RL para la generacion de kernels Triton, siendo este checkpoint la base SFT de ese proceso.

## Capacidades

- Generacion de codigo, con especializacion en la traduccion de implementaciones PyTorch a kernels Triton.
- Generacion de kernels de GPU para operaciones de computacion cientifica y aprendizaje profundo.
- Razonamiento sobre codigo y transformacion entre lenguajes o paradigmas de programacion (PyTorch a Triton).
- Conversacion multi-turno (heredada del modelo base instruct).
- Tool calling / function calling: no confirmado en la model card; probablemente heredado del modelo base, pero no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reproduccion del entrenamiento por refuerzo de DRTriton-7B: el checkpoint sirve como inicializacion para el pipeline de RL descrito en el repositorio de codigo, permitiendo replicar los experimentos del articulo.
- Extension del dataset SFT: investigadores pueden anadir nuevos pares PyTorch–Triton y reentrenar el SFT para ampliar la cobertura de operadores.
- Generacion de kernels Triton en investigacion: partiendo de una implementacion de referencia en PyTorch, el modelo puede proponer un kernel Triton equivalente para su validacion y ajuste manual.
- Estudio de la transferencia de modelos de codigo generalistas a dominios de kernels de GPU: permite analizar que capacidades de Qwen2.5-Coder se conservan tras el ajuste.
- Base para ablaciones sobre datos sinteticos: al ser un SFT acotado (2.932 pares), es util para medir el efecto de la cantidad y calidad de datos en la generacion de kernels.
- Generacion asistida de kernels en entornos de investigacion: integrable en notebooks o scripts de experimentacion para proponer implementaciones Triton que el investigador revisa y valida contra PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se distribuyen en float32 (30,5 GB de repositorio), por lo que la inferencia en precision completa requiere aproximadamente 30 GB o mas de VRAM; con cuantizacion a 8 bits o 4 bits (no documentada oficialmente) podria reducirse, pero no hay datos publicados.
- GPU recomendadas: A100 40/80 GB, H100 o GPUs con 32 GB o mas para float32; para cuantizaciones no documentadas, GPUs consumer de 24 GB (RTX 3090/4090) podrian ser viables, sin confirmacion del autor.
- Cabe en GPU consumer: solo con cuantizacion no documentada; en float32 no cabe en GPUs consumer tipicas.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DRTriton-SFT | 951.952.064 segun safetensors (nominal 7B) | no disponible | Kernels Triton (SFT, base para RL) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en esta ficha | Codigo general | Apache 2.0 | Hugging Face |
| DRTriton-7B | no disponible | no disponible | Kernels Triton (tras RL) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No esta pensado para uso directo en produccion: el autor recomienda usar DRTriton-7B para generar kernels; este checkpoint es una base para RL.
- Discrepancia entre el nombre (7B) y el recuento de parametros de safetensors (951.952.064); no se aclara en la model card.
- Pesos en float32: elevado consumo de VRAM y almacenamiento (30,5 GB), lo que dificulta el despliegue en hardware modesto.
- Dataset de entrenamiento muy acotado (2.932 pares), lo que limita la cobertura de operadores y aumenta el riesgo de sobreajuste tras 10 epocas.
- Riesgo de alucinacion en la generacion de kernels: los kernels Triton propuestos pueden ser sintacticamente validos pero semanticamente incorrectos; requieren validacion contra la implementacion PyTorch.
- Idiomas soportados no documentados; el foco es codigo, no lenguaje natural multilingue.
- Sin datos publicados de benchmarks, sesgos o evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion de calidad desaconseja su uso en produccion sin validacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siqi00/DRTriton-SFT
- Modelo tras RL: https://huggingface.co/siqi00/DRTriton
- Dataset: https://huggingface.co/datasets/siqi00/DRTriton-Data
- Repositorio de codigo: https://github.com/Optimization-AI/DRTriton
- Articulo: arXiv:2603.21465 (DRTriton: Large-Scale Synthetic Data Driven Reinforcement Learning for Triton Kernel Generation)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
