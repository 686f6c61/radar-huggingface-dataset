# valendra/sherryomni-1.0-nvfp4

## Resumen

SherryOmni 1.0 NVFP4 es un asistente de voz multilingue desarrollado por Valendra (Jerez de la Frontera, Espana) a partir de Qwen4-35B-A3B. Recibe audio o texto de forma directa, sin transcripcion intermedia, y puede emitir respuesta en texto y voz, incluyendo streaming de sintesis mientras genera el resto de la respuesta. La arquitectura es un transformer con mezcla de expertos (MoE) sobre el que se han adaptado las proyecciones de lenguaje y los componentes de habla de SherryOmni 1.0 BF16.

Esta variante NVFP4 sustituye los expertos enrutados por versiones cuantizadas en NVFP4 procedentes de nvidia/Qwen4-35B-A3B-NVFP4 e incorpora una tabla de n-gramas en FP8. El snapshot ocupa 55,99 GB en disco, mantiene una ventana de contexto de 32.768 posiciones y soporta seis idiomas (es, en, pt, fr, it, de). Es relevante porque combina razonamiento nativo, function calling desde voz y conversaciones duplex con una cuantizacion de 8 bits optimizada para GPU Blackwell.

El modelo esta pensado para despliegue en servidor con vLLM-Omni (PR #12975) y perfiles mixtos que mantienen los modulos de sintesis en BF16. Su publicacion, del 24 de diciembre de 2026, coincide con la integracion experimental en Transformers y la disponibilidad de recetas de inferencia distribuidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), encoder acustico + SherryTalker + Code2Wav |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible (modelo base denominado Qwen4-35B-A3B, sin datos oficiales en la ficha) |
| Longitud de contexto | 32.768 posiciones (32K) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (tabla de n-gramas), BF16 en modulos de voz y proyecciones adaptadas |
| Idiomas soportados | es, en, pt, fr, it, de (mayor cobertura en es y en) |
| Licencia | other (mit-and-apache-2.0) |
| Formato de pesos | safetensors (snapshot de 55,99 GB, incluye speech_tokenizer/) |

## Arquitectura y entrenamiento

SherryOmni 1.0 parte de Qwen4-35B-A3B y adapta las proyecciones de lenguaje para trabajar con un encoder acustico que envia el audio directamente al modelo, sin pasar por una transcripcion textual. La salida de voz se genera mediante SherryTalker y Code2Wav, que en el perfil de evaluacion permanecen en BF16. La variante NVFP4 hereda los expertos enrutados cuantizados del checkpoint nvidia/Qwen4-35B-A3B-NVFP4 y anade una tabla de n-gramas en FP8 de aproximadamente 19,1 GiB en disco. Las actualizaciones del modulo acustico ya van fusionadas en el snapshot.

El razonamiento nativo admite cuatro niveles (`low`, `high`, `xhigh`, `none`) y el texto de razonamiento queda separado de la respuesta hablada. El servidor emplea parsers `qwen3_xml` para tool calling y `qwen3` para razonamiento. No se han publicado detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Comprension de audio continuo sin transcripcion intermedia.
- Salida en texto y en voz sintetizada con streaming antes de completar la respuesta.
- Multilingue con pruebas de dialogo en espanol, ingles, portugues, frances, italiano y aleman (es y en con mayor cobertura).
- Razonamiento nativo con niveles configurables y separacion del discurso hablado.
- Function calling desde voz o texto: el modelo solicita una funcion, la aplicacion la ejecuta y devuelve el resultado.
- Conversaciones duplex: un cliente compatible puede seguir escuchando durante la reproduccion, detectar interrupciones y cancelar la respuesta.
- Seis voces sinteticas: Dave, Alba, Bruno, Clara, Mateo y Piper.
- Historial multi-turno de texto y audio con ventana de 32K.
- Inferencia en streaming con batching, cache y cancelacion mediante vLLM-Omni.
- Soporte de agentes y razonamiento multi-paso a traves de function calling encadenado.

## Casos de uso

- Atencion al cliente por voz: el modelo gestiona conversaciones multi-turno con 32K de contexto y function calling para consultar pedidos o incidencias mientras responde hablando.
- Asistente de consulta climatica y datos externos: como en el ejemplo de la model card, admite una pregunta hablada, invoca una funcion de busqueda y lee el resultado; se puede refinar por voz en turnos sucesivos.
- Agente telefonico duplex: con deteccion de interrupciones del cliente y cancelacion de respuestas, permite conversaciones naturales en call centers con control de turnos.
- Generacion de codigo asistida por voz: aprovecha el razonamiento nativo y tool calling para dictar instrucciones tecnicas, ejecutar herramientas y recibir la respuesta en audio o texto.
- Traduccion y asistencia multilingue: la cobertura de es, en, pt, fr, it y de permite atender consultas de usuarios en varios idiomas sin cambiar de modelo.
- Formacion y simulacion de dialogos: los seis registros de voz y el control de razonamiento permiten desplegar tutores de idiomas o asistentes de practica conversacional en entornos cerrados.
- Integracion en pipelines de voz en produccion mediante la API OpenAI-compatible del servidor vLLM-Omni, con batching y cache para varios usuarios concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de MMLU, HumanEval, GSM8K, ni de evaluacion de voz; solo describe que el perfil de evaluacion se valido en una RTX PRO 6000 Blackwell de 96 GB con contexto de 32.768 posiciones y 40 grupos de expertos en GPU.

## Requisitos de hardware

- El perfil de evaluacion apunta a una NVIDIA RTX PRO 6000 Blackwell con 96 GB de VRAM (contexto de 32K y 40 grupos de expertos en GPU).
- El snapshot NVFP4 completo ocupa 55,99 GB en disco; la tabla de n-gramas FP8 sola ocupa unos 19,1 GiB, por lo que se requiere VRAM adicional para buffers en tiempo de ejecucion.
- Se recomienda memoria de host adicional para buffers de runtime; el perfil mixto mantiene SherryTalker y Code2Wav en BF16.
- El entorno probado usa Python 3.12, vLLM 0.35.0, transformers 5.22.0, drivers NVIDIA compatibles con CUDA 13.2 y el backend `moe_backend: auto` en la etapa 0 (el backend Triton heredado no carga expertos NVFP4).
- No hay datos sobre compatibilidad con GPU de consumo (RTX 4090, etc.) ni de latencia o throughput medidos.
- Opciones de despliegue: vLLM-Omni (recomendado para esta variante y para streaming), forks de Transformers y SGLang-Omni validados solo con BF16.
- El servidor se lanza con `vllm serve --omni --deploy-config vllm_omni/deploy/sherry_mixed.yaml`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--chat-template-content-format openai`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| SherryOmni 1.0 NVFP4 | no disponible (base Qwen4-35B-A3B) | 32K | NVFP4 + FP8 + BF16 | es, en, pt, fr, it, de | other (mit-and-apache-2.0) | Publicado, 4 descargas |
| SherryOmni 1.0 BF16 | no disponible | 32K | BF16 | es, en, pt, fr, it, de | other (mit-and-apache-2.0) | Validado con Transformers y SGLang-Omni |
| Qwen4-35B-A3B-NVFP4 (NVIDIA) | no disponible | no disponible | NVFP4 | no disponible en la ficha | no disponible | Checkpoint NVIDIA base |

La informacion disponible solo permite comparar con el checkpoint BF16 del mismo modelo y con el checkpoint NVIDIA del que se heredan los expertos y la tabla de n-gramas. No hay datos de otros asistentes de voz comparables en el material proporcionado.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano ni la VRAM a partir de el.
- La model card no publica resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- El comportamiento duplex depende de captura, deteccion de turnos y control de reproduccion en el cliente; es distinto de la RealTime API por turnos.
- La variante NVFP4 solo esta probada con vLLM-Omni; Transformers y SGLang-Omni se validaron exclusivamente con BF16.
- Debe mantenerse `--chat-template-content-format openai`; la deteccion automatica puede alterar el orden de texto y audio en los mensajes.
- El backend Triton heredado no carga los expertos NVFP4 en el runtime probado; es necesario `moe_backend: auto` en la etapa 0.
- La licencia `other` (mit-and-apache-2.0) remite al archivo LICENSE; no se detallan en la ficha las condiciones exactas para uso comercial.
- El despliegue requiere entrenamiento o instalacion desde el fork de vLLM-Omni (PR #12975) y credenciales de acceso para descargar el snapshot.
- La cobertura multilingue esta probada en habla para seis idiomas, pero el dialogo solo se ha evaluado ampliamente en espanol e ingles.
- Riesgo de alucinacion no cuantificado; en tareas de voz a voz con function calling conviene validar las herramientas ejecutadas por el cliente.
- Sesgos conocidos no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/valendra/sherryomni-1.0-nvfp4
- Modelo BF16: https://huggingface.co/valendra/sherryomni-1.0
- Checkpoint NVIDIA base: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Valendra: https://valendra.tech
- QDivZero: https://qdiv0.com
- vLLM-Omni PR #12975: https://github.com/vllm-project/vllm-omni/pull/12975
- Fork vLLM-Omni de Valendra: https://github.com/valendra-tech/vllm-omni
- Transformers PR #52381: https://github.com/huggingface/transformers/pull/52381
- Articulos arXiv referenciados en las tags: arxiv:2509.17765 y arxiv:2612.40932
