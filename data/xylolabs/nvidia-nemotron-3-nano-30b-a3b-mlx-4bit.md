# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (commit `bf77c317`), publicada por Xylolabs para su ejecución en Apple Silicon mediante ml-explore/mlx-lm. El modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA, con arquitectura híbrida Mamba-Transformer Nemotron-H y un régimen de mezcla de expertos con 30.000 millones de parámetros totales y 3.000 millones activos por token.

El problema que resuelve esta publicación concreta es el de ejecutar un modelo de 30B con calidad cercana al BF16 original en equipos Mac con memoria unificada limitada: el repositorio ocupa 18,9 GB y la cuantización combina precisión mixta de 4, 6 y 8 bits con parámetros afines de grupo 64 y normas, escalas y sesgos en BF16. Según los datos de la model card, mantiene un 93,01 % de acuerdo top-1 frente a la referencia BF16 en WikiText-2 y un 92,62 % en prosa no vista.

Es relevante ahora porque permite inferencia local en MacBook Pro desde 36 GB de memoria unificada con ventanas de 32.000 tokens, algo inviable con los pesos BF16 del modelo original en ese hardware, y porque ofrece una alternativa cuantizada reproducible frente a la versión de 8 bits del mismo autor, de 33,56 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida, tag `nemotron_h`); mezcla de expertos segun la nomenclatura A3B del modelo base |
| Parametros totales | 30B (segun nomenclatura del modelo base; recuento no verificado en la ficha de Hugging Face) |
| Parametros activos | 3B aproximados por token (segun nomenclatura A3B; no disponible desglose oficial) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta, afin de grupo g=64, normas/escalas/sesgos en BF16 (variante OBS) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; los terminos exactos no se detallan en la informacion proporcionada) |
| Formato de pesos | safetensors (libreria MLX, pesos cuantizados) |

Datos adicionales del repositorio: tamano de 18,87 GB, 334 descargas, 0 likes, creado el 2026-12-04 y actualizado el 2026-12-23, pipeline `text-generation`, etiquetas `quantized`, `conversational`, `custom_code`.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron-H, una combinacion híbrida de capas de mezcla de expertos (MoE) con capas de atención y capas de espacio de estados (SSM/Mamba). Con 30B de parámetros totales y 3B activos por token, el coste de inferencia se aproxima al de un modelo denso de 3B en tiempo de cálculo, aunque requiere cargar toda la tabla de expertos en memoria.

Sobre el entrenamiento del modelo base (volumen de tokens, composición del dataset, uso de RLHF o DPO, innovaciones como decodificación especulativa) no se proporciona información detallada en la documentación disponible. La contribución de esta publicación es exclusivamente la cuantización: un esquema de precisión mixta con asignación 4/6/8 bits, escalas y sesgos afines de grupo 64 y ausencia de pérdida apreciable en normas, escalas y sesgos, evaluado mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa de validación no vista.

## Capacidades

- Generación de texto y conversación multi-turno (tags `text-generation` y `conversational`).
- Razonamiento y generación de código: capacidades heredadas del modelo base Nemotron 3 Nano; no se documentan benchmarks específicos en la información disponible.
- Capacidad multilingüe: no disponible en la model card; los idiomas soportados no se enumeran.
- Soporte de tool calling y function calling: no se documenta explícitamente en la información proporcionada.
- Uso en modo agente y razonamiento multi-paso: no se documenta explícitamente.
- Contexto de hasta 32.000 tokens en el hardware listado por el autor.
- Integración nativa con el ecosistema MLX de Apple mediante `ml_lm.generate`.

## Casos de uso

- Asistente local en MacBook Pro con 36 GB de memoria unificada: el modelo cabe completo con 32K de contexto, lo que permite su uso como asistente conversacional sin conexión y sin costes de API.
- Procesamiento de documentos largos en local: con 32K de tokens de ventana se pueden resumir o extraer información de contratos, informes o apuntes que ocupen decenas de miles de tokens, sin salir del equipo.
- Prototipado rápido de aplicaciones de texto generativo en Apple Silicon: un desarrollador puede validar prompts y flujos conversacionales con un modelo de 30B antes de migrar a infraestructura con GPU en la nube.
- Generación de código en local para desarrollo con datos sensibles: al ejecutarse íntegramente en el equipo, el código del cliente no abandona la máquina, lo que resulta adecuado para cumplimiento de confidencialidad.
- Evaluacion y referencia de calidad de cuantizaciones: la model card publica divergencia KL y acuerdo top-1 frente a BF16, por lo que el repositorio sirve como punto de comparación para validar nuevas cuantizaciones con los mismos conjuntos de evaluación.
- Investigacion sobre modelos MoE híbridos: la arquitectura Nemotron-H permite estudiar el comportamiento de modelos MoE con 3B activos bajo memoria mucho menor que la versión BF16, en un entorno Apple Silicon frío (poca memoria, sin GPU dedicada).

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tarea (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (esta ficha) | 18,87 GB | 0,029054 | 93,01 % | 0,030982 | 92,62 % |
| Xylolabs MLX 8-bit | 33,56 GB | 0,016924 | 95,45 % | 0,008020 | 96,11 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada necesaria: desde 36 GB en MacBook Pro (32K de contexto); el autor lista configuraciones válidas desde 36 GB hasta 256 GB.
- Equipos recomendados (segun la model card): MacBook Pro 36 GB, MacBook Pro / Mac mini 48 GB, MacBook Pro / Mac Studio 64 GB, Mac Studio 128 GB y Mac Studio Ultra 256 GB.
- Cabe en Mac de consumo/portable con memoria unificada >= 36 GB; no está pensado para GPU NVIDIA (formato MLX, no GGUF ni safetensors estándar).
- Despliegue: librería mlx y ml-explore/mlx-lm con `ml_lm.generate --model Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Fidelidad vs BF16 | Licencia |
|---|---|---:|---|---:|---|---|
| Xylolabs MLX 4-bit (esta ficha) | 30B / 3B activos | 32K | 4/6/8-bit mixta, MLX | 18,87 GB | KL 0,029 (WT-2), 93,01 % top-1 | other |
| Xylolabs MLX 8-bit | 30B / 3B activos | 32K | 8-bit, MLX | 33,56 GB | KL 0,017 (WT-2), 95,45 % top-1 | other |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B / 3B activos | no disponible | BF16 (referencia) | no disponible | referencia | other |

No se dispone de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos en la información disponible; hereda los del modelo base, cuyo dataset de entrenamiento no se detalla.
- Riesgo de alucinación propio de un modelo generativo de 30B; la cuantización a 4 bits añade un 7 % de divergencia top-1 frente a BF16 en WikiText-2, que puede notarse más en tareas sensibles (código, matemáticas).
- Idiomas soportados no documentados: no hay confirmación de calidad multilingüe.
- Licencia "other": antes de uso comercial o de redistribución hay que verificar los términos del modelo base de NVIDIA y del repositorio de Xylolabs.
- Compatibilidad restringida a Apple Silicon con MLX: no es directamente desplegable en NVIDIA GPU ni en toolchains estándar (vLLM, llama.cpp, Ollama).
- El contexto de 32K está condicionado a la memoria del equipo: en configuraciones de 36 GB hay poco margen por encima del peso del modelo.
- Los recuentos de parámetros no están verificados según la ficha de Hugging Face; no se deben inferir tamaños de pesos o VRAM a partir de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
