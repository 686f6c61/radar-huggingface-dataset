# WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125.000 millones de parametros con unos 6.000 millones de parametros activos por token, descrito en la documentacion asociada como una arquitectura hibrida de 48 capas con 512 expertos enrutados por capa (10 activos por token). Este repositorio concreto, publicado por el usuario WaveCut, es un artefacto de cuantizacion mixta derivado de la GGUF de Unsloth (Qwen3.8-Flash-Next Dynamic v3.1 UD-IQ3_XXS) y empaquetado especificamente para NInfer-all, un fork del motor de inferencia NInfer.

El artefacto es relevante porque demuestra un enfoque de cuantizacion por tensor: conserva byte a byte los bloques ggml de la GGUF original (salvo las matrices de inyeccion de las conexiones residuales hiper-conexion, recomputadas de F32 a Q8_0) y anade componentes auxiliares que la GGUF base no incluye, como la torre de vision en BF16, un bloque MTP y un borrador especulativo DFlash2. Su razon de ser es habilitar inferencia multimodal (imagen-texto-texto) y decodificacion especulativa sobre GPU de consumo de gama alta, concretamente la RTX 5090 segun las etiquetas del repositorio.

El modelo no es utilizable con las herramientas habituales de GGUF (llama.cpp, Ollama o vLLM): la model card advierte de que las compilaciones estandar de NInfer rechazan el archivo porque la familia de modelos y los formatos `gguf_*` solo existen en NInfer-all. Se trata, por tanto, de un artefacto de nicho con 2.845 descargas y 2 likes acumulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 48 capas con 512 expertos enrutados por capa, 10 activos por token; 12 capas de atencion dispersa (QSA) y 36 capas Gated DeltaNet; conexiones hiper-conexion (hyper-connections) |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por tensor: expertos enrutados gate/up en IQ2_S (26 capas), IQ3_XXS (21 capas) e IQ4_XS (1 capa); down en IQ4_NL (45 capas) y Q2_0 (3 capas); expertos compartidos con down Q8_0 y gate/up Q6_K (47 capas) o Q8_0 (1 capa); QSA en Q6_K con indexador BF16; Gated DeltaNet en Q6_K (una capa con query/key/value/gate en Q8_0); cabeza de salida y tabla de tokens en Q6_K; router en BF16; proyecciones hiper-conexion en Q8_0; controles GDN, normas, convolucion, A_log y dt_bias en BF16/FP32 |
| Idiomas soportados | no disponibles |
| Licencia | qwen-community-license-1.0 (`other`) |
| Formato de pesos | Artefacto propietario NInfer v3 con bloques ggml; incluye `mmproj-BF16.gguf` (0,9 GB) para la torre de vision, bloque MTP en Q8_0 (2,8 GB) y borrador DFlash2 en GGUF Q4_0 (339 MB); tamano total del repositorio 58,7 GB |
| Libreria / motor | `ninfer` (solo NInfer-all, no el NInfer de origen) |
| Modalidad | image-text-to-text |
| Modelo base | unsloth/Qwen3.8-Flash-Next-GGUF (relacion: quantized) |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos en una sola pila de 48 capas: 12 capas de atencion dispersa (QSA) con proyecciones en Q6_K y un indexador en BF16, y 36 capas Gated DeltaNet con proyecciones Q6_K (una capa usa Q8_0 en query, key, value y gate). El bucle MoE usa 512 expertos enrutados por capa con top-10 activo, lo que da los ~6B parametros activos sobre un total de 125B. El ruteo lo decide un router mantenido en BF16 y existen ademas expertos compartidos con proyecciones gate/up en Q6_K (salvo una capa en Q8_0) y down en Q8_0. Las conexiones residuales emplean hiper-conexiones con proyecciones down, up e inject cuantizadas en Q8_0, lo que introduce un flujo de informacion adicional entre capas que no es el residual convencional.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni la existencia de fases de RLHF o DPO. Lo que si documenta el artefacto es el pipeline de cuantizacion: parte de la GGUF Dynamic v3.1 UD-IQ3_XXS de Unsloth, conserva cada bloque ggml byte a byte para que el motor multiplique los bloques en sitio, y re-cuantiza a Q8_0 las matrices de inyeccion de las hiper-conexiones aplicando el redondeo de referencia de ggml. Los controles GDN, normas, convolucion, A_log y dt_bias se restauran en BF16/FP32 replicando las convenciones del exportador de llama.cpp. La organizacion `expert-major` de los expertos enrutados hace que cada experto ocupe un rango contiguo de bytes, lo que es un detalle deliberado de un motor de inferencia que desea carga y acceso contiguos. Sobre la optimizacion destaca la decodificacion especulativa: el repositorio empaqueta el borrador DFlash2 de incoai y el motor dibuja con el por defecto cuando hay expertos en host, salvo que se pase `--spec` con otra cosa.

