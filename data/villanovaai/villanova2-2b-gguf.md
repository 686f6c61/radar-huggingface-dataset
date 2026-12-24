# VillanovaAI/Villanova2-2B-GGUF

## Resumen

Villanova2-2B-GGUF es la version cuantizada en formato GGUF del modelo Villanova2-2B, desarrollado por VillanovaAI. Se trata de un modelo de lenguaje de 2.411.190.272 parametros (~2,4B) orientado a generacion de texto conversacional y tool calling, disenado especificamente para cinco lenguas europeas: ingles, italiano, aleman, espanol y frances. El modelo base se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El formato GGUF esta disenado para maximizar la portabilidad y la eficiencia en inferencia en el borde (edge): permite ejecutar el modelo en moviles, CPUs y GPUs de consumo mediante llama.cpp. Esto lo hace util para desarrolladores que necesitan desplegar un asistente conversacional o un agente con tool calling en dispositivos con memoria limitada sin depender de infraestructura en la nube.

Su relevancia actual radica en que cubre un nicho poco poblado: modelos pequenos, abiertos y competitivos centrados en lenguas europeas distintas del ingles, con soporte explicito de tool calling y un paper asociado (arXiv:2612.35911) que documenta su entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje, inferido por el formato GGUF y el pipeline de generacion de texto) |
| Parametros totales | 2.411.190.272 (~2,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se mencionan Q4_0 y Q8_0 en los benchmarks de la model card) |
| Idiomas soportados | en, it, de, es, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 15,5 GB para todas las variantes cuantizadas) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Villanova2-2B: no se especifica el tipo de atencion, la composicion del dataset de entrenamiento ni el numero de tokens consumidos. Lo que si puede deducirse del repositorio es que se trata de un modelo de lenguaje de ~2,4B de parametros con una ventana de contexto no documentada, alineado para uso conversacional y con soporte de tool calling.

El paper citado en la model card (arXiv:2612.35911), titulado "Villanova2: Building Competitive Open LLMs for Five European Languages", documenta el proceso de construccion de los modelos Villanova2. La descripcion del paper indica que el objetivo es construir LLMs abiertos competitivos para cinco lenguas europeas, lo que sugiere un entrenamiento multitarea con mezcla de datos en en/it/de/es/fr. No se dispone de informacion sobre si se empleo RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones arquitectonicas como decodificacion especulativa o atencion lineal.

El artefacto GGUF en si no introduce cambios arquitectonicos: es una conversion cuantizada del modelo base, realizada para llama.cpp.

## Capacidades

- Generacion de texto en cinco idiomas: ingles, italiano, aleman, espanol y frances.
- Uso conversacional multirrol (etiqueta `chat` y `conversational` en los metadatos).
- Tool calling / function calling (etiqueta `tool-calling`).
- Compatibilidad con endpoints estilo OpenAI mediante `llama-server`.
- Modelo pequeno (~2,4B) apto para inferencia en dispositivos de borde.
- No se indica soporte de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional en dispositivo movil: con la cuantizacion Q4_0 el modelo ocupa 1,45 GB de pesos, lo que permite ejecutarlo en un smartphone con NPU (por ejemplo, Snapdragon 8 Elite) como asistente local sin conexion a la nube. Adecuado por su tamano reducido y su soporte de las cinco lenguas europeas.
- Agente con tool calling en local: la etiqueta `tool-calling` indica que el modelo puede emitir llamadas a funciones, lo que facilita integrarlo en flujos de automatizacion local (control de dispositivos, consultas a APIs locales) ejecutados en un portatil con GPU de consumo.
- Atencion al cliente multilingue: cubre en/es/fr/de/it en un unico modelo, por lo que sirve para asistentes de soporte en empresas europeas que necesitan responder en varios idiomas sin desplegar un modelo por idioma.
- Servidor compatible con OpenAI para aplicaciones existentes: el uso de `llama-server --port 8080` permite exponer el modelo como API compatible con el cliente de OpenAI, de modo que aplicaciones que ya usan esa interfaz pueden migrar sin cambios de codigo.
- Procesamiento de texto en el borde para entornos IoT o embebidos: la variante Q4_0 con 1,45 GB encaja en dispositivos con 12 GB de RAM y SoC movil, permitiendo generacion de resumenes o respuestas prefabricadas sin red.
- Prototipado y evaluacion de agentes conversacionales: el modelo, al ser pequeno y de licencia Apache 2.0, permite iterar rapidamente sobre prompts y flujos de tool calling en una GPU de consumo (por ejemplo, una RTX 4080 SUPER) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones de rendimiento de inferencia con `llama-bench` (batch 1, prompt de 512 tokens, 128 tokens generados, 3 repeticiones):

