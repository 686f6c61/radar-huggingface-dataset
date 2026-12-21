# PotatoForge/experiments

## Resumen

PotatoForge/experiments es un repositorio de LoRAs experimentales de baja graduación (rank 1 y rank 4) derivados de varios adaptadores LoRA para el modelo de generación de vídeo y audio MiniMax H3. No es un modelo base ni un modelo de lenguaje: es una colección de ficheros de pesos reducidos mediante truncamiento SVD simple de LoRAs originales (lightx2v, TaoLiveAIGC, ZhengmingYu, silveroxides y Pika-Labs), guardados en BF16 y pensados para su uso en pipelines de generación de vídeo con ComfyUI.

El objetivo es reducir el tamaño de los adaptadores originales de 1-4 GB a entre 10 y 80 MB, manteniendo entre el 79,6% y el 99,7% de la actualización de pesos original (medida por norma de Frobenius). El repositorio ocupa 0,7 GB en total y contiene 15 ficheros LoRA. La mayoría no han sido renderizados ni validados visualmente; solo dos ficheros rank 1 de la versión v1.3 tienen una prueba de renderizado de terceros con un único seed.

Es relevante para desarrolladores que quieran ejecutar LoRAs de MiniMax H3 en hardware con VRAM limitada o integrarlos en flujos de ComfyUI sin cargar adaptadores de varios GB, aunque el estado experimental y la ausencia de validación sistemática limitan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de baja graduación) sobre MiniMax H3; no es un modelo base |
| Parametros totales | No disponible (son adaptadores LoRA, no modelos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (ficheros guardados en BF16 tras truncamiento SVD) |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (Model Derivatives) |
| Formato de pesos | BF16 (ficheros LoRA en formato ComfyUI y per_qkv) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: contiene adaptadores LoRA obtenidos por truncamiento SVD simple de LoRAs originales entrenados por terceros (lightx2v, TaoLiveAIGC, ZhengmingYu, silveroxides y Pika-Labs) sobre MiniMax H3, un modelo de generación de vídeo con audio. Los LoRAs originales tienen entre 1 y 4 GB; las versiones reducidas ocupan entre 10 y 80 MB y se guardan en BF16.

La reducción aplica rank 1 o rank 4 a las capas LoRA. La variante `per_qkv` aplica rank 1 por separado a q, k y v dentro de la capa fusionada `qkv_proj` en lugar de una sola vez a toda la capa, lo que conserva más pesos a cambio de unos 5 MB adicionales. La métrica "weight update kept" mide `1 - |W_original - W_small|^2 / |W_original|^2` sobre todas las capas LoRA (norma de Frobenius) y describe los pesos, no la calidad visual del vídeo. Los ficheros DMAD conservan menos actualización (87-91% en rank 4 per_qkv) porque su actualización se distribuye en más direcciones. Los ficheros de 8-step v1.2 y Silver Dareties contienen capas `adaln_proj` que un base pruned reemplaza, por lo que ComfyUI las omite y registra un mensaje por capa.

## Capacidades

- Adaptadores LoRA para generación de vídeo con audio sobre MiniMax H3 (no generan texto ni razonamiento).
- Reducción de tamaño de LoRAs originales de 1-4 GB a 10-80 MB para facilitar su carga en ComfyUI.
- Variantes `per_qkv` que conservan más pesos (hasta 97,5% en el caso v1.3 rank 1 per_qkv) con un coste de ~5 MB adicional.
- Compatibilidad con los ajustes de los LoRAs originales: DMAD (lcm sampler, simple scheduler, video shift 12, audio shift 2, strength 1.0, cfg 1.0) y Pika (8 steps, CFG 1, euler, simple, video shift 6, audio shift 3, strength 1.0).
- Los LoRAs ref2v requieren un base MiniMax H3 ref2va, no el FL2VA.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un adaptador de difusión para vídeo.

## Casos de uso

- Generación de vídeo con audio en ComfyUI con VRAM limitada: los LoRAs reducidos (10-80 MB) permiten cargar adaptadores de MiniMax H3 sin ocupar varios GB de VRAM, usando los ajustes del LoRA original (por ejemplo, 4 u 8 steps, euler, simple, video shift 6, audio shift 3).
- Iteración rápida en prototipos de vídeo: el fichero `rank1_per_qkv` de 15 MB de v1.3 permite probar variantes de estilo con carga rápida y bajo consumo de memoria, a costa de una pérdida mínima de actualización de pesos (97,5% conservado).
- Integración en pipelines de ComfyUI con base pruned: los ficheros de 8-step v1.2 y Silver Dareties incluyen capas `adaln_proj` que ComfyUI omite automáticamente, por lo que el resto de capas siguen aplicándose sin romper el flujo.
- Evaluación comparativa de adaptadores LoRA: el repositorio agrupa variantes de cinco fuentes distintas (lightx2v, TaoMate, DMAD, Silver Dareties, Pika) en un mismo formato BF16, lo que facilita comparar estilos y pasos de muestreo en un mismo pipeline.
- Despliegue en entornos con almacenamiento restringido: reducir de 1-4 GB a 10-80 MB por adaptador permite alojar varios LoRAs en un mismo repositorio de 0,7 GB y distribuirlos en imágenes de contenedor o entornos de CI.
- Experimentación con truncamiento SVD de LoRAs: los ficheros sirven como referencia para estudiar cuánta actualización de pesos se conserva según el rank (rank 1 vs rank 4, per_qkv vs capa fusionada) y su efecto en la salida de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única evaluación descrita es un renderizado de terceros de los ficheros v1.3 rank 1 a 1344×768, 124 frames y 8 steps, frente al LoRA completo, con cuatro prompts y un único seed. En fotogramas muestreados y mediciones de audio ambos ficheros rank 1 se mantuvieron cerca del LoRA completo, sin pérdida de calidad atribuible al rank 1; el fichero `per_qkv` fue habitualmente más cercano en audio. El tester usó el LoRA de 4-step v1.3 a 8 steps porque a 4 steps no le pareció bueno. No se registraron tiempos de generación ni se hizo comprobación auditiva de las palabras habladas. El resto de ficheros de la tabla no han sido renderizados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base MiniMax H3, no del LoRA (los adaptadores ocupan 10-80 MB en BF16).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible; el requisito real lo marca el modelo base MiniMax H3.
- Opciones de despliegue: ComfyUI (formato de los ficheros y ajustes documentados para DMAD y Pika); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusión de vídeo.
- Latencia y throughput: no disponibles; el tester no registró tiempos de generación.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PotatoForge/experiments | LoRA reducido (rank 1/4) sobre MiniMax H3 | 10-80 MB por fichero (0,7 GB repo) | No aplica | minimax-h3-community-license-agreement | Hugging Face (0 descargas, 1 like) |
| lightx2v/Minimax-h3-Turbo | LoRA original MiniMax H3 | 1-4 GB | No aplica | MiniMax H3 Community License | Hugging Face |
| TaoLiveAIGC/TaoMate-H3-FL2VA | LoRA original 3-step FL2VA | 1-4 GB | No aplica | MiniMax H3 Community License | Hugging Face |
| Pika-Labs/Pika-H3-Flex-Turbo-LoRA | LoRA original 8-step HD FL2VA | 1-4 GB | No aplica | MiniMax H3 Community License | Hugging Face |
| ZhengmingYu/DMAD | LoRA original 4/8-step full-critic | 1-4 GB | No aplica | MiniMax H3 Community License | Hugging Face |

## Limitaciones y advertencias

- Estado experimental: el propio autor indica "Experimental files, barely tested"; 13 de los 15 ficheros no han sido renderizados.
- La única validación (v1.3 rank 1) usa un solo seed, cuatro prompts y no incluye comprobación auditiva de las palabras habladas ni medición de tiempos.
- Los ficheros DMAD conservan menos actualización de pesos (87-91% en rank 4 per_qkv) y no se ha comprobado si eso se nota en el vídeo.
- Los ficheros de 8-step v1.2 y Silver Dareties contienen capas `adaln_proj` que un base pruned reemplaza; ComfyUI las omite y registra un mensaje por capa.
- Los LoRAs ref2v requieren un base MiniMax H3 ref2va, no el FL2VA; usar el base equivocado impide su funcionamiento.
- Licencia: los ficheros son Model Derivatives bajo la MiniMax H3 Community License Agreement; aplican sus términos, restricciones de uso y Acceptable Use Policy. No es una licencia permisiva tipo Apache o MIT; el uso comercial está sujeto a las condiciones de dicha licencia.
- Los ficheros son modificaciones (truncamiento SVD) de LoRAs de terceros; el crédito del entrenamiento corresponde a lightx2v, TaoLiveAIGC, ZhengmingYu, silveroxides y Pika.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación porque no es un modelo de lenguaje.
- Repositorio con 0 descargas y fecha de creación/actualización en diciembre de 2026; no hay garantía de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PotatoForge/experiments
- LoRA base lightx2v: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- LoRA base TaoLiveAIGC: https://huggingface.co/TaoLiveAIGC/TaoMate-H3-FL2VA
- LoRA base DMAD: https://huggingface.co/ZhengmingYu/DMAD
- LoRA base silveroxides: https://huggingface.co/silveroxides/MiniMax-H3_tests
- LoRA base Pika-Labs: https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA
- Muestra de vídeo: samples/rank1_per_qkv_864x480_4step.mp4 (ruta relativa dentro del repositorio)
- Licencia: LICENSE (MiniMax H3 Community License Agreement, dentro del repositorio)
