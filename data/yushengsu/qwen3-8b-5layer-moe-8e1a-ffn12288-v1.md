# yushengsu/Qwen3-8B-5layer-MoE-8E1A-FFN12288-v1

## Resumen

Qwen3-8B-5layer-MoE-8E1A-FFN12288-v1 es un modelo borrador (draft model) para decodificacion especulativa sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla el usuario yushengsu y se ha entrenado con SpecForge, la infraestructura de entrenamiento de modelos especulativos del ecosistema DSpark. Su funcion no es generar respuestas finales, sino proponer tokens candidatos que el modelo objetivo verifica en paralelo, de modo que se acelera la inferencia sin alterar la distribucion de salida del modelo grande.

La arquitectura es un transformer compacto de 5 capas que sustituye cada FFN densa por una capa MoE con 8 expertos de anchura 12288 y enrutamiento top-1, sin experto compartido. El resultado son 6,41 mil millones de parametros totales y 1,13 mil millones activos por token, con un coste de FLOPs equivalente a una sola FFN densa del borrador. Incluye atencion con 32 cabezas de consulta y 8 de clave/valor de dimension 128 con normalizacion q/k, un proyector de caracteristicas de 20480 a 4096 sobre las capas 1, 9, 17, 25 y 33 del modelo objetivo, una cabeza de Markov de rango 256 y un tamano de bloque de 16.

Es relevante porque la decodificacion especulativa es una de las tecnicas mas extendidas para reducir la latencia de inferencia en produccion, y este checkpoint ejemplifica el enfoque de borradores con arquitectura MoE de bajo coste activo. No obstante, el propio autor indica que el entrenamiento esta en curso (una epoca) y que el checkpoint definitivo aparecera bajo el directorio `1ep/` al finalizar, por lo que debe considerarse un artefacto en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas con FFN tipo MoE (8 expertos, top-1, sin experto compartido); atencion 32 q / 8 KV heads x 128 con q/k norm; proyector 20480->4096 sobre capas 1/9/17/25/33; cabeza de Markov de rango 256 |
| Parametros totales | 6,41 mil millones |
| Parametros activos | 1,13 mil millones |
| Longitud de contexto | 8192 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (config.json + model.safetensors + tokenizer) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa disenado para predecir varios tokens por paso y ser verificado por Qwen3-8B. Consta de 5 capas con atencion multi-cabeza de 32 cabezas de consulta y 8 de clave/valor de dimension 128, con normalizacion aplicada a q y k. Cada FFN se ha reemplazado por una capa MoE de 8 expertos de anchura 12288 con enrutamiento top-1 y sin experto compartido, lo que mantiene el coste computacional en el de una FFN densa (1x FLOPs) mientras multiplica la capacidad total. Ademas, incorpora un proyector que combina caracteristicas de las capas 1, 9, 17, 25 y 33 del modelo objetivo (20480 a 4096 dimensiones), una cabeza de Markov de rango 256 para modelar dependencias entre tokens propuestos y un tamano de bloque de 16.

