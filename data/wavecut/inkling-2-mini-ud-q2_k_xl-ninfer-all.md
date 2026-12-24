# WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all

## Resumen
Inkling-2-Mini en formato NInfer-all (artefacto `UD-Q2_K_XL-NInfer-all`) es una cuantización de 2 bits del modelo base Inkling 2 Mini de Thinking Machines, distribuida por el autor WaveCut para su motor de inferencia NInfer-all, un fork de NInfer. El modelo original es un transformer con bucle (looped transformer) de mezcla de expertos (MoE) con 26,4B parámetros totales y 3,4B activos por token, con torre de visión y capacidad de tool calling y razonamiento.

El artefacto mantiene los bloques ggml del GGUF de Unsloth byte a byte (sin recuantizar matrices), añade la torre de visión en Q8_0 y los borradores de decodificación especulativa DSpark y DFlash2, de modo que el motor multiplica los bloques en sitio. Es relevante porque permite ejecutar un MoE de 26,4B con visión y decodificación especulativa en hardware de consumo al precio de 10,8 GB de repositorio, aunque queda atado a un fork de motor concreto.

La cuantización UD-Q2_K_XL es la mayor cuantización de 2 bits de la familia (1,1 GB por encima de UD-IQ1_M). Según Unsloth, su divergencia KL media respecto a UD-Q8_K_XL es de 0,0595 y coincide en el token top en el 91,6% de las posiciones.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) de mezcla de expertos (MoE), con torre de visión |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | 3,4B por token |
| Longitud de contexto | No disponible de forma explícita; se mencionan tablas de 1.024 distancias aprendidas y atención sobre todas las posiciones en capas 5, 11, 17 y 23 |
| Tipos de cuantizacion | UD-Q2_K_XL (2 bits); torre de visión en Q8_0; borrador DFlash2 en Q8_G32; matrices con bloques ggml Q8_0 y Q6_K sin recuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF convertido a artefacto NInfer v3 (librería `ninfer`) |

## Arquitectura y entrenamiento
El modelo es un looped transformer MoE: 24 capas almacenadas que se ejecutan como 48 visitas (preludio capas 0–5, núcleo capas 6–17 repetido tres veces con los mismos pesos y coda capas 18–23), y cada visita mantiene sus propias claves, valores e historiales de convolución. La atención usa 24 cabezas de consulta sobre 8 cabezas KV de dimensión 128, sin rotación, con tabla aprendida de 1.024 distancias y «sinks»; las capas 5, 11, 17 y 23 atienden sobre todas las posiciones y el resto sobre 1.024.

El artefacto no recuantiza: conserva los bloques ggml del GGUF de Unsloth y añade la torre de visión del release en Q8_0, el borrador DSpark y el borrador DFlash2 de incoai (este último con proyecciones pasadas de BF16 a filas de 8 bits en grupos de 32, Q8_G32). No se dispone de datos detallados sobre el corpus de entrenamiento, número de tokens ni uso de RLHF/DPO.

## Capacidades
- Generación de texto y razonamiento, con bloques de razonamiento propios del modelo (etiquetas think gestionadas por el motor).
- Entrada de imágenes mediante la torre de visión del release (pipeline `image-text-to-text`).
- Tool calling con bloques JSON devueltos como llamadas de herramienta en formato OpenAI, salida estructurada y argumentos de herramienta estrictos.
- Decisiones tipadas y reranking.
- Decodificación especulativa con borrador DSpark (activo por defecto con una sola petición), borrador DFlash2 (`--spec dflash2`) o por búsqueda en contexto.
- Servicio concurrente: de una a 64 peticiones con reutilización de prefijo de prompt.
- Enrutado de expertos en GPU, en memoria anfitriona fijada (pinned) o leídos directamente desde el fichero.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repositorio).

