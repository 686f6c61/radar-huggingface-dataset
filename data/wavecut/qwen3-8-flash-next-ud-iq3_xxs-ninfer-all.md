# WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all

## Resumen

Qwen3.8-Flash-Next es un modelo de mezcla de expertos (MoE) de 125.000 millones de parametros totales y aproximadamente 6.000 millones de parametros activos por token, desarrollado en la familia Qwen. La arquitectura combina 48 capas de 512 expertos enrutados (10 activos por token), 12 capas de atencion dispersa (QSA) y 36 capas de Gated DeltaNet, lo que reduce de forma sustancial el coste de inferencia frente a un modelo denso de tamano equivalente.

Esta ficha corresponde a la cuantizacion **UD-IQ3_XXS en formato GGUF** publicada por el usuario WaveCut, derivada de la version de Unsloth (`unsloth/Qwen3.8-Flash-Next-GGUF`) y empaquetada como artefacto para **NInfer-all**, un fork de NInfer. El repositorio ocupa 58,7 GB e incluye ademas la torre de vision en BF16 (0,9 GB), el bloque MTP (2,8 GB) y un drafter DFlash2 en Q4_0 (339 MB) para decodificacion especulativa.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de 125B con cuantizacion mixta de precision (IQ2_S, IQ3_XXS, IQ4_XS, IQ4_NL, Q2_0, Q6_K, Q8_0) en hardware de gama alta de consumo, como una RTX 5090, algo impracticable con los pesos originales en BF16. La licencia es la Qwen Community License 1.0, con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: transformer con 12 capas de atencion dispersa (QSA) y 36 capas de Gated DeltaNet; 48 capas, 512 expertos enrutados por capa |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | ~6.000 millones (6B) por token; 10 expertos activos de 512 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: IQ2_S (26 capas gate/up), IQ3_XXS (21), IQ4_XS (1), IQ4_NL (45 down), Q2_0 (3 down), Q6_K, Q8_0, BF16 (router, indexer, normas, controles) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (tag `license: other`) |
| Formato de pesos | GGUF (artefacto NInfer v3); incluye `mmproj-BF16.gguf`, bloque MTP Q8_0 y drafter DFlash2 Q4_0 |

## Arquitectura y entrenamiento

El modelo es un MoE de 125B parametros con 48 capas y 512 expertos enrutados por capa, de los cuales 10 se activan por token, resultando en unos 6B parametros activos. La arquitectura hibrida alterna 12 capas de atencion dispersa (QSA, con proyecciones Q6_K e indexador en BF16) con 36 capas de Gated DeltaNet (Q6_K, con una capa en Q8_0 para query, key, value y gate), lo que combina atencion clasica con mecanismos de estado lineal para reducir coste computacional en secuencias largas.

