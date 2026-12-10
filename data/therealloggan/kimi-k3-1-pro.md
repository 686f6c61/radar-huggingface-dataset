# TheRealLoggan/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de pesos abiertos nativamente multimodal y orientado a tareas agénticas, desarrollado por Moonshot AI como evolución del Kimi K3. Se trata de un transformer con arquitectura Mixture-of-Experts (MoE) de 2,8 billones de parámetros totales y 104 mil millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos de escala 3T. Su ventana de contexto alcanza el millón de tokens, pensada para flujos de trabajo con documentos extensos, repositorios de código completos y razonamiento multi-paso sostenido.

El modelo se presenta como el primero de la serie K3.1 y ha sido post-entrenado desde Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios. Según la model card, las mejoras se concentran en programación, creación 3D, investigación financiera, precisión factual y capacidades agénticas. La combinación de atención híbrida (KDA y Gated DSA) con un MoE de 896 expertos y 16 expertos seleccionados por token busca equilibrar la capacidad de un modelo de gran escala con un coste de activación contenido.

La relevancia de esta ficha radica en que el repositorio alojado en Hugging Face bajo el identificador `TheRealLoggan/Kimi-K3.1-Pro` es una redistribución de los pesos de Moonshot AI, con un tamaño de repositorio de 1.561,4 GB y cuantización de 8 bits mediante `compressed-tensors`. Conviene tratar esta copia con cautela: el autor del repositorio no coincide con el desarrollador original y la licencia declarada es específica del modelo (`kimi-k3.1-pro`), no una licencia estándar de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida: 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8 billones (2.780.110.363.392 según safetensors) |
| Parametros activos | 104 mil millones por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8 bits (compressed-tensors) en este repositorio; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (licencia propia, etiquetada como `other`) |
| Formato de pesos | safetensors con `compressed-tensors`; requiere `custom_code` en transformers |
| Capas totales | 93 (1 capa densa) |
| Dimensión oculta de atención | 7168 |
| Cabezas de atención | 96 |
| Dimensión de cabeza de índice DSA | 128 |
| Cabezas de índice DSA | 32 |
| Top-K de índice DSA | 2048 |
| Dimensión latente MoE | 3584 |
| Dimensión oculta MoE por experto | 3072 |
| Número de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamaño de vocabulario | 160K |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 1561,4 GB |

## Arquitectura y entrenamiento

Kimi K3.1 Pro emplea un transformer MoE de 93 capas, de las cuales solo una es densa. La composición de atención es híbrida: 69 capas usan KDA (atención con decaimiento, orientada a eficiencia en secuencias largas) y 24 capas usan Gated DSA (atención dispersa con compuerta, con 32 cabezas de índice de dimensión 128 y un Top-K de 2048). Esta mezcla busca reducir el coste computacional de la atención a 1M de tokens sin sacrificar la capacidad de recuperación de información en contextos largos.

