# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw es una cuantizacion de precision ultrabaja (1,75 bits por peso) del modelo Mistral 5 Nano Preview de Mistral AI, publicada por Xylolabs. El modelo base es un transformer de arquitectura mixta de expertos (MoE) con 95,2B parametros totales y 6,7B activos, con una ventana de contexto de 1M tokens y capacidad multimodal de entrada (texto e imagen). Esta version cuantizada reduce el peso a 26,74 GB e incluye los pesos de vision y MTP, empaquetados en formato STQ para ejecucion en Apple Silicon mediante el motor `sushi`.

El modelo resuelve el problema de desplegar un MoE de casi 100B parametros en hardware de consumo: en lugar de requerir una H100/H200 (como el modelo base en FP8), la cuantizacion 1,75 bpw permite cargar todo el modelo en un Mac con memoria unificada. La perdida de calidad es acotada: KL medio de 0,1552 y acuerdo Top-1 del 84,8% frente al modelo original MXFP4/BF16 en WikiText-2, chat Mistral v15 y texto ingles y coreano retenido.

Es relevante ahora porque el modelo base (resultado de la colaboracion de Mistral con NVIDIA via Nemotron Coalition) se presento como un salto de rendimiento frontier en un paquete que cabe en una sola GPU, y esta cuantizacion llevaba ese entrenamiento previo al ecosistema local de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del tipo Mistral 5 Nano, multimodal texto e imagen |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | STQ 1,75 bpw (cuantizacion Sushi STQ); base original en MXFP4 |
| Idiomas soportados | Aproximadamente 50 (tokenizer n4-v6, ~262k vocabulario) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (requiere acuerdo separado con Mistral) |
| Formato de pesos | STQ (empaquetado propio para el motor sushi, 26,74 GB); excluye formatos safetensors/GGUF |

Datos adicionales: ventana de esfuerzo de razonamiento configurable (low, high, max; por defecto high), tokenizer n4-v6, libreria `trellis`, repositorio de 26,8 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE) de la familia Mistral 5 Nano, entrenada conjuntamente con NVIDIA en el marco de la Nemotron Coalition. Con 95,2B parametros totales y solo 6,7B activos por token, el coste de inferencia se mantiene bajo a alto volumen. El modelo admite entrada de texto e imagen y salida de texto, con un tokenizer nuevo (n4-v6, ~262k entradas) y una escena de razonamiento controlable por peticion mediante tres niveles de esfuerzo (low, high, max).

No hay informacion disponible sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion STQ de Xylolabs se evalua contra el modelo original MXFP4 y BF16 usando divergencia KL y acuerdo Top-1: el resultado reportado es un KL medio de 0,1552 y Top-1 del 84,8%, con valores detallados de 0,1467/83,8% en WikiText-2, 0,1112/87,1% en chat Mistral v15 y 0,2076/83,6% en texto retenido en ingles y coreano. El paquete incluye tambien los pesos de vision y de MTP (multi-token prediction).

## Capacidades

- Generacion de texto con razonamiento de nivel ajustable (low, high, max).
- Entrada multimodal: imagen y texto, con salida solo de texto.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas extendidas.
- Generacion de codigo y uso de llamadas a herramientas (tool calling) para agentes.
- Razonamiento multi-paso y descomposicion de tareas en flujos agenticos.
- Capacidad multilingue en aproximadamente 50 idiomas.
- Aqui no se aplica: no se documenta capacidad de audio ni modo "thinking" explicito con etiquetas think; el control de esfuerzo se expone como parametro de configuracion.
- Sampling recomendado: temperatura 1,0, top_p 1,0, min_p 0,005.

## Casos de uso

