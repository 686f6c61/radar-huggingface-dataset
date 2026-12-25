# nken1007/looped-moe-cpu-gguf

## Resumen

Looped MoE CPU · GGUF es una conversión no oficial del modelo Neutrino-2 de Fermion Research a formato GGUF, empaquetada específicamente para el runtime Looped MoE CPU sobre Linux x86-64 con instrucciones AVX-512 VNNI y VBMI2. El modelo combina un backbone MoE (mixture of experts) de aproximadamente 2.647 millones de parámetros totales con una cabeza borrador (draft head) separada para decodificación especulativa, un esquema que permite acelerar la generación en CPU sin GPU. La conversión incluye expertos Trellis empaquetados y proyecciones densas, embeddings y cabeza de salida cuantizados en Q8_0, mientras que la cabeza borrador usa matrices Q4_0.

El repositorio ocupa 6,2 GB y se distribuye bajo la Fermion Community License 1.1, con el código del runtime y del conversor bajo Apache 2.0 en repositorios separados. El caso de uso principal es la inferencia local en CPU de un modelo de chat con soporte de decodificación especulativa, orientado a entornos Linux x86-64 modernos sin acelerador gráfico. La ficha no cuenta con información publicada sobre idiomas, benchmarks ni datos de entrenamiento más allá de lo que indica la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con cabeza borrador para decodificación especulativa; arquitectura base Neutrino-2 |
| Parámetros totales | 2.647.399.216 (~2,65 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (proyecciones densas, embeddings y cabeza de salida) y Q4_0 (matrices de la cabeza borrador); expertos Trellis empaquetados |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 (etiquetada como `other`); código del runtime en Apache 2.0 |
| Formato de pesos | GGUF (custom, con expertos Trellis repackaged) |

## Arquitectura y entrenamiento

El modelo es una conversión no oficial de FermionResearch/Neutrino-2, un modelo MoE. La conversión mantiene el backbone principal en formato GGUF con expertos Trellis empaquetados y cuantiza las proyecciones densas, los embeddings y la cabeza de salida en Q8_0. Adicionalmente, se distribuye una cabeza borrador (Neutrino-2-Draft) con matrices Q4_0 que actúa como modelo draft para decodificación especulativa, reduciendo el número de pasos secuenciales necesarios durante la generación en CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas internas del modelo base. La innovación destacable de esta conversión es el empaquetado específico para el runtime Looped MoE CPU, que aprovecha las extensiones AVX-512 VNNI y VBMI2 en procesadores x86-64 Linux para ejecutar la inferencia y la decodificación especulativa de forma local.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Decodificación especulativa mediante cabeza borrador Q4_0, orientada a acelerar la inferencia en CPU.
- Inferencia local en CPU sobre Linux x86-64 con AVX-512 VNNI y VBMI2.
- Ejecución mediante servidor local con interfaz web en `http://127.0.0.1:3000` tras mostrar `Chat ready`.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de chat en CPU: el modelo se ejecuta mediante el runtime Looped MoE CPU y expone una interfaz web local, adecuado para entornos Linux x86-64 sin GPU donde se quiera mantener la privacidad de las conversaciones.
- Servidores sin acelerador gráfico: en máquinas con AVX-512 VNNI y VBMI2, la combinación de MoE y decodificación especulativa reduce el coste por token frente a la inferencia densa en CPU.
- Prototipado de aplicaciones conversacionales: la etiqueta `endpoints_compatible` permite integrar el modelo en un endpoint HTTP local para pruebas de integración con clientes de texto.
- Evaluación de decodificación especulativa en CPU: el par de pesos (modelo principal Q8_0 + cabeza borrador Q4_0) sirve para medir ganancias de throughput en pipelines de generación sobre x86-64.
- Despliegue en contenedores o estaciones de trabajo: el comando de instalación vía `uvx` facilita una puesta en marcha reproducible en entornos con Python y acceso a Git.
- Investigación sobre modelos MoE cuantizados en CPU: útil para estudiar el impacto de cuantizar proyecciones densas en Q8_0 y expertos Trellis en la calidad de generación de un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- CPU: procesador x86-64 con AVX-512 VNNI y VBMI2; el runtime Looped MoE CPU está diseñado específicamente para estas extensiones.
- GPU: no requerida según la documentación del runtime; no se especifican GPU recomendadas.
- VRAM: no aplica para el modo CPU; no se proporciona una estimación de memoria RAM necesaria en la información disponible.
- Tamaño en disco: 6,2 GB para el repositorio, incluido el modelo principal y la cabeza borrador.
- Opciones de despliegue: runtime Looped MoE CPU (v0.1.0) vía `uvx --from git+https://github.com/nken-eccs/looped-moe-cpu.git@v0.1.0 looped-moe-cpu`; interfaz web local en el puerto 3000. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables con datos publicados en la información proporcionada. El propio modelo se define como una conversión especializada de FermionResearch/Neutrino-2 para un runtime CPU concreto, por lo que la comparación directa con otras alternativas no puede realizarse con los datos disponibles.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Looped MoE CPU · GGUF | 2,65 mil millones | no disponible | Fermion Community License 1.1 | GGUF custom | Conversión CPU con decodificación especulativa |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: no está publicada por Fermion Research, sino por el usuario `nken1007`, y puede no reflejar el comportamiento exacto del modelo base.
- Requisitos de CPU estrictos: el runtime Looped MoE CPU está orientado a x86-64 Linux con AVX-512 VNNI y VBMI2; en CPUs sin estas extensiones el despliegue no es viable según la documentación.
- Formato GGUF personalizado: los expertos Trellis repackaged no son compatibles con herramientas GGUF estándar como llama.cpp, Ollama o vLLM según la información disponible.
- Dependencia de la cabeza borrador: la decodificación especulativa requiere cargar además FermionResearch/Neutrino-2-Draft.
- Licencia restrictiva: Fermion Community License 1.1 (etiquetada como `other`), con restricciones que deben revisarse antes de cualquier uso comercial; el código del runtime y del conversor sí es Apache 2.0.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide estimar el comportamiento en conversaciones largas.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones en la información disponible.
- Cero descargas y cero likes en el Hub en la fecha de creación, lo que implica ausencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nken1007/looped-moe-cpu-gguf
- Modelo base Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2/tree/8b242b071c7ff77d34a57c42deb4450d36ce7c27
- Cabeza borrador Neutrino-2-Draft: https://huggingface.co/FermionResearch/Neutrino-2-Draft/tree/3fe722ca90d186221731f2a438c72f28e44756d3
- Runtime Looped MoE CPU: https://github.com/nken-eccs/looped-moe-cpu#readme
- Conversor modificado: https://github.com/danslo/neutrino2-vulkan/tree/b2f73316b31148bb974b6c102c0ff1600ea58b9e
- Licencia: https://huggingface.co/nken1007/looped-moe-cpu-gguf/blob/main/LICENSE
- Checksums: https://huggingface.co/nken1007/looped-moe-cpu-gguf/blob/main/SHA256SUMS
- Notice: https://huggingface.co/nken1007/looped-moe-cpu-gguf/blob/main/NOTICE
- Licencia Apache 2.0: https://huggingface.co/nken1007/looped-moe-cpu-gguf/blob/main/LICENSE-APACHE-2.0.txt
