# philipjohnbasile/ornith-ai-Ornith-1.5-35B-A3B-V2-MTPLX

## Resumen

Ornith-ai-Ornith-1.5-35B-A3B-V2-MTPLX es un artefacto de cuantización publicado por Wisp Science Lab (usuario `philipjohnbasile`) a partir del modelo `ornith-ai/Ornith-1.5-35B-A3B` de Ornith AI. No se trata de un modelo entrenado desde cero, sino de una conversión al runtime MTPLX/MLX pensada para ejecución local en Apple Silicon, con pesos cuantizados en 4 bits y un sidecar de predicción multi-token (MTP) en BF16.

El modelo subyacente es un transformer MoE de arquitectura Qwen3.5 con generación condicional multimodal (image-text-to-text), 35.107.180.016 parámetros totales según los metadatos del índice de safetensors y aproximadamente 3.000 millones de parámetros activos por token. El contexto configurado en `config.json` es de 262.144 tokens, aunque el autor advierte que ni la visión ni el contexto largo han sido cualificados de forma independiente.

Su relevancia es doble: por un lado, permite experimentar con un MoE de 35B en hardware de Apple Silicon gracias a la carga de pesos de aproximadamente 22,09 GB; por otro, incorpora decodificación especulativa nativa mediante MTP, con profundidad máxima D3 y D1 seleccionada por defecto en el manifiesto. Es un artefacto de investigación y ablación, no un checkpoint listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE de generación condicional; arco de runtime MTPLX `qwen3-next-mtp` |
| Parametros totales | 35.107.180.016 (incluye visión, excluye el sidecar MTP) |
| Parametros activos | Aproximadamente 3B por token (según la model card upstream) |
| Longitud de contexto | 262.144 tokens (configurado en `config.json`) |
| Tipos de cuantizacion | 4-bit afín con group size 64; overrides a 8-bit en router y gates de expertos compartidos; sidecar MTP en BF16 |
| Idiomas soportados | Inglés (etiqueta `en` en la model card); no disponible información adicional |
| Licencia | No disponible; la model card documenta metadatos de licencia contradictorios |
| Formato de pesos | Safetensors empaquetados para MLX (shards del cuerpo, `model-vision.safetensors`, `mtp.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen3.5, con generación condicional que admite entradas de imagen y texto. El artefacto conserva tres componentes separados: el cuerpo del modelo de lenguaje en shards cuantizados (19,51 GB), los pesos de visión en `model-vision.safetensors` con 333 tensores (0,89 GB) y un sidecar MTP de 1,69 GB que contiene una capa transformer de predicción multi-token con los 785 tensores en BF16. La cuantización es afín de 4 bits con grupo de 64, con excepciones a 8 bits en el router y en los gates de expertos compartidos para preservar la estabilidad del enrutamiento.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card remite a la ficha upstream para esos datos. La innovación técnica destacable de este artefacto es la integración de MTP como mecanismo de decodificación especulativa dentro del runtime MTPLX, con profundidad de especulación configurable (máximo D3, D1 seleccionado) y un perfil de ejecución recomendado denominado `sustained`. El manifiesto `mtplx_runtime.json` registra la revisión upstream fijada (`e4dfb35a93d4b6822a811a7676f3488514abe7e2`), los ajustes de conversión y una huella del artefacto que el autor no ha recalculado de forma independiente.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat multimodal incluida.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con pesos de visión preservados.
- Razonamiento multi-paso y decodificación especulativa mediante predicción multi-token (MTP), con profundidad ajustable.
- Contexto largo de hasta 262.144 tokens a nivel de configuración.
- Ejecución local en Apple Silicon a través de MTPLX, con perfiles de ejecución predefinidos.
- Capacidades de código, matemáticas y function calling: no disponibles en la información proporcionada.
- Soporte multilingüe: limitado al inglés según la etiqueta de idioma; no disponible información sobre otros idiomas.

## Casos de uso

- Experimentación local en Apple Silicon: el artefacto está diseñado para ejecutarse con MTPLX en Macs con memoria unificada suficiente, permitiendo probar un MoE de 35B sin GPU dedicada. El payload de 22,09 GB encaja en configuraciones de 32 GB o superiores dejando margen para el runtime y la caché KV.
- Investigación en decodificación especulativa: la presencia de un sidecar MTP en BF16 con profundidades D1 a D3 permite medir la ganancia de throughput frente a decodificación autoregresiva estándar y comparar perfiles (`sustained` frente a otros).
- Análisis de documentos largos: con 262.144 tokens configurados, es adecuado para resumir o extraer información de contratos, informes técnicos o expedientes extensos, siempre que se valide empíricamente la calidad en esa longitud.
- Prototipado de asistentes multimodales: la plantilla de chat multimodal y los pesos de visión permiten construir demos de descripción de imágenes, respuesta a preguntas visuales o extracción de datos de capturas y diagramas.
- Evaluación comparativa de cuantizaciones: al ser un artefacto de ablación, sirve para contrastar la pérdida de calidad de la mezcla 4-bit/8-bit frente al modelo upstream en BF16 en tareas de razonamiento y generación.
- Docencia y formación técnica: permite ilustrar en un equipo pequeño cómo funcionan MoE, cuantización afín por grupos y decodificación especulativa sobre un modelo real de 35B sin infraestructura de datacenter.
- Generación de texto conversacional en local: para flujos de chat con requisitos de privacidad donde los datos no pueden salir del dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la auditoría del artefacto no ejecutó comparaciones de calidad, carga, generación ni visión de forma independiente, y remite a la ficha del modelo upstream para los resultados de evaluación originales.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 22,09 GB solo de pesos (19,51 GB cuerpo + 0,89 GB visión + 1,69 GB MTP). Debe añadirse espacio para el runtime MTPLX, el sistema operativo y la caché KV, que crece con la longitud de contexto.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada. No se documenta soporte para GPU NVIDIA ni ROCm.
- Cabe en GPU de consumo: no aplica en el sentido habitual, al ser un artefacto MLX; en Apple Silicon requiere configuraciones de 32 GB o más para operar con holgura.
- Opciones de despliegue: MTPLX (runtime específico, versión de manifiesto 2.9.0; CLI validada en dry-run con 2.8.0/2.8.1). Compatibilidad con Transformers, vLLM o SGLang no está establecida.
- Latencia y throughput: no medidos en la auditoría de la model card. El beneficio de MTP depende de la profundidad seleccionada y del perfil; se recomienda re-perfilar en el hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ornith-ai-Ornith-1.5-35B-A3B-V2-MTPLX | 35,1B | ~3B | 262.144 | Safetensors MLX 4/8-bit + MTP BF16 | No disponible | Hugging Face, 173 descargas |
| ornith-ai/Ornith-1.5-35B-A3B (upstream) | 35,1B | ~3B | No disponible en esta ficha | Safetensors BF16 | No disponible | Hugging Face |
| Alternativas MoE de ~30-40B con ~3B activos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada; la comparación se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- La licencia no está disponible y la propia model card señala metadatos de licencia contradictorios: es imprescindible revisar la atribución y las condiciones antes de cualquier uso comercial.
- El artefacto es específico del runtime MTPLX/MLX; no es un checkpoint intercambiable con Transformers, vLLM o SGLang, lo que limita su portabilidad a otros stacks.
- La visión y el contexto de 262.144 tokens están presentes y configurados, pero no han sido cualificados de forma independiente por el autor de la conversión.
- No se han medido el pico de memoria en ejecución ni una configuración mínima viable; los 22,09 GB son solo el payload de pesos.
- La auditoría de la model card no reprodujo la conversión ni recalculó la huella del artefacto, por lo que la trazabilidad respecto al upstream depende de la documentación del autor.
- El modelo solo declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables por herencia del modelo base y agravados potencialmente por la cuantización de 4 bits.
- El recuento histórico de elementos empaquetados (5.865.901.936) no debe interpretarse como número de parámetros lógicos; los metadatos del índice reportan 35.107.180.016.
- Uso previsto como artefacto de experimentación y ablación, no como servicio en producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/ornith-ai-Ornith-1.5-35B-A3B-V2-MTPLX
- Modelo upstream: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Revisión upstream fijada: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/tree/e4dfb35a93d4b6822a811a7676f3488514abe7e2
- Laboratorio: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
- Guía de IA local (Space): https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Perfil del autor: https://huggingface.co/philipjohnbasile
- Herramienta MTPLX: https://github.com/youssofal/MTPLX
