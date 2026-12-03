# netprojects/Inkling-2-Mini-MLX-4-8bit

## Resumen

Inkling 2 Mini es un modelo de mezcla de expertos (MoE) desarrollado por Thinking Machines, publicado originalmente en Hugging Face como `thinkingmachines/Inkling-2-Mini`. La versión analizada aquí es una conversión comunitaria a MLX realizada por el usuario `netprojects`, pensada para ejecutar el modelo de forma nativa en Apple Silicon. La build combina cuantización de 4 bits en las capas 0-19 y de 8 bits en las capas 20-23, manteniendo atención, embeddings, capa de salida y codificador visual en bf16.

El modelo cuenta con 26.388.641.280 parámetros totales y aproximadamente 3.400 millones activos por token, gracias a su arquitectura MoE con enrutamiento de expertos. Emplea 24 capas, de las cuales las doce centrales se ejecutan tres veces, lo que da lugar a 48 pasadas de capa por token. Soporta entrada de texto e imagen, con una longitud de contexto de hasta 1.000.000 de tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran contexto en hardware de consumo Apple, con un tamaño de descarga de 19,5 GB más 0,64 GB del borrador de decodificación especulativa DSpark. Incluye además integración con tool calling estilo OpenAI y compatibilidad con mlx-vlm y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (inkling2_loop); 24 capas, las 12 centrales se ejecutan 3 veces (48 pasadas por token) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | ~3.400 millones por token |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | 4 bits NVFP4 en capas 0-19; 8 bits MXFP8 en capas 20-23; bf16 en atención, embeddings, capa de salida y codificador visual |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX nativo nvfp4/mxfp8); borrador DSpark en `mtp.safetensors` |

## Arquitectura y entrenamiento

Inkling 2 Mini es un modelo de mezcla de expertos con una innovación estructural denominada bucle de capas: de sus 24 capas totales, las doce intermedias se reutilizan tres veces, resultando en 48 pasadas de capa por token. Esta configuración busca aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El modelo activa aproximadamente 3.400 millones de parámetros por token sobre un total de 26.400 millones, lo que reduce el coste computacional por inferencia.

