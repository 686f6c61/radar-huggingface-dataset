# WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all

## Resumen

Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all es un artefacto GGUF cuantizado de tipo mixto (mixed-precision) del modelo Qwen4-35B-A3B, un mixture of experts de 35.000 millones de parametros con unos 3.000 millones activos por token. Lo publica el usuario WaveCut como adaptacion para NInfer-all, un fork del motor de inferencia NInfer, y deriva de la cuantizacion QAT (quantization-aware training) de QUASAR-QAT. La arquitectura combina 40 capas, de las cuales 30 son Gated DeltaNet y 10 son atencion dispersa (QSA), con 256 expertos enrutados por capa (ocho activos mas un experto compartido), un bloque MTP, un tower de vision y proyecciones de embeddings n-gram con hash.

El artefacto es relevante porque ejemplifica una tendencia concreta: cuantizaciones agresivas (IQ2_S, IQ2_XS, Q2_K, IQ3_XXS) entrenadas con QAT en lugar de post-entrenamiento, combinadas con decodificacion especulativa (MTP ajustado y DFlash2) para hacer viable un modelo de 35B en GPUs de consumo como la RTX 4090. El repositorio ocupa 15,0 GB y los ficheros de pesos rondan los 13,93-13,94 GiB. La licencia es Apache 2.0, pero el artefacto solo funciona con NInfer-all: las builds estandar de NInfer rechazan el fichero porque la familia del modelo y los formatos `gguf_*` solo existen en ese fork.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts hibrida: 40 capas (30 Gated DeltaNet, 10 atencion dispersa QSA), 256 expertos enrutados por capa, 1 experto compartido, bloque MTP, tower de vision, proyecciones n-gram con hash |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, IQ2_XS, IQ3_XXS, Q2_K, Q4_K, Q4_XS, Q5_K, Q6_K, Q8_0, IQ4_NL, BF16, FP32 (cuantizacion mixta por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3); tower de vision en `mmproj-Qwen4-35B-A3B-BF16.gguf` (BF16, 0,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B de parametros con unos 3B activos por token. Sus 40 capas se reparten en 30 capas Gated DeltaNet (una familia de estado recurrente lineal) y 10 capas de atencion dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan ocho mas un experto compartido. Ademas incorpora un bloque MTP (multi-token prediction), un tower de vision para entrada image-text-to-text y proyecciones de embeddings n-gram con hash (PLE).

La cuantizacion no es uniforme: cada tensor recibe su propio tipo ggml. En los expertos enrutados, las proyecciones gate usan IQ2_XS en 18 capas, IQ2_S en 13 e IQ3_XXS en 9; las proyecciones up usan IQ2_XS en 9, IQ2_S en 21 e IQ3_XXS en 10; las down usan IQ2_S en 20, Q2_K en 7 e IQ3_XXS en 13, y en 11 capas gate y up tienen tipos distintos. Los expertos compartidos van en Q8_0. En las 10 capas QSA, query va en IQ4_XS (9 capas) o Q5_K (1), output en Q5_K, Q6_K o Q8_0, y key/value e indexer en BF16. En las 30 capas Gated DeltaNet, query-key-value-gate usa IQ4_XS, Q5_K, Q6_K o Q8_0 segun la capa, output usa Q5_K, Q6_K o Q8_0, y las proyecciones a y b van en BF16. Routers y proyecciones n-gram PLE se conservan en BF16, y las proyecciones hyper-connection en Q8_0.

El artefacto integra dos drafters para decodificacion especulativa: un bloque MTP de fussraider/Qwen4-35B-A3B-MTP-Tuned (revision `4c996a07`, con 26 tensores entrenados y los expertos e indexer de la release de Qwen del 2026-12-03) y DFlash2 de OceanZ. El proposal head reutiliza 131.072 filas del output head en sus bloques Q5_K, correspondientes a los tokens mas frecuentes del corpus de ranking del repositorio NInfer-all. El autor indica que este artefacto se mantiene mas cerca del modelo original que la variante GSQ-RCO IQ2_S, a costa de decodificar un 8-9% mas lento sin drafts.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con ~3B activos por token.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`) mediante el tower de vision en BF16 y los preprocesadores de imagen y video de la release.
- Decodificacion especulativa con dos drafters: bloque MTP ajustado y DFlash2, que aceleran la generacion cuando se activan.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 4090: el artefacto esta etiquetado `rtx-4090` y pesa unos 13,93 GiB en pesos, por lo que encaja en GPUs de consumo de 24 GB con la cuantizacion IQ2_S y el motor NInfer-all. Es el caso de uso principal declarado por el autor.
- Prototipado de decodificacion especulativa: al incluir bloque MTP ajustado y DFlash2, permite medir el impacto de los drafters frente a decodificacion sin drafts (el autor reporta un 8-9% de diferencia).
- Evaluacion de cuantizacion QAT agresiva: util para investigadores que comparan IQ2_S frente a IQ2_XS, IQ3_XXS y Q2_K en un mismo modelo y estudian el impacto de tipos mixtos por tensor en calidad y velocidad.
- Aplicaciones multimodal imagen-texto: el tower de vision en BF16 y los preprocesadores de imagen y video habilitan tareas de descripcion, VQA o analisis de video, siempre que el motor NInfer-all soporte la entrada multimodal.
- Desarrollo y pruebas del fork NInfer-all: el artefacto fue convertido y verificado con la release 2026-12-14.12, por lo que sirve como caso de prueba de los formatos `gguf_*` y de la familia Qwen4 en ese motor.
- Experimentacion con embeddings n-gram con hash (PLE): las proyecciones PLE se conservan en BF16, lo que permite estudiar el comportamiento de esta componente sin perdida de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo aporta un dato comparativo de velocidad: este artefacto decodifica un 8-9% mas lento sin drafts que la variante GSQ-RCO IQ2_S, con tamanos de fichero practicamente identicos (13,93 frente a 13,94 GiB).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan unos 13,93 GiB; el tower de vision anade 0,9 GB en BF16. Con overhead de contexto y buffers del motor, el total se situa por encima de 15 GB, compatible con GPUs de 24 GB.
- GPU recomendadas: RTX 4090 (etiqueta explicita del artefacto); GPUs de 24 GB o mas en general. No hay datos para A100, H100 u otras.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 24 GB o mas de VRAM.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan el fichero.
- Latencia y throughput estimados: no disponibles; solo se conoce la diferencia relativa del 8-9% sin drafts frente a la variante GSQ-RCO IQ2_S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all | 35B totales, ~3B activos | no disponible | 8-9% mas lento sin drafts que GSQ-RCO IQ2_S; incluye MTP ajustado y DFlash2 | Apache 2.0 | Solo NInfer-all |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all | 35B totales, ~3B activos | no disponible | Referencia de velocidad; sin los drafters nuevos | Apache 2.0 | Solo NInfer-all |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | no disponible | no disponible | no disponible | GGUF para motores compatibles |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Modelo base original |

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all; las builds estandar de NInfer lo rechazan porque la familia del modelo y los formatos `gguf_*` no existen en upstream.
- La cuantizacion IQ2_S, IQ2_XS y Q2_K es muy agresiva en los expertos enrutados; aunque se entrena con QAT, cabe esperar degradacion de calidad frente al modelo original, no cuantificada en la informacion disponible.
- El proposal head usa solo 131.072 filas del output head (los tokens mas frecuentes del corpus de ranking del repositorio), lo que puede sesgar los borradores de decodificacion especulativa hacia vocabulario frecuente.
- El bloque MTP proviene de un tercero (fussraider) y combina tensores entrenados con expertos e indexer de la release de Qwen del 2026-12-03; la calidad de los drafts depende de esa mezcla.
- El autor declara que el proyecto depende de financiacion externa para las GPU de pruebas; el mantenimiento del fork no esta garantizado.
- Sesgos conocidos, riesgo de alucinacion, limitaciones de idioma y contexto: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base y de los componentes de terceros (MTP, DFlash2) no estan detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Variante GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Modelo base cuantizado: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bloque MTP ajustado: https://huggingface.co/fussraider/Qwen4-35B-A3B-MTP-Tuned
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release de verificacion 2026-12-14.12: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-14.12
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