## Casos de uso
- Asistente multimodal de consumo: análisis de capturas, diagramas o documentos escaneados mediante la torre de visión en Q8_0, ejecutable en una GPU de 12–16 GB gracias a la cuantización de 2 bits.
- Atención al cliente automatizada con varias sesiones simultáneas: el motor soporta hasta 64 peticiones concurrentes con reutilización de prefijo, adecuado para un servidor de chat multi-turno con system prompt fijo.
- Pipelines de agentes con tool calling: los bloques JSON de llamada se devuelven como llamadas OpenAI, lo que facilita integrarlo en frameworks de agentes existentes y encadenar varios pasos de razonamiento.
- Generación y refactorización de código asistida: el modo de razonamiento del modelo y la salida estructurada permiten integrarlo en tareas de revisión o extracción de datos dentro de CI/CD.
- Extracción estructurada de información desde imágenes: facturas, formularios y tickets combinando visión y salida JSON estricta con argumentos validados.
- Reranking y clasificación con decisiones tipadas en un motor de búsqueda o RAG, aprovechando la API de reranking del motor.
- Investigación sobre looped transformers y decodificación especulativa: la variante incluye los borradores DSpark y DFlash2 para experimentar con estrategias de aceleración sobre el mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad de la cuantización es el publicado por Unsloth: divergencia KL media de 0,0595 respecto a UD-Q8_K_XL y coincidencia en el token top en el 91,6% de las posiciones.

## Requisitos de hardware
- VRAM estimada: repositorio de 10,8 GB; otros artefactos de la misma serie van de 8,9 GiB (UD-IQ1_M) a 19,1 GiB (UD-Q8_K_XL), por lo que esta variante ronda los 10–11 GiB de pesos.
- Cabe en GPU de consumo de 12–16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti 16 GB, RTX 4080/4090), con margen según el contexto y la caché KV; el mecanismo de expertos en memoria anfitriona fijada o leídos del fichero permite delegar parte de los pesos a RAM/almacenamiento.
- GPU de datacenter (A100, H100) recomendadas si se necesita alta concurrencia (hasta 64 peticiones) o contextos largos.
- Despliegue: exclusivamente mediante NInfer-all (rama `master` de iamwavecut/ninfer-all), instalable desde sus releases o con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta). El NInfer upstream no soporta este fichero; llama.cpp mainline necesita la release `2026-11-24.1` o posterior para el borrador DSpark y `2026-11-24.7` o posterior para `--spec dflash2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini UD-Q2_K_XL NInfer-all (este) | 26,4B totales / 3,4B activos | No disponible | KL 0,0595 frente a Q8; top-1 91,6% | Apache 2.0 | Solo NInfer-all |
| Inkling-2-Mini UD-IQ1_M NInfer-all | 26,4B / 3,4B | No disponible | 1,1 GB menos de tamaño, fidelidad inferior esperada | Apache 2.0 | NInfer-all, 8,9 GiB |
| Inkling-2-Mini UD-Q8_K_XL NInfer-all | 26,4B / 3,4B | No disponible | Referencia de fidelidad (19,1 GiB) | Apache 2.0 | NInfer-all |
| Inkling-2-Mini original (thinkingmachines) | 26,4B / 3,4B | No disponible | No disponible | No disponible en el repo | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias
- El artefacto solo funciona con NInfer-all, fork no oficial de NInfer; el NInfer upstream lo rechaza y llama.cpp mainline requiere versiones muy recientes (`2026-11-24.1` o posterior, y `2026-11-24.7` o posterior para DFlash2).
- La cuantización de 2 bits introduce pérdida de calidad medible: divergencia KL de 0,0595 frente a Q8 y 8,4% de posiciones con token top distinto; para tareas sensibles conviene usar UD-IQ4_XS o superiores.
- Riesgo de alucinación no evaluado en la información disponible; el modelo base es de razonamiento y puede generar bloques de pensamiento extensos.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la condición de funcionar solo en un fork comunitario con soporte limitado añade riesgo de mantenimiento en producción.
- La longitud máxima de contexto y la calidad de la visión cuantizada (Q8_0) no están documentadas en el repositorio.
- El autor solicita patrocinio para costes de alquiler de GPU de NInfer-all, lo que sugiere un proyecto personal con continuidad incierta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q2_K_XL-NInfer-all
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Variantes de la serie: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ1_M-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ2_S-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-GSQ-RCO-IQ3_S-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-APEX-I-MiniPlus-V2.1-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q3_K_XL-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Inkling-2-Mini-UD-Q8_K_XL-NInfer-all
