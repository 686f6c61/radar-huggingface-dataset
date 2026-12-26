# PGRG/Qwen3-8B-FinQA-AttnGp-FFNGr-step150

## Resumen

Qwen3-8B-FinQA-AttnGp-FFNGr-step150 es un modelo de analisis experimental publicado por el usuario PGRG que combina tensores de dos checkpoints derivados de Qwen/Qwen3-8B: las proyecciones de atencion (Q, K, V, O y normas Q/K) provienen de PGRG/Qwen3-8B-FinQA-Gp-step150 y las proyecciones FFN (gate, up y down) de PGRG/Qwen3-8B-FinQA-Gr-step150. El resto de parametros (embeddings, layer norms, LM head), el tokenizador y la configuracion se copian directamente de Qwen/Qwen3-8B.

El modelo no ha sido entrenado como una entidad separada: es un ensamblaje de tensores BF16 completos copiados de checkpoints publicos, creado especificamente para estudios de atribucion de modulos (module attribution studies). Su interes reside en permitir comparar el efecto de modularidades concretas (atencion frente a FFN) en el comportamiento de un modelo Qwen3-8B afinado en tareas FinQA.

Al estar construido sobre Qwen3-8B, hereda la arquitectura transformer densa de 8.190.735.360 parametros del modelo base, aunque no se publican datos especificos de contexto, idiomas ni cuantizaciones en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (derivada de Qwen3-8B; atencion y FFN ensamblados de checkpoints distintos) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parametros. La particularidad de este checkpoint es que los tensores de atencion (proyecciones Q, K, V y O, junto con las normas Q/K) se tomaron del checkpoint PGRG/Qwen3-8B-FinQA-Gp-step150 en la revision `53f45d655bd485df339ccc3d3926b7267f4229d1`, mientras que las proyecciones FFN (gate, up y down) se copiaron de PGRG/Qwen3-8B-FinQA-Gr-step150 en la revision `49dbc911821e3878ca258674559ccf9c12214eff`.

Todos los parametros restantes, incluidos embeddings, layer norms y LM head, asi como el tokenizador y la configuracion, provienen de Qwen/Qwen3-8B en la revision `b968826d9c46dd6066d109eabc6255188de91218`. El autor indica explicitamente que no se ha entrenado como modelo independiente, sino que se ha ensamblado para estudios de atribucion de modulos. No se dispone de informacion sobre datos de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en el marco de la arquitectura Qwen3-8B.
- Hereda las capacidades del modelo base subyacente, aunque el modelo card no detalla capacidades especificas verificadas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible de forma verificada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.
- Uso principal declarado: analisis experimental de atribucion de modulos (atencion frente a FFN).

## Casos de uso

- Estudios de atribucion de modulos: el modelo permite comparar, frente a checkpoints de referencia, en que medida las proyecciones de atencion o de FFN son responsables de capacidades concretas adquiridas tras el ajuste FinQA.
- Ablacion controlada en investigacion: serviria como variante experimental dentro de un conjunto de checkpoints para medir el impacto de sustituir bloques especificos de una red Qwen3-8B.
- Analisis de tasas de alucinacion por componente: al comparar respuestas con y sin el bloque FFN original, se puede estudiar si la alucinacion proviene principalmente de atencion o de FFN.
- Reproduccion de experimentos de interpretabilidad: el modelo documenta explicitamente las revisiones de los checkpoints fuente, lo que facilita la replicacion exacta del ensamblaje en entornos de investigacion.
- Generacion de texto en entornos de investigacion con licencia Apache 2.0: sirve como referencia textual controlada en estudios comparativos sin restricciones comerciales en la licencia.
- Benchmarking interno de variantes: util como linea base para evaluar futuras combinaciones de bloques de atencion y FFN sobre Qwen3-8B en tareas de QA financiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos (tamano del repo), por lo que se recomienda al menos 20-24 GB de VRAM para KV cache y overhead.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer con 24 GB o mas.
- Compatibilidad con GPU consumer: cabe en RTX 4090 (24 GB) en BF16 con poco margen; en cuantizacion de 8 bits o 4 bits no confirmada (no hay pesos cuantizados publicados en el repo), seria necesario generarla localmente.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y en general herramientas compatibles con safetensors de arquitectura Qwen3-8B.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PGRG/Qwen3-8B-FinQA-AttnGp-FFNGr-step150 | 8,19 mil M | No disponible | Apache 2.0 | Ensamblaje experimental para atribucion de modulos |
| PGRG/Qwen3-8B-FinQA-Gp-step150 | No disponible | No disponible | No disponible | Fuente de las proyecciones de atencion |
| PGRG/Qwen3-8B-FinQA-Gr-step150 | No disponible | No disponible | No disponible | Fuente de las proyecciones FFN |
| Qwen/Qwen3-8B | 8,19 mil M | No disponible en la informacion | Apache 2.0 | Modelo base original |

## Limitaciones y advertencias

- No es un modelo entrenado de forma autonoma: es un ensamblaje artificial de tensores y su comportamiento puede no ser coherente en todas las tareas.
- No se han publicado evaluaciones de calidad, tasas de alucinacion ni sesgos conocidos.
- No se documentan idiomas soportados ni longitud de contexto especifica; deben verificarse antes de usar en produccion.
- El modelo esta orientado a investigacion (module attribution studies); su uso en produccion no esta recomendado sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no garantiza el rendimiento del modelo ensamblado.
- El numero de descargas y likes es 0, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-AttnGp-FFNGr-step150
- Checkpoint fuente de atencion: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gp-step150/tree/53f45d655bd485df339ccc3d3926b7267f4229d1
- Checkpoint fuente FFN: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gr-step150/tree/49dbc911821e3878ca258674559ccf9c12214eff
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
