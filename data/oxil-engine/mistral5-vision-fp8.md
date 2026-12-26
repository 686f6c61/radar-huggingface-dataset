# oxil-engine/Mistral5-Vision-FP8

## Resumen

Mistral5-Vision-FP8 es una cuantización autónoma en FP8 E4M3 del torre de visión (vision tower) de Pixtral, extraída del modelo mixto de expertos `mistralai/NemoChonk-Nano-95B-A7B-Preview` y publicada por el usuario oxil-engine. El paquete contiene únicamente el codificador visual (`vision_encoder`, `patch_merger` y `vision_language_adapter`) y está pensado para acoplarse a cualquier empaquetado OXIL de texto de Mistral 5, de forma que el modelo pueda procesar imágenes sin necesidad de cargar los pesos visuales en BF16.

La relevancia del artefacto es práctica: reduce el peso en disco del torre de visión de 3,110 GiB (3,339 GB) en BF16 a 1,605 GiB (1,723 GB), un 48,4 % menos, manteniendo una fidelidad numérica alta (coseno mínimo 0,999640 y error L2 relativo máximo de 0,02684) y una política de carga perezosa que deja el consumo de RAM en reposo en 0,0 MiB. Está orientado a Apple Silicon mediante Metal 4 y se distribuye con licencia Apache 2.0.