- Asistentes de codigo en local sobre Apple Silicon: desplegar el modelo con `sushi serve` en un Mac y conectar agentes de programacion mediante tool calling, aprovechando los 6,7B parametros activos para mantener latencia baja en sesiones interactivas.
- Analisis de documentos largos: procesar contratos, informes tecnicos o bases de codigo completas (hasta 1M tokens) en una sola pasada, sin fragmentacion ni perdida de contexto.
- Copilotos empresariales con privacidad: ejecutar un MoE de casi 100B dentro de la maquina del empleado, evitando el envio de datos a la nube, con razonamiento high por defecto para tareas ambiguas.
- Atencion al cliente automatizada multilingue: gestionar conversaciones multi-turno en ~50 idiomas, ajustando `reasoning_effort` a low para respuestas rapidas y a max para reclamaciones complejas.
- Extraccion y clasificacion de imagenes de documentos: usar la entrada imagen-texto para digitalizar y clasificar facturas, capturas o formularios, con salida estructurada y few-shot.
- Investigacion y evaluacion comparativa: seguir experimentando con cuantizaciones de precision ultra baja (1,75 bpw) como referencia de calidad y rendimiento en hardware local.
- Traduccion y resumen de gran volumen: tareas de traduccion y resumen masivo con contexto largo y coste de inferencia reducido por los 6,7B activos.

## Benchmarks y rendimiento

Accuracy de la cuantizacion frente al modelo original MXFP4/BF16:

| Comparativa | Pesos (GB) | WikiText-2 KL | Wiki Top-1 | Chat KL | Chat Top-1 | Held-out KL | Held-out Top-1 | KL medio | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-1.75bpw | 26,74 | 0,1467 | 83,8% | 0,1112 | 87,1% | 0,2076 | 83,6% | 0,1552 | 84,8% |

El modelo original reporta resultados en Artificial Analysis Intelligence Index v5.0.2 (con esfuerzo Max) frente a otros modelos, pero en la informacion disponible no se registran los valores numericos completos de la tabla ni de otros benchmarks estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- El paquete STQ ocupa 26,74 GB, por lo que necesita al menos ~32 GB de memoria unificada en Apple Silicon; se recomienda un Mac con 32 GB o mas (M2/M3/M4 Max o Ultra).
- Modelo base sin cuantizar: requiere 1 GPU H100 o H200 (FP8) segun la ficha original.
- No cabe en GPUs de consumo independientes de 24 GB; en Apple Silicon el limite es la memoria unificada total.
- Opciones de despliegue: `sushi serve` (sushi de beamivalice/sushi en macOS 26.2 o superior con soporte `mistral5_stq_v1`), vLLM, llama.cpp, Ollama o TGI no estan soportados para los pesos STQ.
- Latencia y throughput estimados no disponibles.
- La guia de descarga y arranque esta en el Model Zoo de Xylolabs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw | 95,2B totales / 6,7B activos | 1M tokens | STQ 1,75 bpw | Mistral 5 Ecosystem Open-Weight License | Hugging Face, Apple Silicon |
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M tokens | MXFP4, FP8 en H100/H200 | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Inkling 2 Small | 594B totales / 17B activos | no disponible | no disponible | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B activos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 1,75 bpw introduce degradacion medible: KL medio de 0,1552 y ponderacion Top-1 de 84,8%, que puede afectar tareas sensibles a matices.
- La licencia Mistral 5 Ecosystem Open-Weight License exige un acuerdo separado con Mistral para operar un negocio Model-as-a-Service o para organizaciones con ingresos anuales superiores a 1.000 millones de dolares (o equivalente).
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- La cuantizacion esta ligada al motor `sushi` y a macOS 26.2 o superior; no hay ejecucion en Windows, Linux ni en GPUs CUDA con los pesos STQ.
- El modelo es de solo salida de texto, con capacidad de entrada de imagen pero no de generacion de imagen, audio o video.
- No se dispone de datos sobre sesgos especificos, tasa de alucinacion ni cobertura detallada por idioma; el ingles y el coreano fueron los unicos idiomas usados en la evaluacion de cuantizacion.
- Es una version Preview: puede cambiar o ser retirada; el rendimiento en produccion no esta validado.
- Tamaño del paquete de 26,74 GB con solo 1,75 bpw: la compression no es absoluta, y el requisito real de memoria incluye buffers y KV cache (que escala con los 1M tokens de contexto).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-sushi-stq-1.75bpw/
- Repositorio sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Sushi-STQ-1.75bpw/blob/main/NOTICE
