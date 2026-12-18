# WaveCut/Edge0-145B-q3k-NInfer-v3

## Resumen

Edge0-145B-q3k-NInfer-v3 es un artefacto cuantizado en formato propietario NInfer v3 del modelo Edge0-145B-q3k, publicado por el usuario WaveCut. No es un modelo entrenado desde cero, sino una conversión de pesos del release original de Edge0 (modelo base `Edge0/Edge0-145B-q3k`) a un formato optimizado para el motor de inferencia NInfer-all, un fork comunitario de NInfer mantenido por iamwavecut. El modelo pertenece a la familia Edge0, que hereda la arquitectura Qwen3.8-Flash-Next y sustituye los expertos enrutados clásicos por expertos latentes agrupados en 8 grupos.

La relevancia de este artefacto es fundamentalmente de infraestructura: permite ejecutar un modelo MoE de 145.000 millones de parámetros en hardware más modesto gracias a la cuantización Q3_K/IQ4_NL de los expertos y a un formato de archivo único (`.ninfer`) de aproximadamente 50 GB, frente a los 101 GB del repositorio completo. Incorpora además la torre de visión de Qwen3.8-Flash-Next en BF16 y el bloque MTP (multi-token prediction), lo que habilita inferencia multimodal imagen-texto y decodificación especulativa.

El modelo está pensado para usuarios avanzados que despliegan modelos MoE grandes en local o en infraestructura propia con el runtime NInfer-all. Su licencia comunitaria y su dependencia de un fork específico del motor lo hacen poco adecuado para producción estándar sin evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con expertos latentes (latent MoE) sobre esqueleto Qwen3.8-Flash-Next: Gated DeltaNet, atención dispersa, hyper-connections, router, experto compartido y bloque MTP |
| Parametros totales | 145B (según nombre del modelo; no se detalla desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K (gate y up de expertos), IQ4_NL (down de expertos), Q8_0 (codificadores/decodificadores de grupo y matrices MTP), Q2_0 (expertos MTP), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3); componentes internos en bloques GGUF/ggml |

## Arquitectura y entrenamiento

El modelo mantiene el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet (atención lineal recurrente), atención dispersa, hyper-connections, un router, un experto compartido, una tabla de embeddings n-gram y un bloque MTP para predicción multi-token. La innovación principal de Edge0 es la sustitución de los 512 expertos enrutados por capa (48 capas) por expertos latentes: cada experto pertenece a uno de 8 grupos y opera en una anchura latente de 1792 dimensiones, con un codificador y decodificador de grupo que proyectan desde y hacia las 2560 dimensiones del modelo. Esto reduce el coste computacional y de memoria de los expertos.

Este artefacto concreto no aporta entrenamiento nuevo: conserva los bloques del release original byte a byte y el motor NInfer-all los multiplica in situ. La torre de visión proviene de Qwen3.8-Flash-Next (fichero `mmproj-Qwen3.8-Flash-Next-BF16.gguf` de ISTA-DASLab), con 27 bloques de anchura 1152 que fusionan parches 2×2 a las 2560 dimensiones del modelo de texto. La tabla n-gram no está incluida en el archivo: el modelo la referencia por el SHA-256 de sus filas y debe descargarse por separado (`WaveCut/Edge0-ngram-table-FP8-NInfer-all`). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en el modelo de texto subyacente (heredado de Qwen3.8-Flash-Next).
- Capacidad multimodal imagen-texto: incluye torre de visión en BF16 y pipeline `image-text-to-text`.
- Soporte de vídeo a través de la configuración de preprocesador de imagen y vídeo de Qwen3.8-Flash-Next.
- Predicción multi-token (bloque MTP) para decodificación especulativa y mayor throughput.
- Tabla de embeddings n-gram para mejorar la modelización de secuencias locales (requiere descarga separada).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y uso agéntico: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de 145B en hardware propio: gracias a la cuantización Q3_K/IQ4_NL y al archivo único de ~50 GB, el modelo puede cargarse en GPUs con 48-80 GB de VRAM usando NInfer-all, algo inviable con pesos en BF16.
- Análisis de imágenes y documentos con texto: la torre de visión integrada permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas en pipelines de procesamiento documental.
- Investigación sobre arquitecturas MoE latentes: el artefacto sirve para reproducir y medir el comportamiento de los expertos latentes agrupados en 8 grupos frente a MoE clásicos, comparando perplejidad y latencia.
- Evaluación de decodificación especulativa con MTP: el bloque MTP incluido permite medir aceleraciones de throughput en el runtime NInfer-all frente a decodificación autorregresiva estándar.
- Prototipado de asistentes multimodales en entornos de investigación: combinando visión y texto en un único archivo `.ninfer`, se pueden construir demos de chat con imágenes sin gestionar múltiples ficheros de pesos.
- Benchmarking de cuantizaciones: el artefacto documenta perplejidad (3,145938 frente a 3,127031 con tabla FP8, +0,60% en los primeros 40 KB de WikiText con KV INT8), lo que permite comparar configuraciones de cuantización de la tabla n-gram.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es de perplejidad sobre los primeros 40 KB de WikiText con KV en INT8: 3,145938 usando la tabla n-gram IQ4_NL de 26,92 GiB frente a 3,127031 con la tabla FP8 (+0,60%).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `.ninfer` ocupa aproximadamente 50 GB; se necesita VRAM suficiente para cargar los pesos más la caché KV. Con cuantización Q3_K/IQ4_NL de expertos, el mínimo práctico ronda los 48-64 GB, aunque no se especifica oficialmente.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, GPUs de 80 GB (A100, H100) o configuraciones multi-GPU serían las candidatas razonables.
- ¿Cabe en consumer GPU? No en una sola GPU de consumo; requeriría múltiples RTX 4090 (24 GB cada una) o similar, aunque no hay confirmación oficial.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Edge0-145B-q3k-NInfer-v3 (este) | 145B (MoE latente) | no disponible | edge0-community-model-license-1.0 | Solo NInfer-all |
| Edge0/Edge0-145B-q3k (base) | 145B (MoE latente) | no disponible | edge0-community-model-license-1.0 | Release original de Edge0 |
| Qwen3.8-Flash-Next (esqueleto) | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

No se dispone de datos suficientes para comparar rendimiento entre estos modelos; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Dependencia crítica de NInfer-all: las builds estándar de NInfer rechazan el archivo; los expertos latentes y los formatos `gguf_*` solo existen en el fork desde el commit `72d1d8e04`. Esto limita la portabilidad y el soporte.
- La tabla n-gram no está incluida en el archivo y debe descargarse por separado (`WaveCut/Edge0-ngram-table-FP8-NInfer-all`); sin ella el modelo puede degradarse.
- Licencia comunitaria `edge0-community-model-license-1.0`: deben revisarse las restricciones de uso comercial antes de desplegar en producción.
- Riesgo de alucinación y sesgos: no hay información publicada sobre evaluación de sesgos ni tasas de alucinación.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Proyecto comunitario con mantenimiento dependiente de financiación externa (el autor solicita patrocinadores para costes de GPU), lo que supone riesgo de continuidad.
- Cuantización agresiva (Q3_K/IQ4_NL) implica pérdida de calidad frente a pesos originales; no se han publicado evaluaciones exhaustivas de esa degradación.
- Contexto máximo no documentado; no debe asumirse una ventana larga sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-q3k
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL (Qwen3.8-Flash-Next): https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Guía Edge0: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Commit con soporte de expertos latentes: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit con soporte de tablas n-gram por hash: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Contacto del autor: https://selit.ski/#contact
