# Yauntyours/Qwen4-35B-A3B-Q4E

## Resumen

Qwen4-35B-A3B-Q4E es una cuantizacion del checkpoint oficial Qwen4-35B-A3B-FP8, desarrollada por el usuario Yauntyours y empaquetada en el formato propietario Q4E para el motor de inferencia C++/CUDA q4eng. No se trata de un modelo nuevo, sino de una distribucion de pesos optimizada para ejecutar el modelo base de Qwen (Alibaba Cloud) en hardware de consumo, concretamente en entornos con 16 GB de VRAM y 32 GB de RAM. El checkpoint resultante ocupa aproximadamente 38 GB en disco y combina pesos lineales en INT8, expertos enrutados en INT4, una tabla PLE n-gram en FP8 y componentes de vision y embeddings en BF16.

El modelo base es un transformer hibrido con arquitectura MoE y capas de atencion lineal Gated DeltaNet intercaladas con atencion completa, 40 capas en total, hidden size 2048 y 256 expertos enrutados mas uno compartido con activacion top-8. Incorpora una torre de vision de 27 capas, lo que habilita el pipeline image-text-to-text, y una inyeccion de n-gramas PLE en la capa 1. Los idiomas declarados son ingles y chino.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de 35B parametros totales (3B activos) en una GPU consumer de 16 GB mediante streaming LRU de expertos, a costa de depender de un motor de inferencia especifico que no es compatible con transformers ni con las pilas habituales de despliegue. Es, por tanto, una pieza de infraestructura para experimentacion local mas que un artefacto listo para produccion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas Gated DeltaNet (atencion lineal) y atencion completa; 40 capas = 10 x (3 x Gated DeltaNet + 1 x full attention); hidden 2048; 4-way hyper-connections; torre de vision de 27 capas |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 per-row (256-element symmetric blocks) en lineales; INT4 row-pair packed en expertos enrutados; FP8 en tabla PLE n-gram; BF16 en embeddings, norms, conv y vision; soporte opcional NVFP4 en el motor (no incluido en este repo) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Binario propietario Q4E (core.bin, experts.bin, ngram.bin, meta.json); no cargable por transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que alterna bloques de atencion lineal Gated DeltaNet con bloques de atencion completa en una proporcion 3:1, organizados en 10 grupos de 4 capas. El hidden size es de 2048 y se aplican 4-way hyper-connections. La capa MoE contiene 256 expertos enrutados mas uno compartido, con enrutamiento top-8, lo que explica que solo 3B parametros esten activos por token pese a los 35B totales. La inyeccion de n-gramas PLE se realiza en la capa 1 mediante una tabla de 20,48 GB en FP8. La torre de vision de 27 capas habilita la entrada de imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. La cuantizacion Q4E, por su parte, se genero a partir de los shards FP8 oficiales (no desde el cache INT4, para evitar doble recuantizacion con perdida). El motor q4eng implementa un subconjunto de la arquitectura y documenta sus limitaciones actuales en el repositorio. Como innovacion destacable, el motor soporta un segundo origen de expertos en NVFP4 (E2M1 con escala de bloque UE4M3 cada 16 elementos K y escala global FP32 por proyeccion) que en Blackwell se ejecuta sobre tensor cores FP4 nativos mediante `mma.sync` con block-scale, requiriendo codegen `sm_120a`; sin ese target se produce fallback a dequantizacion mas GEMM en BF16.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) gracias a la torre de vision de 27 capas.
- Soporte de tool calling y flujos multi-turno, con reutilizacion de prefijo KV para cargas de trabajo de llamadas a herramientas.
- Razonamiento multi-paso orientado a agentes, segun el enfasis del autor en cargas de tool-calling.
- Capacidades de codigo y matematicas heredadas del modelo base (no cuantificadas de forma explicita en la informacion disponible).
- Ejecucion en hardware consumer mediante streaming LRU de expertos desde RAM/almacenamiento.
- Modo de cuantizacion alternativa NVFP4 en el motor (no incluida en este repositorio).

## Casos de uso

