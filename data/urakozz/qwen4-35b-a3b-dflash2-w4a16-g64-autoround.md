# urakozz/Qwen4-35B-A3B-DFlash2-W4A16-g64-AutoRound

## Resumen

Este repositorio contiene una cuantización de 4 bits del modelo borrador (draft model) DFlash 2 de RadixArk, asociado a la familia Qwen4-35B-A3B. No es un modelo de lenguaje autónomo: es un drafter para decodificación especulativa que se ejecuta dentro de un servidor de inferencia junto al modelo objetivo, del que toma el embedding, la cabeza de salida y los estados ocultos. El autor, urakozz, lo publica como pieza complementaria de su propia cuantización del modelo objetivo (`urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ`), contra cuyos estados ocultos se ha calibrado.

La relevancia es doble. Por un lado, reduce el borrador de 0,75 GB en bf16 a 0,40 GB en int4 con grupo 64 simétrico, lo que abarata cada pasada de draft en tarjetas Intel Arc Pro B70 (Battlemage, Xe2), donde ese paso está limitado por ancho de banda de memoria. Por otro, demuestra que la decodificación especulativa sigue siendo sin pérdida con un drafter cuantizado: el modelo objetivo verifica cada token, de modo que la cuantización solo puede alterar cuántos tokens se aceptan por paso, nunca el texto generado.

El paquete pesa 0,4 GB y declara 165.445.888 parámetros en safetensors, cifra que corresponde a los pesos lineales del borrador y no al modelo Qwen4-35B-A3B completo. La ficha del autor advierte de que la cuantización y la exportación están verificadas, pero la aceptación frente al original bf16 aún se está midiendo y la carga en SGLang o vLLM no se ha probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador DFlash 2 para decodificacion especulativa (forward por bloques no causal, block size 8), derivado de Qwen4-35B-A3B |
| Parametros totales | 165.445.888 (pesos del borrador, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la calibracion usa 2304 filas de contexto por muestra) |
| Tipos de cuantizacion | W4A16, int4 con grupo 64 simetrico, empaquetado GPTQ (`auto_round:auto_gptq`), escalas fp16, qzeros `0x77777777`, sin act-order |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (packed GPTQ int4 para pesos lineales; normas y codebooks en precision original) |

## Arquitectura y entrenamiento

El modelo base es DFlash 2, un borrador de decodificación especulativa que opera con un forward por bloques no causal de tamaño 8 y que predice tokens a partir de los estados ocultos del modelo objetivo en cinco puntos de extracción (taps) correspondientes a las capas 19, 23, 27, 31 y 35 de Qwen4-35B-A3B. Incluye componentes específicos como `attention_conv` y `mlp_conv` con `kernel_projection` y `base_kernel`, un `candidate_selector` con codebooks y proyección oculta, y un `fc` de entrada. El borrador no tiene embedding ni cabeza propios: los hereda del objetivo.

La cuantización se realizó con AutoRound 0.18.0 (commit `f438881baa40ce8fd1a355803e5ea38cb6de7945`, fork con rama `local-patches-v2`, AR_PATCH=0), esquema W4A16, grupo 64, simétrico, 200 iteraciones de ajuste, 128 muestras, batch 8 y semilla 42, sobre una Intel Arc Pro B70, con un tiempo total de 423 s en torch 2.15.0+xpu. Se cuantizaron `fc`, las proyecciones `q/k/v/o_proj` y `gate/up/down_proj` de todas las capas, las `kernel_projection` de `attention_conv` y `mlp_conv`, y `candidate_selector.hidden_projection`. Se mantuvieron bit a bit en precisión original todas las normas (`hidden_norm`, `norm`, `input/post_attention_layernorm`, `q_norm`, `k_norm`), los `base_kernel` de las convoluciones y los codebooks del selector de candidatos.

