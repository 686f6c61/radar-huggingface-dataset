# nken1007/looped-moe-cpu-gguf

## Resumen

Looped MoE CPU · GGUF es una conversión no oficial a GGUF del modelo Neutrino-2 de Fermion Research, publicada por el usuario nken1007. El objetivo es ejecutar un modelo de arquitectura Mixture of Experts (MoE) en CPU, sin GPU, en Macs con Apple Silicon (incluido M5) y en equipos Linux con soporte AVX2, AVX-512 o ARM64 dot product. El paquete se distribuye junto a un runtime propio (`looped-moe-cpu`) que sirve una interfaz de chat en local en `http://127.0.0.1:3000`.

El repo ocupa 6,2 GB e incluye el modelo principal (GGUF personalizado con expertos Trellis repaquetados y proyecciones densas, embeddings y cabeza de salida en Q8_0) y una cabeza draft en Q4_0 para decodificación especulativa, lo que permite acelerar la generación en hardware sin aceleradora dedicada. Los metadatos del Hub indican 2.647.399.216 parámetros en los pesos completos.

Su relevancia ahora es doble: por un lado, demuestra que un MoE de ~2,6 mil millones de parámetros puede desplegarse en CPU con decodificación especulativa; por otro, introduce una licencia propia, la Fermion Community License 1.1, que condiciona el uso comercial y la redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con expertos Trellis repaquetados en GGUF personalizado; proyecciones densas, embeddings y cabeza de salida en Q8_0 |
| Parametros totales | 2.647.399.216 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (proyecciones densas, embeddings y cabeza de salida); Trellis repaquetado en los expertos del modelo principal; Q4_0 en la cabeza draft para decodificación especulativa |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (modelo principal y cabeza draft) |

## Arquitectura y entrenamiento

El modelo base es Neutrino-2, de Fermion Research, con arquitectura Mixture of Experts. La conversión de nken1007 no es un GGUF estándar: emplea un formato GGUF personalizado en el que los expertos se almacenan en formato Trellis repaquetado y las capas densas (proyecciones, embeddings y cabeza de salida) se cuantizan a Q8_0. La cabeza draft, derivada de FermionResearch/Neutrino-2-Draft, usa matrices Q4_0 y actúa como modelo auxiliar para decodificación especulativa, requiriendo siempre el modelo principal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO. La conversión se realizó con una versión modificada del conversor `neutrino2-vulkan` de danslo. El runtime `looped-moe-cpu` (v0.4.0) es el encargado de cargar el GGUF personalizado y expone un servidor de chat local compatible con endpoints.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Decodificación especulativa mediante cabeza draft en Q4_0, orientada a reducir la latencia en CPU.
- Ejecución en CPU exclusivamente: Apple Silicon (incluido M5) y Linux con AVX2, AVX-512 o ARM64 dot product.
- Servidor de chat local embebido en el runtime `looped-moe-cpu`, accesible en `http://127.0.0.1:3000`.
- Compatibilidad declarada con `endpoints_compatible`.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el Hub no declara idiomas.

## Casos de uso

- Asistente conversacional local en Mac Apple Silicon: el runtime `looped-moe-cpu` levanta un servidor en `127.0.0.1:3000` y el modelo se ejecuta íntegramente en CPU, sin GPU ni servicios en la nube, lo que encaja en entornos con requisitos de privacidad.
- Prototipado de aplicaciones de chat sin infraestructura GPU: desarrolladores que quieran probar un MoE de ~2,6 mil millones de parámetros en un portátil Linux con AVX2 o AVX-512 pueden arrancarlo con `uvx --from git+https://github.com/nken-eccs/looped-moe-cpu.git@v0.4.0 looped-moe-cpu`.
- Evaluación de decodificación especulativa en CPU: el par modelo principal (Q8_0) más cabeza draft (Q4_0) permite medir el impacto de la especulación sobre throughput en hardware sin aceleradora.
- Servidor local compatible con endpoints: al declararse `endpoints_compatible`, puede conectarse a clientes que hablen la API de chat estándar para integrarlo en herramientas internas de desarrollo.
- Despliegue en estaciones de trabajo Linux sin GPU dedicada: para equipos con AVX-512 o ARM64 con dot product, el paquete de 6,2 GB se ejecuta en memoria del sistema sin necesidad de VRAM.
- Experimentación en investigación con arquitecturas MoE cuantizadas: el GGUF personalizado con expertos Trellis repaquetados sirve como material de estudio para quienes investigan formatos de compresión de expertos y su rendimiento en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU. El repo ocupa 6,2 GB en disco, por lo que se recomienda al menos esa cantidad de RAM libre, más margen para el contexto.
- GPU: no requiere GPU. El objetivo declarado son Apple Silicon (incluido M5) y CPUs x86 con AVX2 o AVX-512, además de ARM64 con soporte de dot product.
- Cabe en consumer: sí, en Macs Apple Silicon y en PCs Linux con las extensiones SIMD indicadas; no se especifican modelos concretos de CPU.
- Despliegue: runtime propio `looped-moe-cpu` v0.4.0 (instalación vía `uvx` desde el repositorio de GitHub). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el GGUF es personalizado.
- Latencia y throughput: no disponible; no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparativa cuantitativa fiable con alternativas. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Looped MoE CPU · GGUF (Neutrino-2) | 2.647.399.216 | no disponible | Fermion Community License 1.1 | GGUF personalizado + draft Q4_0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: Fermion Community License 1.1, etiquetada como `other` en el Hub. Es obligatorio revisar el texto completo antes de cualquier uso comercial o redistribución; la descarga implica aceptación.
- Conversión no oficial: el autor indica explícitamente que es una conversión no oficial de Neutrino-2, sin soporte de Fermion Research.
- Formato GGUF personalizado: no es un GGUF estándar, por lo que no puede cargarse con llama.cpp, Ollama u otras herramientas habituales; requiere el runtime `looped-moe-cpu` v0.4.0.
- Requisitos de CPU específicos: sin AVX2, AVX-512 o ARM64 dot product el modelo no funcionará; no hay soporte declarado para GPUs.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento multilingüe, en particular en castellano.
- Longitud de contexto no disponible: no hay garantía documentada sobre conversaciones largas.
- Riesgo de alucinación: no se han publicado evaluaciones ni benchmarks que permitan estimarlo.
- Sesgos: no disponible.
- La cabeza draft depende del modelo principal y añade un archivo adicional al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/nken1007/looped-moe-cpu-gguf
- Modelo base Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2/tree/8b242b071c7ff77d34a57c42deb4450d36ce7c27
- Cabeza draft Neutrino-2-Draft: https://huggingface.co/FermionResearch/Neutrino-2-Draft/tree/3fe722ca90d186221731f2a438c72f28e44756d3
- Runtime Looped MoE CPU: https://github.com/nken-eccs/looped-moe-cpu#readme
- Requisitos de uso: https://github.com/nken-eccs/looped-moe-cpu/blob/v0.4.0/USAGE.md#requirements
- Conversor (modificado): https://github.com/danslo/neutrino2-vulkan/tree/b2f73316b31148bb974b6c102c0ff1600ea58b9e
- Licencia: https://huggingface.co/nken1007/looped-moe-cpu-gguf/blob/main/LICENSE
- Checksums: SHA256SUMS (en el repositorio del modelo)
- Aviso legal: NOTICE (en el repositorio del modelo)
- Apache 2.0 del runtime: LICENSE-APACHE-2.0.txt (en el repositorio del modelo)
