# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP es una conversión cuantizada del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs, orientada específicamente al hardware de aceleración de IA de Tenstorrent (arquitectura Tensix, chips Blackhole y Wormhole). La cuantización no emplea formatos genéricos como GPTQ o AWQ, sino el formato de coma flotante por bloques nativo de Tensix (`bfloat4_b` y `bfloat8_b`), almacenado en tiles empaquetados (`bfp4-packed/`).

La propuesta es relevante para desarrolladores que despliegan modelos en hardware no-GPU de Tenstorrent: el paquete aplica cuantización de 4 bits a las capas MLP y de 8 bits a la atención, manteniendo el resto de tensores en BF16, con una divergencia media de KL de 0,050273 frente al modelo BF16 de referencia sobre 16.312 posiciones en inglés y coreano. El repositorio ocupa 4,7 GB y se carga mediante la herramienta `tensix-runner` o se desempaqueta a BF16 con el kit `tensix-bfp-gptq`.

La licencia es MIT, heredada del modelo base, y el modelo está pensado exclusivamente para inferencia de generación de texto en inglés según los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-mini-instruct); cuantización por bloques Tensix (`bfloat4_b` en MLP, `bfloat8_b` en atención) |
| Parametros totales | No disponible en la información proporcionada (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atención), BF16 para el resto de tensores; tiles empaquetados Tensix |
| Idiomas soportados | Inglés (metadatos del repositorio); la evaluación KL cubre inglés y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`bfp4-packed/`), desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-mini-instruct, un transformer decoder-only de la familia Phi-4. Esta publicación no reentrena el modelo: aplica una cuantización post-entrenamiento (PTQ) con el kit `tensix-bfp-gptq` de Xylolabs, que convierte los pesos a formatos de coma flotante por bloques propios de Tenstorrent. En concreto, las capas MLP se cuantizan a `bfloat4_b` (4 bits por bloque), las capas de atención a `bfloat8_b` (8 bits por bloque) y el resto de tensores permanecen en BF16.

Los pesos resultantes se almacenan como tiles Tensix empaquetados en la carpeta `bfp4-packed/`, con un tamaño de 4,689 GB. La fidelidad de la cuantización se mide con la divergencia KL media frente al modelo BF16 sobre 16.312 posiciones en inglés y coreano, con un valor de 0,050273. En las capas 0, 16 y 31 se alcanza un PCC de al menos 0,999988 y la decodificación greedy coincide con Transformers en 32 de 32 tokens.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO), ya que corresponden al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Razonamiento y respuesta a instrucciones, heredados de Phi-4-mini-instruct.
- Cuantización optimizada para ejecución en chips Tenstorrent Tensix (Blackhole y Wormhole) mediante `tt-metal`/`ttnn`.
- Decodificación greedy verificada con coincidencia exacta frente a Transformers en 32/32 tokens en las capas evaluadas.
- Soporte de decodificación trazada (traced decode) en `tensix-runner`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole: despliegue del modelo en TT-QuietBox 2 o tarjetas `p300c` usando `tensix-runner`, aprovechando el formato de tiles nativo para evitar conversiones en tiempo de ejecución. El rendimiento medido alcanza 5.399,67 tok/s en pp512 con 1 chip y 154,63 tok/s en decodificación sostenida con 2 chips.
- Servicio de generación de texto en inglés de baja latencia en entornos con restricción energética: con 1 chip se obtiene una eficiencia de 0,629 J/token a 75,6 W, adecuado para despliegues en el borde o en centros de datos con presupuesto térmico limitado.
- Evaluación de cuantización BFP4/BFP8: el repositorio sirve como referencia para medir el impacto de la cuantización por bloques Tensix (KL media de 0,050273 frente a BF16) antes de aplicar la misma receta a otros modelos.
- Prototipado de pipelines de inferencia con `ttnn 0.83.0`: útil para desarrolladores que integran modelos en la pila de software de Tenstorrent y necesitan un modelo de tamaño medio ya convertido.
- Investigación en formatos de coma flotante por bloques: el kit `tensix-bfp-gptq` permite desempaquetar los tiles a BF16 y estudiar la degradación por capas.
- Despliegue multi-chip escalable: con 4 chips se alcanzan 9.339,22 tok/s en pp512 y 158,71 tok/s en decodificación sostenida, adecuado para cargas de batch moderado con paralelismo tensorial.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| `bfp4-packed/` | 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| `bfp4-packed/` | 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Calidad de la cuantización: KL media de 0,050273 frente a BF16 sobre 16.312 posiciones en inglés y coreano; PCC ≥ 0,999988 en las capas 0, 16 y 31; coincidencia greedy con Transformers en 32/32 tokens.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole (`p300c`, 180 W TDP) y, según las etiquetas, también Tensix en general (Wormhole). No está pensado para GPU convencionales.
- VRAM: no aplica; el modelo se ejecuta sobre memoria del chip Tensix. El repositorio empaquetado ocupa 4,7 GB.
- GPU recomendadas: no aplica (no es un formato para CUDA). Para ejecutar el modelo base en GPU sería necesario usar microsoft/Phi-4-mini-instruct en BF16 o una cuantización GGUF/AWQ independiente.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `python -m tensix_bfp.packed unpack` del kit `tensix-bfp-gptq` para desempaquetar a BF16; pila `tt-metal`/`ttnn 0.83.0`.
- Throughput medido: 5.399,67 tok/s (pp512, 1 chip) hasta 9.339,22 tok/s (pp512, 4 chips); decodificación sostenida de 120,48 a 158,71 tok/s según número de chips.
- Eficiencia energética: 0,629 J/token con 1 chip; 1,278 J/token con 4 chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP (este) | No disponible | No disponible | Tiles Tensix BFP4/BFP8 | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-mini-instruct | No disponible en la información | No disponible | safetensors BF16 | MIT | GPU/CPU |
| Otras cuantizaciones de Phi-4-mini (GGUF, AWQ) | No disponible | No disponible | GGUF/AWQ | MIT | CPU/GPU |

La comparativa se limita al modelo base y a cuantizaciones genéricas, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. La diferencia clave de esta publicación es el formato de tiles Tensix, que no es portable a GPU sin desempaquetar a BF16.

## Limitaciones y advertencias

- El modelo está cuantizado específicamente para Tensix; no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI sin desempaquetar a BF16, lo que elimina la ventaja de compresión.
- La cuantización introduce una divergencia media de KL de 0,050273 frente a BF16; puede degradar tareas sensibles a precisión numérica.
- Los metadatos declaran únicamente inglés como idioma soportado, aunque la evaluación KL incluya coreano; no hay garantía de calidad multilingüe.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido en esta publicación.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- La licencia MIT se hereda del modelo base; es necesario citar microsoft/Phi-4-mini-instruct y revisar `NOTICE` y `CODE_LICENSE` para los cambios introducidos.
- El rendimiento medido corresponde a configuraciones concretas (batch 1, MTP desactivado, `ttnn 0.83.0`); otros entornos pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