La calibración ejecuta el forward propio del borrador (block size 8, 32 bloques por muestra, 2304 filas de contexto) alimentado con los estados ocultos del objetivo cuantizado en los cinco taps indicados. El texto de calibración son 63 peticiones de sesiones reales de programación agéntica (opencode) renderizadas con la plantilla de chat de Qwen4-35B-A3B; se reservaron para validación una grabación completa adicional (`opencode-session-2`) y los conjuntos A4 y golden. La exportación se comprobó con `tools/quantize/check_gptq_export.py --dflash --source` (VERIFIED el 2026-12-06), confirmando que cada lineal listado está empaquetado y que cada tensor conservado es idéntico bit a bit al original.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen4-35B-A3B; no genera texto de forma autónoma.
- Aceleración de la decodificación sin pérdida: el objetivo verifica cada token, por lo que la salida es idéntica a la del objetivo sin borrador.
- Predicción multi-token por bloque (block size 8) a partir de estados ocultos intermedios del objetivo.
- Integración prevista con `intel-arc-inference-server` mediante el flag `--draft-model`.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en el borrador; depende del modelo objetivo.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Servicio de Qwen4-35B-A3B en Intel Arc Pro B70 con decodificación especulativa: el borrador int4 reduce el coste de cada pasada de draft, que en estas tarjetas está limitado por memoria, aumentando los tokens aceptados por unidad de tiempo sin alterar la salida.
- Programación agéntica con opencode u orquestadores similares: el borrador se calibró con sesiones reales de este tipo, por lo que su distribución de predicción se ajusta a prompts de herramientas, edición de ficheros y turnos multi-paso.
- Despliegue en entornos con VRAM ajustada: al ocupar 0,40 GB frente a 0,75 GB del original bf16, deja más memoria para el objetivo cuantizado en la misma tarjeta.
- Investigación en decodificación especulativa: sirve como caso de estudio reproducible de cuantización de un drafter con calibración sobre los estados ocultos del objetivo cuantizado, con receta y script de verificación publicados.
- Evaluación de cadenas de cuantización objetivo + borrador: el par `Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ` más este drafter permite medir la tasa de aceptación de extremo a extremo en hardware Intel.
- Pruebas de regresión de motores de inferencia: útil para validar la integración de DFlash en servidores propios comparando la salida con y sin borrador, ya que la verificación del objetivo garantiza equivalencia textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la aceptación frente al original bf16 se está midiendo y que la carga en SGLang o vLLM no se ha probado.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,40 GB solo para los pesos del borrador; hay que sumar la del modelo objetivo Qwen4-35B-A3B (no disponible en la información proporcionada).
- GPU recomendadas: Intel Arc Pro B70 (Battlemage, Xe2), plataforma para la que se creó y calibró el modelo.
- Cabe en GPU de consumo: probablemente sí por tamaño del borrador, pero no hay datos de compatibilidad con GPUs de consumo en la información disponible.
- Opciones de despliegue: `intel-arc-inference-server` (soporte en curso mediante `--draft-model`); SGLang y vLLM con soporte DFlash sin probar.
- Latencia y throughput: no disponible; el autor señala que la pasada de draft está limitada por ancho de banda de memoria en Arc Pro B70 y que el int4 la abarata, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| urakozz/Qwen4-35B-A3B-DFlash2-W4A16-g64-AutoRound | 165.445.888 (borrador) | no disponible | W4A16 int4 g64 GPTQ | no disponible | Publicado, verificacion de exportacion completada, aceptacion en medicion |
| RadixArk/Qwen4-35B-A3B-Dflash2 (original bf16) | no disponible (0,75 GB) | no disponible | bf16 | no disponible | Publicado, referencia de calidad |
| urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ (objetivo) | no disponible | no disponible | W4A16 int4 g64 GPTQ | no disponible | Publicado, objetivo con el que se sirve este borrador |

No se dispone de otros borradores DFlash 2 comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje independiente: sin el objetivo Qwen4-35B-A3B y su servidor de decodificación especulativa no produce salida útil.
- La tasa de aceptación frente al borrador bf16 original aún no se ha publicado; el rendimiento real en producción es incierto.
- La integración en SGLang y vLLM no se ha probado; solo está prevista en `intel-arc-inference-server`.
- La calibración se hizo con 63 peticiones de sesiones de programación agéntica de opencode; el comportamiento puede degradarse en dominios alejados de ese texto.
- El borrador está calibrado contra una revisión concreta del objetivo cuantizado (`d252b73d`); usarlo con otro objetivo o revisión puede reducir la aceptación.
- Licencia no disponible: no puede confirmarse el uso comercial ni las obligaciones de atribución.
- Idiomas soportados no disponibles; la cobertura lingüística depende del objetivo.
- Sesgos y riesgo de alucinación: no aplicables directamente al borrador, ya que el objetivo verifica cada token; cualquier sesgo proviene del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/urakozz/Qwen4-35B-A3B-DFlash2-W4A16-g64-AutoRound
- Modelo base (borrador original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo cuantizado: https://huggingface.co/urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ
- Motor de inferencia Intel Arc: https://github.com/urakozz/intel-arc-inference-server
- AutoRound: https://github.com/intel/auto-round
- Receta de cuantizacion: `dflash_recipe.json` (incluido en el repositorio)
- Script de verificacion: `tools/quantize/check_gptq_export.py --dflash --source` (incluido en el repositorio)
