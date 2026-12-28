# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw

## Resumen
NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw es una cuantización de 2,0 bits por peso (bpw) del modelo Mistral 5 Flash Preview de la familia NemoChonk, publicado por Xylolabs. El modelo base es un transformer de mezcla de expertos (MoE) con 422,1B de parámetros totales y 24,1B activos, entrenado conjuntamente con NVIDIA a través de la Nemotron Coalition, orientado a cargas de trabajo agénticas y de código.

La variante Sushi-STQ reduce el peso de los archivos de 258,31 GB (originales en MXFP4/BF16) hasta 103,64 GB conservando los pesos de visión y el módulo MTP, lo que permite ejecutarla en equipos Apple Silicon de 128 GB mediante el motor `sushi`. Su relevancia actual reside en que lleva un modelo fronterizo de 422B a hardware de consumo profesional (Mac con memoria unificada), manteniendo una ventana de contexto de 1M de tokens y entrada multimodal.

El repo suma 8.129 descargas y 2 likes en apenas nueve días, y la licencia es la Mistral 5 Ecosystem Open-Weight License, que restringe el uso comercial a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal texto/imagen |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Sushi-STQ 2,0 bpw (este repo); también GGUF, NVFP4, MLX-4bit, MLX-3bit, MLX-2bit, Strata y Sushi sin STQ |
| Idiomas soportados | No disponible (la model card menciona datos de evaluación en inglés y coreano) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Sushi STQ `mistral5_stq_v1` (librería trellis); repo de 103,7 GB |
| Tokenizador | n4-v6 (~262k de vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |
| Hardware del modelo base | 8x H100, 4x H200, 2x B200 o 2x B300 |

## Arquitectura y entrenamiento
El modelo base Mistral 5 Flash Preview pertenece a la familia NemoChonk y emplea una arquitectura de mezcla de expertos que concentra 422,1B de parámetros totales con solo 24,1B activos por token. El preentrenamiento se realizó de forma conjunta con NVIDIA dentro de la Nemotron Coalition. La model card del cuantizador no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Respecto a innovaciones, el modelo base incorpora tres niveles de esfuerzo de razonamiento (low, high y max) para intercambiar latencia por precisión por petición, una ventana de 1M tokens, entrada multimodal texto+imagen y un tokenizador n4-v6 de ~262k entradas. Los pesos cuantizados conservan además los módulos de visión y MTP (multi-token prediction), que suelen descartarse en cuantizaciones agresivas.

La cuantización STQ 2,0 bpw de Xylolabs aplica un esquema propio de cuantización de pesos con soporte específico en el motor `sushi` (`mistral5_stq_v1`), pensado para Apple Silicon. El empaquetado final ocupa 103,64 GB frente a los 258,31 GB del modelo original.

## Capacidades
- Generación de texto con razonamiento ajustable en tres niveles (low, high, max).
- Codificación y tareas agénticas de largo horizonte, con uso de herramientas en múltiples pasos (multi-step tool use).
- Comprensión de imágenes (entrada image-text-to-text) con salida únicamente textual.
- Contexto de 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Capacidad multilingüe: la model card no declara lista de idiomas, aunque los benchmarks de cuantización incluyen textos en inglés y coreano.
- Módulo MTP (multi-token prediction) conservado en los pesos cuantizados.
- Adecuado para copilotos de código, flujos agénticos y tareas complejas de varios pasos.

## Casos de uso
- Copiloto de código en producción: con 1M de contexto puede cargar repositorios completos y mantener sesiones de refactorización largas; los 24,1B de parámetros activos reducen el coste por token frente a un modelo denso de 400B.
- Agentes autónomos de múltiples pasos: el modelo está entrenado específicamente para uso de herramientas en cadena y tareas de largo horizonte, lo que lo hace apropiado para automatización de flujos de trabajo en empresas.
- Análisis de documentos extensos con imágenes: la entrada multimodal permite procesar informes con tablas, diagramas y figuras manteniendo el contexto de todo el documento gracias a la ventana de 1M tokens.
- Despliegue local en Mac de 128 GB: la cuantización STQ 2,0 bpw permite servir el modelo en Apple Silicon sin infraestructura de centro de datos, útil para desarrollo y demos con datos sensibles que no deben salir del dispositivo.
- Evaluación y prototipado de cargas fronterizas: investigadores pueden probar el comportamiento de un MoE de 422B en hardware de consumo antes de decidir un despliegue en GPUs H100/H200/B200.
- Atención al cliente compleja: conversaciones multiturno con historial extenso y adjuntos de imagen, ajustando el esfuerzo de razonamiento según la complejidad de cada consulta para controlar latencia.
- Generación asistida de código en pipelines de CI: integrable mediante servidor local (`sushi serve`) para revisión de cambios y resúmenes de errores sin enviar código a servicios externos.

## Benchmarks y rendimiento
La model card publica únicamente métricas de fidelidad de la cuantización frente al modelo original MXFP4/BF16 (KL y Top-1), no benchmarks de tareas como MMLU o HumanEval.

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,1304 | 87,7 % |
| Mistral v15 chat | 0,0543 | 92,3 % |
| Texto held-out (inglés y coreano) | 0,2133 | 87,0 % |
| Media | 0,1327 | 89,0 % |

Peso del paquete: 103,64 GB. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria necesaria: unos 103,64 GB de pesos; con overhead de contexto y KV cache, se recomienda un Mac Apple Silicon de 128 GB de memoria unificada.
- Hardware objetivo de esta cuantización: Apple Silicon de 128 GB ejecutando `sushi` sobre macOS 26.2 o superior con soporte `mistral5_stq_v1`.
- El modelo base sin cuantizar requiere 8x H100, 4x H200, 2x B200 o 2x B300 según la model card de Mistral.
- No cabe en GPUs de consumo con VRAM convencional (RTX 4090 de 24 GB) en esta configuración; para ese perfil habría que recurrir a las variantes GGUF/MLX de menor precisión y aun así el tamaño de 422B lo hace inviable en una sola tarjeta.
- Opciones de despliegue: motor `sushi` (este repo), más variantes GGUF, NVFP4, MLX (4/3/2 bits) y Strata publicadas por el mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Flash Sushi-STQ 2,0 bpw (este) | 422,1B totales / 24,1B activos | 1M | Sushi STQ, 103,64 GB | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |
| NemoChonk Flash 422B-A24B Preview (base) | 422,1B / 24,1B | 1M | MXFP4/BF16, 258,31 GB | Mistral 5 Ecosystem Open-Weight | Hugging Face (mistralai) |
| NemoChonk Flash GGUF / MLX / NVFP4 (Xylolabs) | 422,1B / 24,1B | 1M | GGUF, MLX 2-4 bit, NVFP4 | Mistral 5 Ecosystem Open-Weight | Hugging Face (Xylolabs) |

No disponible información sobre modelos de terceros directamente comparables en la documentación consultada.

## Limitaciones y advertencias
- La cuantización a 2,0 bpw introduce degradación: KL medio de 0,1327 y Top-1 medio de 89,0 % frente al modelo original, con peor resultado en texto held-out (KL 0,2133).
- La licencia Mistral 5 Ecosystem Open-Weight exige un acuerdo separado con Mistral para operar un negocio de Model-as-a-Service o para organizaciones con ingresos anuales superiores a 1.000 millones de dólares.
- El modelo base no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Requiere macOS 26.2 o posterior y una build específica de `sushi` con soporte `mistral5_stq_v1`; no es portable a otros runtimes sin reconvertir.
- No se declara la lista completa de idiomas soportados.
- Tamaño de 103,64 GB: inviable en hardware sin al menos 128 GB de memoria unificada.
- Riesgo de alucinación propio de modelos de razonamiento agéntico con contexto de 1M tokens: conviene validar salidas en tareas críticas.
- Pocas señales de adopción (2 likes) en el momento de la ficha.

## Enlaces
- Cuantización Sushi-STQ 2,0 bpw: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi-STQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-sushi-stq-2.0bpw/
- Variante GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-2bit
- Variante Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Variante Sushi: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Sushi
- Motor sushi: https://github.com/beamivalice/sushi
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
