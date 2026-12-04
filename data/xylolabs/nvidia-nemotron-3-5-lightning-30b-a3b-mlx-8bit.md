# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint BF16 original de NVIDIA a un formato optimizado para su ejecucion en chips de la serie M de Apple mediante la libreria MLX. El prefijo "A3B" del nombre original indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos por token sobre un total de unos 30 mil millones.

El paquete de pesos ocupa 33,56 GB y contiene 31.577.935.872 parametros totales segun los safetensors del repositorio. La cuantizacion emplea un esquema afin de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16. Segun la model card, la divergencia KL media frente a la referencia BF16 es de 0,004752 en WikiText-2 y 0,005568 en prosa reservada, con una tasa de coincidencia top-1 del 97,17% y 97,06% respectivamente.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE de ~30B en equipos Mac con memoria unificada de 48 GB o mas, sin GPU dedicada. La model card documenta encajes de contexto concretos (8K en 48 GB, 32K en 64 GB o mas) y se publica junto a una variante de 4 bits (18,87 GB) que emplea calibracion OBS con precision mixta 4/6/8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `nemotron_h`), derivada de NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Parametros totales | 31.577.935.872 |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | hasta 32K segun memoria unificada (8K con 48 GB; 32K con 64 GB o mas) |
| Tipos de cuantizacion | 8 bits afin con grupo 64, normas/escalas/sesgos en BF16; existe variante 4 bits OBS mixta 4/6/8 bits |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar terminos de NVIDIA) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe el entrenamiento del modelo base; solo documenta el proceso de conversion. El checkpoint original es un transformer de mezcla de expertos (tag `nemotron_h`) con unos 30B parametros totales y aproximadamente 3B activos por token, segun la nomenclatura A3B. Los detalles sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO o innovaciones como decodificacion especulativa no estan disponibles en la informacion proporcionada y deben consultarse en la model card de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion: cuantizacion afin de 8 bits con grupo de 64 sobre los pesos lineales, manteniendo normas, escalas y sesgos en BF16. La variante de 4 bits utiliza calibracion Hessian OBS (Optimal Brain Surgeon) con asignacion mixta de precision 4/6/8 bits. Xylolabs evalua ambas variantes midiendo divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y un corpus de prosa reservado, lo que permite estimar la perdida de fidelidad de forma cuantitativa.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base NVIDIA; no se detallan en la model card de la cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan listados en el repositorio.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX, con contexto configurable hasta 32K segun memoria unificada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` permite autocompletar y revisar codigo sin enviar datos a la nube, aprovechando la cuantizacion de 8 bits con un 97% de acuerdo top-1 frente a BF16.
- Prototipado de aplicaciones de chat en portatiles Apple: con 48 GB de memoria unificada se dispone de 8K de contexto, suficiente para conversaciones multi-turno y documentos cortos en un MacBook Pro.
- Procesamiento de documentos largos en estaciones Mac Studio: con 64 GB o mas se alcanzan 32K tokens de contexto, adecuado para resumir informes, analizar contratos o extraer informacion de transcripciones extensas.
- Evaluacion comparativa de cuantizaciones: investigadores pueden medir el impacto real de 8 bits frente a 4 bits (18,87 GB) usando los datos de KL y top-1 publicados como referencia y replicar la evaluacion sobre sus propios dominios.
- Despliegue de un servidor de inferencia interno en hardware Apple: MLX permite servir el modelo via API compatible con OpenAI en una red local, util para equipos pequenos que no disponen de GPUs NVIDIA.
- Filtrado y clasificacion de texto a granel en local: la naturaleza MoE con ~3B parametros activos reduce el coste por token frente a un modelo denso de 30B, lo que lo hace viable para procesar lotes de correos, tickets o resenas en un Mac mini de 48 GB.
- Base para ajuste fino ligero o experimentacion con prompts: al estar en safetensors MLX, se integra en el ecosistema `mlx-lm` para pruebas de prompting y evaluacion sin infraestructura de datacenter.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K u otros).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64, BF16 en normas/escalas/sesgos) | 33,56 GB | 0,004752 | 97,17% | 0,005568 | 97,06% |
| MLX 4-bit OBS (mixta 4/6/8 bits, g=64) | 18,87 GB | 0,019470 | 94,25% | 0,019010 | 94,65% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 48 GB para la variante de 8 bits con 8K de contexto (MacBook Pro, Mac mini).
- 64 GB: 8 bits con 32K de contexto (MacBook Pro, Mac Studio).
- 128 GB y 256 GB: 8 bits con 32K de contexto (Mac Studio, Mac Studio Ultra).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon. Para CUDA seria necesario usar el checkpoint BF16 o una cuantizacion GGUF/AWQ del modelo base.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere un Mac con memoria unificada de al menos 48 GB. No cabe en una RTX 4090 de 24 GB en esta variante de 8 bits.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.server` y el ecosistema `mlx-lm`; para otras plataformas, usar el modelo base con vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit | 31,58B totales, ~3B activos | 8K-32K segun RAM | 8 bits MLX | other | Apple Silicon (MLX) |
| Xylolabs NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit | 31,58B totales, ~3B activos | no disponible | 4 bits OBS mixta | other | Apple Silicon (MLX) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58B totales, ~3B activos | no disponible | BF16 | other | CUDA / multiplataforma |

No se dispone de informacion sobre modelos de otros fabricantes comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una divergencia KL media de 0,004752 en WikiText-2 y un 2,83% de tokens con top-1 distinto respecto a BF16; en tareas sensibles a la precision puede haber degradacion adicional no medida.
- La licencia es "other" y se hereda del modelo base de NVIDIA; es imprescindible revisar los terminos de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 antes de cualquier uso comercial.
- El repositorio no declara idiomas soportados; el rendimiento en castellano no esta documentado.
- No hay informacion sobre sesgos, alineacion o riesgo de alucinacion especifica de esta variante; se aplican los del modelo base, no documentados aqui.
- El contexto maximo practico depende de la memoria unificada: 8K en equipos de 48 GB, lo que limita casos de uso con documentos muy largos.
- El formato MLX solo es compatible con Apple Silicon; no se puede cargar directamente en CUDA, ROCm ni en CPU convencional sin conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- El identificador del modelo base en la model card incluye el hash `a9904d24`; conviene verificar que coincide con la revision deseada antes de reproducir resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio del pipeline de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de MLX: no disponible en la informacion proporcionada
- Paper o blog de NVIDIA sobre Nemotron 3.5 Lightning: no disponible en la informacion proporcionada