El repositorio tiene un tamaño de 1,7 GB y el Hub reporta 1.721.749.504 parámetros en los pesos (aproximadamente 1,72 mil millones), cifra coherente con el citado tamaño en disco. No se dispone de información sobre la longitud de contexto, los idiomas soportados ni el pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer de 30 bloques tipo Pixtral (codificador visual + patch merger + adaptador vision-lenguaje) |
| Parametros totales | 1.721.749.504 (según metadatos del Hub) |
| Parametros activos | No aplica: el paquete contiene solo el torre de visión, no un MoE completo |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3fn + UE8M0 en bloques de 32 para 213 capas lineales 2D; 62 pesos RMSNorm y `patch_conv` en BF16 exacto (2,66 MB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El paquete reproduce la torre de visión de Pixtral con 30 bloques de Vision Transformer, incluyendo el codificador visual propiamente dicho, el `patch_merger` que reduce la secuencia de parches y el adaptador vision-lenguaje que proyecta las representaciones visuales al espacio del modelo de texto. La cuantización aplica FP8 E4M3fn con escalas UE8M0 en bloques de 32 sobre 213 capas lineales 2D, mientras que la convolución de parches (`patch_conv`) y 62 pesos RMSNorm se conservan en BF16 exacto (2,66 MB en total) para evitar degradaciones en capas sensibles.

La carga es estrictamente perezosa mediante mmap bajo demanda: los pesos se mapean solo ante peticiones con imagen y se liberan con `madvise(MADV_DONTNEED)` y `munmap` tras la codificación, lo que explica el consumo de 0,0 MiB en reposo dentro del runtime OXIL. No se dispone de información sobre la composición del dataset de entrenamiento del modelo base, el número de tokens utilizados ni sobre fases de RLHF o DPO, ya que este repositorio es una redistribución cuantizada de un componente de un modelo ajeno.

## Capacidades

- Codificación de imágenes para modelos de lenguaje: transforma imágenes en representaciones visuales consumibles por los empaquetados OXIL de texto de Mistral 5.
- Integración automática mediante descubrimiento por OXIL en paquetes como `Mistral 5 OXIL Lite 26.0 GB`, `Q2.5-FITQ` y `Q3-MTP`, sin regresiones en el comportamiento del texto.
- Inferencia acelerada en Apple Silicon mediante Metal 4, con sustrato nativo para el runtime OXIL.
- Gestión de memoria bajo demanda: mapeo únicamente durante peticiones con imagen y liberación inmediata al terminar la codificación.
- No incluye capacidades de generación de texto, tool calling, agentes ni audio por sí solo: el paquete solo aporta el componente visual y depende de un modelo de texto compatible para el resto de tareas.
- No se dispone de información sobre soporte multilingüe o capacidades de razonamiento visual específicas del modelo base.

## Casos de uso

- Inferencia multimodal en Apple Silicon: el paquete se integra en OXIL sobre modelos de texto Mistral 5 y permite procesar imágenes en equipos basados en chips Apple M con Metal 4, sin cargar el torre de visión en BF16 y con un perfil de memoria en reposo nulo.
- Servicios de visión bajo demanda: al liberar los pesos tras cada codificación, es adecuado para entornos donde las peticiones con imagen son esporádicas y el presupuesto de memoria residente es reducido.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantización FP8 E4M3 con UE8M0 en pipelinas de visión sobre un mismo modelo base.
- Distribuciones ligeras de modelos multimodales: reduce casi a la mitad el tamaño del componente visual para repositorios, contenedores o artefactos de despliegue.
- Pipelines de análisis documental o de imagen en local: cuando un empaquetado de texto Mistral 5 requiere entrada de imagen, este paquete aporta la parte visual sin aumentar significativamente la huella en disco.
- Prototipado de agentes multimodales: en combinación con el modelo de texto, permite construir prototipos sobre OXIL que alternan peticiones de texto e imagen con recuperación automática del torre de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos aportados son las métricas de fidelidad de la cuantización: `worst_cosine = 0.999640` y `worst_rel_l2 = 0.02684` sobre las capas cuantizadas.

## Requisitos de hardware

- Huella en disco: 1,605 GiB (1,723 GB), frente a 3,110 GiB (3,339 GB) del original en BF16.
- VRAM/RAM en inferencia: no se publican cifras concretas; la carga es perezosa vía mmap, con 0,0 MiB en reposo y asignación únicamente durante el procesamiento de la imagen.
- Plataformas objetivo: Apple Silicon con Metal 4; el runtime indicado es OXIL (versión 0.2.5 o superior).
- GPU de NVIDIA o de clase centro de datos: no se indica compatibilidad; el repositorio está etiquetado para Metal y Apple Silicon.
- Opciones de despliegue: `oxil models pull mistral5-vision` para instalación independiente o mediante `oxil models pull mistral5-lite` para su empaquetado automático. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| oxil-engine/Mistral5-Vision-FP8 | 1.721.749.504 | No disponible | Apache 2.0 | safetensors | Torre de visión FP8 E4M3 para OXIL en Apple Silicon |
| Torrade de visión BF16 de NemoChonk-Nano-95B-A7B-Preview | No disponible | No disponible | No disponible | No disponible | Referencia original; 3,110 GiB en BF16 |
| Mistral 5 OXIL Lite (paquete de texto) | No disponible | No disponible | No disponible | No disponible | Paquete de texto al que se acopla el componente visual |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información suministrada.

## Limitaciones y advertencias

- No es un modelo completo: solo contiene el torre de visión y depende de un paquete de texto OXIL compatible para generar respuestas.
- No se ha publicado información sobre sesgos ni sobre el dataset de entrenamiento del modelo base.
- Riesgo de alucinación: no evaluable con la información disponible; el componente visual no genera texto por sí mismo.
- Limitaciones de Idioma: los idiomas soportados no están declarados.
- La cuantización introduce un error cuantificable (L2 relativo máximo 0,02684); congelar columnas sensibles a BF16 es una decisión de diseño que no exime de validar la calidad percibida en tareas visuales concretas.
- Dependencia de entorno: la inferencia está pensada para OXIL (>= 0.2.5) y Apple Silicon con Metal 4; no se garantiza su uso en otros runtimes.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos redistribuidos deben verificarse individualmente antes de producción.
- Sin garantía de rendimiento en centros de datos: no hay información sobre latencia o throughput ni sobre GPU de NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oxil-engine/Mistral5-Vision-FP8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
