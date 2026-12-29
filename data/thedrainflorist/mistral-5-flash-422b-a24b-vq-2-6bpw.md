# TheDrainFlorist/Mistral-5-Flash-422B-A24B-VQ-2.6bpw

## Resumen
Mistral-5-Flash-422B-A24B-VQ-2.6bpw es una cuantización vectorial (vector quantization) del modelo Mistral 5 Flash Preview de Mistral AI (422B parámetros totales, 24B activos) orientada a Apple Silicon mediante MLX. La desarrolla el usuario TheDrainFlorist y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license. Resuelve el problema de llevar un modelo MoE multimodal de 422B a memoria unificada de Mac: el release oficial ocupa 258,3 GB con expertos en 4-bit, mientras que este build reduce los pesos de texto a 126,3 GiB (133,3 GiB de descarga completa con torre de visión y cabeza MTP).

El modelo acepta texto e imágenes como entrada y genera texto, con soporte de decodificación especulativa mediante la cabeza MTP propia de Mistral. Requiere Knurlogic 0.1.12 o superior, y el propio autor indica que demasiado grande para una única Mac de 128 GB, habiendo sido probado repartido entre una Mac Studio M3 Ultra (96 GB) y un MacBook Pro M4 Max (128 GB) por Thunderbolt.

Es relevante ahora porque publica métricas de fidelidad (KL al teacher) frente a builds anteriores no publicados, con una mejora marcada: KL medio de 109,9 millinats/token frente a 131,5 del primer build 2.6bpw y 300,7 del codebook d4 anterior.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basada en Mistral 5 Flash Preview), con torre de visión y cabeza MTP de borrador; cuantización vectorial sobre 72 módulos en 52 capas |
| Parámetros totales | 422B (según model card del base); recuento sin verificar en el repo |
| Parámetros activos | 24B (sufijo A24B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Vector quantization 2.6 bpw en expertos (códigos trellis de 5, 6 y 7 bits; 2,5/3/3,5 bits de código por peso) + esqueleto en 6-bit affine (group 32) con 346 overrides; cabeza MTP en 2,5 bits/peso; torre de visión sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (campo "other", LICENSE.md) |
| Formato de pesos | safetensors en layout MLX (librería mlx); MTP en `mtp-head-q6.safetensors` |

## Arquitectura y entrenamiento
El modelo base es un MoE de 422B parámetros totales con 24B activos, multimodal (entrada de texto e imagen), propiedad de Mistral AI. Esta build no reentrena: cuantiza los pesos del release oficial mediante vector quantization en lugar de redondeo escalar. Cada grupo pequeño de pesos almacena un índice en un codebook aprendido de patrones conjuntos (d2/K1024, 512 expertos por módulo), de modo que las entradas del codebook se sitúan donde está la distribución real de pesos. Los 72 módulos VQ cubren 52 capas con tres geometrías: 32 módulos con códigos de 5 bits (2,5 bits/peso), 32 con 6 bits (3 bits/peso) y 8 con 7 bits (3,5 bits/peso). El resto del esqueleto usa 6-bit affine con grupo 32 y 346 overrides por módulo en `config.json`. Según el autor, esta es la primera release de VQLab que emplea trellis codes.

No hay release en precisión completa: el "teacher" es el release oficial convertido a layout MLX con sus expertos 4-bit intactos. La fidelidad se mide con KL al teacher en millinats por token sobre 12.288 tokens por corpus (prose, code y literary), usando mlx 0.32.3, mlx-lm 0.32.0 y knurlogic 0.1.11. No se documentan datos de entrenamiento ni procesos de RLHF/DPO, ya que son herencia del base.

## Capacidades
- Generación de texto con razonamiento, código y matemáticas (evaluado en prompts de story, code, facts y math).
- Entrada de imágenes: pipeline image-text-to-text con torre de visión de Mistral sin cuantizar; el autor verificó descripción correcta de imágenes de prueba, incluido texto dentro de una imagen.
- Decodificación especulativa con cabeza MTP propia de Mistral (`mtp-head-q6.safetensors`, 2,5 bits/peso, 4,1 GB frente a 6,5 GB originales), verificada con 756 borradores aceptados en 453 pasos frente a 757/452 del original.
- Multilingüe: solo inglés.
- Servidor compatible con clientes OpenAI, Anthropic y Ollama (modelo `local`) vía `knurlogic serve`.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en Apple Silicon de gran memoria: ejecutar un MoE de 422B/24B activos en una Mac de 192 GB o repartido en dos Macs por Thunderbolt, sin servidores GPU ni cuotas de API, aprovechando el formato MLX y el soporte de Knurlogic.
- Asistencia de escritura y código en local: la model card reporta 30,2 tokens/s con 3 borradores en prompts de story, code, facts y math, suficiente para generación interactiva de código y documentos técnicos con decodificación especulativa.
- Procesamiento de prompts largos: lectura de 10.465 tokens en 58,9 s (178 tokens/s) con drafting desactivado, útil para analizar ficheros de código, documentación o transcripciones extensas actuales (los prompts de "agent session" y "code" mantienen KL de 41,6 y 38,6 millinats).
- Análisis de imágenes con texto: descripción de capturas con texto incrustado (el autor confirmó lectura correcta del texto en una imagen de prueba) para indexación de documentación escaneada o revisión de interfaz.
- Investigación en cuantización: validación de trellis codes y vector quantization frente a esquemas escalares mediante KL al teacher con tamaños de muestra fijos (12.288 tokens) y pruebas emparejadas con t estadístico.
- Despliegue de servidor local compatible: exponer el modelo mediante `knurlogic serve` y conectarlo con clientes OpenAI/Anthropic/Ollama para prototipos de agentes sin salida a red, sobre dos máquinas Apple Silicon unidas por Thunderbolt.

## Benchmarks y rendimiento
Resultados de fidelidad publicados por el autor en KL al teacher (millinats/token, menor es mejor; 12.288 tokens por corpus):

| Build | GiB (texto) | Prose | Code | Literary | Mean |
|---|---|---|---|---|---|
| VQ-2.0bpw | 99,9 | 433,4 | 109,5 | 489,0 | 343,9 |
| Earlier d4 codebooks (no publicado) | 126,3 | 390,6 | 102,8 | 408,6 | 300,7 |
| First 2.6bpw build (no publicado) | 126,4 | 170,3 | 46,4 | 177,9 | 131,5 |
| VQ-2.6bpw | 126,3 | 144,5 | 40,6 | 144,7 | 109,9 |

Deltas emparejados en posiciones idénticas (|t|>2 indica diferencia):

| Rung | vs | Prose | Code | Literary |
|---|---|---|---|---|
| VQ-2.0bpw | Earlier d4 codebooks | +42,8 (t +5,8) | +6,7 (t +2,0) | +80,4 (t +8,9) |
| First 2.6bpw build | Earlier d4 codebooks | -220,3 (t -31,7) | -56,4 (t -19,2) | -230,8 (t -30,3) |
| VQ-2.6bpw | Earlier d4 codebooks | -246,1 (t -35,2) | -62,1 (t -21,0) | -264,0 (t -34,6) |

Fidelidad en texto nuevo (escrito este mes, no visto en entrenamiento):

| Build | Agent session | Code |
|---|---|---|
| VQ-2.0bpw | 112,9 | 107,3 |
| Earlier d4 codebooks | 80,2 | 81,2 |
| VQ-2.6bpw | 41,6 | 38,6 |

Throughput medido repartido entre M3 Ultra (96 GB) y M4 Max (128 GB), greedy: 30,2 tokens/s con 3 borradores (story 25,1; code 31,0; facts 32,8; math 32,1), y 21,9–22,2 tokens/s sin drafting en dos prompts. Lectura de prompt de 10.465 tokens: 58,9 s sin drafting (178 tokens/s) y 61,3 s con 3 borradores (171 tokens/s).

## Requisitos de hardware
- Tamaño en disco: 126,3 GiB de pesos de texto; torre de visión +3,13 GiB; cabeza MTP de borrador +3,82 GiB; descarga completa 133,3 GiB (repo de 143,1 GB).
- Memoria: demasiado grande para una Mac de 128 GB según el autor. Repartido entre Mac Studio M3 Ultra (96 GB) y MacBook Pro M4 Max (128 GB) por Thunderbolt, Knurlogic asignó 23 capas al M4 Max (78,5 GiB en su pico) y 29 al M3 Ultra (58,0 GiB de pesos; pico no leído).
- Una Mac de 192 GB o más debería cargarlo, aunque el autor indica que no se ha probado.
- Para una sola Mac de 128 GB existe el hermano VQ-2.0bpw (115 GB).
- Requiere macOS con Apple Silicon y MLX; no hay soporte GPU CUDA documentado para este build.
- Herramienta de despliegue: Knurlogic 0.1.12 o superior, que ejecuta el `model.py` incluido en el repo (declarado en `model_file` de `config.json`). El autor advierte que mlx-vlm público 0.8.6 carga el build pequeño de esta pareja, pero este no se ha ejecutado en él.
- Servidor: `knurlogic serve` expone chat en http://127.0.0.1:8080/ y compatibilidad con clientes OpenAI, Anthropic y Ollama.
- Latencia y throughput: ver sección de benchmarks (30,2 tokens/s con drafting en dos máquinas; 178 tokens/s de lectura de prompt sin drafting).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento/fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-VQ-2.6bpw (esta build) | 422B total, 24B activos | No disponible | KL medio 109,9 mNats/token (12.288 tokens por corpus) | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, repo 143,1 GB) |
| Mistral-5-Flash-422B-A24B-VQ-2.0bpw (hermano) | 422B total, 24B activos | No disponible | KL medio 343,9 mNats/token; 115 GB, cabe en una Mac de 128 GB | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Mistral 5 Flash Preview oficial (base) | 422B total, 24B activos | No disponible | Referencia teacher; 258,3 GB con expertos en 4-bit | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai/NemoChonk-Flash-422B-A24B-Preview) |

