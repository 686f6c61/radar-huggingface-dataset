# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 es una version cuantizada para hardware Tenstorrent del modelo Qwen3-4B-Thinking-2507 de Alibaba, preparada por Xylolabs. El modelo permite ejecutar el modelo base de 4.000 millones de parametros directamente sobre aceleradores Tenstorrent Tensix (Blackhole y, por extension de la cadena de herramientas, TT-QuietBox 2), usando formatos de bloque bloque-flotante propietarios (`bfloat4_b` y `bfloat8_b`) empaquetados como tiles Tensix.

El motivo de su relevancia inmediata es que habilita inferencia de alta velocidad fuera del ecosistema GPU habitual: en una configuracion de 2 chips Blackhole p300c con el paquete BFP4 alcanza 7.898,62 tokens por segundo en pp512 y 167,22 tokens por segundo de decodificacion sostenida con un consumo de 128 W. El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas y 262.144 tokens de contexto nativo, con modo de razonamiento siempre activado.

Este repositorio no contiene un modelo nuevo: es un artefacto de despliegue con dos carpetas separadas (`bfp4-packed/` y `bfp8-packed/`), cada una con su propio compromiso entre tamano y degradacion numerica, lo que permite elegir entre menor huella (3,612 GB empaquetados) o menor perdida de calidad (KL media de 0,00087 frente a BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, 36 capas, GQA (32 cabezas Q, 8 cabezas KV) |
| Parametros totales | 4.0B (3.6B sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` (BFP4, atencion y MLP) y `bfloat8_b` (BFP8, atencion y MLP); resto de tensores en BF16 |
| Idiomas soportados | No disponibles (la evaluacion KL del cuantizador cubre 16.256 posiciones en ingles y coreano) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Tiles Tensix empaquetados (safetensors), con opcion de desempaquetar a BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de la familia Qwen3, con 36 capas, atencion por consultas agrupadas (GQA) con 32 cabezas de consulta y 8 de clave/valor, y una ventana de contexto nativa de 262.144 tokens. El modelo es la version "Thinking-2507" del Qwen3-4B, que amplia la longitud de razonamiento respecto a la version original de Qwen3-4B y opera exclusivamente en modo pensamiento: la plantilla de chat anade las etiquetas think por defecto y no es necesario activar ningun interruptor para que el modelo razone antes de responder.

Xylolabs no ha reentrenado ni ajustado el modelo; aplica una cuantizacion post-entrenamiento a block floating point para los tiles de atencion y MLP, manteniendo BT16 en el resto de tensores, y almacena los resultados como tiles Tensix listos para consumir con `tensix-runner` (v0.2.0 o superior) o `ttnn`. El paquete `bfp4-packed/` cuantiza atencion y MLP a `bfloat4_b` y ocupa 3,612 GB empaquetados, con una KL media de 0,04599 frente a BF16; el paquete `bfp8-packed/` usa `bfloat8_b` en esas mismas capas, ocupa 5,428 GB y reduce la KL media a 0,00087. Las mediciones de KL se realizaron sobre 16.256 posiciones en ingles y coreano, en modo plano y con plantilla de chat.

## Capacidades

- Generacion de texto con razonamiento encadenado obligatorio (modo thinking siempre activo).
- Razonamiento logico, matematicas, ciencia y codigo, con mejoras anunciadas por el autor en tareas de conocimiento y problemas academicos.
- Comprension de contexto largo: hasta 262.144 tokens nativos, util para documentos extensos o sesiones prolongadas.
- Seguimiento de instrucciones, uso de herramientas y alineacion con preferencias humanas reforzados en la version 2507.
- Generacion multilingue: el autor no declara lista de idiomas, pero la evaluacion de cuantizacion cubre ingles y coreano.
- Inferencia en hardware Tenstorrent mediante `tensix-runner` o `ttnn`, con decodificacion trazada y coincidencia codiciosa verificada frente a Transformers (`32/32` en BFP4 2chips/4chips y BFP8 2chips; `31+1/32` en BFP8 1chip/4chips).
- No incluye vision, audio ni capacidades multimodales.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modo thinking obligatorio y la ventana de 262.144 tokens lo hacen adecuado para resolver problemas paso a paso con enunciados largos, aunque exige mas tokens de salida que un modelo instructivo.
- Analisis de documentos extensos: informes tecnicos o legales que superen los 10.000 tokens pueden procesarse en una sola pasada, sin troceado ni recuperacion por fragmentos.
- Generacion y revision de codigo con explicacion del razonamiento: el modelo produce la cadena de pensamiento antes de la solucion, lo que facilita auditar decisiones de diseno, a costa de mayor latencia.
- Despliegue en infraestructura Tenstorrent: su caso de uso natural es un tt-forge o TT-QuietBox 2 donde interesa alta velocidad de prefill (hasta 7.898 tok/s en BFP4 con 2 chips) y baja energia por token (0,766 J/token).
- Prototipado de agentes con herramientas: el modelo soporta uso de herramientas y seguimiento de instrucciones, integrable en bucles multi-paso siempre que la latencia de razonamiento sea aceptable.
- Evaluacion comparativa de cuantizacion: al ofrecer BFP4 y BFP8 con metricas KL publicadas, sirve como banco de pruebas para medir el impacto de la cuantizacion en tareas de razonamiento.
- Atencion al cliente en escenarios complejos: la ventana nativa de 262K permiten conversaciones multi-turno muy largas con historial completo, aunque el coste por token es mayor que en modelos instructivos.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (Qwen3-4B-Thinking-2507), comparados con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking:

| Tarea | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78.5 | 70.4 | 74.0 |
| MMLU-Redux | 89.5 | 83.7 | 86.1 |
| GPQA | 65.8 | 55.9 | 65.8 |

No se han publicado mas resultados de benchmarks en la informacion disponible.

Rendimiento de la cuantizacion en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | 7.898,62 | 154,25 | 128,55 | 167,22 | 128,0 | 0,766 |
| `bfp4-packed/` | 4 | 6.617,06 | 137,90 | 120,48 | 158,04 | 200,8 | 1,271 |
| `bfp8-packed/` | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |
| `bfp8-packed/` | 2 | 6.576,27 | 123,18 | 106,53 | 134,43 | 134,1 | 0,998 |
| `bfp8-packed/` | 4 | 7.873,68 | 132,62 | 114,67 | 143,86 | 218,2 | 1,517 |

El autor reporta que las capas 0, 18 y 35 alcanzan un PCC mayor o igual a 0,999941 frente a la referencia.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Tensix, en particular Blackhole p300c y TT-QuietBox 2. No hay versiones listadas para GPU CUDA.
- Tamano empaquetado: 3,612 GB para `bfp4-packed/` y 5,428 GB para `bfp8-packed/`; el repositorio completo ocupa 7,5 GB.
- Numero de chips en las mediciones: 1, 2 o 4 chips Blackhole. El BFP4 requiere al menos 2 chips en la configuracion medida; el BFP8 funciona con 1 chip.
- No cabe en GPU de consumo, porque los tiles Tensix estan pensados para la arquitectura propia de Tenstorrent. Para GPU o CPU hay que usar los pesos BF16 originales de Qwen3-4B-Thinking-2507 (no disponibles en este repositorio).
- Despliegue: `tensix-runner` v0.2.0 o superior, o precision `ttnn` 0.83.0. Opcionalmente, `python -m tensix_bfp.packed unpack` para convertir los tiles empaquetados a BF16.
- Latencia y throughput: segun la tabla anterior, entre 83,33 y 167,22 tok/s de decodificacion sostenida, con 0,766 a 1,517 J por token.
- Nota sobre el recuento de parametros no verificado: el recuento de parametros del repositorio no se ha verificado, por lo que no se deben derivar de el estimaciones de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 | 4,0B (BFP4/BFP8) | 262.144 | GPQA 65,8; MMLU-Pro 74,0 (modelo base) | Apache 2.0 | HF + tensix-runner |
| Qwen3-4B-Thinking-2507 (base BF16) | 4,0B | 262.144 | Identico al modelo base | Apache 2.0 | HF |
| Qwen3-4B Thinking (version anterior) | 4,0B | No disponible | MMLU-Pro 70,4; GPQA 55,9 | Apache 2.0 | HF |
| Qwen3-30B-A3B Thinking | 30B MoE (3B activos) | No disponible | MMLU-Pro 78,5; GPQA 65,8 | Apache 2.0 | HF |

La diferencia practica frente a los otros Qwen3 no es de calidad, sino de plataforma: esta version solo ejecuta sobre Tenstorrent, a cambio de throughput y eficiencia energetica superiores a lo que se obtendria con los pesos BF16 en CPU.

## Limitaciones y advertencias

- Solo funciona en hardware Tenstorrent Tensix; no es util de forma directa en GPU NVIDIA o CPU.
- Modo thinking obligatorio: el modelo piensa siempre antes de responder, lo que incrementa la longitud de salida, los tokens facturados y la latencia frente a un modelo instructivo.
- Degradacion numerica en BFP4: la KL media de 0,04599 frente a BF16 es dos ordenes de magnitud mayor que la del paquete BFP8 (0,00087); para tareas sensibles conviene el paquete BFP8.
- Riesgo de alucinacion propio de un modelo de 4.000 millones de parametros en el modo de razonamiento.
- La evaluacion de la cuantizacion solo cubre ingles y coreano; no hay datos de idiomas adicionales.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, pero debe conservarse el aviso de cambios en `NOTICE`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El repositorio tiene 25 descargas y 0 me gusta en Hugging Face, lo que indica un uso muy reducido y poco contraste comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- GitHub tensix-runner: https://github.com/XylolabsInc/tensix-runner
- GitHub tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-tenstorrent-tensix/
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
