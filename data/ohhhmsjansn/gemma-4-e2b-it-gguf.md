# Ohhhmsjansn/gemma-4-E2B-it-GGUF

## Resumen

Ohhhmsjansn/gemma-4-E2B-it-GGUF es una cuantizacion en formato GGUF del modelo google/gemma-4-E2B-it, publicado por el usuario Ohhhmsjansn (con plantilla y flujo de trabajo de Unsloth). Se trata de la variante "E2B" (effective 2B) de la familia Gemma 4 de Google DeepMind, un modelo multimodal que acepta texto, imagen y audio como entrada y genera texto, con una ventana de contexto de 128K tokens y soporte para mas de 140 idiomas.

El modelo esta disenado para ejecucion local en dispositivos de gama media (portatiles, moviles y GPUs de consumo) gracias a su tamano efectivo de 2,3B parametros (5,1B incluyendo embeddings), su atencion hibrida con ventana deslizante y su soporte nativo de audio y vision. La cuantizacion GGUF permite desplegarlo con llama.cpp, Ollama o Unsloth Studio sin necesidad de GPUs de datacenter.

Es relevante ahora porque la familia Gemma 4 introduce modos de razonamiento configurables, soporte nativo de system prompt, function calling y una arquitectura optimizada para inferencia en el borde, lo que la convierte en una opcion practica para prototipos de agentes multimodales en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante + atencion global intercalada (ultima capa global), p-RoPE y claves/valores unificados en capas globales |
| Parametros totales | 4.647.450.147 (pesos completos segun metadatos del Hub); 2,3B efectivos (5,1B con embeddings) segun model card |
| Parametros activos | No aplica (variante densa; la familia incluye variantes MoE como 26B A4B) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | GGUF (dynamic 2.0 de Unsloth; niveles concretos no disponibles en la informacion proporcionada) |
| Idiomas soportados | Mas de 140 idiomas (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Gemma 4 E2B es un transformer denso de 35 capas con atencion hibrida: intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales emplean claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el consumo de memoria en contextos largos. El vocabulario es de 262K tokens. El modelo incorpora un codificador de vision de aproximadamente 150M de parametros y un codificador de audio de aproximadamente 300M de parametros, lo que habilita entrada multimodal nativa (texto, imagen y audio).

La model card indica que la familia se publica en variantes preentrenada e instruction-tuned, con modos de razonamiento configurables y soporte nativo del rol `system`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La cuantizacion GGUF de este repositorio proviene del flujo de Unsloth Dynamic 2.0, que segun la model card incluye benchmarks propios de cuantizacion y soporte para MTP (multi-token prediction) anadido en la actualizacion del 9 de junio.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprension multimodal: texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio (audio nativo en E2B y E4B).
- Generacion de codigo y matematicas, con mejoras declaradas en benchmarks de coding.
- Function calling / tool calling nativo, orientado a agentes autonomos.
- Razonamiento multi-paso y flujos agenticos.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidad conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente multimodal en local para portatiles: el modelo acepta imagen y audio ademas de texto con 128K de contexto, por lo que puede resumir documentos escaneados, transcribir notas de voz y mantener conversaciones largas sin salir del dispositivo.
- Atencion al cliente automatizada: con soporte nativo de system prompt y mas de 140 idiomas, puede gestionar conversaciones multi-turno con instrucciones de marca persistentes y contexto extenso.
- Agentes de automatizacion con tool calling: su function calling nativo permite integrarlo en pipelines que consultan APIs, bases de datos o sistemas internos mediante llamadas a herramientas.
- Generacion de codigo asistida en el editor: al ser un GGUF ejecutable con llama.cpp u Ollama, puede integrarse en extensiones de IDE para autocompletado y explicacion de codigo sin depender de la nube.
- Analisis de imagenes en el borde: el codificador de vision de ~150M permite clasificar, describir o extraer informacion de capturas y fotos en aplicaciones moviles o de escritorio.
- Procesamiento de audio en dispositivos: el codificador de audio de ~300M habilita transcripcion y comprension de voz en local, util para asistentes de accesibilidad o grabadoras inteligentes.
- Prototipado rapido de agentes multimodales: al ser una cuantizacion ligera con licencia Apache 2.0, es adecuado para experimentar con flujos agenticos antes de escalar a variantes mayores (26B A4B o 31B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras en benchmarks de coding y remite a los benchmarks de cuantizacion de Unsloth Dynamic 2.0, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otros) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,3B parametros efectivos (5,1B con embeddings) y cuantizacion GGUF de 4 bits, la huella tipica se situa en el rango de pocos GB, aunque la informacion proporcionada no confirma cifras exactas.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el diseno "optimized for on-device" de la model card, esta pensado para portatiles, moviles y GPUs de consumo.
- Cabe en GPU de consumo: si, segun la model card el modelo esta orientado a ejecucion local en dispositivos de gama media; no se especifican modelos concretos (RTX 4090, etc.) en los datos disponibles.
- Opciones de despliegue: llama.cpp, Ollama, Unsloth Studio (mencionado en la model card); compatible con endpoints. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E2B (este GGUF) | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | GGUF y 16-bit en coleccion Unsloth |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | GGUF y 16-bit en coleccion Unsloth |
| Gemma 4 26B A4B (MoE) | No disponible en detalle | 256K (segun familia) | No disponible | Apache 2.0 | Coleccion Unsloth |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion proporcionada; como modelo entrenado con datos web, es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; debe validarse en dominios sensibles.
- Limitaciones de contexto o idioma: la ventana es de 128K tokens en E2B (frente a 256K en los modelos medios); el soporte de 140 idiomas no implica calidad uniforme en todos ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia especifica de Gemma 4 (ai.google.dev/gemma/docs/gemma_4_license), que conviene revisar por si anade terminos adicionales.
- Caveats para produccion: es una cuantizacion GGUF de terceros (Ohhhmsjansn) con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria; el repo ocupa 80,7 GB, lo que sugiere multiples archivos de cuantizacion. La model card recomienda re-descargar tras la actualizacion del 11 de abril por cambios en la plantilla de chat y correcciones de llama.cpp.
- El modelo base es google/gemma-4-E2B-it; la calidad final depende de la fidelidad de la cuantizacion respecto al original.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Ohhhmsjansn/gemma-4-E2B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it (referenciado como base_model)
- Coleccion Gemma 4 de Google: https://huggingface.co/collections/google/gemma-4
- Coleccion Gemma 4 de Unsloth: https://huggingface.co/collections/unsloth/gemma-4
- Guia de ejecucion de Gemma 4 (Unsloth): https://docs.unsloth.ai/models/gemma-4
- Benchmarks de cuantizacion Unsloth Dynamic 2.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Guia MTP de Unsloth: https://unsloth.ai/docs/models/mtp
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- GitHub de Unsloth: https://github.com/unslothai/unsloth/
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