| Plataforma | Cuantizacion | PP (t/s) | TG (t/s) |
|---|---|---|---|
| Snapdragon 8 Elite (Hexagon NPU, LPDDR5X 84,8 GB/s) | Q4_0 | 913 | 27,4 |
| Snapdragon 8 Elite (Hexagon NPU) | Q8_0 | 883 | 17,6 |

Todas las cifras son para Villanova2-2B en las condiciones descritas. No se han publicado resultados de benchmarks de calidad (precision) en la informacion disponible.

## Requisitos de hardware

- Peso de los pesos: 1,45 GB con cuantizacion Q4_0; mayor con Q8_0 (no se indica el tamano exacto en la model card, el repo completo ocupa 15,5 GB con todas las variantes).
- Cabe en GPU de consumo: si, con Q4_0 y Q8_0 es viable en GPUs con 4 GB o mas de VRAM (estimacion basada en el peso de los pesos; no se aporta dato explicito de VRAM maxima).
- Cabe en dispositivo movil: si, con Q4_0 en un Galago S25 (12 GB de RAM) con Snapdragon 8 Elite, segun la model card.
- Opciones de despliegue: llama.cpp (`llama cli -hf VillanovaAI/Villanova2-2B-GGUF:Q8_0`), `llama-server` para API compatible con OpenAI. No se mencionan vLLM, Ollama ni TGI en la model card.
- Throughput estimado (batch 1): 27,4 t/s en Snapdragon 8 Elite con Q4_0 (TG) y 17,6 t/s con Q8_0. No se indica throughput en GPU dedicada para el modelo 2B.
- Latencia: no se proporciona una cifra de latencia por token; el dato de TG puede tomarse como referencia aproximada.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. La model card menciona Villanova2-15B-A3B (modelo mayor de la misma familia) con datos de rendimiento en las mismas plataformas, pero no se incluye ninguna comparativa de calidad con modelos de terceros.

| Modelo | Parametros | Contexto | Benchmarks de calidad | Licencia |
|---|---|---|---|---|
| Villanova2-2B-GGUF | ~2,4B | no disponible | no disponibles | Apache 2.0 |
| Villanova2-15B-A3B | no disponible (MoE inferido por la nomenclatura A3B) | no disponible | no disponibles | no disponible |

No disponible para modelos de terceros.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad, por lo que el rendimiento frente a otros modelos de ~2,4B no puede verificarse con datos.
- La model card no documenta la longitud de contexto ni el comportamiento con entradas muy largas; conviene verificar empiricamente antes de usarlo en produccion con conversaciones extensas.
- No hay informacion sobre sesgos conocidos, alineacion (RLHF/DPO) ni tasas de alucinacion.
- El soporte multilingue se limita a en/it/de/es/fr; otros idiomas no estan cubiertos.
- Las cifras de rendimiento de la model card corresponden a batch 1 (una conversacion cada vez); no se proporcionan datos de throughput con batching.
- Las mediciones de la model card estan hechas con llama.cpp en plataformas concretas (Snapdragon 8 Elite y, para el 15B, RTX 4080 SUPER); el rendimiento en otros entornos puede variar.
- No se indica si el modelo incluye soporte de vision, audio o razonamiento extendido, por lo que no debe asumirse ninguna de esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VillanovaAI/Villanova2-2B-GGUF
- Modelo base: https://huggingface.co/VillanovaAI/Villanova2-2B
- Paper (arXiv): https://arxiv.org/abs/2612.35911
- llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