El modelo acepta entradas multimodales de texto e imagen, e incorpora un codificador visual que se mantiene en bf16 en esta conversión. Incluye un mecanismo de decodificación especulativa llamado DSpark, cuyo borrador se distribuye empaquetado en el archivo `mtp.safetensors` (0,64 GB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (valores: `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`, o un número entre 0,0 y 0,99).
- Procesamiento de imágenes: pipeline `image-text-to-text`, con codificador visual incluido. Permite responder preguntas sobre capturas de pantalla, imágenes y documentos visuales.
- Tool calling y function calling compatible con el formato OpenAI, a través de la librería `inkling2-mlx`.
- Decodificación especulativa mediante el borrador DSpark, que acelera la generación manteniendo la salida codiciosa del modelo (hasta empates cercanos).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Contexto largo de hasta 1.000.000 de tokens para conversaciones multi-turno o documentos extensos.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M de tokens, manteniendo el hilo de la conversación sin truncar historial. El modo `reasoning_effort` permite ajustar la profundidad de razonamiento según la complejidad de la consulta.
- **Análisis de capturas de pantalla y documentación visual**: con su codificador visual y su pipeline image-text-to-text, puede interpretar capturas de terminal, interfaces de usuario o diagramas y responder preguntas concretas sobre errores o elementos visibles.
- **Generación de código en producción**: soporta tool calling en formato OpenAI, lo que permite integrarlo en pipelines de CI/CD o en asistentes de código que necesiten invocar funciones externas (ejecutar tests, consultar APIs, leer archivos).
- **Agentes autónomos multi-paso**: la combinación de tool calling, razonamiento configurable y contexto largo lo hace adecuado para agentes que deben planificar varios pasos, consultar herramientas y mantener estado a lo largo de sesiones extensas.
- **Asistente local en Mac**: al ejecutarse en Apple Silicon mediante MLX, puede desplegarse como servidor local (`mlx_vlm.server`) para uso personal o en equipos de desarrollo, sin depender de la nube, con un consumo de memoria máximo de 27,8 GB para prompts de 8K tokens en la build de 4/8 bits.
- **Análisis de documentos extensos**: con 1M de tokens de contexto, puede procesar informes, expedientes o bases de código completas en una sola pasada, resumiendo o extrayendo información sin necesidad de fragmentación.
- **Prototipado rápido con LM Studio**: la compatibilidad con LM Studio y mlx-vlm permite a desarrolladores probar el modelo en local con una instalación mínima, evaluando su comportamiento antes de integrarlo en producción.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación de la propia conversión MLX frente a la implementación de referencia de Thinking Machines en Transformers, no a benchmarks estándar del modelo original.

| Build | Tamano | Mismo siguiente token que el codigo original | KL vs codigo original | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens |
|---|---|---|---|---|---|
| 4/8-bit (esta build) | 19,5 GB + 0,64 GB borrador | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| 3-bit | 14,1 GB + 0,64 GB borrador | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| 2,5-bit | 10,8 GB + 0,64 GB borrador | 91,0% | 0,0656 | 46/50 | 18,25 GB |
| 2-bit | 9,5 GB + 0,64 GB borrador | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| 4-bit (recomendada) | 16,5 GB + 0,64 GB borrador | 98,6% | 0,0023 | 48/50 | 23,6 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo original en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: la build de 4/8 bits ocupa 19,5 GB de pesos más 0,64 GB del borrador DSpark. Con un prompt de 8K tokens, el pico de memoria es de 27,8 GB.
- **Mac recomendados**: 64 GB de memoria unificada o más para esta build (la de menor error). Para 32 GB y 48 GB existe la build de 4 bits (16,5 GB, pico de 23,6 GB). Para 24 GB, la de 2,5 bits (10,8 GB, pico de 18,25 GB). Para 16 GB, la de 2 bits (9,5 GB, pico de 17,05 GB, con ajuste de `iogpu.wired_limit_mb`).
- **GPU dedicadas**: no aplica; esta conversión es específica para Apple Silicon (MLX). No se dispone de información sobre ejecución en GPU NVIDIA o AMD para esta build.
- **Opciones de despliegue**: mlx-vlm 0.8.1 o superior desde PyPI; `inkling2-mlx` (fork con kernels específicos y soporte DSpark) desde GitHub; servidor integrado `mlx_vlm.server`; LM Studio.
- **Latencia y throughput**: no disponibles en la información proporcionada. La decodificación especulativa con DSpark (tamaño de bloque 3) está pensada para acelerar la generación, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini (esta build, MLX 4/8-bit) | 26,4B | ~3,4B | 1M tokens | Apache 2.0 | Hugging Face, MLX, LM Studio |
| Inkling 2 Mini (original, Transformers) | 26,4B | ~3,4B | 1M tokens | Apache 2.0 | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Inkling 2 Mini LayerFit 4-bit (MLX) | 26,4B | ~3,4B | 1M tokens | Apache 2.0 | Hugging Face (`netprojects/Inkling-2-Mini-LayerFit-MLX-4bit`) |
| Inkling 2 Mini LayerFit 3-bit (MLX) | 26,4B | ~3,4B | 1M tokens | Apache 2.0 | Hugging Face (`netprojects/Inkling-2-Mini-LayerFit-MLX-3bit`) |

No se dispone de información sobre otros modelos de la misma categoría (MoE multimodal de ~26B con contexto de 1M) en la documentación proporcionada para establecer una comparativa más amplia.

## Limitaciones y advertencias

- **Tendencia a bucles de razonamiento**: el autor original advierte que el modelo puede pensar en exceso incluso con `reasoning_effort="none"` y quedarse atrapado en bucles largos de razonamiento. Es imprescindible fijar `max_tokens` en producción.
- **Sesgos**: no se dispone de información sobre sesgos conocidos en la documentación proporcionada.
- **Riesgo de alucinación**: no se aportan datos específicos; como todo modelo generativo, existe riesgo, especialmente en contextos largos o con imágenes ambiguas.
- **Idiomas**: no se especifican los idiomas soportados. No se puede garantizar un rendimiento óptimo en castellano sin evaluación previa.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y la atribución correspondiente.
- **Requisito de memoria**: esta build requiere 64 GB de memoria unificada o más en Mac para funcionar con prompts largos. En equipos de 16 GB solo es viable la build de 2 bits con ajustes del sistema.
- **Actualización de pesos**: el 21 de noviembre de 2026 se renombraron los tensores del gate de bucle para adaptarlos a mlx-vlm. Si se descargó la build antes de esa fecha, es necesario volver a descargarla.
- **Compatibilidad**: requiere mlx-vlm 0.8.1 o superior, o el fork `inkling2-mlx` v0.2.8 para funcionalidades específicas como DSpark y tool calling. PyTorch y torchvision solo se usan en CPU para el procesador de imágenes.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del fork MLX con soporte Inkling: https://github.com/internet-projects/inkling2-mlx
- Build de 4 bits recomendada: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build de 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Perfil del autor de las conversiones: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
