# WaveCut/Edge0-145B-NVFP4-NInfer-all

## Resumen

Edge0-145B-NVFP4-NInfer-all es un artefacto de cuantización en formato NInfer v3 del modelo Edge0-145B-NVFP4, publicado por el usuario WaveCut el 13 de noviembre de 2026. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE latente ("latent-moe"), construido sobre el esqueleto de Qwen3.8-Flash-Next, que el autor describe como compuesto por Gated DeltaNet, atención dispersa, hiperconexiones, embeddings de n-gramas, un bloque MTP y un router con experto compartido.

La relevancia de este artefacto es de empaquetado e inferencia más que de investigación: redistribuye los pesos del modelo original en bloques ggml NVFP4, tablas Q8_0 para codificadores y decodificadores de grupo, el bloque MTP en Q2_0 y la torre de visión en BF16, con un tamaño de repositorio de 58,4 GB. Su uso comercial está sujeto a la licencia edge0-community-model-license-1.0.

Advertencia clave: el autor declara explícitamente que el artefacto solo funciona en su fork NInfer-all y que las builds estándar de NInfer lo rechazan. No hay datos publicados de benchmarks, idiomas ni requisitos de hardware en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE latente sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hiperconexiones, router, experto compartido, bloque MTP) |
| Parámetros totales | 145B (según el nombre del modelo); desglose exacto no disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (bloques `gguf_nvfp4`, 64 valores en 36 bytes con cuatro escalas UE4M3), Q8_0 (codificadores/decodificadores de grupo y matrices del MTP), Q2_0 (expertos del MTP), BF16 (torre de visión) |
| Idiomas soportados | No disponible |
| Licencia | edge0-community-model-license-1.0 (`license: other`) |
| Formato de pesos | GGUF con bloques personalizados (`gguf_nvfp4`, `gguf_q2_0`), más `latent_dense_q8.bin` y `labels.bin` |

## Arquitectura y entrenamiento

El modelo mantiene el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet, atención dispersa, hiperconexiones, tabla de embeddings de n-gramas, router, experto compartido y bloque MTP (multi-token prediction). La modificación propia de Edge0 es que cada una de las 48 capas de texto sustituye sus 512 expertos enrutados por expertos latentes: cada experto pertenece a uno de 8 grupos y opera en la anchura latente de su grupo (1792), que un codificador y un decodificador de grupo proyectan desde y hacia la dimensión del modelo (2560).

