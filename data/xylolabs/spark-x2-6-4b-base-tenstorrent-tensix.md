# Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix

## Resumen

Spark-X2.6-4B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo de texto base XHToken/Spark-X2.6-4B-Base, distribuida por Xylolabs y empaquetada específicamente para las NPU Tenstorrent de arquitectura Tensix (Wormhole y Blackhole). El modelo original tiene 4.000 millones de parámetros y es un modelo base de continuación de texto, no un modelo afinado para instrucciones; los pesos se han convertido a formatos de coma flotante por bloques (bfloat8_b y bfloat4_b) que aprovechan las unidades de matriciales de Tensix mediante el formato block-floating-point.

La relevancia de esta ficha reside en el soporte de hardware: no es una cuantización genérica para GPU, sino un artefacto de despliegue para tt-metal/ttnn con runtime propio (tensix-runner). Xylolabs publica métricas de divergencia KL frente a BF16 y trazados de rendimiento en un Blackhole p300c, lo que permite evaluar la pérdida de calidad y la latencia energética antes de adoptarlo.

El repo ocupa 16,4 GB e incluye dos carpetas principales: `bfp4/` (2,798 GB empaquetados, KL media 0,03158) y `bfp8/` (4,685 GB empaquetados, KL media 0,00029). Existe además una variante GGUF Q4_K_M publicada en otro repo para llama.cpp (2,600 GB, KL 0,02702).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la información disponible) |
| Parámetros totales | 4 000 millones (según nombre del modelo base) |
| Parámetros activos | No procede (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bfloat8_b (BFP8) en MLP y atención; bfloat4_b (BFP4) en MLP y atención; GGUF Q4_K_M en repo separado |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout Tenstorrent/tensix (ttnn), más GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo subyacente es XHToken/Spark-X2.6-4B-Base, un modelo de 4B parámetros etiquetado como `text-generation` y de tipo base (continúa texto, no responde a instrucciones). La model card no documenta la arquitectura interna, los datos de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; únicamente indica la relación `base_model_relation: quantized` respecto al modelo original.

La innovación técnica de esta publicación es la cuantización en coma flotante por bloques orientada a Tensix: en las carpetas `bfp4/` y `bfp8/` los pesos de MLP y atención se almacenan como `bfloat4_b` y `bfloat8_b`, mientras el resto de capas permanecen en bf16. El autor informa de una divergencia KL media frente a BF16 de 0,03158 para BFP4 y 0,00029 para BFP8, medida sobre 8 188 posiciones de texto en inglés y coreano. Incluye dos scripts propios, `pack_tensix.py` y `verify_grid.py`, bajo Apache 2.0.

## Capacidades

- Generación de texto y continuación de contexto (modelo base, sin alineación para instrucciones).
- Procesamiento de texto en inglés y chino como idiomas declarados.
- Ejecución nativa sobre NPU Tenstorrent Wormhole y Blackhole mediante tt-metal/ttnn y tensix-runner (v0.2.0 o posterior).
- Decodificación trazada con coincidencia exacta frente a ejecución eager (32/32 en decodificación greedy según el autor).
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Despliegue en NPU Tenstorrent para inferencia de texto de bajo consumo: el modelo se ejecuta en un único chip Blackhole p300c con 58,2 W de consumo de placa y 1,206 J por token, lo que resulta adecuado para entornos con restricciones térmicas o presupuesto eléctrico ajustado.
- Pruebas de calidad de cuantización: la métrica KL frente a BF16 (0,03158 en BFP4; 0,00029 en BFP8) permite elegir el nivel de cuantización según la tolerancia de calidad en una aplicación concreta.
- Prototipado de pipelines de continuación de texto: al ser un modelo base, encaja en tareas de autocompletado de documentos y generación de borradores en inglés y chino.
- Evaluación de infraestructura alternativa a GPU: sirve para validar tt-metal/ttnn y tensix-runner frente a vLLM o llama.cpp en flujos de investigación de hardware acelerador.
- Comparación cruzada de runtimes: al existir la misma familia publicada como GGUF Q4_K_M, se puede medir la caída de calidad (KL 0,02702) frente a BFP4 (0,03158) y BFP8 (0,00029) en condiciones controladas.
- Integración en agentes de codificación: la model card propone un prompt de arranque para agentes que descarguen y ejecuten el modelo en tensix-runner, útil como escenario de automatización de despliegue.

## Benchmarks y rendimiento

Divergencia KL media frente a BF16, medida por el autor sobre 8 188 posiciones de texto en inglés y coreano:

| Formato | Tamaño empaquetado | KL media vs BF16 |
|---|---|---|
| BFP4 (MLP y atención bfloat4_b) | 2,798 GB | 0,03158 |
| BFP8 (MLP y atención bfloat8_b) | 4,685 GB | 0,00029 |
| GGUF Q4_K_M (llama.cpp) | 2,600 GB | 0,02702 |

Rendimiento de `bfp8/` en un chip Tenstorrent Blackhole p300c (QuietBox 2, decodificación trazada de un solo usuario, mediana de 3 ejecuciones):

| Métrica | Valor |
|---|---|
| Chips | 1 |
| pp512 (prefill) | 3 963,73 tok/s |
| tg128, distancia 0 | 45,42 tok/s |
| tg128, distancia 4096 | 43,73 tok/s |
| tg512 | 48,27 tok/s |
| Consumo de placa | 58,2 W |
| Eficiencia energética | 1,206 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU Tenstorrent Wormhole o Blackhole; el rendimiento medido corresponde a un único chip Blackhole p300c.
- Tamaño de pesos por formato: 2,798 GB empaquetados para BFP4 y 4,685 GB para BFP8, sobre un repositorio total de 16,4 GB.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) con ttnn/tt-metal; alternativa en GPU/CPU mediante llama.cpp con la variante GGUF Q4_K_M.
- Rendimiento declarado en Blackhole p300c: 3 963,73 tok/s en prefill de 512 tokens, 45,42 tok/s en generación tg128 a distancia 0 y 43,73 tok/s a distancia 4096.
- No se proporcionan estimaciones de VRAM para GPU ni información sobre compatibilidad con vLLM, TGI, Ollama o GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B-Base-Tenstorrent-Tensix (BFP8/BFP4) | 4B | No disponible | Apache 2.0 | Hugging Face, runtime tensix-runner |
| Spark-X2.6-4B-Base-GGUF (Q4_K_M) | 4B | No disponible | Apache 2.0 | Hugging Face, llama.cpp |
| XHToken/Spark-X2.6-4B-Base | 4B | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de terceros que permitan una comparación cuantitativa con otros modelos de 4B parámetros en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no está afinado para seguir instrucciones ni declarar una política de seguridad, por lo que requiere ajuste fino o ingeniería de prompt para tareas de asistente.
- La cuantización introduce pérdida de calidad; el autor cuantifica la divergencia KL frente a BF16, pero no detalla el impacto por tarea.
- Idiomas limitados a inglés y chino; el coreano aparece en la evaluación de KL, pero no se declara como idioma soportado oficialmente.
- La longitud de contexto no está documentada; la métrica tg128 a distancia 4096 sugiere al menos 4 096 tokens atendidos, sin confirmación explícita.
- El despliegue está restringido a hardware Tenstorrent Tensix con tensix-runner v0.2.0 o superior; fuentes de tensix-kernels y tensix-runner de diciembre de 2026.
- El proyecto es independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent; Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent.
- No hay benchmark estándar ni evaluación de sesgos publicado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/Spark-X2.6-4B-Base-GGUF
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/spark-x2.6-4b-base-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