El bloque MoE cuenta con 896 expertos de dimensión oculta 3072, de los que se activan 16 por token, más 2 expertos compartidos. La dimensión latente del MoE es 3584 y la dimensión oculta de atención es 7168, con 96 cabezas. El vocabulario es de 160K tokens. Según la model card, el modelo parte de Kimi K3 y se post-entrena con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios, lo que sugiere un pipeline de RL multi-dominio más que un simple RLHF/DPO. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multi-paso, con contexto de hasta 1M de tokens.
- Procesamiento nativo de imagen y texto (pipeline `image-text-to-text`), lo que habilita tareas de visión-lenguaje.
- Programación y generación de código, con mejoras declaradas en coding respecto a Kimi K3.
- Creación 3D, según la model card.
- Investigación financiera y análisis de documentos extensos.
- Precisión factual mejorada mediante post-entrenamiento con RL.
- Capacidades agénticas: razonamiento multi-paso y ejecución de tareas encadenadas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica del modelo lo hace esperable.
- Capacidades multilingües: no disponibles en detalle; el vocabulario de 160K sugiere cobertura amplia, pero no se especifican idiomas.
- Modo de razonamiento extendido (thinking): no confirmado en la información disponible.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir un monorepositorio entero y responder preguntas sobre arquitectura, dependencias y deuda técnica sin fragmentar el código en trozos.
- Asistencia en programación en producción: generación y revisión de código con contexto de múltiples ficheros, integrable en pipelines de CI/CD para revisión automática de pull requests y detección de regresiones.
- Investigación financiera automatizada: extracción y síntesis de información de informes anuales, transcripciones de llamadas de resultados y filings regulatorios, aprovechando la ventana de 1M tokens para comparar ejercicios completos.
- Agentes autónomos multi-paso: orquestación de tareas que requieren planificación, uso de herramientas y verificación de resultados, apoyándose en las capacidades agénticas declaradas.
- Análisis de documentos legales o científicos: revisión de contratos o artículos largos con preguntas de detalle que exigen recuperar información distribuida a lo largo de cientos de páginas.
- Creación 3D y diseño asistido: generación de descripciones estructuradas y asistencia en flujos de modelado, según la capacidad declarada en la model card.
- Atención al cliente con historial largo: conversaciones multi-turno con memoria de interacciones previas extensas gracias al contexto de 1M tokens.
- Procesamiento de imagen y texto combinados: extracción de información de capturas, diagramas o documentos escaneados junto con texto asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 2,8 billones de parámetros en 8 bits, los pesos ocupan aproximadamente 2,8 TB; no cabe en ninguna GPU individual ni en configuraciones consumer. Se requiere un clúster multi-nodo con agregación de memoria.
- GPU recomendadas: H100, H200 o B200 en configuraciones multi-nodo; A100 de 80 GB en clústeres grandes. El despliegue en una sola máquina de 8 GPU es inviable con estos pesos.
- Consumer GPU: no cabe en ninguna GPU de consumo (RTX 4090, 3090, etc.) ni en estaciones de trabajo con 4 GPU.
- Opciones de despliegue: transformers con `custom_code` y `compressed-tensors`; vLLM, TGI o llama.cpp no están confirmados para esta arquitectura en la información disponible. El pipeline `image-text-to-text` y los tags `endpoints_compatible` sugieren compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles. Con 104B parámetros activos por token, el coste por token es comparable a un modelo denso de ese tamaño, pero el peso total exige infraestructura de memoria distribuida.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1M | `kimi-k3.1-pro` (propia) | Pesos en HF (redistribución) |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Referencia en la model card |
| Alternativas de escala 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Repositorio no oficial: el identificador `TheRealLoggan/Kimi-K3.1-Pro` no pertenece a la organización `moonshotai`; se trata de una redistribución de terceros y debe verificarse la integridad de los pesos antes de usarlos en producción.
- Licencia restrictiva: la licencia `kimi-k3.1-pro` es propia y etiquetada como `other`; no es una licencia de código abierto estándar y puede imponer restricciones al uso comercial. Es imprescindible revisar el fichero LICENSE del repositorio original de Moonshot AI.
- Riesgo de alucinación: como todo modelo generativo, puede producir afirmaciones factualmente incorrectas, especialmente en dominios especializados; la model card declara mejoras en precisión factual, pero no elimina el riesgo.
- Sesgos: no se documentan en la información disponible los sesgos conocidos del modelo.
- Idiomas: no se especifican los idiomas soportados ni su calidad relativa; el rendimiento en castellano no está verificado.
- Contexto largo: aunque la ventana es de 1M tokens, el rendimiento efectivo en el extremo superior del contexto no está cuantificado en la información disponible.
- Requisitos de infraestructura: el tamaño de 2,8T parámetros hace inviable el despliegue en hardware de consumo y exige clústeres multi-nodo, lo que limita su uso a organizaciones con capacidad de cómputo significativa.
- Formato de pesos: la cuantización a 8 bits con `compressed-tensors` y el uso de `custom_code` pueden complicar la integración con herramientas estándar de inferencia.
- Sin benchmarks publicados: no hay datos de rendimiento verificables en la información disponible, lo que impide validar las mejoras declaradas frente a Kimi K3.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheRealLoggan/Kimi-K3.1-Pro
- Organización original en Hugging Face: https://huggingface.co/moonshotai
- Repositorio original del modelo: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Página de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