El entrenamiento, aun en curso y limitado a una epoca, usa prompts regenerados de "perfectblend" con temperatura 0 y sin modo de razonamiento (no-think), contexto de 8192 tokens, plantilla de Qwen3-instruct sin prompt de sistema, tasa de aprendizaje 6e-4 con decaimiento coseno y 4 % de warm-up, 132 muestras por paso de optimizador y 10 764 pasos por epoca. Se ha ejecutado con Liger RMSNorm sobre dos nodos GB300 de 4 GPUs cada uno, usando servidores de captura sglang 0.5.18 y el entrenador SpecForge DSpark.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3-8B, con bloques de hasta 16 tokens propuestos por paso.
- Aprovechamiento de caracteristicas intermedias del modelo objetivo mediante el proyector multi-capa, lo que mejora la tasa de aceptacion frente a borradores independientes.
- Modelado de dependencias entre tokens propuestos gracias a la cabeza de Markov de rango 256.
- Capacidad multilingue: no disponible (no se documenta en la model card).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible como capacidad propia; hereda el comportamiento del modelo objetivo al que asiste.
- Modo de pensamiento: el borrador se ha entrenado con prompts sin etiquetas think (no-think), por lo que su alineacion con el modo de razonamiento de Qwen3 no esta garantizada.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegado junto a Qwen3-8B en un servidor compatible con decodificacion especulativa (por ejemplo, sglang o vLLM), el borrador propone bloques de 16 tokens que el modelo objetivo verifica, reduciendo la latencia por token en cargas interactivas.
- Servicio de chat de baja latencia: al tener solo 1,13 mil millones de parametros activos, el coste por paso de borrador es bajo, lo que permite mantener tiempos de primera respuesta ajustados en conversaciones multi-turno con contexto de hasta 8192 tokens.
- Generacion de codigo asistida en IDE: la decodificacion especulativa acelera la salida de Qwen3-8B en tareas de autocompletado y generacion de funciones, donde la distribucion de tokens es relativamente predecible y la tasa de aceptacion del borrador suele ser alta.
- Procesamiento por lotes de documentos: en pipelines de resumen o extraccion de informacion con Qwen3-8B, el borrador reduce el coste computacional por token generado, mejorando el throughput en GPUs de gama alta.
- Investigacion en decodificacion especulativa: el checkpoint sirve como referencia reproducible de un borrador MoE entrenado con SpecForge/DSpark, util para comparar estrategias de enrutamiento, proyectores multi-capa y cabezas de Markov.
- Despliegue en entornos con restricciones de VRAM: al ser un modelo pequeno en almacenamiento (12,8 GB en safetensors), puede coubicarse con el modelo objetivo en nodos con memoria limitada, siempre que el motor de inferencia soporte borradores separados.
- Evaluacion de tasas de aceptacion: util para medir empiricamente la longitud media aceptada por paso en distintos dominios y ajustar el tamano de bloque o el numero de tokens especulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 13 GB en precision de 16 bits para el borrador (12,8 GB de pesos), mas la memoria del modelo objetivo Qwen3-8B (unos 16 GB en bf16) si se coubica en el mismo dispositivo.
- GPU recomendadas: el entrenamiento se realizo en nodos GB300; para inferencia se recomienda A100 80 GB, H100 o GPUs con al menos 24 GB si se separa el borrador del modelo objetivo.
- Cabe en GPU de consumo: si, el borrador por si solo cabe en tarjetas de 16 GB o superiores (RTX 4080, RTX 4090, RTX 5090); el modelo objetivo completo requiere 24 GB o mas en bf16.
- Opciones de despliegue: sglang (usado en el entrenamiento con la version 0.5.18) y motores que soporten decodificacion especulativa con borradores separados; compatibilidad con vLLM, llama.cpp u Ollama no disponible.
- Latencia y throughput estimados: no disponible; dependen de la tasa de aceptacion del borrador y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-5layer-MoE-8E1A-FFN12288-v1 | 6,41 B totales / 1,13 B activos | 8192 | Borrador especulativo MoE | Apache 2.0 | Hugging Face (yushengsu) |
| Qwen/Qwen3-8B | 8,2 B | 32 768 (nativo, ampliable) | Modelo denso generativo | Apache 2.0 | Hugging Face (Qwen) |
| Borradores EAGLE-3 para Qwen3-8B | no disponible | no disponible | Borrador especulativo denso | no disponible | Ecosistema EAGLE / SpecForge |
| Borradores Medusa para modelos de 7-8 B | no disponible | no disponible | Cabezas especulativas | no disponible | Repositorios de investigacion |

La comparacion directa con otros borradores resulta limitada porque no se han publicado tasas de aceptacion ni aceleraciones medidas para este checkpoint. Frente a Qwen3-8B, la diferencia clave es funcional: este modelo no responde por si mismo, sino que asiste al modelo denso en la generacion.

## Limitaciones y advertencias

- Entrenamiento incompleto: el autor indica que solo se ha completado una epoca y que el checkpoint definitivo aparecera en el directorio `1ep/`; el estado actual puede no ser representativo del rendimiento final.
- No es un modelo generativo autonomo: no debe usarse para responder directamente a usuarios, ya que su salida son tokens candidatos sujetos a verificacion.
- Alineacion con el modo de razonamiento: el borrador se entreno con prompts sin etiquetas think, por lo que su eficacia con el modo de pensamiento de Qwen3 puede degradarse.
- Idiomas: no se documenta la cobertura linguistica; la tasa de aceptacion puede variar notablemente entre idiomas.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero una baja tasa de aceptacion reduce la aceleracion y puede hacer que la decodificacion especulativa sea contraproducente frente a la generacion estandar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene su propia licencia que debe respetarse al desplegar el conjunto.
- Compatibilidad de motores: el soporte de decodificacion especulativa con borradores MoE y proyector multi-capa depende del motor de inferencia; no se garantiza en todas las implementaciones.
- Madurez: con cero descargas y cero likes en el momento de la ficha, no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yushengsu/Qwen3-8B-5layer-MoE-8E1A-FFN12288-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo de entrenamiento (PR de SpecForge): https://github.com/yushengsu-thu/SpecForge/pull/23
- Repositorio SpecForge: https://github.com/yushengsu-thu/SpecForge