- Despliegue local de un modelo multimodal en una GPU de 16 GB: el checkpoint Q4E con streaming de expertos permite ejecutar Qwen4-35B-A3B en tarjetas como la RTX 5060 Ti, algo inviable con los pesos FP8 o BF16 originales.
- Experimentacion con arquitecturas hibridas MoE + atencion lineal: util para investigadores que quieran medir el comportamiento de Gated DeltaNet y el enrutamiento top-8 en tareas reales sin acceso a clusters.
- Agentes con tool calling en multi-turno: la reutilizacion de prefijo KV del motor reduce el coste de prefill en conversaciones largas con llamadas a funciones, adecuado para prototipos de asistentes automatizados.
- Procesamiento de documentos con imagenes en ingles o chino: la torre de vision permite tareas de image-text-to-text como extraccion de informacion de capturas o formularios.
- Evaluacion comparativa de cuantizaciones: el motor incluye un harness BPB teacher-forced (`q4eval`) que permite comparar INT4 frente a NVFP4 sobre un corpus propio, util para decidir el compromiso calidad/velocidad.
- Servidor compatible con API OpenAI en local: `q4serve` expone una API compatible que facilita integrar el modelo en herramientas existentes sin reescribir clientes.
- Pruebas de rendimiento en hardware Blackwell: quienes dispongan de GPUs sm_120a pueden generar el blob NVFP4 y medir el impacto de los tensor cores FP4 en la velocidad de decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente reporta metricas de rendimiento del motor medidas en una RTX 5060 Ti de 16 GB con 8 GB de cache de expertos:

| Metrica | Valor |
|---|---|
| Decodificacion | ~29,8 tok/s |
| Prefill | ~750 tok/s (prompt de 2.793 tokens) |
| Reutilizacion de prefijo KV | Si, para multi-turno con tool calling |

## Requisitos de hardware

- VRAM objetivo: 16 GB (configuracion de referencia del motor) con 32 GB de RAM para el streaming de expertos y la tabla n-gram paginada.
- GPU de referencia medida: RTX 5060 Ti 16 GB con 8 GB de cache de expertos.
- Cabe en GPUs consumer de 16 GB; el tamaño total del checkpoint (~38 GB) exige almacenamiento local rapido y suficiente RAM para el page-in de expertos y n-gramas.
- GPUs profesionales (A100, H100) no estan documentadas en la informacion disponible; el motor esta orientado a CUDA y en Blackwell aprovecha `sm_120a` para NVFP4.
- Opciones de despliegue: exclusivamente el motor q4eng (`q4serve`, `q4chat`, `q4eval`), compilado con CMake. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~29,8 tok/s de decodificacion y ~750 tok/s de prefill en la configuracion medida; el rendimiento escala con la cache de expertos y el ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4E (este) | 35B totales / 3B activos | no disponible | Q4E propietario | apache-2.0 | Solo q4eng |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | apache-2.0 | transformers, vLLM, TGI |
| Qwen4-35B-A3B-FP8 (oficial) | 35B totales / 3B activos | no disponible | safetensors FP8 | apache-2.0 | transformers, vLLM, TGI |

La comparativa con otras familias de modelos no esta disponible en la informacion proporcionada. Frente al checkpoint base y al FP8 oficial, la diferencia clave de esta variante es el menor requisito de VRAM a cambio de perder portabilidad de ecosistema y de depender de un motor con un subconjunto de la arquitectura implementado.

## Limitaciones y advertencias

- No es cargable por transformers ni por las pilas de inferencia convencionales; requiere compilar y usar q4eng.
- El motor implementa solo un subconjunto de la arquitectura del modelo base y documenta limitaciones actuales en su repositorio; conviene revisarlas antes de confiar en el comportamiento completo.
- La cuantizacion INT8/INT4/FP8 introduce perdida de calidad respecto al FP8 oficial; el autor recomienda generar NVFP4 desde los shards FP8 y no desde el cache INT4 para evitar doble recuantizacion.
- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta cuantizacion.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la distribucion se ofrece "AS IS" sin garantias; los nombres Qwen y Qwen4 son marcas de sus propietarios y se usan solo de forma descriptiva.
- El blob NVFP4 no esta incluido en el repositorio; quien lo quiera debe generarlo por su cuenta.
- El rendimiento medido corresponde a una unica GPU (RTX 5060 Ti); no hay datos de escalado a otros hardwares.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yauntyours/Qwen4-35B-A3B-Q4E
- Checksums: https://huggingface.co/Yauntyours/Qwen4-35B-A3B-Q4E/blob/main/SHA256SUMS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor de inferencia q4eng: https://github.com/yauntyour/q4eng
