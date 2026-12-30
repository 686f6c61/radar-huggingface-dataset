# xfxcwynlc/hybrid-3b-9b-checkpoints

## Resumen

`hybrid-3b-9b-checkpoints` es un repositorio de checkpoints de entrenamiento en formato Megatron distributed checkpoint, no un modelo listo para inferencia directa. Lo publica el usuario `xfxcwynlc` y corresponde a cinco ejecuciones de entrenamiento de un modelo de aproximadamente 3B parámetros denominado "hybrid" (con variantes GDN-2 y DeltaFrac), organizadas por etapa de longitud de contexto (4K y 32K) y paso de optimización. El tamaño del repositorio es de 45,5 GB.

Su relevancia es acotada y de carácter experimental: los checkpoints incluyen estado de entrenamiento completo, incluidos tensores de optimizador, y se distribuyen como shards `.distcp` junto con ficheros `metadata.json`, `common.pt` y el fichero oculto `.metadata`. No está pensado para uso en producción ni para inferencia con runtimes convencionales como vLLM o llama.cpp, sino para reanudar o analizar entrenamiento con la librería Megatron-LM y una configuración de modelo compatible.

La información pública disponible es muy limitada: el repositorio no declara licencia, idiomas ni especificaciones de arquitectura o de los datos de entrenamiento, y el propio autor indica que las subidas están en curso y que varias rutas figuran como "Pending".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura del repositorio sugiere un modelo híbrido con variantes GDN-2 y DeltaFrac; no se detalla) |
| Parametros totales | aproximadamente 3B (según el nombre "3b" del repositorio y de las etapas) |
| Parametros activos | no disponible |
| Longitud de contexto | 4K y 32K (según las etapas publicadas: 4K · 48.000, 4K · 60.000 y 32K · 12.000) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Megatron distributed checkpoint: shards `.distcp` (16 shards en los directorios 4K C2; 32 shards en el resto), `metadata.json`, `common.pt` y `.metadata` |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna más allá de lo que sugiere la nomenclatura del repositorio: modelo "hybrid" de aproximadamente 3B parámetros, con ejecuciones experimentales denominadas "Original GDN-2", "Preconditioned GDN-2", "DeltaFrac B1 Champ Fast", "DeltaFrac C2 TMW Sphere" y "DeltaFrac W7". El entrenamiento se realiza con Megatron-LM y se organiza en etapas de longitud de contexto: los experimentos publicados incluyen checkpoints del paso 48.000 y 60.000 en la etapa de 4K, y del paso 12.000 en la etapa de 32K. Los números de paso son locales a cada etapa.

Los archivos contienen estado de entrenamiento completo (optimizador incluido), lo que habla de un proyecto de investigación en fase de experimentación más que de una release de pesos inferibles. No se informa del número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. El autor advierte que las subidas están en curso y que algunas rutas marcadas como "Pending" todavía no están disponibles; un guion indica que un checkpoint queda fuera de esta coleccion.

## Capacidades

- El repositorio no distribuye un modelo listo para inferencia general: contiene checkpoints de entrenamiento nativos de Megatron-LM.
- Con una configuración de modelo de Megatron compatible, estos checkpoints permiten reanudar o inspeccionar el entrenamiento en las etapas de contexto 4K y 32K.
- Uso orientado a investigación en diferencias entre variantes de arquitectura (GDN-2 original frente a GDN-2 precondicionado, y variantes DeltaFrac).
- Generación de texto: la pipeline declarada es `text-generation`, aunque no hay pesos convertidos a formatos estándar (safetensors/GGUF) ni documentación de calidad de generación.
- Tool calling, agentes, capacidades multilingües, visión o audio: no disponible.
- Descarga recomendada por el autor: descargar el directorio de paso completo, incluidos el fichero oculto `.metadata`, `metadata.json`, `common.pt` y todos los shards `.distcp`, y volver a crear los ficheros de lanzador o receta necesarios en la raíz local del checkpoint.

## Casos de uso

