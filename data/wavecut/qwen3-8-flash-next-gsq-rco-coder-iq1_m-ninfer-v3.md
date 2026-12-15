# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3

## Resumen

Qwen3.8-Flash-Next GSQ-RCO Coder IQ1_M (artefacto NInfer v3) es una cuantización extrema y podada de un modelo MoE multimodal de la familia Qwen3.8, publicada por el usuario WaveCut sobre el trabajo de ISTA-DASLab. El artefacto elimina la mitad de los expertos enrutados del modelo original (256 de 512 por capa, seleccionados con RCO frente al modelo completo) y almacena el resto a unos 3,5 bits por peso, lo que da un promedio efectivo de 1,89 bits por parámetro. La etiqueta IQ1_M alude a esa media efectiva, no a un tipo de bloque GGUF concreto.

El modelo conserva 48 capas de expertos enrutados, 36 capas Gated DeltaNet y 12 capas de atención dispersa (QSA), e incluye una torre de visión en BF16 (0,9 GB) para entrada imagen-texto. Su propósito es ejecutar un modelo de codificación y razonamiento agéntico de gran tamaño en una GPU de consumo, concretamente una RTX 3090, según las etiquetas del repositorio. Es relevante porque muestra hasta dónde se puede comprimir un MoE multimodal moderno combinando poda de expertos, cuantización mixta y decodificación especulativa (bloque MTP y drafter DFlash2).

