# TomekkkFir/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de pesos abiertos, multimodal de forma nativa y orientado a agentes, desarrollado por Moonshot AI. Se presenta como el primer modelo de la serie K3.1 y deriva de Kimi K3 mediante post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios. La ficha de Hugging Face analizada corresponde a la réplica publicada por el usuario TomekkkFir (`TomekkkFir/Kimi-K3.1-Pro`), que redistribuye el modelo original de Moonshot AI.

La arquitectura es un transformer de mezcla de expertos (MoE) con 2,8 billones de parámetros totales y 104.000 millones activos por token, 93 capas y una ventana de contexto de 1 millón de tokens. La composición de capas de atención combina 69 capas KDA (atención con decaimiento) y 24 capas Gated DSA (atención dispersa con índice top-k de 2048), lo que permite escalar el contexto sin coste cuadrático completo.

Su relevancia actual radica en que compite en la categoría de modelos frontera de tres billones de parámetros con pesos descargables, algo poco habitual, y en que su entrenamiento está orientado a tareas agénticas: programación, creación 3D, investigación financiera y precisión factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida KDA + Gated DSA |
| Parametros totales | 2,8T (2.800.000 millones) |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (etiqueta `compressed-tensors` en el repo); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | `other`, con nombre de licencia `kimi-k3.1-pro` (texto no incluido en la información disponible) |
| Formato de pesos | safetensors, con `compressed-tensors` y `custom_code` |

Datos adicionales de arquitectura recogidos en la model card: 93 capas (1 densa), dimensión de atención 7168, 96 cabezas de atención, dimensión de cabeza de índice DSA 128 con 32 cabezas de índice y top-k de 2048, dimensión latente MoE 3584, dimensión oculta por experto 3072, 896 expertos con 16 seleccionados por token y 2 expertos compartidos, y vocabulario de 160K tokens. La model card está truncada en el apartado de longitud de contexto, por lo que no se dispone del resto de filas.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de tipo transformer con dos mecanismos de atención diferenciados: 69 capas KDA y 24 capas Gated DSA. La atención DSA (atención dispersa con índice) selecciona los 2048 tokens más relevantes mediante cabezas de índice dedicadas, lo que reduce el coste de atención en contextos de un millón de tokens. El bloque MoE utiliza una dimensión latente de 3584 y 896 expertos, de los cuales se activan 16 por token más 2 expertos compartidos, lo que explica la relación entre los 2,8T de parámetros totales y los 104B activos.

El entrenamiento parte de Kimi K3 y se completa con post-entrenamiento mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream. La model card no detalla el número de tokens de preentrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF o DPO más allá de la mención al refuerzo conjunto. Tampoco se documentan innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 1 millón de tokens.
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con entrada nativa de imágenes.
- Razonamiento y capacidades agénticas: la model card destaca mejoras en tareas de varios pasos y uso de herramientas.
- Programación y generación de código, con mejoras declaradas en coding.
- Creación 3D, según la descripción del autor.
- Investigación financiera y precisión factual, según la descripción del autor.
- Capacidades multilingües: no se especifican los idiomas soportados.
- No se documenta soporte explícito de tool calling ni de modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 1 millón de tokens de contexto, el modelo puede mantener conversaciones multi-turno arrastrando historiales largos, documentación de producto y tickets previos sin truncar.
- Generación de código en producción: su orientación agéntica y las mejoras declaradas en coding permiten integrarlo en pipelines de revisión y generación de parches, aunque el soporte de tool calling no está confirmado en la documentación disponible.
- Análisis de documentos extensos: contratos, informes anuales o expedientes de cientos de miles de tokens caben en una sola ventana, lo que evita estrategias de troceado y recuperación.
- Investigación financiera asistida: la model card menciona mejoras específicas en financial research, aplicable a extracción de métricas de informes y comparación entre ejercicios.
- Creación 3D asistida: dado el soporte multimodal imagen-texto y la mejora declarada en 3D creation, puede usarse para generar descripciones estructuradas o código de escenas a partir de imágenes de referencia.
- Agentes autónomos de varios pasos: el post-entrenamiento con refuerzo conjunto en dominios downstream está orientado a tareas agénticas, adecuado para flujos de planificación y ejecución encadenada.
- Verificación factual sobre corpus internos: la mejora declarada en factual accuracy permite usarlo como capa de contraste sobre bases de conocimiento grandes cargadas en contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1561,4 GB, lo que da una cota inferior del almacenamiento necesario para los pesos en el formato publicado.
- Con 2,8T de parámetros totales, la inferencia en precisión completa requiere un clúster multi-GPU; no cabe en ninguna GPU de consumo.
- La cuantización a 8 bits reduce el peso a aproximadamente 2,8 TB, todavía muy por encima de una GPU individual; se necesitan nodos con múltiples aceleradores.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el despliegue realista exige clústeres de H100, H200 o equivalentes con decenas de aceleradores.
- Opciones de despliegue: el repo declara `transformers` con `custom_code` y `compressed-tensors`, además de `endpoints_compatible`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T / 104B | 1.000.000 tokens | `kimi-k3.1-pro` (other) | Pesos en Hugging Face (réplica de terceros) |
| Kimi K3 | no disponible | no disponible | no disponible | Modelo base del que deriva K3.1 Pro |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- La ficha corresponde a una réplica publicada por un usuario tercero (`TomekkkFir`), no a la cuenta oficial de Moonshot AI; conviene verificar la integridad de los pesos antes de usarlos en producción.
- La licencia es `other` con nombre `kimi-k3.1-pro`; el texto completo no está incluido en la información disponible, por lo que no puede confirmarse si permite uso comercial.
- La model card está truncada: faltan datos de contexto, idiomas y parte de la tabla de especificaciones.
- No hay resultados de benchmarks publicados en la información disponible, lo que impide validar las mejoras declaradas en coding, 3D, finanzas y precisión factual.
- No se documentan sesgos conocidos ni tasas de alucinación.
- El tamaño de 1561,4 GB y los 2,8T de parámetros hacen inviable el despliegue en hardware de consumo y complican incluso el despliegue en un solo nodo.
- El soporte de tool calling y de modo de razonamiento no está confirmado en la documentación disponible.
- Al tratarse de un modelo multimodal, existen riesgos habituales de interpretación errónea de imágenes que no se detallan en la ficha.

## Enlaces

- Repositorio analizado: https://huggingface.co/TomekkkFir/Kimi-K3.1-Pro
- Organización oficial en Hugging Face: https://huggingface.co/moonshotai
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Guía rápida de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Web oficial: https://www.kimi.ai
- Página de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia (referenciada en la model card): https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