El artefacto conserva los bloques de la release byte a byte y el motor los multiplica en sitio. Incluye la torre de visión de Qwen3.8-Flash-Next en BF16 (0,9 GB, 27 bloques de anchura 1152, fusionando parches 2×2 a los 2560 del modelo de texto) procedente de `mmproj-Qwen3.8-Flash-Next-BF16.gguf` de ISTA-DASLab, junto con los preprocesadores de imagen y vídeo de Qwen/Qwen3.8-Flash-Next. La tabla de n-gramas no está incluida: el modelo identifica su tabla por el hash SHA-256 de sus filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`), publicada aparte en WaveCut/Edge0-ngram-table-FP8-NInfer-all. No hay información disponible sobre el número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto y comprensión de imagen (pipeline image-text-to-text).
- Procesamiento de vídeo según los preprocesadores de Qwen3.8-Flash-Next; capacidades concretas no detalladas.
- Razonamiento multi-paso implícito en el bloque MTP de predicción multi-token, según la arquitectura declarada.
- Soporte de tool calling y function calling: no disponible en la documentación.
- Capacidades de agente: no disponibles.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en local o en servidor propio: el artefacto integra texto y torre de visión en un único paquete de 58,4 GB, lo que permite desplegar un modelo image-text-to-text sin ensamblar componentes por separado.
- Procesamiento de documentos con imágenes: al soportar image-text-to-text, puede usarse para extraer información de capturas, formularios escaneados o diagramas combinando visión y generación de texto, siempre que se disponga de hardware capaz de cargar el modelo.
- Despliegue con NVFP4 en GPUs con soporte de precisión de 4 bits: el formato NVFP4 (64 valores en 36 bytes) reduce drásticamente el ancho de banda de memoria frente a BF16, lo que lo hace adecuado para entornos donde la VRAM es el cuello de botella.
- Experimentación con arquitecturas MoE latentes: el artefacto conserva los expertos latentes, codificadores/decodificadores de grupo y etiquetas de grupo, por lo que sirve para investigar el comportamiento de esta variante arquitectónica frente a MoE estándar.
- Evaluación de la cadena de conversión con NInfer-all: el autor documenta el proceso de conversión en su guía de Edge0, lo que lo convierte en referencia práctica para convertir releases propios a bloques `gguf_nvfp4`.
- Sustitución de tabla n-gramas para ajustar memoria y calidad: el motor compatible lee cualquier tabla del mismo hash y geometría, permitiendo elegir entre la tabla FP8 y la IQ4_NL de 26,92 GiB con un impacto medido de +0,87% en perplejidad.
- Pipeline de vídeo o imagen con preprocesado Qwen: al incluir las configuraciones de preprocesador de imagen y vídeo de Qwen3.8-Flash-Next, puede integrarse en flujos que ya esperan ese formato de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato medido que aparece en la model card es de perplejidad sobre los primeros 40 KB de WikiText con KV INT8: 3,094717 con la tabla de n-gramas IQ4_NL de Flash-Next frente a 3,067910 con la tabla FP8 (+0,87%).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 58,4 GB, de los cuales 47,6 GB corresponden a los expertos enrutados en NVFP4, 3,74 GB a codificadores/decodificadores (Q8_0) y 0,9 GB a la torre de visión (BF16), por lo que el modelo completo no cabe en una GPU de consumo.
- GPUs recomendadas: no disponible; el autor menciona imágenes Docker con CUDA 13.4 para tarjetas recientes y CUDA 12.9 para Pascal y Volta, lo que indica soporte de generaciones antiguas.
- GPU de consumo: no disponible; el tamaño del artefacto sugiere que no cabe en una única GPU de consumo.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), disponible desde sus releases de GitHub o mediante la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). Las builds estándar de NInfer rechazan el archivo.
- Latencia y throughput: no disponibles.
- Dependencia adicional: se necesita una tabla de n-gramas externa (WaveCut/Edge0-ngram-table-FP8-NInfer-all o la tabla IQ4_NL de Qwen3.8-Flash-Next de 26,92 GiB) porque no está incluida en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Edge0-145B-NVFP4-NInfer-all | 145B (nombre) | No disponible | edge0-community-model-license-1.0 | HF, solo NInfer-all | Cuantización NVFP4 con MoE latente y torre de visión BF16 |
| Edge0-145B-NVFP4 (modelo base) | 145B (nombre) | No disponible | No disponible | HF | Release original del que se deriva este artefacto |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | HF (Qwen) | Origen del esqueleto, router, MTP y torre de visión |

No se dispone de datos de rendimiento comparados para ninguno de los modelos citados.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo lo carga NInfer-all desde el commit `72d1d8e04`; la versión estándar de NInfer lo rechaza, lo que impide usar el ecosistema habitual de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Dependencia externa obligatoria: la tabla de n-gramas no está en el repositorio y debe descargarse por separado (FP8 o IQ4_NL), lo que añade hasta 26,92 GiB adicionales en el caso de la tabla IQ4_NL.
- Licencia: edge0-community-model-license-1.0 es una licencia "other" cuyo texto no se detalla en la información disponible; hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- Idiomas: no se especifican idiomas soportados, por lo que no se puede garantizar cobertura multilingüe.
- Longitud de contexto desconocida: no permite planificar casos de uso que dependan de ventanas largas.
- Riesgo de alucinación: no hay información de evaluaciones de fiabilidad; como cualquier modelo generativo, requiere validación en producción.
- Sesgos: no disponibles.
- Estabilidad del ecosistema: el artefacto depende de un fork personal con mantenimiento financiado por el propio autor, que ha solicitado patrocinadores para cubrir los costes de GPU; existe riesgo de discontinuidad.
- Ausencia de benchmarks: no hay datos públicos de MMLU, HumanEval, GSM8K ni similares para evaluar calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-NVFP4-NInfer-all
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guía de Edge0: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Commit de soporte de expertos latentes: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de sustitución de tablas n-gramas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- NInfer original: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