La contrapartida es una dependencia fuerte de un motor concreto: el artefacto solo funciona con NInfer-all, el fork de iamwavecut de NInfer, y las compilaciones estándar de NInfer rechazan estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 36 capas Gated DeltaNet + 12 capas de atención dispersa (QSA); 48 capas de expertos enrutados; bloque MTP; torre de visión de 27 bloques, ancho 1152 |
| Parametros totales | no disponible (el modelo base es Qwen3.8-Flash-Next; el artefacto retiene 256 de 512 expertos enrutados por capa) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0, Q4_K, Q5_K, Q6_K, Q8_0; router en BF16; controles GDN, normas, convolución, A_log y dt_bias en BF16/FP32; media efectiva de 1,89 bits por parámetro |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | GGUF (artefacto NInfer v3); torre de visión en GGUF BF16 (mmproj, 0,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido que alterna capas Gated DeltaNet (atención lineal recurrente) con capas de atención dispersa QSA, lo que reduce el coste de atención en contextos largos. Sobre esa columna vertebral se sitúan 48 capas de expertos enrutados, con 512 expertos por capa en el modelo original y 256 tras la poda. La selección de expertos se realizó con RCO (un criterio de relevancia frente al modelo completo) para conservar los necesarios en código, uso agéntico de herramientas, visión y razonamiento espacial. Los expertos se almacenan en formato expert-major, de modo que cada experto ocupa un rango contiguo de bytes, lo que facilita la carga selectiva.

La cuantización es mixta y por proyección: gate y up usan IQ2_S (20 capas), IQ3_XXS (17), IQ3_S (10) e IQ4_XS (1); down usa IQ4_NL (39 capas) y Q2_0 (9). Los expertos compartidos, las capas Gated DeltaNet y QSA, la cabeza de salida y la tabla de tokens emplean Q4_K a Q6_K e IQ4_XS. Las proyecciones de hiperconexión se recuantizaron de BF16 a Q8_0. El artefacto incluye el bloque MTP y el drafter DFlash2 de incoai para decodificación especulativa, y NInfer-all multiplica los bloques ggml in situ en lugar de descomprimirlos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con orientación declarada a código y uso agéntico de herramientas.
- Razonamiento espacial y visión: entrada imagen-texto mediante la torre de visión Qwen3.5/3.6 (27 bloques, ancho 1152), que fusiona parches 2×2 sobre la dimensión 2560 del modelo de texto; incluye preprocesadores de imagen y vídeo.
- Decodificación especulativa: bloque MTP incluido y drafter DFlash2; NInfer-all usa DFlash2 por defecto salvo que `--spec` indique otra cosa.
- Servido con hasta ocho peticiones concurrentes, reutilización de prefijo de prompt y salida estructurada (según la model card).
- Tabla de n-gramas referenciada por hash SHA-256, publicada por separado; NInfer-all puede sustituirla por cualquier tabla con las mismas constantes de hash y geometría.
- Capacidades multilingües: no disponible.

## Casos de uso

- Autocompletado y generación de código en local: el modelo está podado específicamente para retener los expertos relevantes en código, y su tamaño comprimido permite ejecutarlo en una RTX 3090 sin depender de la nube.
- Asistentes de programación con llamadas a herramientas: el soporte de salida estructurada y de tool calling en NInfer-all permite integrarlo en flujos donde el modelo invoca funciones y consume sus resultados.
- Agentes multi-paso sobre repositorios: las capas Gated DeltaNet reducen el coste de atención, lo que resulta adecuado para sesiones largas con muchas iteraciones de lectura y edición de ficheros.
- Análisis de capturas y diagramas: la torre de visión en BF16 permite pasar imágenes de interfaz, diagramas de arquitectura o capturas de error junto con el código para su diagnóstico.
- Razonamiento espacial sobre imágenes: la poda se guió también por razonamiento espacial, de modo que tareas como interpretar planos o disposiciones de elementos en una captura quedan cubiertas.
- Inferencia con caché de prefijo en servidores pequeños: la reutilización de prefijo de prompt y las ocho peticiones concurrentes hacen viable atender a varios usuarios sobre un mismo system prompt largo.
- Experimentación en investigación sobre cuantización extrema: el artefacto sirve como banco de pruebas para medir la pérdida de calidad de un MoE multimodal a 1,89 bits efectivos por parámetro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 129,5 GB, aunque el artefacto está pensado para ejecutarse en una RTX 3090 (24 GB) según las etiquetas del autor, lo que implica carga selectiva de expertos y no residente en memoria.
- GPU recomendadas: RTX 3090 como objetivo declarado; no se indican otras.
- Cabe en GPU de consumo: sí, en RTX 3090 según el autor; no hay datos para otras tarjetas.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, desde el commit `5395ec30b`; para la tabla de n-gramas, desde `57395b20b`), en binario o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estándar de NInfer rechazan estos ficheros.
- Latencia y throughput: no disponible. Se menciona decodificación especulativa con DFlash2 y hasta ocho peticiones concurrentes, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3 | no disponible (MoE podado, 256/512 expertos por capa) | no disponible | no disponible | qwen-community-license-1.0 | GGUF para NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF (modelo base de este artefacto) |
| WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all | no aplica (tabla auxiliar) | no aplica | no aplica | no disponible | GGUF/tabla para NInfer-all |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de motor: el artefacto solo funciona con NInfer-all; NInfer estándar lo rechaza. Esto limita la portabilidad frente a llama.cpp, vLLM u Ollama.
- Cuantización agresiva: 1,89 bits efectivos por parámetro y expertos en IQ2_S y Q2_0 implican una pérdida de calidad no cuantificada en la información disponible.
- Poda de expertos: se han eliminado 256 de 512 expertos por capa; las capacidades fuera de código, agentes, visión y razonamiento espacial pueden degradarse.
- Licencia: qwen-community-license-1.0, etiquetada como "other"; conviene revisar sus términos antes de un uso comercial.
- Idiomas soportados no disponibles, por lo que no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta en producción.
- El autor solicita patrocinio para costear el alquiler de GPU, lo que sugiere que el mantenimiento del proyecto puede ser irregular.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Tabla FP8 alternativa: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Commit para tablas de n-gramas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer upstream: https://github.com/Neroued/ninfer
- Artículos citados: arxiv:2604.18556, arxiv:2605.00649
