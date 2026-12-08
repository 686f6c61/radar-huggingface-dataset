# uzer4509/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, publicado como parte de la serie abierta Qwen4. Se trata de un modelo Mixture of Experts (MoE) de 35B parametros totales con solo 3B activos por token, lo que lo situa en la categoria de modelos dispersos pensados para inferencia eficiente y despliegue local. El repositorio aqui descrito es una cuantizacion GGUF realizada por el usuario uzer4509 a partir de los pesos oficiales `Qwen/Qwen4-35B-A3B`, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs).

La relevancia del modelo radica en su arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), que le permite operar con una ventana de contexto nativa de 1.048.576 tokens manteniendo un coste de cache reducido. Ademas incorpora mecanismos poco habituales como embeddings de n-gramas (hasta 10 millones de bigramas/trigramas) y decodificacion especulativa MTP (Multi-Token Prediction) integrada en cada cuantizacion, orientados a mejorar la calidad y la velocidad de inferencia sin incrementar el coste computacional.

El modelo esta pensado para aplicaciones agenticas de largo horizonte, generacion de codigo (incluido desarrollo frontend, modelado 3D y videojuegos) y tareas de productividad sostenidas. Su licencia Apache 2.0 y su naturaleza abierta lo hacen atractivo para despliegues autoalojados, aunque en el momento de redactar esta ficha los resultados de benchmarks oficiales aun no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con vision encoder, embeddings de n-gramas y MTP |
| Parametros totales | 35B (mas 20B de embeddings de n-gramas y 2B de MTP; 56.376.690.560 parametros reales en safetensors) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1), incluye variante de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |
| Dimension oculta | 2048 |
| Numero de capas | 40 (layout 10 × [3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)]) |
| Expertos | 256 totales, 8 enrutados + 1 compartido, dimension intermedia 512 |
| Cabezas de atencion lineal | 32 para V, 16 para QK, dimension 128 |
| Cabezas de atencion dispersa | 16 para Q, 2 para KV, dimension 256, presupuesto 512 bloques / 2048 tokens |
| Embeddings de n-gramas | 10.000.000 (bigramas/trigramas en capa 2) |
| MTP | 1 capa, entrenada con multiples pasos |
| Tamano del repo | 743,7 GB |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion en un patron repetido: por cada bloque de cuatro capas, tres usan Gated DeltaNet (atencion lineal con estado recurrente, 32 cabezas para V y 16 para QK con dimension 128) y una usa Qwen Sparse Attention (atencion dispersa con 16 cabezas Q y 2 KV de dimension 256, con indexer MQA de 4 cabezas de consulta y 1 compartida, y un presupuesto de 512 bloques o 2048 tokens). Cada capa de atencion va seguida de un bloque MoE con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Esta combinacion reduce drasticamente la huella de cache en secuencias largas y permite el contexto nativo de un millon de tokens.

Sobre esa base se anaden dos innovaciones destacables. La primera son los embeddings de n-gramas (hasta 10 millones de bigramas y trigramas insertados en la capa 2), que mejoran la calidad del modelo sin coste adicional de computo ni memoria de acelerador. La segunda es MTP (Multi-Token Prediction), una capa entrenada con multiples pasos que actua como decodificacion especulativa opcional integrada en cada cuantizacion para acelerar la inferencia. El modelo se entrena en dos fases (pre-entrenamiento y post-entrenamiento) e incluye un encoder de vision. No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Razonamiento de multiples pasos y modo de pensamiento (thinking) con niveles de esfuerzo de razonamiento claramente separados y mas concisos.
- Generacion de codigo, con enfasis en desarrollo frontend, modelado 3D y videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas y entregables de productividad.
- Soporte de contexto extremadamente largo (1.048.576 tokens) gracias a la atencion hibrida lineal/dispersa.
- Decodificacion especulativa MTP integrada para acelerar la inferencia.
- Offload de los embeddings de n-gramas (Engram) a SSD para reducir uso de RAM/VRAM, con posibilidad de intercambiar n-gramas.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- **Asistentes agenticos de largo horizonte**: el modelo puede mantener tareas sostenidas de multiples pasos durante horas o dias, encadenando llamadas a herramientas y conservando el estado en su ventana de un millon de tokens, lo que lo hace adecuado para automatizacion de flujos de trabajo de conocimiento.
- **Desarrollo frontend asistido**: generacion y refactorizacion de codigo de interfaz de usuario, con soporte para iteraciones rapidas gracias a la decodificacion especulativa MTP y a la eficiencia de la atencion lineal en secuencias largas de codigo.
- **Analisis de documentos extensos y multimodal**: procesamiento de contratos, informes o manuales de cientos de miles de tokens junto con imagenes o diagramas, aprovechando el encoder de vision y el contexto nativo de 1M tokens.
- **Modelado 3D y desarrollo de videojuegos**: generacion de scripts, shaders y logica de juego con herramientas profesionales, un area en la que el modelo declara mejoras especificas.
- **Despliegue local en estaciones de trabajo**: la variante de 3 bits con offload de Engram a SSD permite ejecutar el modelo en equipos con 18 GB de RAM, habilitando inferencia autoalojada sin GPU de datacenter.
- **Atencion al cliente multi-turno**: conversaciones largas con historial extenso y contexto de producto/documentacion, donde la ventana de 1M tokens evita truncamientos y la eficiencia de cache reduce el coste por sesion.
- **Investigacion y prototipado en IA abierta**: al ser Apache 2.0 y estar disponible en GGUF, sirve como base para experimentacion, fine-tuning y evaluacion comparativa en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de Qwen4-35B-A3B "se estan finalizando y se actualizaran en esta seccion".

## Requisitos de hardware

- **VRAM/RAM estimada**: el modelo base en safetensors ocupa 743,7 GB en el repo (incluye todas las cuantizaciones). La variante de 3 bits de Unsloth Dynamic puede ejecutarse con 18 GB de RAM gracias al offload de Engram a SSD.
- **GPU recomendadas**: no disponible de forma explicita; por tamano, un modelo MoE de 35B con 3B activos es apto para GPU de datacenter (A100, H100) y, en cuantizaciones bajas, para GPU de consumo de gama alta.
- **Cabe en GPU de consumo**: si, en cuantizaciones de 3-4 bits con offload de Engram; el fabricante de la cuantizacion lo demuestra en Unsloth Desktop.
- **Opciones de despliegue**: llama.cpp, Unsloth Desktop y cualquier runtime compatible con GGUF. Los tags indican `endpoints_compatible`.
- **Latencia y throughput**: no disponible; MTP actua como decodificacion especulativa para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables de la misma categoria.

## Limitaciones y advertencias

- **Benchmarks no publicados**: no hay resultados oficiales que permitan validar el rendimiento real frente a la competencia.
- **Riesgo de alucinacion**: como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en tareas de conocimiento especializado.
- **Idiomas no confirmados**: la informacion no detalla la cobertura linguistica; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- **Sesgos**: no se documentan evaluaciones de sesgo en la informacion disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de la cuantizacion por separado.
- **Cuantizacion de terceros**: este repo es una cuantizacion no oficial (autor uzer4509); la calidad y fidelidad respecto al modelo original dependen del proceso de Unsloth y deben validarse.
- **Requisitos de infraestructura**: el offload de Engram a SSD introduce dependencia de almacenamiento rapido y puede afectar la latencia en entornos con I/O limitado.
- **Madurez**: el repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/uzer4509/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guia de GGUFs dinamicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guia de MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- App Unsloth Desktop: https://unsloth.ai/docs/desktop
- Discord de Unsloth: https://discord.gg/unsloth
