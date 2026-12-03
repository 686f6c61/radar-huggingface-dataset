# OrbitLabsCo/Qwen3.5-397B-A17B-MTP-GGUF

## Resumen

Qwen3.5-397B-A17B es un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. Este repositorio concreto, publicado por OrbitLabsCo, contiene una cuantizacion GGUF del modelo original en formato Transformers, generada con la metodologia Unsloth Dynamic 2.0 e imatrix. El modelo combina una arquitectura hibrida de Gated Delta Networks con atencion dispersa MoE, lo que permite una inferencia de alto rendimiento con un coste computacional reducido al activar solo una fraccion de sus parametros.

El modelo resuelve tareas multimodales (texto e imagen) con capacidades de razonamiento, generacion de codigo, agentes y tool calling. Su relevancia actual radica en que integra entrenamiento de fusion temprana de tokens multimodales, alcanzando paridad con la generacion Qwen3 y superando a los modelos Qwen3-VL en benchmarks de razonamiento, codigo y comprension visual. Ademas, soporta 201 idiomas y dialectos, y su cuantizacion GGUF con decodificacion especulativa MTP permite ejecutarlo localmente con una mejora de velocidad de generacion de aproximadamente 1,5 a 2 veces.

El repositorio tiene 149,8 GB de tamano, 391 descargas y esta bajo licencia Apache 2.0. Los pesos estan en formato GGUF, lo que facilita su despliegue en llama.cpp y entornos de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated Delta Networks y MoE disperso |
| Parametros totales | 402.941.918.464 (~403B) |
| Parametros activos | 17B (segun nomenclatura A17B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0, imatrix); ejemplo UD-Q4_K_XL |
| Idiomas soportados | 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura combina Gated Delta Networks con un Mixture-of-Experts disperso, lo que permite una inferencia de alto throughput con baja latencia y coste reducido. El modelo emplea fusion temprana de tokens multimodales, integrando vision y lenguaje desde las primeras etapas del entrenamiento. Segun la model card, el entrenamiento utiliza infraestructura asincrona de RL que soporta scaffolds de agentes a gran escala, con generalizacion de RL escalada a traves de entornos de millones de agentes y distribuciones de tareas progresivamente complejas. No se especifica el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion de este repositorio emplea Unsloth Dynamic 2.0 con datos imatrix, que segun el autor mejora la precision en chat, codigo, contexto largo y tool calling respecto a cuantizaciones convencionales. Incluye un algoritmo de cuantizacion mejorado y una plantilla de chat corregida para mejorar el rendimiento en tool calling y codigo. El modelo soporta decodificacion especulativa MTP (Multi-Token Prediction) integrada en llama.cpp, que acelera la generacion entre 1,5 y 2 veces.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen).
- Generacion de codigo y matematicas.
- Comprension visual y tareas image-text-to-text.
- Soporte de tool calling y function calling, con parsing de objetos anidados mejorado.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues: 201 idiomas y dialectos.
- Modo thinking activable o desactivable mediante `enable_thinking`.
- Soporte de Developer Role para integracion en Codex, OpenCode y similares.
- Decodificacion especulativa MTP para generacion acelerada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con comprension de imagenes adjuntas (capturas, documentos) y tool calling para consultar sistemas internos, gracias a su naturaleza multimodal y su soporte de agentes.
- Generacion de codigo en produccion: soporta tool calling y Developer Role, lo que permite integrarlo en pipelines de CI/CD y entornos como Codex u OpenCode para autocompletado, revision y generacion de parches.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar facturas, formularios o capturas y extraer informacion estructurada mediante function calling.
- Asistentes de razonamiento multi-paso: el modo thinking permite tareas de planificacion y descomposicion de problemas complejos en entornos de agentes.
- Despliegue local con llama.cpp: la cuantizacion GGUF UD-Q4_K_XL y la decodificacion MTP permiten ejecutar el modelo en servidores con GPU y obtener latencias reducidas sin depender de la nube.
- Aplicaciones multilingues globales: con 201 idiomas, es adecuado para plataformas de traduccion, moderacion o soporte en mercados regionales.
- Fine-tuning y RL: segun la model card, el modelo base es ajustable con Unsloth mediante notebooks gratuitos de Colab, lo que permite adaptarlo a dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona mejoras cualitativas en razonamiento, codigo, agentes y comprension visual, y enlaza a benchmarks del modelo 122B-A10B, pero no incluye tablas de resultados para este modelo concreto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 403B parametros totales y 17B activos, una cuantizacion Q4 requiere del orden de 200 GB o mas de VRAM para cargar los pesos completos; el repo ocupa 149,8 GB, por lo que se necesita un entorno multi-GPU o con memoria unificada.
- GPU recomendadas: no disponible en la informacion. Por el tamano, se requieren configuraciones multi-GPU de clase A100/H100 o equivalentes.
- Consumer GPU: no cabe en GPU de consumo individual; requiere multiples GPU o sistemas con gran memoria.
- Opciones de despliegue: llama.cpp (con `llama-server`, `llama-mtmd-cli`), vLLM, SGLang, KTransformers y Transformers.
- Latencia y throughput: la decodificacion especulativa MTP ofrece aproximadamente 1,5 a 2 veces mas velocidad de generacion. No se proporcionan cifras absolutas de tokens por segundo.
- Nota: `-np > 1` y `--mmproj` no estan soportados aun con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B (este) | 403B totales / 17B activos | no disponible | Apache 2.0 | GGUF | MoE hibrido, multimodal, 201 idiomas |
| Qwen3-VL | no disponible | no disponible | no disponible | no disponible | Superado por Qwen3.5 en benchmarks segun la model card |
| Qwen3.5-122B-A10B | 122B totales / 10B activos | no disponible | Apache 2.0 | GGUF | Version menor de la misma familia, con benchmarks publicados por Unsloth |

No se dispone de datos numericos de rendimiento para establecer una comparativa cuantitativa con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad para este modelo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible.
- La cuantizacion GGUF puede degradar ligeramente la precision respecto a los pesos originales en safetensors, aunque el autor afirma que Unsloth Dynamic 2.0 supera a otras cuantizaciones.
- Con MTP activo, no se soportan `-np > 1` (multiples peticiones paralelas) ni `--mmproj` (proyeccion multimodal), lo que limita el despliegue multimodal concurrente.
- El repositorio es una cuantizacion de terceros (OrbitLabsCo), no la publicacion oficial de Qwen; conviene verificar la integridad y procedencia de los pesos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen3.5-397B-A17B-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B/blob/main/LICENSE
- Guia de ejecucion Qwen3.5 de Unsloth: https://unsloth.ai/docs/models/qwen3.5
- Guia MTP: https://unsloth.ai/docs/models/qwen3.5#mtp-guide
- Guia de fine-tuning: https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Benchmarks GGUF 122B-A10B: https://unsloth.ai/docs/models/qwen3.5/gguf-benchmarks
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- PR de MTP en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/22673
- Qwen Chat: https://chat.qwen.ai
