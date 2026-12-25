# WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all

## Resumen

Qwen3.8-Flash-Next UD-IQ2_XS NInfer-all es una cuantización GGUF de precisión mixta de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros totales y unos 6.000 millones activos por token. La publica el usuario WaveCut como artefacto específico para NInfer-all, un fork del motor de inferencia NInfer desarrollado por iamwavecut, y deriva del GGUF Dynamic v3.1 UD-IQ2_XS de Unsloth.

El modelo base combina 48 capas con 512 expertos enrutados cada una (10 activos por token), con una mezcla de capas de atención dispersa (QSA) y capas Gated DeltaNet, además de una torre de visión, un bloque MTP y un drafter DFlash2 para decodificación especulativa. El paquete está pensado para ejecutarse en GPUs de consumo como la RTX 5090, ya que la cuantización IQ2_XS reduce el peso del modelo a un tamaño manejable manteniendo bloques ggml por tensor.

Su relevancia radica en que permite ejecutar un MoE multimodal de 125B en hardware de gama alta de consumo mediante un formato de precisión mixta agresivo, con soporte de hasta 64 peticiones concurrentes, reutilización de prefijos de prompt y salida estructurada. No obstante, requiere obligatoriamente el motor NInfer-all: las builds estándar de NInfer rechazan este archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (QSA + Gated DeltaNet), con torre de visión, bloque MTP y drafter DFlash2 |
| Parametros totales | 125B (48 capas × 512 expertos enrutados) |
| Parametros activos | ~6B (10 expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta: IQ2_S, IQ2_XXS, IQ4_NL, Q2_0, Q5_0, Q8_0, Q6_K, IQ4_XS; router y torre de visión en BF16; drafter DFlash2 en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (librería ninfer) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 125B parámetros con 48 capas, cada una con 512 expertos enrutados de los que se activan 10 por token, lo que resulta en unos 6B parámetros activos. La arquitectura combina 12 capas de atención dispersa QSA (con proyecciones Q6_K e indexador BF16 en esta cuantización) y 36 capas Gated DeltaNet (query, key, value y output en Q8_0, gate `z` en Q6_K). Incluye proyecciones de hiperconexión, bloque MTP, torre de visión en BF16 (0,9 GB) con preprocesadores de imagen y vídeo, y un drafter DFlash2 de incoai en Q4_0 (339 MB) para decodificación especulativa.

La cuantización preserva los bloques ggml de cada tensor byte a byte respecto al GGUF original de Unsloth (salvo las matrices de inyección de hiperconexión, recuantizadas de BF16 a Q8_0), lo que permite al motor multiplicar los bloques in situ. Los expertos enrutados emplean IQ2_S en gate y up (40 capas) o IQ2_XXS (8 capas), con down en IQ4_NL (24), Q2_0 (23) o Q5_0 (1), en disposición expert-major. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) con torre de visión.
- Capacidades de vídeo mediante los preprocesadores incluidos.
- Decodificación especulativa con DFlash2 y bloque MTP, con drafting automático sobre expertos en host salvo indicación de `--spec`.
- Reutilización de prefijos de prompt (prompt-prefix reuse).
- Salida estructurada (structured output).
- Hasta 64 peticiones concurrentes soportadas por el motor.
- Tabla n-gram externa como componente opcional (publicada aparte por el mismo autor).

## Casos de uso

- Asistente multimodal en escritorio: el modelo puede procesar imágenes y texto en local sobre una RTX 5090 gracias a la cuantización IQ2_XS y la torre de visión BF16, sirviendo consultas de documentos escaneados o capturas.
- Chat conversacional de contexto amplio en producción: la reutilización de prefijos de prompt y las 64 peticiones concurrentes lo hacen adecuado para servicios de atención al cliente con sesiones multi-turno.
- Inferencia en laboratorio con presupuesto limitado: la activación de solo ~6B parámetros por token permite throughput razonable en hardware de consumo sin renunciar a un modelo de 125B.
- Generación de código asistida con salida estructurada: el soporte de structured output encaja en pipelines que necesitan JSON o formatos validados programáticamente.
- Prototipado de agentes multietapa: la combinación de MTP, DFlash2 y salidas estructuradas facilita ciclos de razonamiento encadenado con baja latencia de decodificación.
- Investigación en cuantización de precisión mixta: el artefacto sirve para medir el impacto de bloques IQ2_S/IQ2_XXS en un MoE con disposición expert-major y compararlo con otras representaciones.
- Procesamiento de vídeo y documentos visuales en local: la torre de visión con preprocesadores de vídeo permite análisis de clips sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 50,9 GB, de los cuales la torre de visión BF16 son 0,9 GB, el bloque MTP 2,8 GB y el drafter DFlash2 0,339 GB; el resto corresponde a los pesos cuantizados del MoE en IQ2_XS/IQ4_NL/Q2_0.
- GPU pensada por el autor: RTX 5090 (etiqueta `rtx-5090` en el artefacto). No cabe en GPUs de consumo de menor VRAM por el tamaño total del conjunto.
- Motor obligatorio: NInfer-all, fork de iamwavecut. Las builds estándar de NInfer rechazan este archivo. Versión probada: release 2026-11-09.2.
- Despliegue: ejecutable desde releases de GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta).
- Latencia y throughput estimados: no disponibles; el autor solo indica soporte de hasta 64 peticiones concurrentes y decodificación especulativa con DFlash2.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no compatibles con este artefacto, al ser formatos y modelos propios de NInfer-all.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next UD-IQ2_XS (este artefacto) | 125B totales / ~6B activos | No disponible | qwen-community-license-1.0 | Hugging Face, NInfer-all |
| unsloth/Qwen3.8-Flash-Next-GGUF | 125B / ~6B activos | No disponible | no disponible | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Drafter complementario | No disponible | no disponible | Hugging Face |
| nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF (Q4_0) | Drafter complementario | No disponible | no disponible | Hugging Face |

El único comparable directo en la información disponible es el GGUF original de Unsloth, del que este artefacto deriva por recuantización y reempaquetado para NInfer-all. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la documentación; al tratarse de una cuantización agresiva (IQ2_XS en gate y up), es esperable degradación adicional frente al modelo en BF16, aunque el autor no aporta mediciones.
- Idiomas soportados no declarados explícitamente; la model card no detalla cobertura multilingüe.
- Licencia: qwen-community-license-1.0 clasificada como "other"; es necesario revisar sus términos antes de uso comercial.
- Dependencia estricta del motor NInfer-all: no funciona con NInfer upstream ni con llama.cpp, vLLM u Ollama, lo que limita su portabilidad y aumenta el riesgo de mantenimiento (el autor pide patrocinadores para financiar las GPUs de desarrollo).
- La tabla n-gram no está incluida en el archivo y debe descargarse por separado; su componente debe resolverse correctamente o el hash no coincidirá.
- La cuantización IQ2_S/IQ2_XXS en expertos enrutados puede afectar de forma desigual a ciertas capacidades; no hay evaluación publicada del impacto.
- Contexto máximo no documentado; no asumir ventanas largas sin verificar en el motor.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Drafter DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 GGUF Q4_0 (nazeshinjite): https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor: https://selit.ski/#contact
