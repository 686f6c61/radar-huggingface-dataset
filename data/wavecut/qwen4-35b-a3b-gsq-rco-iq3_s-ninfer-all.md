# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros desarrollado por Alibaba Qwen, con unos 3.000 millones de parametros activos por token. Esta ficha corresponde a la cuantizacion IQ3_S (3,50 bits por peso) producida por ISTA-DASLab mediante GSQ-RCO y reempaquetada por WaveCut como artefacto de NInfer v3 para el motor NInfer-all. El modelo combina 30 capas de Gated DeltaNet con 10 capas de atencion dispersa (QSA), e incluye torre de vision y un bloque MTP (multi-token prediction) con cabeza de propuesta y borrador DFlash2 de RadixArk.

El artefacto ocupa 18,2 GB, un tamano pensado para ejecutarse en GPU de consumo como la RTX 3090, y esta orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) con generacion asistida por borradores. Su relevancia actual radica en que demuestra cuantizacion de precision mixta por tensor (un tipo ggml distinto por capa y proyeccion, asignado bajo un presupuesto de tamano) manteniendo los bloques originales byte a byte, salvo las matrices de hiperconexion requantizadas a Q8_0.

Es importante senalar que el archivo solo funciona con el fork NInfer-all de WaveCut: las builds oficiales de NInfer rechazan la familia de modelo y los formatos `gguf_*` presentes en el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa con 8 activos + 1 experto compartido, embedding de n-gramas con hash (PLE), torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | ~3.000 millones por token (aproximado) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ3_S global (3,50 bits por peso); precision mixta interna: expertos enrutados IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S segun capa; expertos compartidos Q8_0; atencion QSA en IQ4_XS/Q4_K/Q5_K/Q6_K/Q8_0 con clave, valor e indexador en BF16; DeltaNet en IQ4_XS/Q4_K/Q5_K/Q6_K/Q8_0; cabeza de salida y tabla de tokens Q6_K/BF16; matrices de hiperconexion Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con NInfer v3 / NInfer-all, no con llama.cpp ni NInfer oficial) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 40 capas: 30 capas usan Gated DeltaNet (una arquitectura de atencion lineal/estado recurrente con compuertas) y 10 capas usan atencion dispersa QSA con indexador BF16. Cada capa enruta cada token a 8 de sus 256 expertos, mas un experto compartido siempre activo, lo que reduce el coste de inferencia a unos 3.000 millones de parametros activos. Ademas incorpora un embedding de n-gramas con hash (llamado PLE en la documentacion), una torre de vision para entrada multimodal y un bloque MTP (multi-token prediction) que incluye cabeza de propuesta y el borrador DFlash2 de RadixArk para decodificacion especulativa.

