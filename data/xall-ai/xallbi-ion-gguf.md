# Xall-AI/XaLLbi-IoN-GGUF

## Resumen

XaLLbi-IoN-GGUF es una cuantización GGUF publicada por Xall-AI a partir del modelo base Qwen/Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) orientado a generación de texto conversacional. El repositorio empaqueta los pesos en formato GGUF para su uso con llama.cpp y otros runners compatibles, con un tamaño de 63,9 GB y 56.376.690.560 parámetros totales según los metadatos del Hub.

Según la model card, el modelo es un derivado elaborado por Aperfold (bajo el nombre Dabl 1) a partir de una variante OpenUncensored de Qwen4-35B-A3B y de una cuantización Abiray IQ4_XS. Se ha fusionado un adaptador LoRA de rango 32 en 190 matrices de atención, espacio de estados y feed-forward compartido, almacenadas en F16, mientras que los expertos enrutados usan IQ4_XS. El modelo declara soporte para inglés y ruso y licencia Apache 2.0.

Su relevancia práctica radica en que permite ejecutar localmente un MoE de gran tamaño con expertos en RAM del sistema y parte de las capas en GPU, gracias al soporte `--cpu-moe` de llama.cpp, lo que lo hace desplegable en estaciones de trabajo sin necesidad de GPUs de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con capas de atención, espacio de estados (state-space) y feed-forward compartido; derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (incluye tabla de n-gramas y MTP, según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens según la configuración del modelo (el ejemplo de ejecución usa 8.192 tokens) |
| Tipos de cuantizacion | IQ4_XS en expertos enrutados; matrices de atención, state-space y FFN compartido en F16 tras fusionar LoRA; cache KV cuantizada q4_0 en el ejemplo |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo principal de ejemplo de 31,95 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer MoE con componentes híbridos: la model card menciona explícitamente matrices de atención, state-space y feed-forward compartido, además de un módulo MTP (Multi-Token Prediction) y una tabla de n-gramas incluida en el recuento de parámetros. La variante XaLLbi-IoN-GGUF se obtiene por derivación: parte de la versión OpenUncensored de Qwen4-35B-A3B, aplica un proceso de abliteration (según la nomenclatura del repositorio Abiray referenciado) y fusiona un adaptador LoRA de rango 32 sobre 190 matrices, que quedan en F16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo fases de RLHF o DPO. La model card tampoco documenta innovaciones de decodificación especulativa más allá de la mención al módulo MTP.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento en modo "thinking" (la model card menciona una versión previa con reasoning y "checked mode" en evaluaciones históricas).
- Soporte de inferencia con llama.cpp y endpoint compatible con OpenAI (`/v1`).
- Ejecución con expertos en RAM del sistema (`--cpu-moe`) y capas selectivas en GPU.
- Cuantización de cache KV (`-ctk q4_0 -ctv q4_0`) para reducir memoria en contextos largos.
- Compatibilidad con flash attention (`-fa on`).
- Función de verificación de integridad mediante manifiesto SHA-256.
- Soporte de contextos extensos configurados hasta 1.048.576 tokens (sin garantía de precisión de recuperación a esa longitud, según la propia model card).
- No se documenta soporte de tool calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: gracias al modo `--cpu-moe`, el modelo puede ejecutarse con expertos en RAM del sistema y 16 capas en GPU, permitiendo usar el modelo en equipos con VRAM limitada.
- Servidor conversacional compatible con OpenAI: el ejemplo de la model card lanza `llama-server` en `127.0.0.1:11435` con alias `dabl-1`, lo que facilita integrarlo en aplicaciones existentes que hablen con la API de OpenAI.
- Despliegue en contextos multilingües inglés-ruso: útil para asistentes o herramientas internas en organizaciones que operen en ambos idiomas.
- Experimentación con modelos derivados y abliterated: el repositorio documenta el proceso de fusión de LoRA y cuantización IQ4_XS, sirviendo como referencia para quienes quieran reproducir o adaptar el pipeline.
- Evaluación de cuantizaciones: al incluir manifiesto SHA-256 y detalle de qué componentes están en IQ4_XS vs. F16, es adecuado para comparar calidad de cuantizaciones frente a los pesos originales.
- Pruebas de contexto largo: con configuración de hasta 1.048.576 tokens, es útil para validar el comportamiento del modelo en ventanas grandes, aunque la propia model card advierte de que el ajuste máximo no garantiza precisión de recuperación ni velocidad.
- Entornos de investigación sin GPU dedicada: el perfil de memoria descrito (expertos en RAM, algunas capas en GPU) hace viable la experimentación en hardware consumer con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones históricas ("48Q") de una versión anterior IoN, pero aclara que los registros carecen de vínculo verificado con el GGUF público actual y que no respaldan una puntuación de la release actual. No se ofrece ranking frente a otros modelos ni rendimiento de ventana completa.

## Requisitos de hardware

- VRAM estimada: variable; la model card indica que los expertos se ubican en RAM del sistema y algunas capas en GPU (`-ngl 16` en el ejemplo). El archivo IQ4_XS de ejemplo ocupa 31,95 GB en disco.
- RAM del sistema: necesaria para alojar los expertos no cargados en GPU; la model card advierte que los requisitos de memoria crecen con el contexto.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en consumer GPU: no hay confirmación explícita; el perfil `--cpu-moe` con `-ngl 16` sugiere un enfoque mixto que puede funcionar en GPUs de consumo con suficiente RAM del sistema.
- Opciones de despliegue: llama.cpp (build con soporte para esta familia de modelos), `llama-server` con endpoint OpenAI-compatible; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica explícitamente que la configuración máxima de contexto no establece velocidad de generación a esa longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XaLLbi-IoN-GGUF | 56.376.690.560 (MoE) | Hasta 1.048.576 (config.) | Apache 2.0 | GGUF | Derivado de Qwen4-35B-A3B con LoRA fusionado e IQ4_XS |
| Qwen/Qwen4-35B-A3B | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo base; solo se referencia |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | no disponible | Variante intermedia referenciada |
| Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF | no disponible | no disponible | no disponible | GGUF | Cuantización referenciada en la model card |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la procedencia y el formato.

## Limitaciones y advertencias

- Alucinación: no hay datos de evaluación de fiabilidad en la release actual; la model card descarta explícitamente respaldar la puntuación de las evaluaciones históricas.
- Contexto largo: la model card advierte que la configuración de hasta 1.048.576 tokens no implica precisión de recuperación ni velocidad de generación a esa longitud.
- Idiomas: solo se declaran inglés y ruso; otros idiomas pueden degradarse notablemente.
- Origen del modelo: derivado de una variante "Uncensored" y con proceso de abliteration, lo que puede afectar a la calibración de negativas y a la seguridad en producción.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el `NOTICE.md` de procedencia por si añade condiciones.
- Hardware: aunque el perfil `--cpu-moe` reduce la VRAM, el archivo IQ4_XS ocupa ~32 GB, por lo que se requiere RAM del sistema abundante.
- Versiones de llama.cpp: la ejecución depende de un build con soporte para esta familia de modelos; versiones antiguas pueden no cargar correctamente el archivo.
- Cache KV cuantizada (`q4_0`): puede introducir pérdida de calidad si se usa en contextos muy largos; la model card no documenta evaluación al respecto.
- Funcionalidades no documentadas: no se detalla soporte de tool calling, agentes ni multimodalidad, por lo que no deben asumirse en producción.

## Enlaces

- [Hugging Face: Xall-AI/XaLLbi-IoN-GGUF](https://huggingface.co/Xall-AI/XaLLbi-IoN-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Variante: OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [Cuantización: Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF](https://huggingface.co/Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF)
- [Ecosistema Tavi (Aperfold)](https://aperfold.vercel.app/#ecosystem)
- Repositorio referenciado en la model card del autor original: Aperfold/Dabl-1-GGUF (ruta indicada en el ejemplo `hf download`)
