# Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4

## Resumen

Clef-Flash for Tenstorrent Tensix es una cuantización del modelo de decisión Cloudflare/clef-flash, publicada por Xylolabs, orientada a la ejecución nativa sobre aceleradores Tenstorrent (arquitectura Tensix, en concreto Blackhole). El modelo original es un modelo de clasificación de texto (pipeline `text-classification`) con arquitectura híbrida que combina atención, capas DeltaNet y bloques MLP, y que se usa como "decision model": evalúa opciones permitidas en lugar de generar texto libre.

La aportación de esta versión es el formato de pesos: las matrices de atención, DeltaNet y MLP se cuantizan a bloques `bfloat4_b` (block floating point de 4 bits) empaquetados como tiles de Tensix en `bfp4-packed/`, mientras el resto de tensores permanecen en BF16. El objetivo es reducir el tamaño del repositorio a 9,14 GB empaquetados y habilitar decodificación de bajo consumo sobre TT-QuietBox 2 (1, 2 o 4 chips), con una degradación medida de KL medio de 0,008462 frente a BF16.

Es relevante para quienes despliegan modelos de decisión o clasificación sobre hardware Tenstorrent en lugar de GPU, ya que el formato incluye kernels y un runner específico (`tensix-runner`) y métricas de rendimiento y energía medidas en silicio real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención + DeltaNet + MLP (según carpetas descritas en la model card) |
| Parametros totales | No disponible (el recuento del hub está sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las evaluaciones cubren de 152 a 16.384 tokens) |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (4 bits) en atención, DeltaNet y MLP; resto de tensores en BF16; tiles Tensix empaquetados |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; requiere código personalizado |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash emplea una arquitectura híbrida que combina capas de atención, capas DeltaNet y bloques MLP. Esta versión no es un reentrenamiento: parte de los pesos del modelo base y aplica una cuantización a bloques `bfloat4_b` sobre las matrices de atención, DeltaNet y MLP, dejando el resto de tensores en BF16 y almacenando todo como tiles nativos de Tensix para su carga directa en hardware Tenstorrent.

La cuantización se generó con el proyecto `tensix-bfp-gptq` de Xylolabs y se valida con una métrica de divergencia: KL medio de 0,008462 sobre distribuciones de opciones permitidas, calculado a partir de 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens. En Blackhole `p300c` se reporta una correlación PCC superior a 0,999951 en las capas 0, 16 y 31, y coincidencia de decodificación greedy con Transformers de 32/32 en un chip y 31+1/32 en configuraciones de 2 y 4 chips. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto y toma de decisiones sobre opciones permitidas (decision model), no generación libre de texto.
- Evaluación de preguntas con contexto de hasta 16.384 tokens según la batería de validación reportada.
- Soporte multilingüe limitado a inglés y coreano.
- Inferencia en hardware Tenstorrent Tensix mediante `tensix-runner` (v0.2.0 o superior), con decodificación trazada (traced decode).
- Despliegue multi-chip con paralelismo de tensor (TP2 en 2 chips, TP4 en 4 chips).
- Decodificación greedy determinista validada frente a Transformers en BF16.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de consultas en un pipeline de enrutamiento: el modelo evalúa opciones permitidas y devuelve la etiqueta más probable, lo que encaja con su naturaleza de decision model y evita la necesidad de un generador de texto.
- Moderación o etiquetado en inglés y coreano: al soportar ambos idiomas, puede clasificar contenido en aplicaciones bilingües con un único modelo.
- Enrutamiento de tickets de soporte: clasificar la categoría de una incidencia a partir de contextos de hasta 16.384 tokens, útil cuando el historial de conversación es largo.
- Despliegue en entornos con restricciones energéticas: las mediciones en Blackhole reportan 1,090 J/token en un chip y 69,9 W de consumo, lo que permite operar en nodos con presupuesto térmico ajustado.
- Evaluación de opciones en sistemas de recomendación o selección: el modelo puntúa alternativas discretas, adecuado para ranking de candidatos predefinidos.
- Servicio de inferencia de baja latencia en TT-QuietBox 2: con 60,01 tok/s en decodificación de un chip y 131,99 tok/s sostenidos en cuatro chips, es viable para cargas de clasificación en línea.
- Integración en pipelines de CI para validación de modelos cuantizados: el formato permite comparar KL frente a BF16 y verificar que la cuantización no degrada la decisión.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.032,29 | 60,01 | 59,52 | 64,13 | 69,9 | 1,090 |
| `bfp4-packed/` | 2 | 4.326,19 | 88,19 | 86,32 | 94,83 | 134,1 | 1,414 |
| `bfp4-packed/` | 4 | 5.112,71 | 118,95 | 109,09 | 131,99 | 236,9 | 1,794 |

Calidad de la cuantización: KL medio de 0,008462 frente a BF16 sobre 44 registros y 55 preguntas (40 etiquetadas), con longitudes entre 152 y 16.384 tokens. PCC superior a 0,999951 en las capas 0, 16 y 31. Coincidencia greedy con Transformers: 32/32 en 1 chip y 31+1/32 en 2 y 4 chips. El repositorio incluye un `BENCHMARKS.md` con el detalle completo.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole, validado en `p300c` dentro de TT-QuietBox 2. También se menciona Wormhole como marca de Tenstorrent, aunque no hay mediciones.
- VRAM en GPU: no aplica; el formato está empaquetado como tiles Tensix y no está pensado para ejecutarse en GPU. No se proporcionan estimaciones de VRAM.
- Memoria del repositorio: 9,1 GB en disco para los pesos empaquetados (`bfp4-packed/`).
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- Consumo: 69,9 W con 1 chip, 134,1 W con 2 chips y 236,9 W con 4 chips.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o superior) para carga directa; `tensix_bfp.packed unpack` para desempaquetar a BF16. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (pp512 entre 3.032 y 5.113 tok/s; decodificación sostenida entre 64,13 y 131,99 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4 | No disponible | No disponible | Tenstorrent Tensix (Blackhole) | Apache 2.0 | Hugging Face, 37 descargas |
| Cloudflare/clef-flash (base, BF16) | No disponible | No disponible | GPU / CPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo modelo base | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | No disponible en la información proporcionada |

No se dispone de datos de rendimiento de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo es un clasificador de decisiones sobre opciones permitidas, no un generador de texto libre; usarlo como chat o para generación abierta no es su propósito.
- Cobertura lingüística limitada a inglés y coreano; el rendimiento en otros idiomas no está documentado.
- La cuantización a 4 bits introduce una divergencia medible (KL medio 0,008462 frente a BF16); en dominios sensibles conviene validar la decisión frente a la versión BF16.
- Dependencia fuerte de hardware y software propietarios: requiere Tenstorrent Blackhole y `tensix-runner`, con código personalizado (`custom-code` en los tags). No hay soporte documentado para GPU ni para runtimes convencionales.
- El recuento de parámetros del hub está sin verificar; no debe inferirse el tamaño del modelo a partir de él.
- La decodificación greedy no coincide al 100 % con Transformers en configuraciones multi-chip (31+1/32 en 2 y 4 chips), lo que puede introducir diferencias puntuales en la salida.
- Licencia Apache 2.0 heredada del modelo base; se debe citar Cloudflare/clef-flash y respetar el `NOTICE` y `CODE_LICENSE` del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero sí existe riesgo de clasificación errónea en entradas fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/clef-flash-tenstorrent-tensix/
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo
