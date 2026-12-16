# SuperLogic/Qwen4-35B-A3B-abliterated-Dflash2-GGUF

## Resumen

SuperLogic/Qwen4-35B-A3B-abliterated-Dflash2-GGUF es un empaquetado de integración para motor de inferencia del modelo abliterado Qwen4-35B-A3B de SC117 (a su vez derivado de la familia Qwen4 de Alibaba). No añade pesos nuevos ni modifica el modelo: redistribuye el mismo archivo IQ3_XXS abliterado en una disposición "trunk-40" que el motor Flash2 carga de forma nativa, junto con un cabezal borrador (drafter) para decodificación especulativa DFlash2.

El modelo subyacente es un transformer MoE (mixture of experts) de 35.037.607.040 parámetros totales con aproximadamente 3B activos por token (denominación A3B), cuantizado a IQ3_XXS con calibración imatrix y con una ventana de contexto habilitada de 262K tokens en este build. Su relevancia radica en demostrar que la aceleración por decodificación especulativa con coincidencia de sufijos es agnóstica al modelo: el mismo pipeline que acelera otros modelos funciona sobre un build abliterado sin cambios en los pesos.

El autor reporta velocidades de ~110 tok/s en chat y ~200 tok/s en edición de código sobre una RTX 4060 Laptop de 8 GB, pero únicamente con el motor Flash2 y un conjunto específico de flags; en llama.cpp, Ollama u otros runtimes GGUF genéricos se obtiene velocidad ordinaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); detalles internos no disponibles |
| Parámetros totales | 35.037.607.040 |
| Parámetros activos | ~3B (denominación A3B; cifra exacta no disponible) |
| Longitud de contexto | 262K tokens (habilitada en este build) |
| Tipos de cuantización | IQ3_XXS (pesos principales), IQ4_NL (tabla PLE / n-gram), q4_0 (cabezal drafter DFlash2), BF16 (proyector de visión) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (trunk-40 para Flash2; shards estándar en `standard/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y ~3B activos por token. El build redistribuido por SuperLogic no modifica los pesos: reparte el archivo IQ3_XXS abliterado de SC117 en una disposición trunk-40 que el motor Flash2 lee de forma nativa, añade un pack de motor (índice, tensores densos, tokenizador y plantilla de chat), un cabezal borrador DFlash2 cuantizado a q4_0 y un perfil de enrutamiento de expertos (40x256) para la caché por capas.

La innovación técnica destacable es la integración de decodificación especulativa DFlash2 con coincidencia de sufijos de 24 gramos, ventana de verificación de 16 tokens, búsqueda amplia (`--lookup-max-t 16 --lookup-sizes 4,8,12,16`), K/V en fp16 con 4096 celdas residentes, slots de expertos por capa y todos los expertos en RAM (`--ram-experts-gb 12`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. El proceso de abliteración (reducción de alineamiento de seguridad) fue realizado por SC117, no por SuperLogic.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y modo de razonamiento (etiquetas think según los tags del repositorio).
- Edición de código con aceleración específica reportada (~200 tok/s con el motor Flash2).
- Capacidad de visión mediante el proyector `mmproj-BF16.gguf` heredado del modelo base.
- Compatibilidad con endpoints estilo OpenAI (`/v1`) a través del servidor del motor Flash2.
- Comportamiento "uncensored": el modelo abliterado cumple con solicitudes que el Qwen4 original rechazaría.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación de interpretabilidad y mecanismos de rechazo: el build abliterado permite estudiar cómo se comporta un modelo sin alineamiento de seguridad, comparándolo con el Qwen4-35B-A3B original en tareas controladas de elicitación de respuestas.
- Red teaming y evaluación de robustez: sirve para generar ataques y prompts adversarios que prueben la eficacia de filtros y moderadores propios antes de desplegarlos en producción.
- Edición de código asistida de baja latencia en portátiles: con el motor Flash2 y una GPU de 8 GB, el modo de edición copy-paste alcanza ~200 tok/s, adecuado para asistentes de refactorización interactivos en máquinas con recursos limitados.
- Chat local en GPU de consumo: ~110 tok/s en RTX 4060 Laptop con 8 GB de VRAM y 32 GB de RAM recomendados permiten un asistente conversacional fluido sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 262K tokens habilitada en este build permite resumir o analizar contratos, informes o bases de código extensas en una sola pasada.
- Análisis de imágenes con texto: el proyector de visión BF16 permite describir o extraer información de capturas y diagramas en flujos locales.
- Demostración de decodificación especulativa agnóstica al modelo: el repositorio sirve como caso de referencia para integrar DFlash2 sobre builds cuantizados y abliterados sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor únicamente reporta métricas de velocidad medidas con el motor Flash2 en una RTX 4060 Laptop (8 GB, sm_89):

| Métrica | Valor |
|---|---|
| Velocidad en chat / prosa | ~110 tok/s |
| Velocidad en edición de código (copy-paste) | ~200 tok/s |
| Contexto habilitado | 262K tokens |
| Runtime | Flash2 engine con flags específicos |

Estas cifras corresponden al envelope del motor y no se re-benchmarkearon por cuantización; en runtimes GGUF genéricos la velocidad es ordinaria.

## Requisitos de hardware

- VRAM: 8 GB o más en GPU NVIDIA (sm_89+ probado); el arranque inicial llena la caché de expertos usando ~3 GiB de VRAM durante unos minutos.
- RAM: 32 GB recomendados (los expertos se cargan en RAM con `--ram-experts-gb 12`).
- Disco: ~30 GB para el repositorio completo (tamaño del repo: 27,7 GB).
- GPU recomendadas: RTX 4060 Laptop (8 GB) verificada por el autor; cualquier NVIDIA con 8 GB o más y sm_89+ debería funcionar con el motor Flash2.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con el motor Flash2; en runtimes genéricos el requisito de VRAM depende de la cuantización IQ3_XXS y del offload de expertos.
- Opciones de despliegue: motor Flash2 (repositorio GitHub del autor, servidor con API `/v1` en el puerto 18080); los shards de `standard/` funcionan en llama.cpp, Ollama, LM Studio, Unsloth, Strata o cualquier runtime compatible con Qwen4, pero sin la aceleración reportada.
- Latencia y throughput: ~110 tok/s en chat y ~200 tok/s en edición de código con Flash2; en runtimes genéricos no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Dflash2-GGUF (este) | 35B totales, ~3B activos (MoE) | 262K | Apache 2.0 | GGUF + motor Flash2 | Build abliterado con decodificación especulativa DFlash2 |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | GGUF estándar | Modelo base de este build; mismos pesos abliterados sin integración de motor |
| Qwen4-35B-A3B original | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Pesos originales | Modelo con alineamiento de seguridad intacto; rechaza solicitudes dañinas |

No se dispone de datos de rendimiento comparativo en benchmarks entre estas variantes.

## Limitaciones y advertencias

- Los pesos están abliterados: el alineamiento de seguridad está sustancialmente reducido y el modelo cumplirá con muchas solicitudes dañinas, poco éticas, ofensivas o ilegales que el Qwen4 original rechazaría.
- Riesgo elevado de alucinación y de contenido inapropiado; es obligatorio añadir capas propias de seguridad, moderación y prevención de abuso antes de cualquier despliegue.
- Uso declarado estrictamente para investigación legítima: interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo, red teaming y evaluación de robustez.
- Las velocidades de ~110 y ~200 tok/s solo se obtienen con el motor Flash2 y flags específicos; en llama.cpp, Ollama o LM Studio la velocidad es ordinaria.
- Los archivos de la raíz (trunk40, packs/, dflash2/, expert-profile) no son intercambiables con los shards de `standard/`; mezclarlos provoca fallos de carga.
- El soporte de idiomas se limita a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 se hereda del modelo base; el uso debe cumplirla y respetar la legislación aplicable.
- Los uploaders no aceptan responsabilidad por el mal uso y los pesos pertenecen a SC117 y al equipo Qwen.
- El arranque inicial requiere varios minutos y ~3 GiB de VRAM para llenar la caché de expertos.
- No hay información sobre sesgos específicos, calidad en tareas de razonamiento o matemáticas, ni sobre el proceso de entrenamiento del modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-abliterated-Dflash2-GGUF
- Modelo base (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Motor Flash2: https://github.com/zgsndzq/qwen4-35b-flash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
