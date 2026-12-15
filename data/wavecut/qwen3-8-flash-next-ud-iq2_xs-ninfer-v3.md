# WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros desarrollado dentro de la familia Qwen, del que solo unos 6.000 millones están activos por token. Esta ficha corresponde a una cuantización dinámica de Unsloth (UD-IQ2_XS, versión v3.1) empaquetada por WaveCut como artefacto específico para NInfer-all, un fork del motor de inferencia NInfer. El modelo base es multimodal (image-text-to-text) y está pensado para ejecutarse en hardware de consumo de gama alta, en particular la RTX 5090, según las etiquetas del repositorio.

El artefacto conserva los bloques ggml de cada tensor del GGUF original (con excepción de las matrices de inyección de hiperconexión, requantizadas de BF16 a Q8_0) e incluye el bloque MTP, el borrador especulativo DFlash2 de incoai y la torre de visión en BF16. Es relevante porque demuestra la tendencia de empaquetar modelos MoE grandes con cuantizaciones mixtas agresivas para inferencia local, aunque con dependencia estricta de un motor concreto (NInfer-all) que no es compatible con las compilaciones estándar de NInfer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 48 capas con 512 expertos enrutados (10 activos por token), 12 capas de atención dispersa (QSA) y 36 capas Gated DeltaNet, más bloque MTP y borrador DFlash2 |
| Parámetros totales | 125.000 millones (125B) |
| Parámetros activos | ~6.000 millones (~6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XS (UD), IQ2_S, IQ2_XXS, IQ4_NL, Q2_0, Q5_0, Q6_K, Q8_0, IQ4_XS, BF16/FP32 (normas, router, controles) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | GGUF (artefacto NInfer v3), con mmproj-BF16.gguf para visión, MTP en Q8_0 y borrador DFlash2 en Q4_0 |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 48 capas y 512 expertos enrutados por capa, de los cuales 10 se activan por token, lo que da unos 6B de parámetros activos sobre 125B totales. La arquitectura combina 12 capas de atención dispersa (QSA) con 36 capas Gated DeltaNet, un esquema híbrido que alterna atención con mecanismos de estado recurrente lineal. Incluye además un bloque MTP (multi-token prediction) y un borrador especulativo DFlash2 de incoai para decodificación especulativa. El modelo es multimodal: incorpora una torre de visión en BF16 (0,9 GB) con preprocesadores de imagen y vídeo.

La cuantización es mixta y por capa/proyección: los expertos enrutados usan IQ2_S en 40 capas e IQ2_XXS en 8 para gate y up, y IQ4_NL (24), Q2_0 (23) y Q5_0 (1) para down; los expertos compartidos van en Q8_0; las capas QSA en Q6_K con indexador BF16; las Gated DeltaNet en Q8_0 (query, key, value, output) y Q6_K (gate). El router se mantiene en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran escala con ~6B de parámetros activos por token.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16 y preprocesadores de imagen y vídeo.
- Decodificación especulativa mediante el bloque MTP y el borrador DFlash2 incluidos en el artefacto.
- Reutilización de prefijo de prompt y hasta ocho peticiones concurrentes en NInfer-all (versión 2026-11-09.2).
- Salida estructurada (structured output) soportada por el motor NInfer-all.
- Tabla n-gram publicada por separado para el componente `ngram` del modelo.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en RTX 5090: el artefacto está etiquetado explícitamente para RTX 5090 y empaqueta visión, MTP y borrador especulativo en un único GGUF, lo que permite ejecutar un MoE de 125B en una GPU de consumo con cuantización mixta agresiva.
- Despliegue con decodificación especulativa: al incluir el borrador DFlash2 (339 MB en Q4_0) y el bloque MTP (2,8 GB en Q8_0), el motor puede acelerar la generación sin descargar artefactos adicionales.
- Servicio multiusuario de baja concurrencia: NInfer-all soporta hasta ocho peticiones concurrentes y reutilización de prefijo de prompt, adecuado para prototipos de API interna con prompts compartidos.
- Aplicaciones de salida estructurada: el soporte de structured output del motor permite generar JSON u otros formatos validados en pipelines de extracción de datos.
- Experimentación con arquitecturas híbridas: las 36 capas Gated DeltaNet y las 12 capas QSA permiten estudiar el comportamiento de atención lineal frente a atención dispersa en un modelo grande.
- Investigación sobre cuantización extrema: el artefacto documenta tipo de cuantización por capa y proyección, útil para analizar el impacto de IQ2_S/IQ2_XXS en expertos enrutados frente a Q8_0 en expertos compartidos.
- Evaluación de modelos MoE con visión en entornos de laboratorio: la torre de visión en BF16 con preprocesadores de imagen y vídeo permite tareas de descripción y análisis de imágenes junto a texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 50,9 GB, lo que da una cota superior del espacio en disco necesario para el artefacto completo.
- VRAM estimada: no disponible de forma explícita; el tamaño del repo (50,9 GB) sugiere un requisito de memoria en torno a esa cifra o algo inferior si se carga por partes, pero no se confirma en la información.
- GPU recomendada: RTX 5090, según la etiqueta `rtx-5090` del repositorio.
- Otras GPU (A100, H100, RTX 4090): no disponible.
- Despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, rama `master`), instalable desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan el archivo.
- Versión mínima del motor: release 2026-11-09.2 para ejecutarlo; desde el commit `57395b20b` se acepta cualquier tabla n-gram con los mismos hash constants y geometría.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (este artefacto, UD-IQ2_XS NInfer v3) | 125B totales / ~6B activos | no disponible | qwen-community-license-1.0 | Solo NInfer-all |
| unsloth/Qwen3.8-Flash-Next-GGUF (base) | 125B totales / ~6B activos | no disponible | qwen-community-license-1.0 | GGUF estándar, motores compatibles con GGUF |
| incoai/Qwen3.8-Flash-Next-DFlash2 (borrador) | no disponible | no disponible | no disponible | Hugging Face |
| nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF (Q4_0) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de motor: el artefacto solo funciona en NInfer-all; las compilaciones estándar de NInfer lo rechazan porque la familia de modelo y los formatos `gguf_*` existen únicamente en el fork.
- Licencia restrictiva: qwen-community-license-1.0 (etiquetada como "other"); deben revisarse las condiciones para uso comercial antes de producción.
- Cuantización muy agresiva: los expertos enrutados usan IQ2_S e IQ2_XXS en gate y up, lo que puede degradar la calidad frente al modelo en BF16; no hay benchmarks publicados que cuantifiquen la pérdida.
- Tabla n-gram ausente: el componente `ngram` no está en el archivo; requiere descargar la tabla publicada aparte (WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all) o una equivalente con los mismos hash constants y geometría.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Longitud de contexto: no disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Mantenimiento: el autor solicita patrocinio para costear alquileres de GPU, lo que indica que el soporte del motor puede depender de financiación externa.
- Fecha del artefacto: creado el 2026-11-10 y actualizado el 2026-12-15; verificar compatibilidad con versiones posteriores de NInfer-all.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release 2026-11-09.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-11-09.2
- Commit 57395b20b: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Borrador DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Borrador DFlash2 GGUF (nazeshinjite): https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Tabla n-gram NInfer-all: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Tabla n-gram FP8 (Edge0): https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Contacto del autor: https://selit.ski/#contact
