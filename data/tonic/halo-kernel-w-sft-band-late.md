# Tonic/halo-kernel-w-sft-band-late

## Resumen

`halo-kernel-w-sft-band-late` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507` de Alibaba Qwen. Lo desarrolla el usuario Tonic (equipo liderado por @Josephrp) en el contexto de la White Circle Halo Competition, una competicion centrada en la generacion y optimizacion de kernels (presumiblemente kernels de GPU/CUDA) mediante modelos de lenguaje. El adaptador se entrena sobre 1955 filas verificadas del dataset `Tonic/halo-kernel-traj-v2/sft.jsonl`, con rango LoRA r=64, tasa de aprendizaje 1e-4 y una epoca en precision bf16 sobre el modelo base congelado.

El modelo hereda la arquitectura y el conocimiento del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4 mil millones de parametros con una ventana de contexto amplia y capacidades de instruccion mejoradas. El adaptador anade una especializacion en la escritura de kernels (kernel-writer), es decir, la generacion de codigo de bajo nivel para aceleracion en GPU. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde al peso del adaptador LoRA y no al modelo completo.

Es relevante ahora porque ejemplifica una tendencia creciente: adaptadores especializados de bajo coste sobre modelos abiertos de tamano medio para tareas tecnicas muy concretas. Al publicarse bajo licencia Apache 2.0 y con formato PEFT, cualquier desarrollador puede cargarlo sobre Qwen3-4B-Instruct-2507 y evaluar su utilidad en pipelines de generacion de kernels sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base ronda los 4 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion del base no indicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA con rango r=64 sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`, que permanece congelado en bf16 durante el entrenamiento. El ajuste se realiza con el script `scripts/training/sft.py` de Halo, con tasa de aprendizaje 1e-4 y una sola epoca. El conjunto de entrenamiento consta de 1955 filas verificadas extraidas de `Tonic/halo-kernel-traj-v2/sft.jsonl`, presumiblemente trayectorias de generacion de kernels filtradas por calidad.

No se especifica en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio ajuste LoRA. El entrenamiento se realizo en una GPU RTX 4090 (Daytona), lo que confirma que el proceso es viable en hardware de consumo.

## Capacidades

- Generacion de codigo de bajo nivel orientado a kernels (kernel-writer), especialidad principal del adaptador.
- Razonamiento tecnico y resolucion de problemas de programacion heredados del modelo base Qwen3-4B-Instruct-2507.
- Generacion de texto general e instrucciones, al conservar las capacidades del modelo base.
- Soporte de tool calling y function calling: no confirmado de forma explicita para este adaptador, aunque el modelo base Qwen3 suele ofrecerlo.
- Razonamiento multi-paso y uso en agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; dependen del modelo base.
- Modo de razonamiento con etiquetas think: no confirmado para esta variante.

## Casos de uso

- Generacion de kernels CUDA/GPU en entornos de investigacion: el adaptador puede producir borradores de kernels optimizados que el desarrollador revisa y compila, acelerando la exploracion de alternativas.
- Optimizacion de codigo existente: dado un kernel base, el modelo puede proponer variantes con mejor uso de memoria compartida, vectorizacion o tileo, gracias a su entrenamiento sobre trayectorias verificadas.
- Automatizacion de pruebas de rendimiento: integrado en un pipeline que genera kernels, los compila y mide, el modelo actua como generador de candidatos en busquedas iterativas.
- Formacion y documentacion tecnica: generar ejemplos comentados de kernels para materiales didacticos o documentacion interna de equipos de HPC.
- Prototipado rapido en competiciones: como punto de partida en retos de optimizacion de kernels, permitiendo iterar sobre propuestas generadas.
- Investigacion sobre adaptadores especializados: caso de estudio para evaluar como un LoRA de bajo coste (0,1 GB) modifica el comportamiento de un modelo de 4B en una tarea tecnica concreta.
- Asistente interno para equipos de rendimiento: integrado en un IDE o chatbot interno que sugiere implementaciones de kernels y explica compromisos de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento y la evaluacion estan en curso y que los resultados se actualizaran automaticamente en `Tonic/halo-demo-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade una sobrecarga minima; el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits puede bajar a unos 3-4 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: RTX 4090 (usada en el entrenamiento), A100 o H100 para mayor throughput; tambien viable en RTX 3090, RTX 4080 o GPUs con 8 GB o mas en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB en bf16 o 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base fusionado con el adaptador; PEFT para cargar el adaptador directamente sobre el base en transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-w-sft-band-late | Adaptador LoRA sobre 4B | No disponible | Escritura de kernels | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible en la informacion | Instruccion general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en generacion de kernels | No disponible | No disponible | Generacion de codigo/kernels | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo ni de otros adaptadores equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de competicion: sin resultados de evaluacion publicados; su calidad real no esta validada.
- Riesgo de alucinacion en codigo: como cualquier modelo generativo, puede producir kernels sintacticamente plausibles pero incorrectos o no compilables.
- Dataset de entrenamiento pequeno (1955 filas) y una sola epoca: posible sobreajuste a los estilos de las trayectorias de entrenamiento.
- Idiomas y contexto no documentados: no se puede garantizar comportamiento multilingue ni un uso optimo de ventanas largas.
- Dependencia del modelo base: requiere cargar Qwen3-4B-Instruct-2507, con sus propias limitaciones y sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin datos de seguridad, sesgos o filtrado de contenido: no recomendado para produccion sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-band-late
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Resultados de la competicion (demo): https://huggingface.co/Tonic/halo-demo-v1
