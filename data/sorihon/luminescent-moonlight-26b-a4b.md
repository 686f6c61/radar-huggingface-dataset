# Sorihon/Luminescent-Moonlight-26B-A4B

## Resumen

Luminescent-Moonlight-26B-A4B es un modelo de lenguaje multimodal (image-text-to-text) publicado por el usuario Sorihon en Hugging Face. No es un modelo entrenado desde cero, sino un merge de tres modelos derivados de la familia Gemma 4 de 26B con arquitectura MoE (A4B indica aproximadamente 4B de parámetros activos). El merge se ha realizado con mergekit aplicando el método DARE TIES sobre el modelo base Naphula/Erebus-RP-Engine-26B-A4B, combinándolo con Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B y Naphula/Kerberos-26B-A4B.

El resultado es un modelo de pesos completos de 25.999.063.326 parámetros (26B) orientado por sus componentes base a tareas de rol y generación creativa, con capacidad de procesar imagen y texto. Su relevancia es limitada: se trata de una publicación reciente (diciembre de 2026) con cero descargas y cero likes, sin model card técnica detallada, sin licencia declarada y sin idiomas especificados, lo que lo convierte en un artefacto experimental más que en un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4, tag `gemma4`); detalles internos no disponibles |
| Parámetros totales | 25.999.063.326 (26B) |
| Parámetros activos | ~4B (según el sufijo A4B del nombre; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; el repo ocupa 52,0 GB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de sus componentes base, etiquetados como `gemma4` y con nomenclatura A4B, lo que indica un transformer con mezcla de expertos (MoE) de 26B parámetros totales y aproximadamente 4B activos por token. No se dispone de información sobre el número de capas, dimensión del modelo, número de expertos, mecanismo de atención ni longitud de contexto entrenada.

No ha habido entrenamiento adicional: el modelo se ha generado mediante merge de pesos con mergekit. La configuración YAML declara `merge_method: dare_ties`, `dtype: bfloat16` y `normalize: false`, con tres modelos y los siguientes parámetros: Erebus-RP-Engine-26B-A4B como base (density 0,71, weight 0,64), Gemma-4-Irrlicht-Untied-26B-A4B (density 0,32, weight 0,41) y Kerberos-26B-A4B (density 0,41, weight 0,45). DARE TIES combina poda aleatoria de deltas (DARE) con la selección de signos y fusión de TIES, un método pensado para reducir interferencias entre modelos al fusionar. No hay información sobre datos de entrenamiento, RLHF, DPO ni innovaciones técnicas propias.

## Capacidades

- Generación de texto e image-text-to-text: el pipeline declarado es `image-text-to-text`, por lo que acepta entradas de imagen y texto.
- Generación creativa y roleplay: los tres modelos base tienen nombres orientados a RP (Erebus-RP-Engine, Irrlicht, Kerberos), lo que sugiere afinidad por narrativa y conversación de personaje.
- Razonamiento, código y matemáticas: no hay información específica; se espera lo propio de la familia Gemma 4, pero no está verificado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, audio, visión): visión probable por el pipeline image-text-to-text; el resto no disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está construido a partir de tres modelos con nombres de motor de RP, por lo que su uso natural es la generación de personajes y ficción conversacional multi-turno.
- Prototipado de asistentes multimodales: al declarar el pipeline image-text-to-text, puede emplearse para experimentar con entradas de imagen acompañadas de texto en entornos de investigación.
- Exploración de técnicas de merge: sirve como caso de estudio reproducible de DARE TIES con la configuración YAML publicada, útil para investigadores que comparan métodos de fusión.
- Evaluación comparativa de merges: al derivar de tres modelos concretos, permite medir el efecto de la combinación de pesos frente a cada componente base por separado.
- Generación creativa con contexto visual: para tareas de descripción de imágenes con estilo narrativo, siempre que se valide la calidad real del modelo.
- Base para fine-tuning experimental: al estar en safetensors y ser compatible con transformers, puede usarse como punto de partida para ajustes posteriores en dominios creativos.
- No se recomienda su uso en atención al cliente, código en producción, agentes autónomos ni aplicaciones reguladas: no hay benchmarks, licencia ni garantías de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 52 GB solo para pesos (el repo ocupa 52,0 GB), más overhead de activaciones y KV cache; en la práctica requiere GPUs de 80 GB (A100/H100) o reparto multi-GPU.
- Con cuantización a 8 bits: en torno a 26-28 GB de VRAM, viable en una RTX 4090 de 24 GB solo con cuantización de 4 bits o inferior.
- Con cuantización a 4 bits: aproximadamente 13-15 GB de VRAM, cabe en RTX 4090, RTX 3090 y GPUs consumer de 16 GB o más.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para precisión completa; RTX 4090/3090 con cuantización.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI son posibles si existe soporte para la arquitectura Gemma 4 MoE, pero no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Luminescent-Moonlight-26B-A4B | 26B totales (~4B activos) | no disponible | no disponible | Hugging Face, 0 descargas | Merge DARE TIES de tres modelos Gemma 4 |
| Naphula/Erebus-RP-Engine-26B-A4B | 26B (A4B) | no disponible | no disponible | Hugging Face | Modelo base del merge, orientado a RP |
| Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B | 26B (A4B) | no disponible | no disponible | Hugging Face | Componente del merge, variante Untied |
| Naphula/Kerberos-26B-A4B | 26B (A4B) | no disponible | no disponible | Hugging Face | Componente del merge |

No se dispone de datos de rendimiento para comparar ninguno de estos modelos; la comparativa se limita a procedencia y configuración del merge.

## Limitaciones y advertencias

- Licencia no declarada: no hay permiso explícito de uso comercial; debe consultarse con el autor y con las licencias de los modelos base (Gemma suele tener términos de uso propios) antes de cualquier despliegue.
- Sin benchmarks ni evaluaciones publicadas: el rendimiento real es desconocido.
- Sin idiomas declarados: no se puede garantizar calidad multilingüe ni siquiera en castellano.
- Riesgo de alucinación y de degradación por merge: la fusión de pesos con DARE TIES puede producir interferencias entre modelos y comportamientos impredecibles, especialmente en tareas fuera del dominio de roleplay.
- Contexto desconocido: no se puede planificar su uso en conversaciones largas o documentos extensos.
- Publicación con cero descargas y cero likes: no hay evidencia comunitaria de funcionamiento correcto.
- Posible sesgo heredado de los modelos base de RP, no documentado.
- No apto para producción sin validación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/Sorihon/Luminescent-Moonlight-26B-A4B
- Modelo base del merge: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Componente del merge: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Componente del merge: https://huggingface.co/Naphula/Kerberos-26B-A4B
- mergekit: https://github.com/cg123/mergekit
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