## Capacidades

- Generacion de texto en un modelo de razonamiento multimodal de la familia Qwen3.8.
- Vision: procesa imagenes y video mediante la torre BB16 `mmproj-BF16.gguf`, que incluye las configuraciones de preprocesador de imagen y video del checkpoint original.
- Decodificacion especulativa con el borrador DFlash2 con `Q4_0` de 339 MB, pensada para reducir el numero de pasos de verificación del experto sobre un modelo con activos de solo ~6B.
- Bloque MTP (Multi-Token Prediction) en Q8_0 de 2,8 GB incluido en el archivo.
- Soporte de salida estructurada, reutilizacion de prefijo de prompt y hasta 64 peticiones concurrentes segun la release [2026-11-09.2](https://github.com/iamwavecut/ninfer-all/tree/2026-11-09.2) de NInfer-all citada en la model card.
- Componente `ngram` que referencia una tabla de n-gramas externa, publicada aparte como [WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all](https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all); NInfer-all acepta cualquier tabla con la misma geometría y constantes de hash, en cualquier formato de fila.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la informacion proporcionada.

## Casos de uso

- **Analisis de imagenes y video en local:** la torre de vision en BF16 dentro del artefacto permite enviar fotogramas o imagenes junto a prompts de texto a un servidor NInfer-all local, sin depender de API externa y con los pesos bajo un mismo paquete de 58,7 GB que se carga una vez.
- **Inferencia de perfil alto con contexto reutilizado:** la release 2026-11-09.2 expone reutilizacion de prefijo de prompt y hasta 64 solicitudes concurrentes, lo que encaja con servicios locales que repiten el mismo system prompt y documentos de apoyo en cada consulta.
- **Prototipado de decodificacion especulativa:** al incluir conjunto borrador DFlash2 y bloque MTP, el repositorio sirve directamente para medir el impacto de la especulacion sobre un modelo MoE de ~6B activos en una RTX 5090, comparando configuraciones por la opcion `--spec` del motor.
- **Demostraciones de un modelo open source de 125B en GPU de consumo:** el artefacto esta enfocado a la RTX 5090 segun sus etiquetas, de modo que puede usarse para pruebas de concepto academicas o personales sobre cuantizacion por tensor y rendimiento de kernels, no para produccion de alta disponibilidad.
- **Salida estructurada local:** la funcionalidad de structured output de NInfer-all permite usar el modelo como extractor de campos JSON en un pipeline de documentos cuando no se requiere un modelo de vision de mayor escala.
- **Investigacion de arquitecturas hibridas QSA + GDN:** el repositorio da acceso a un montaje real con atencion dispersa y capas Gated DeltaNet cuantizadas de forma diferenciada (Q6_K y Q8_0 en una capa), util para estudiar el efecto de la precision por tipo de capa.
- **Replicar el entorno de cuantizacion:** investigadores interesados en reproducir el artefacto NInfer v3 pueden usar este repo, el modelo base de Unsloth y el código de `iamwavecut/ninfer-all` para validar que la conservacion byte a byte de bloques ggml no degrada la calidad perceptible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card del artefacto ni los metadatos de Hugging Face incluyen mediciones de MMLU, HumanEval, GSM8K u otras métricas; no se debe inferir rendimiento de la etiqueta "RTX-5090" ni del tamano del paquete.

## Requisitos de hardware

- Tamaño del repositorio de 58,7 GB. La inferencia debe prever espacio en disco y en RAM/VRAM igual o superior, junto con la tabla de n-gramas y los 0,9 GB de vision, 2,8 GB de MTP y 339 MB de DFlash2 si se cargan de forma simultanea.
- La model card asocia el artefacto a la RTX 5090 (etiqueta `rtx-5090`) y requiere una build de NInfer-all (release 2026-11-09.2 o posterior, con commit `57395b20b` para el alias de tabla n-grama).
- No se indica cuanta VRAM exacta requiere la configuracion mixta; dado que el trabajo de expertos enrutados en IQ2_S/IQ3_XXS se descarga desde `expert-major`, la contencion de memoria depende de como el motor disponga de expertos en host frente a GPU. No disponible el reparto exacto.
- Opciones de despliegue documentadas: binario de las releases de `iamwavecut/ninfer-all` o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (etiqueta `cuda12.9` para Pascal y Volta).
- vLLM, llama.cpp, Ollama y TGI no figuran como compatibles: las builds estandar de NInfer rechazan este archivo y la model card declara explicitamente que solo funciona en NInfer-all.
- Latencia y throughput estimados: no disponibles; únicamente se menciona el limite de 64 solicitudes concurrentes de la release.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este artefacto ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a la disponibilidad del formato y el tamaño de paquete.

| Modelo | Formato y motor | Tamaño del paquete | Motor de inferencia | Licencia |
|---|---|---|---|---|
| Este artefacto: WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all | NInfer v3 con bloques ggml | 58,7 GB | Solo NInfer-all | qwen-community-license-1.0 |
| unsloth/Qwen3.8-Flash-Next-GGUF (modelo base) | GGUF (Dynamic v3.1 UD-IQ3_XXS) | no disponible | Ecosistema GGUF | licencia del repositorio base |
| incoai/Qwen3.8-Flash-Next-DFlash2 | Borrador especulativo DFlash2 | no disponible | no especificado | no disponible |
| nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF | GGUF Q4_0 | 339 MB | Ecosistema GGUF | no disponible |

No hay disponibles modelos comparables de otros fabricantes con datos de parametros, contexto y pruebas que permitan una comparacion cuantitativa; no se inventan cifras.

## Limitaciones y advertencias

- **Compatibilidad muy restringida:** las builds estandar de NInfer rechazan el archivo y la familia de modelos y los formatos `gguf_*` solo existen en el fork NInfer-all. No es seguro que el artefacto cargue en llama.cpp, Ollama, vLLM o TGI.
- **Licencia `other` con nombre `qwen-community-license-1.0`:** antes de uso comercial es obligatorio leer el archivo LICENSE incluido en el repositorio; la ficha no puede determinar las restricciones concretas.
- **Idiomas no declarados:** los metadatos indican "no disponibles"; no se puede asumir un soporte multilingüe concreto mas alla del de la familia Qwen3.8 subyacente.
- **Riesgo de alucinacion:** cualquier modelo generativo puede producir contenido incorrecto; no hay datos de calibracion ni de evaluacion de veracidad disponibles para este artefacto.
- **Sesgos:** no hay informacion sobre sesgos demograficos, politicos o culturales del modelo base ni del proceso de cuantizacion.
- **N-gramas externos:** el archivo no contiene la tabla de n-gramas; si se omite o se usa una incompatible con el hash esperado, el componente `ngram` no operara como se indica. La tabla debe conseguirse por separado.
- **Reputacion no verificada del autor del artefacto:** con 2.845 descargas y 2 likes, no hay señal de comunidad suficiente para asumir un comportamiento replicado a gran escala en produccion.
- **Cuantizacion mixta agresiva:** los expertos enrutados usan tipos de baja precision como IQ2_S, IQ3_XXS, Q2_0 e IQ4_NL; no hay datos de perdida de calidad frente al checkpoint original.
- **Longitud de contexto no documentada:** no se puede planificar con ventana de contexto sin confirmarlo en el fork o en el modelo base.
- **Artefacto con fecha antigua de creacion (2026-11-10) y ultima actualizacion el 2026-12-24:** pueden aparecer builds posteriores de NInfer-all que cambien el formato.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- NInfer original: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-11-09.2 de NInfer-all: https://github.com/iamwavecut/ninfer-all/tree/2026-11-09.2
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de soporte de tabla n-grama personalizada: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Borrador especulativo DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Borrador DFlash2 en GGUF Q4_0 (nazeshinjite): https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Tabla de n-gramas del modelo: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Contacto del autor del artefacto (sponsorship): https://selit.ski/#contact
