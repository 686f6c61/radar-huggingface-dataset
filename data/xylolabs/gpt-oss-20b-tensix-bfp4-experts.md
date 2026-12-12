# Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts

## Resumen

`Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts` es una cuantizacion del modelo `openai/gpt-oss-20b` realizada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es el mismo conjunto de pesos de OpenAI, pero reempaquetado en formatos de coma flotante por bloques (BFP4 y BFP8) y almacenado como tiles nativos de Tensix, de modo que pueda cargarse directamente en hardware Tenstorrent mediante el runtime `tensix-runner`.

El modelo base es un transformer disperso (MoE) de 21B parametros totales y aproximadamente 3,6B parametros activos por token, disenado por OpenAI para razonamiento, tareas agenticas y casos de uso locales. Esta variante concreta aplica cuantizacion BFP4 a los expertos enrutados y BFP8 a la atencion y a la LM head, dejando el resto en bf16, con un tamano empaquetado de 13,246 GB y una divergencia media (KL) de 0,0636 frente al modelo en BF16.

Su relevancia es doble: por un lado, demuestra que es posible llevar un MoE de 21B a un formato de 4 bits por bloque manteniendo una fidelidad razonable; por otro, es una de las pocas distribuciones publicas de pesos pensadas especificamente para NPUs Tenstorrent, un ecosistema con mucha menos oferta de modelos optimizados que el de NVIDIA o AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (MoE) del modelo base gpt-oss-20b, reempaquetado en tiles Tensix |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | Aproximadamente 3,6B (herencia del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (expertos enrutados), BFP8 (atencion y LM head), bf16 (resto); variante BFP8 completa para atencion, expertos y LM head |
| Idiomas soportados | No disponible (los datos de calibracion KL cubren ingles y coreano) |
| Licencia | Apache 2.0, con la politica de uso del modelo base |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desembalables a bf16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del `gpt-oss-20b` de OpenAI: un transformer con mezcla de expertos que activa una fraccion reducida de parametros por token (alrededor de 3,6B de 21B), entrenado por OpenAI sobre su formato de respuesta `harmony` y con esfuerzo de razonamiento configurable (bajo, medio, alto). El modelo base fue entrenado con datos no especificados en la informacion disponible y emplea cadena de pensamiento completa accesible al usuario.

Esta variante de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento mediante su herramienta `tensix-bfp-gptq`, que convierte los pesos a coma flotante por bloques y los empaqueta como tiles Tensix. Se publican dos configuraciones: BFP4 (expertos enrutados a 4 bits, atencion y LM head a 8 bits, resto en bf16) y BFP8 (atencion, expertos y LM head a 8 bits). La fidelidad se mide con divergencia KL sobre 8.188 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), obteniendo 0,0636 para BFP4 y 0,0488 para BFP8 respecto a BF16.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Razonamiento multi-paso con cadena de pensamiento completa expuesta.
- Generacion de codigo y resolucion de problemas matematicos (capacidades heredadas del modelo base).
- Soporte del formato de respuesta `harmony`, obligatorio para un funcionamiento correcto segun OpenAI.
- Capacidades agenticas y de uso de herramientas heredadas del modelo base (no detalladas en la informacion disponible para esta variante).
- Ejecucion nativa en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Desembalaje a bf16 para su uso con Transformers en GPU convencionales.
- Capacidades multilingues: no disponibles de forma explicita; la evaluacion KL cubre ingles y coreano.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta pensado para ejecutarse en NPUs Wormhole o Blackhole con `tensix-runner`, lo que permite servir un MoE de 21B en hardware no NVIDIA con un consumo energetico contenido.
- Prototipado en laboratorios con aceleradores Tenstorrent: util para equipos que ya disponen de estas tarjetas y necesitan un modelo de razonamiento listo para usar sin pasar por un pipeline de cuantizacion propio.
- Razonamiento local con requisitos de memoria ajustados: la variante BFP4 ocupa 13,246 GB empaquetada, lo que facilita su alojamiento en nodos con memoria limitada frente a los 34,2 GB del repositorio completo o al checkpoint bf16.
- Evaluacion comparativa de cuantizacion: sirve para medir el impacto real de BFP4 frente a BFP8 en tareas de generacion, usando la divergencia KL publicada como referencia de fidelidad.
- Investigacion en formatos de coma flotante por bloques: el repositorio y la herramienta `tensix-bfp-gptq` permiten reproducir y extender el proceso de cuantizacion a otros modelos.
- Generacion de codigo y asistencia tecnica en entornos de desarrollo con hardware Tenstorrent, aprovechando las capacidades del modelo base y el formato `harmony`.
- Desembalaje a bf16 para integracion en pipelines existentes de Transformers cuando se quiera reutilizar los pesos cuantizados en GPU.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 13,246 | 22,802 |
| Divergencia KL media frente a BF16 | 0,0636 | 0,0488 |
| Posiciones evaluadas | 8.188 (WikiText-2 test y Wikipedia en coreano) | 8.188 (WikiText-2 test y Wikipedia en coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a `BENCHMARKS.md` del repositorio para la comparacion completa.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole.
- Runtime: `tensix-runner` version `e4361257` o posterior, obligatorio para cargar los tiles empaquetados.
- Memoria: 13,246 GB para la variante BFP4 y 22,802 GB para BFP8 (tamanos de carpeta empaquetada).
- GPU convencionales: no es el objetivo; para usar los pesos en GPU hay que desembalarlos a bf16 con `tensix_bfp.packed` y cargarlos con Transformers, lo que eleva los requisitos de memoria muy por encima de los tamanos empaquetados.
- Despliegue alternativo: vLLM, llama.cpp, Ollama o TGI no estan soportados de forma nativa para estos pesos empaquetados; solo tras el desembalaje a bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts | 20,9B (3,6B activos) | No disponible | Tiles Tensix BFP4/BFP8 | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| openai/gpt-oss-20b | 21B (3,6B activos) | No disponible | Safetensors bf16 | Apache 2.0 | Hugging Face, ampliamente soportado |
| gpt-oss-120b | 117B (5,1B activos) | No disponible | Safetensors | Apache 2.0 | Hugging Face, cabe en una GPU de 80 GB |

La comparacion con alternativas cuantizadas para GPU (por ejemplo, variantes GGUF o AWQ del mismo modelo base) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del hardware Tenstorrent: los pesos empaquetados solo se cargan con `tensix-runner`; no funcionan directamente en GPU ni en CPU.
- Requiere una version concreta del runtime (`e4361257` o posterior); versiones anteriores no cargaran los tiles.
- Perdida de fidelidad medible: la divergencia KL de 0,0636 en BFP4 implica degradacion frente a BF16, mas acusada que en BFP8 (0,0488).
- El modelo solo funciona correctamente con el formato de respuesta `harmony`; usarlo con otras plantillas de prompt produce resultados incorrectos segun OpenAI.
- Los datos de calibracion KL cubren unicamente ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible para esta variante; se heredan los del modelo base.
- Licencia Apache 2.0 con politica de uso adicional del modelo base; conviene revisar `USAGE_POLICY` antes de un despliegue comercial.
- El repositorio completo ocupa 34,2 GB, aunque las carpetas empaquetadas son mas ligeras; hay que descargar solo la carpeta necesaria.
- Las carpetas de rejilla sin empaquetar (`bfp4/`, `bfp8/`) se eliminaron el 2026-12-12; solo quedan las empaquetadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor de la familia: https://huggingface.co/openai/gpt-oss-120b
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime de inferencia: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Formato de respuesta harmony: https://github.com/openai/harmony
- Model card del paper: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guias de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Sitio del modelo: https://gpt-oss.com
