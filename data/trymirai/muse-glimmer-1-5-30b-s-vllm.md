# trymirai/Muse-Glimmer-1.5-30B-S-vllm

## Resumen

Muse-Glimmer-1.5-30B-S-vllm es una cuantización del modelo de texto Muse-Glimmer-1.5-30B (meta-models) realizada por Mirai (trymirai) para su despliegue en vLLM sobre GPUs NVIDIA. Los pesos se almacenan empaquetados tanto en el repositorio como en la memoria de la GPU, incluidos el embedding y la cabeza de salida, y se ejecutan mediante un plugin de vLLM incluido en el propio repositorio.

La variante "S" reduce el peso de los pesos a 8,7 GB (8,4 GiB en GPU), una cifra muy inferior a la de un modelo de 30.000 millones de parámetros en BF16, con una tasa de acuerdo en top-1 frente a BF16 del 93,2% y una métrica de divergencia RomaKL de 0,0546 sobre 20 conversaciones. Es relevante porque permite servir un modelo de 30B con ventana de contexto de hasta 262.144 tokens en una única GPU, a un rendimiento de 91 tokens/s para un usuario y 1.190 tokens/s para 16 usuarios en una NVIDIA B200.

El repositorio es solo de texto: el codificador de visión del modelo original no está incluido y, por tanto, esta variante no admite entrada de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de texto `muse_glimmer_text`) con cuantización empaquetada por Mirai |
| Parametros totales | 2.963.276.560 según metadatos del Hub; la model card lo presenta como cuantización de un modelo de 30B denotado Muse-Glimmer-1.5-30B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (`--max-model-len 262144` en la configuración recomendada) |
| Tipos de cuantizacion | Cuantización propietaria "Mirai S" (pesos empaquetados en GPU); no se detalla el esquema numérico |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con política de uso original (USAGE_POLICY.md) |
| Formato de pesos | safetensors empaquetados, cargados con el plugin `mirai_trellis` 0.2.0 sobre vLLM 0.34.0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base Muse-Glimmer-1.5-30B, más allá de identificarlo como un modelo multimodal del que aquí solo se conserva la parte de texto (`muse_glimmer_text`). Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO.

La innovación destacable de esta variante es el método de cuantización de Mirai: los pesos se mantienen empaquetados en memoria de GPU, incluidos el embedding y la cabeza de salida, y se ejecutan con kernels del plugin `mirai_trellis`, que compila sus kernels al arrancar el servidor vLLM sin necesidad de toolchain CUDA en el proceso de instalación. Según la model card, el modelo original dispone de un modelo borrador (`Muse-Glimmer-1.5-30B-assistant`) compatible con decodificación especulativa (`dflash`, con 7 tokens especulativos configurados), lo que incrementa el rendimiento a un usuario de 89 a 238 tokens/s en una B200.

## Capacidades

- Generación de texto y conversación multi-turno con hasta 262.144 tokens de contexto.
- Razonamiento con separación de trazas mediante el parser `muse_glimmer` (`--reasoning-parser muse_glimmer`), que gestiona las etiquetas think del modelo.
- Tool calling y función de llamada a herramientas, con selección automática (`--enable-auto-tool-choice`) y el parser `muse_glimmer`.
- Soporte de cargas concurrentes en vLLM (hasta 16 secuencias configuradas en el ejemplo oficial).
- Decodificación especulativa opcional con el modelo borrador de 5,5 GB adicionales.
- Modo solo texto: sin capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con historiales largos gracias a la ventana de 262.144 tokens; el servidor vLLM permite atender hasta 16 usuarios concurrentes a 1.190 tokens/s agregados en una B200.
- Asistentes con tool calling en producción: el plugin y los parsers `muse_glimmer` permiten invocar herramientas de forma autónoma dentro de un servicio vLLM estándar, sin infraestructura adicional.
- Generación y revisión de código en pipelines CI/CD: el modelo soporta razonamiento y llamadas a herramientas, y su cuantización empaquetada permite desplegarlo en una única GPU compartida entre varios peticionarios.
- Resumen y análisis de documentos extensos: la ventana de 262.144 tokens cubre libros, expedientes o repositorios completos sin necesidad de fragmentación agresiva.
- Agentes de múltiples pasos: la combinación de tool calling, razonamiento con parser dedicado y decodificación especulativa facilita tareas en las que la latencia por token importa (238 tokens/s para un usuario con el modelo borrador en B200).
- Servicio de inferencia de bajo coste para un modelo de 30B: los 8,4 GiB de memoria ocupados por los pesos permiten dejar decenas de GiB libres para la caché KV de vLLM en GPUs de gama alta, aumentando el número de secuencias activas.

