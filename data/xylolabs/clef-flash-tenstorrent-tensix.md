# Xylolabs/clef-flash-Tenstorrent-Tensix

## Resumen

Clef-Flash for Tenstorrent Tensix es una cuantizacion del modelo Cloudflare/clef-flash, un modelo de clasificacion de texto (decision-model) desarrollado originalmente por Cloudflare y adaptado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo base emplea una arquitectura mixta con atencion, capas DeltaNet y MLP, y esta orientado a tareas de clasificacion y toma de decisiones sobre opciones etiquetadas.

La relevancia de esta version radica en que traslada un modelo de lenguaje a hardware no-GPU (Tenstorrent) mediante cuantizacion en block floating point con formato `bfloat4_b` y almacenamiento en tiles Tensix. El repositorio ocupa 9,1 GB empaquetado y la cuantizacion mantiene una divergencia KL media de 0,008462 frente a BF16, lo que indica una perdida de calidad muy contenida.

El modelo soporta ingles y coreano, se distribuye bajo licencia Apache 2.0 y requiere el runtime `tensix-runner` o las herramientas `tensix-bfp-gptq` para su carga y ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion, DeltaNet y MLP (arquitectura del modelo base Cloudflare/clef-flash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las comparativas de cuantizacion cubren de 152 a 16.384 tokens) |
| Tipos de cuantizacion | Block floating point `bfloat4_b` en tensores de atencion, DeltaNet y MLP; tensores restantes en BF16; almacenamiento en tiles Tensix |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash combina mecanismos de atencion con capas DeltaNet (una variante de atencion lineal recurrente) y bloques MLP, lo que sugiere un diseno hibrido orientado a eficiencia en secuencias largas. La cuantizacion de Xylolabs aplica `bfloat4_b` (block floating point de 4 bits) a los tensores de atencion, DeltaNet y MLP, dejando el resto en BF16, y reorganiza los pesos en tiles nativos de Tensix para su ejecucion directa en hardware Tenstorrent.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La validacion de la cuantizacion se realizo comparando distribuciones sobre opciones permitidas en 44 registros, 55 preguntas y 40 preguntas etiquetadas, con una KL media de 0,008462 respecto a BF16. En las capas 0, 16 y 31 se alcanza un PCC mayor o igual a 0,999951, y la decodificacion greedy coincide con Transformers (32/32 en 1 chip, 31+1/32 en 2 y 4 chips).

## Capacidades

- Clasificacion de texto y modelos de decision sobre opciones etiquetadas (pipeline `text-classification`).
- Generacion de texto y decodificacion autoregresiva (se reportan metricas de pp512 y tg128).
- Razonamiento multi-paso limitado a la tarea de clasificacion/decision.
- Soporte multilingue en ingles y coreano.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole p300c) con paralelismo de tensor en 1, 2 y 4 chips.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo puede asignar categorias o prioridades a incidencias en ingles y coreano, aprovechando su naturaleza de decision-model sobre opciones etiquetadas.
- Enrutamiento de consultas en sistemas de atencion al cliente: clasificar la intencion del usuario para dirigir la conversacion al agente o flujo adecuado.
- Moderacion de contenido: evaluar textos y decidir entre categorias predefinidas (permitido, revisable, bloqueado) con baja latencia en hardware Tenstorrent.
- Clasificacion de documentos en pipelines de ingestion: etiquetar contratos, correos o articulos por tipo o tematica antes de indexarlos.
- Evaluacion de respuestas en sistemas de QA: decidir si una respuesta candidata es correcta, incorrecta o ambigua frente a opciones etiquetadas.
- Despliegue en entornos con aceleradores Tenstorrent: escenarios donde no hay GPU disponible pero si Blackhole o Wormhole, con throughput medido de hasta 131,99 tok/s sostenidos en 4 chips y 1,794 J/tok.
- Clasificacion de senales de riesgo en analisis financiero o de fraude, usando el modelo como clasificador binario o multiclase sobre opciones definidas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.032,29 | 60,01 | 59,52 | 64,13 | 69,9 | 1,090 |
| `bfp4-packed/` | 2 | 4.326,19 | 88,19 | 86,32 | 94,83 | 134,1 | 1,414 |
| `bfp4-packed/` | 4 | 5.112,71 | 118,95 | 109,09 | 131,99 | 236,9 | 1,794 |

Calidad de cuantizacion: KL media de 0,008462 frente a BF16 sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas (152 a 16.384 tokens). PCC mayor o igual a 0,999951 en las capas 0, 16 y 31. Coincidencia de decodificacion greedy con Transformers: 32/32 en 1 chip, 31+1/32 en 2 y 4 chips.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecutarse en aceleradores Tenstorrent Tensix, no en GPU.
- GPU recomendadas: no disponible; el modelo no esta orientado a GPU. Para ejecucion en GPU habria que desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack`, pero no se documentan requisitos de VRAM para ese caso.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 y 4 chips (TP2 y TP4).
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) para carga directa; `tensix-bfp-gptq` para desempaquetar los tiles a BF16.
- Latencia y throughput: ver tabla de benchmarks (hasta 131,99 tok/s sostenidos en 4 chips y 1,794 J/tok).
- Consumo: 69,9 W en 1 chip, 134,1 W en 2 chips y 236,9 W en 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Tensix (Blackhole) | Apache 2.0 | Hugging Face (37 descargas) |
| Cloudflare/clef-flash | no disponible | no disponible | GPU/CPU (formato original) | Apache 2.0 | Hugging Face |
| Otros modelos de clasificacion comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. La comparacion mas directa es con el modelo base Cloudflare/clef-flash, del que esta version es una cuantizacion para hardware Tenstorrent.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser una cuantizacion del modelo base, hereda los sesgos de este.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo es de clasificacion, por lo que el riesgo se manifiesta como etiquetas incorrectas mas que como texto inventado.
- Limitaciones de contexto o idioma: solo se declaran ingles y coreano; no hay datos sobre el maximo de contexto efectivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe citar Cloudflare/clef-flash y respetar los archivos LICENSE, NOTICE y CODE_LICENSE del repositorio.
- Dependencia de hardware y software especificos: requiere Tenstorrent Tensix y el runtime `tensix-runner` (v0.2.0 o superior); no es ejecutable directamente en GPU sin desempaquetar los tiles.
- Perdida de precision por cuantizacion: KL media de 0,008462 frente a BF16; en 2 y 4 chips la coincidencia greedy es 31+1/32, no 32/32.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Repositorio con 37 descargas y 0 likes: adopcion muy baja, lo que implica poca validacion externa y soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/clef-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