El artefacto es doblemente cuantizado: GSQ-RCO (de ISTA-DASLab) asigna a cada tensor un tipo ggml bajo un presupuesto de tamano, produciendo un GGUF de 3,50 bits por peso; NInfer-all conserva los bloques ggml byte a byte y multiplica directamente en el sitio, excepto las matrices de hiperconexion, que se requantizan a Q8_0. La cabeza de propuesta usa 131.072 filas de la cabeza de salida en bloques Q6_K (los tokens mas frecuentes del corpus de ranking del repositorio) para proyectar borradores MTP. No se dispone en la informacion proporcionada de detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en modalidad multimodal imagen-texto (pipeline `image-text-to-text`).
- Procesamiento de imagenes mediante torre de vision integrada.
- Generacion asistida por borradores con bloque MTP y borrador DFlash2 para decodificacion especulativa multi-token.
- Arquitectura hibrida DeltaNet + atencion dispersa, orientada a secuencias largas con coste recurrente reducido en capas DeltaNet.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Asistente multimodal en GPU de consumo: el modelo cabe en 18,2 GB de pesos, por lo que con cuantizacion IQ3_S puede ejecutarse en una RTX 3090 (24 GB) atendiendo consultas imagen-pregunta-respuesta.
- Generacion asistida por borradores en produccion: el bloque MTP y DFlash2 permiten aceptar multiples tokens por paso de verificacion, util en cargas interactivas de baja latencia donde el cuello de botella es el ancho de banda de memoria.
- Procesamiento de documentos con imagenes: digitalizacion de capturas, graficos o paginas escaneadas con salida estructurada de texto, aprovechando la torre de vision y el bajo coste por token activo.
- Servicio de chat multi-turno con presupuesto de VRAM limitado: al activar solo ~3B de parametros por token, los 35B totales permanecen residentes y la inferencia compite con cargas de trabajo que necesitan 24 GB o menos.
- Evaluacion de cuantizacion de precision mixta: investigadores que comparan IQ3_S con IQ4_XS o BF16 pueden usar este artefacto para medir degradacion de perplejidad y velocidad de aceptacion de borradores.
- Prototipado de agentes multimodales en entornos de un solo nodo: combinando torre de vision y MTP, se pueden construir pipelines de razonamiento multi-paso con verificacion especulativa sin GPU de centro de datos.
- Investigacion sobre atencion lineal y dispersa: las 30 capas DeltaNet y 10 QSA permiten estudiar degradacion en modelos hibridos cuantizados a 3,5 bits por peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18,2 GB solo de pesos; con cache KV, estados DeltaNet, buffer de vision y margen del runtime, el total practico se situa por encima de 20 GB en contextos moderados (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo citado por el autor en los tags; tambien cabria en RTX 4090, RTX 5090, L40S, A6000, A100 y H100, aunque estas ultimas resultan sobredimensionadas.
- GPU de consumo compatibles: RTX 3090 de forma directa; RTX 4090 y 5090 con margen; GPUs de 16 GB no son suficientes para el archivo completo.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master`, commit `bd95713857`, release 2026-12-06.2) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). La build oficial de NInfer rechaza este archivo; llama.cpp u Ollama no estan soportados para esta familia segun la model card.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo ni de tasa de aceptacion del borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentarios |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all | 35B totales, ~3B activos | No disponible | Apache-2.0 | Solo NInfer-all | Artefacto cuantizado IQ3_S (3,50 bpp), 18,2 GB |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | No disponible | Apache-2.0 | GGUF (NInfer-all segun el autor del derivado) | Modelo base del que deriva este artefacto, misma cuantizacion GSQ-RCO |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | Apache-2.0 | Pesos originales | Modelo fuente en mayor precision; requiere VRAM notablemente mayor |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo no funciona con builds oficiales de NInfer ni con motores como llama.cpp u Ollama; solo NInfer-all a partir del commit `bd95713857` y las imagenes Docker indicadas.
- Requisito de runtime concreto: admitir la torre de vision, el bloque MTP y DFlash2 depende del fork de un cuidador individual; la sostenibilidad del proyecto es una advertencia explicita del autor, que busca patrocinadores para pagar las GPU de prueba.
- Version del bloque MTP: el archivo se actualizo el 7 de diciembre de 2026 con los pesos MTP publicados por Qwen (commit `e45bb952`); las descargas anteriores contienen el bloque viejo y debe repetirse la descarga. La cache de contexto y los perfiles de expertos deben reiniciarse.
- Cuantizacion agresiva: los expertos enrutados llegan a IQ1_M (1 capa), IQ2_XXS y IQ2_S, lo que puede degradar tareas sensibles al matiz (matematicas, codigo, seguir instrucciones) respecto al modelo original.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de calibracion para esta cuantizacion.
- Idiomas: la lista de idiomas soportados no esta disponible; no conviene asumir cobertura multilingue sin prueba previa.
- Licencia Apache-2.0: permite uso comercial, pero los derechos sobre el modelo base Qwen4 y las herramientas del fork (NInfer-all) deben verificarse por separado.
- Sesgos: no hay informe publicado de sesgos ni de evaluacion de seguridad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer.all
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de pesos MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit requerido de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- Ultima release de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta)
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Paperes referenciados en los tags: arXiv 2604.18556 y arXiv 2605.00649