La cuantizacion es mixta y asigna un tipo ggml distinto a cada tensor: los expertos enrutados usan IQ2_S, IQ3_XXS e IQ4_XS en las proyecciones gate y up, e IQ4_NL y Q2_0 en las proyecciones down; los expertos compartidos usan Q6_K y Q8_0; el router se mantiene en BF16; las proyecciones de hiper-conexion se cuantizan a Q8_0 (las matrices de inyeccion se recuantizan desde F32 con redondeo de referencia de ggml). Los controles GDN, normas, convolucion, `A_log` y `dt_bias` se restauran en BF16/FP32. El artefacto incluye el bloque MTP (multi-token prediction) en Q8_0 y el drafter DFlash2 de incoai en Q4_0, que NInfer-all usa para decodificacion especulativa salvo que `--spec` indique lo contrario. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con arquitectura MoE de bajo coste por token.
- Procesamiento de imagen y video: el pipeline es `image-text-to-text` y se incluye la torre de vision en BF16 junto con las configuraciones de preprocesado de imagen y video.
- Codigo y matematicas: capacidades inferidas de la familia Qwen3.8, sin datos de benchmarks en la informacion disponible.
- Decodificacion especulativa mediante bloque MTP y drafter DFlash2, con soporte de hasta ocho peticiones concurrentes en NInfer-all.
- Reutilizacion de prefijo de prompt y salida estructurada (structured output) segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- **Inferencia multimodal en estacion de trabajo con RTX 5090**: el artefacto esta etiquetado explicitamente para RTX 5090 y permite ejecutar un modelo de 125B con cuantizacion IQ3_XXS en una unica GPU de consumo, gestionando entrada de imagen y texto mediante la torre de vision incluida.
- **Servicio de chat concurrente de baja latencia**: NInfer-all soporta hasta ocho peticiones concurrentes con reutilizacion de prefijo de prompt, adecuado para atender varios usuarios simultaneos en un servidor con una o dos GPU.
- **Generacion de codigo con salida estructurada**: la salida estructurada y el bloque MTP permiten integrar el modelo en pipelines de CI/CD que requieran respuestas en JSON o formatos fijos con menor latencia.
- **Analisis de imagenes y video en local**: la torre de vision en BF16 y las configuraciones de preprocesado de video habilitan tareas de descripcion, extraccion de informacion y respuesta a preguntas sobre contenido visual sin salida a la nube.
- **Prototipado de agentes con decodificacion especulativa**: el drafter DFlash2 en Q4_0 y el bloque MTP reducen el coste de generacion en tareas de varios pasos, utiles para experimentar con agentes antes de pasar a despliegue con pesos sin cuantizar.
- **Evaluacion comparativa de cuantizaciones**: al mantener los bloques ggml byte a byte del GGUF de Unsloth (salvo las matrices de inyeccion de hiper-conexion), sirve para medir el impacto de IQ3_XXS frente a otras cuantizaciones sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 58,7 GB; el artefacto principal de pesos ronda los 55 GB, mas 0,9 GB de torre de vision, 2,8 GB de bloque MTP y 339 MB del drafter DFlash2. Se requiere una GPU con al menos 64 GB de VRAM para cargar todo el conjunto, o bien descarga parcial de componentes opcionales.
- **GPU recomendadas**: RTX 5090 (etiqueta explicita del autor), A100 80GB, H100 80GB, RTX PRO 6000. En GPUs de 24-48 GB no cabe el conjunto completo.
- **Consumer GPU**: si, en RTX 5090 (32 GB) solo si se prescinde de componentes opcionales y se reduce contexto; el autor lo etiqueta como objetivo principal.
- **Opciones de despliegue**: NInfer-all (fork de iamwavecut, builds desde 2026-11-09.2 o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). Las builds estandar de NInfer rechazan este archivo porque la familia de modelo y los formatos `gguf_*` solo existen en el fork. No se indica compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- **Latencia y throughput**: no disponibles. La model card menciona hasta ocho peticiones concurrentes, reutilizacion de prefijo y decodificacion especulativa con DFlash2, sin cifras concretas.
- **Dependencia externa**: la tabla n-gram no esta incluida en el repositorio; debe descargarse por separado desde `WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all` (o una tabla equivalente con el mismo hash SHA-256 `dd55c289…6cc3`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (este artefacto, UD-IQ3_XXS) | 125B totales / ~6B activos | no disponible | Qwen Community License 1.0 | GGUF para NInfer-all |
| Qwen3.8-Flash-Next (Unsloth GGUF base) | 125B totales / ~6B activos | no disponible | Qwen Community License 1.0 | GGUF para llama.cpp y derivados |
| Qwen3.8-Flash-Next (pesos originales) | 125B totales / ~6B activos | no disponible | Qwen Community License 1.0 | safetensors, requiere BF16 |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el archivo solo funciona con NInfer-all; las builds estandar de NInfer lo rechazan. No hay evidencia de soporte en llama.cpp, vLLM u otros motores.
- **Dependencia de un fork mantenido por un particular**: el autor declara que financia los alquileres de GPU de su bolsillo y busca patrocinadores a largo plazo, lo que supone un riesgo de continuidad para produccion.
- **Componente externo obligatorio**: la tabla n-gram no esta en el repositorio y debe obtenerse por separado; sin ella el modelo no arranca correctamente.
- **Cuantizacion agresiva**: los expertos enrutados usan IQ2_S e IQ3_XXS en la mayoria de capas, lo que puede degradar la calidad frente a pesos BF16 o cuantizaciones de mayor precision; no hay benchmarks publicados que cuantifiquen la perdida.
- **Riesgo de alucinacion**: no evaluado en la informacion disponible; aplican los riesgos habituales de modelos de lenguaje de gran escala.
- **Idiomas**: no se especifican los idiomas soportados.
- **Contexto**: la longitud de contexto no esta indicada en la informacion disponible.
- **Licencia**: Qwen Community License 1.0 impone restricciones para uso comercial; es necesario revisar el texto de la licencia antes de desplegar en produccion.
- **Sesgos**: no se documentan sesgos conocidos en la informacion proporcionada.
- **Fecha de creacion**: el repositorio se creo el 2026-11-10 y se actualizo el 2026-12-17; la build compatible de NInfer-all es la 2026-12-17.4.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Tabla n-gram FP8 (alternativa): https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 GGUF: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- Contacto del autor: https://selit.ski/#contact