- Reanudación de entrenamiento con Megatron-LM: descargar el directorio de paso (por ejemplo `3b-gdn2-original/4k/iter_0048000`) y cargarlo con una configuración de modelo compatible y el loader de checkpoints distribuidos de Megatron para continuar el entrenamiento desde ese paso.
- Estudio comparativo de arquitecturas híbridas: comparar "Original GDN-2" con "Preconditioned GDN-2" y las variantes DeltaFrac a pasos equivalentes (48.000 y 60.000 en 4K) para analizar el efecto del precondicionamiento en la pérdida o en métricas de desarrollo.
- Evaluación de la extensión a contexto largo: usar los checkpoints de la etapa 32K (paso 12.000) para estudiar el comportamiento del modelo al ampliar la ventana de 4K a 32K.
- Análisis de estado del optimizador: los archivos incluyen tensores de optimizador, lo que permite investigar la evolución de estados de Adam/Muon o similares y reproducir trayectorias de entrenamiento a partir de los pasos intermedios.
- Reproducción de resultados de investigación: dado que los pasos se numeran de forma local a cada etapa, los checkpoints sirven para reproducir experimentos de ablación en un entorno de entrenamiento distribuido con Megatron.
- Integración en pipelines de experimentación internos: como el repositorio no ofrece pesos inferibles en safetensors ni GGUF, su uso práctico se limita a entornos de entrenamiento y no a despliegues de producción con vLLM, TGI, llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para ejecución en runtimes estándar; al tratarse de checkpoints de entrenamiento de aproximadamente 3B parámetros, un estado de entrenamiento completo (pesos + optimizador) ocupa varias veces el tamaño de los pesos, coherente con los 45,5 GB del repositorio.
- GPU recomendadas: no disponible de forma oficial; el entrenamiento distribuido con Megatron-LM requiere típicamente GPUs de datacenter (A100, H100) con conectividad NVLink/InfiniBand y paralelismo tensor/datos configurado según la receta usada.
- Comportamiento en GPU de consumo: no disponible. La carga y reanudación de un checkpoint de entrenamiento de ~3B con estado de optimizador probablemente exceda la VRAM de una RTX 4090 aislada, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: Megatron-LM con el checkpoint loader distribuido. No consta soporte de vLLM, llama.cpp, Ollama ni TGI para estos archivos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| xfxcwynlc/hybrid-3b-9b-checkpoints | ~3B | 4K / 32K | no disponible | Megatron distributed checkpoint | público, en curso de subida |
| Modelos estándar de ~3B de la comunidad (por ejemplo Llama-3.2-3B o Qwen2.5-3B) | ~3B | 8K–128K según modelo | open weights (licencias específicas) | safetensors, GGUF | ampliamente disponible |
| Checkpoints experimentales de laboratorios de investigación (GDN-2 / DeltaFrac) | no disponible | no disponible | no disponible | Megatron | no disponible en fuentes públicas generales |

No hay en la información proporcionada un modelo comparable directo en el mismo estado (checkpoints brutos de entrenamiento con estado de optimizador en formato Megatron).

## Limitaciones y advertencias

- No es un modelo inferible: los archivos incluyen estado de entrenamiento (optimizador) y exigen Megatron-LM y una configuración de modelo compatible; sin ella no se pueden cargar.
- Licencia no declarada: no se especifica condición alguna de uso comercial, atribución ni redistribución. No se debería utilizar en producción sin aclaración previa del autor.
- Idiomas no declarados: no hay información sobre cobertura lingüística.
- Publicación incompleta: la model card indica que las subidas están en curso y que varias rutas aparecen como "Pending"; a fecha de la información disponible solo figura un enlace de checkpoint operativo (`3b-gdn2-original/4k/iter_0048000`). Un guion significa que el checkpoint queda fuera de esta colección.
- Sin benchmarks: no hay ningún dato de rendimiento que permita evaluar la calidad del modelo entrenado.
- Riesgo de seguridad en la carga: el autor recomienda cargar checkpoints solo de fuentes de confianza; además, la carga de ficheros `.distcp` con dimensión 16/32 shards requiere verificar la integridad y coherencia de los metadatos.
- Sin repositorio asociado: no se menciona código de entrenamiento, receta de datos ni paper, lo que limita la reproducibilidad externa.
- Posible ausencia de pesos convertidos: no se ofrecen versiones en safetensors ni GGUF, por lo que no hay camino documentado hacia despliegue de producción.
- Fecha de creación y actualización reciente (2026-12-30) y cero descargas o likes: proyecto sin validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xfxcwynlc/hybrid-3b-9b-checkpoints
- Checkpoint publicado (Original GDN-2, 4K, iteración 48.000): https://huggingface.co/xfxcwynlc/hybrid-3b-9b-checkpoints/tree/main/3b-gdn2-original/4k/iter_0048000
- Árbol completo del repositorio: https://huggingface.co/xfxcwynlc/hybrid-3b-9b-checkpoints/tree/main
- Megatron-LM (librería indicada en la model card): https://github.com/NVIDIA/Megatron-LM
- Documentación de checkpoints distribuidos de Megatron-LM: no disponible en la información proporcionada
