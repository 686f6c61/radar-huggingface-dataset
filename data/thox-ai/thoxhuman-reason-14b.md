# Thox-ai/ThoxHuman-Reason-14B

## Resumen

ThoxHuman-Reason-14B es un paquete de configuración publicado por Thox-ai sobre los pesos de Qwen3-14B de Alibaba Cloud. No se trata de un modelo entrenado ni afinado: el repositorio contiene únicamente el empaquetado (un Modelfile de Ollama, un manifiesto de release y un Knowledge Pack en JSONL de 8 entradas), mientras que los pesos reales son los del Qwen3-14B original, byte a byte idénticos. La build ejecutable se distribuye a través de Ollama.

El modelo está pensado para front-ends de "DigitalHuman" que inyectan en tiempo de ejecución una tarjeta de rol (persona) que el modelo debe adoptar. Sobre esa base, Thox añade un perfil de sistema orientado a seguir personas, un pack de prompts de razonamiento empresarial y un conjunto de conocimiento versionado (v0.1) para fundamentar respuestas sobre la plataforma Thox. El modelo no tiene una persona fija propia: la calidad del rol depende enteramente de la tarjeta que aporte la aplicación anfitriona.

Es relevante ahora como ejemplo de patrón de distribución "configuration-derived": empaquetar un modelo abierto con licencia Apache-2.0 y perfiles de sistema versionados en lugar de publicar pesos nuevos. Conviene evaluarlo como lo que es, una capa de configuración sobre Qwen3-14B, y no como un modelo con capacidades propias distintas de las del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B; no se detalla en la informacion disponible) |
| Parametros totales | 14B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens verificados en la carga de la build de Ollama (la ventana nativa del base no se especifica en la informacion disponible) |
| Tipos de cuantizacion | No disponible (la build de Ollama referenciada ocupa 9,28 GB; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Modelfile de Ollama (repositorio de empaquetado; no contiene safetensors ni GGUF propios) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-14B de Alibaba Cloud, un transformer decoder-only de 14.000 millones de parametros. Thox no aporta ninguna modificacion arquitectonica: el repositorio no contiene pesos, y el Modelfile apunta al pin `qwen3:14b` con digest `sha256:bdbd181c33f2ed1b31c972991882db3cf4d192569092138a7d29e973cd9debe8`, de 9,28 GB.

No ha habido entrenamiento, fine-tuning ni RLHF/DPO por parte de Thox. Su trabajo se limita al perfil de sistema (orientado a seguir personas), al pack de prompts de razonamiento empresarial, al Knowledge Pack v0.1 (8 entradas publicas verificadas en JSONL) y a la documentacion y el empaquetado. Cualquier innovacion tecnica del modelo (modos de razonamiento, etiquetas think, atencion, decodificacion) proviene del Qwen3-14B original y no se documenta en esta ficha.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-14B, incluido el modo de razonamiento con etiquetas think del modelo base.
- Adopcion de una persona DigitalHuman suministrada en tiempo de ejecucion mediante una tarjeta de rol del anfitrion.
- Transparencia declarada: el modelo indica que es sintetico cuando se le pregunta sinceramente por ello.
- Respuestas fundamentadas en el Knowledge Pack v0.1 para consultas sobre la plataforma Thox (8 de 8 topicos cubiertos en la evaluacion del autor).
- Conversacion multi-turno dentro de la ventana de 8.192 tokens verificada.
- Soporte de tool calling y function calling: no documentado en la informacion disponible (dependera de las capacidades del base).
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: limitado al ingles segun la model card.

## Casos de uso

- Asistentes empresariales con persona: la aplicacion anfitriona inyecta una tarjeta de rol y el modelo razona y redacta en esa voz, lo que encaja en asistentes internos con identidad de marca definida.
- Preguntas y respuestas sobre la plataforma Thox: el Knowledge Pack v0.1 permite respuestas fundamentadas sobre 8 topicos verificados, adecuado para soporte de producto de alcance acotado.
- Front-ends de DigitalHuman: el modelo esta disenado explicitamente para hosts que gestionan la persona en runtime, de modo que el mismo despliegue sirve a varios roles sin reentrenar.
- Borradores de documentacion y comunicaciones: generacion de texto largo (la medicion de throughput usa 2.576 tokens) en ingles para equipos internos.
- Despliegue local en estaciones de trabajo: con 10,49 GB de huella en contexto 8.192, cabe en equipos con GPU de gama de 16 GB y permite ejecucion en local sin dependencia de API externa.
- Prototipado rapido con Ollama: el flujo `ollama create` a partir del Modelfile permite reconstruir la build y versionar el perfil de sistema junto al codigo de la aplicacion.
- Base para experimentacion con perfiles de sistema: util para comparar variantes de prompt de sistema y packs de conocimiento sobre un mismo modelo fijo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---:|
| Throughput (texto largo, 2.576 tokens) | 27,67 tok/s |
| Huella del runner (contexto 8.192) | 10,49 GB |
| Preguntas de smoke de fabrica | 3/3 |
| Grounding del Knowledge Pack | 8/8 topicos |

Medido por Thox el 2026-11-01 en una estacion x86_64 con GPU de clase 16 GB y ejecucion en host compartido; el autor advierte que el throughput debe tratarse como suelo, no como perfil de estacion dedicada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/huella: 10,49 GB con contexto de 8.192 tokens (VRAM mas RAM de sistema segun la planificacion del runner); el pin base descargado ocupa 9,28 GB.
- GPU: el autor midio en una GPU de clase 16 GB; no se especifica el modelo concreto. GPU de 24 GB o mas (RTX 4090, A100, H100) dejan margen para contextos mayores o mayor paralelismo, aunque no hay mediciones publicadas para esos casos.
- GPU de consumo: si, en tarjetas de 16 GB o mas con la build medida; por debajo de esa cifra no hay datos del autor.
- Despliegue: Ollama es la via oficial (`ollama run Thox-ai/thoxhuman-reason-14b` o construccion local con `ollama create`). vLLM, llama.cpp, TGI u otros no se documentan en la informacion disponible.
- Latencia y throughput: 27,67 tok/s en generacion larga bajo host compartido; sin datos de latencia por peticion ni de throughput en concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxHuman-Reason-14B | 14B | 8.192 (verificado en build) | 27,67 tok/s; grounding 8/8 (medicion propia) | Apache-2.0 | Ollama + empaquetado en Hugging Face |
| Qwen/Qwen3-14B | 14B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face y ecosistema estandar |
| Otros modelos de 14B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es con el propio Qwen3-14B: los pesos son identicos, por lo que las diferencias se limitan al perfil de sistema, el pack de prompts y el Knowledge Pack. No se dispone de datos de benchmarks del base en la informacion proporcionada para cuantificar esa diferencia.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son byte a byte los de Qwen3-14B; no hay fine-tuning ni RLHF propio de Thox.
- No tiene persona fija: la calidad del rol depende de la tarjeta que aporte la aplicacion anfitriona; sin tarjeta, el comportamiento es el del perfil base.
- La evaluacion de smoke se ejecuto sin tarjeta de rol, por lo que mide el perfil base y el grounding, no ninguna persona concreta.
- Solo ingles declarado; el rendimiento en castellano no esta verificado.
- Grounding limitado al Knowledge Pack v0.1: 8 entradas publicas, 4.652 bytes; fuera de ese alcance el modelo puede alucinar como cualquier LLM.
- Riesgo de alucinacion inherente al modelo base, no mitigado mas alla del pack de conocimiento.
- Sesgos: no documentados en la informacion disponible; heredados del base.
- Throughput medido en host compartido y con GPU de clase 16 GB; no debe extrapolarse a produccion sin medir en el hardware objetivo.
- Licencia Apache-2.0 permisiva para uso comercial, tanto en el base como en el empaquetado; no se declaran restricciones adicionales.
- Repositorio de 0,0 GB: no contiene pesos; requiere descargar el base desde el pin de Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxHuman-Reason-14B
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Ejecucion en Ollama: `ollama run Thox-ai/thoxhuman-reason-14b`