## Limitaciones y advertencias
- El modelo tiene memorizados parcialmente los textos de prose y literary, por lo que la perplejidad sobre ellos es poco informativa; el autor usa KL al teacher como métrica principal.
- No existe release en precisión completa del base; el teacher es el release oficial convertido a MLX con expertos 4-bit.
- Solo soporta inglés.
- No cabe en una sola Mac de 128 GB; la inferencia en una Mac de 192 GB o más no está probada.
- Requiere Knurlogic 0.1.12 o superior; mlx-vlm 0.8.6 no ha sido validado con este build.
- Librería MLX: el despliegue está atado a Apple Silicon y macOS; no se documenta soporte para GPU NVIDIA ni para vLLM, llama.cpp o TGI.
- Las pruebas de velocidad y reparto de capas se hicieron en una configuración concreta (M3 Ultra 96 GB + M4 Max 128 GB por Thunderbolt) y pueden no trasladarse a otros equipos.
- Licencia "other" con nombre mistral-5-ecosystem-open-weight-license: hay que revisar LICENSE.md antes de cualquier uso comercial; no se detallan restricciones en la información disponible.
- Repo con 0 descargas y 0 likes, creado y actualizado el 2026-12-29: build muy reciente y con poca validación comunitaria.
- El recuento de parámetros figura como sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM; los tamaños reales son los declarados en GiB en la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TheDrainFlorist/Mistral-5-Flash-422B-A24B-VQ-2.6bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Hermano VQ-2.0bpw: https://huggingface.co/TheDrainFlorist/Mistral-5-Flash-422B-A24B-VQ-2.0bpw
- Repositorio de Knurlogic: https://github.com/noahzelezny/Knurlogic