## Benchmarks y rendimiento

### Fidelidad frente al modelo BF16

| Metrica | Valor |
|---|---:|
| RomaKL, 20 conversaciones | 0.0546 |
| Concordancia top-1 con BF16 | 93.2% |

### Rendimiento en una NVIDIA B200 (tokens por segundo)

| Configuracion | 1 usuario | 16 usuarios | Prompt |
|---|---:|---:|---:|
| Sin modelo borrador | 91 | 1.190 | 16.500 |
| Con modelo borrador (8 tareas mixtas, greedy, 1/4/16 usuarios) | 238 / 566 / 796 (1, 4 y 16 usuarios) | — | — |

### Rendimiento con y sin decodificación especulativa (tokens/s por usuario)

| Configuracion | 1 usuario | 4 usuarios | 16 usuarios |
|---|---:|---:|---:|
| Sin modelo borrador | 89 | 351 | 1.180 |
| Con modelo borrador | 238 | 566 | 796 |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria GPU para los pesos: 8,4 GiB (8,7 GB en disco), incluidos embedding y cabeza de salida; a ello se suma la reserva de caché KV de vLLM, que por defecto ocupa el 92% de la GPU (`--gpu-memory-utilization` para ajustarlo).
- Decodificación especulativa: requiere 5,5 GiB adicionales de GPU para el modelo borrador `Muse-Glimmer-1.5-30B-assistant`.
- Despliegue probado: una única GPU NVIDIA B200 con vLLM 0.34.0. Según la model card, los kernels compilan para A100, H100, H200, RTX 30, 40 y 50, L40 y RTX PRO 6000, pero no se han ejecutado en esas GPU.
- Solo una GPU: la model card indica explícitamente "One GPU only".
- Cabe en GPU de consumo como RTX 3090/4090 (8,4 GiB de pesos más la caché KV), siempre que la longitud de contexto y la concurrencia se ajusten al presupuesto de memoria.
- Despliegue recomendado: vLLM 0.34.0 más el wheel `mirai_trellis-0.2.0-py3-none-any.whl` publicado en el repositorio; no se mencionan soporte de llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 91 tokens/s con un usuario y 16.500 de prompt en una B200; 1.190 tokens/s agregados con 16 usuarios; con decodificación especulativa, 238 tokens/s con un usuario.
- Primera puesta en marcha: el arranque inicial puede superar los 10 minutos porque vLLM compila kernels de muestreo adicionales y puede requerir `nvcc`.
- Nota operativa: al cambiar `num_speculative_tokens` debe usarse un nuevo `VLLM_CACHE_ROOT`, porque vLLM 0.34.0 reutiliza kernels compilados para la longitud anterior y se detiene.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables dentro de la información proporcionada. La única referencia directa es el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| trymirai/Muse-Glimmer-1.5-30B-S-vllm (cuantizado S) | 30B (modelo base); pesos de 8,7 GB | 262.144 tokens | Apache 2.0 | Hugging Face, vLLM 0.34.0 + plugin mirai_trellis |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B; precisión BF16 según la comparativa de la model card | no disponible | Apache 2.0 con política de uso | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-assistant (borrador) | no disponible; 5,5 GB adicionales de GPU | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo texto: el codificador de visión del modelo original no está incluido, por lo que las capacidades multimodales del base se pierden en esta variante.
- Pérdida de precisión respecto a BF16: 93,2% de concordancia top-1 y RomaKL de 0,0546 en la evaluación publicada; en tareas sensibles a la fidelidad numérica este margen puede resultar relevante.
- Idiomas soportados sin especificar: la model card no documenta cobertura lingüística, por lo que conviene validar el comportamiento en castellano antes de usarlo en producción.
- Riesgo de alucinación: no se publican evaluaciones de veracidad ni de seguridad; el comportamiento del modelo base en estos frentes no se describe.
- Sesgos: no hay información sobre sesgos conocidos del modelo cuantizado ni del base.
- Licencia: Apache 2.0 con política de uso original; conviene revisar `USAGE_POLICY.md` por si impone restricciones adicionales al uso comercial.
- Restricciones de despliegue: requiere vLLM 0.34.0 y el plugin propietario `mirai_trellis`; los kernels solo se han probado en B200 y en una única GPU.
- Operación del modelo borrador: empeora el rendimiento agregado a 16 usuarios (796 frente a 1.180 tokens/s), por lo que debe desactivarse en escenarios de alta concurrencia.
- Numero de descargas bajo (102) y fecha reciente: no hay evidencia comunitaria amplia de estabilidad ni de resultados de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-S-vllm
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Licencia original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
