# srmortal/SilentVision-4B

## Resumen

SilentVision-4B es una adaptacion del modelo Qwen/Qwen3-4B orientada a entornos edge de recursos extremadamente limitados, en particular la Raspberry Pi Zero 2 W (512 MiB de RAM fisica, cuatro nucleos ARM Cortex-A53 a 1,0 GHz). El autor, srmortal (Youssef Mohamed Aly), lo distribuye como un paquete de inferencia en streaming con segmentacion por capas en formato GGUF Q4_K_M, pensado para ejecutar un modelo de 4.000 millones de parametros dentro de un presupuesto de 512 MiB sin paginacion sostenida.

La propuesta tecnica no es un modelo nuevo entrenado desde cero, sino una reorganizacion del checkpoint de Qwen3-4B en 36 segmentos por capa (aproximadamente 64 MB cada uno) mas un segmento compartido de embeddings y proyeccion de salida (319 MB), con un runtime que mantiene en memoria solo la capa activa mediante mmap y transmite el vocabulario en bloques de 64 filas. El modelo es bilingue ingles-arabe, con licencia Apache 2.0 y pesos publicados en el repositorio de Hugging Face.

Su relevancia actual radica en que demuestra una via practica para superar la "barrera de capacidad" en dispositivos con menos de 1 GB de RAM: en lugar de reducir el modelo a 0,5B o 1B, mantiene la arquitectura completa de Qwen3-4B (36 capas, dimension oculta 2560, FFN 9728, 32 cabezas de atencion con 8 cabezas KV por GQA) y traslada la restriccion al runtime de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, hidden 2560, FFN 9728, 32 cabezas de atencion, 8 cabezas KV (GQA), head dim 128 |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en la politica de runtime para Raspberry Pi (`configs/pi_target.yaml`); el modelo base Qwen3-4B soporta contextos mayores, pero la configuracion edge limita a 256 |
| Tipos de cuantizacion | GGUF Q4_K_M (segmentado en `.seg` por capa); el repo tambien incluye artefactos ONNX segun los tags |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF Q4_K_M segmentado (`.seg`), ONNX, y pesos compatibles con Transformers/PyTorch para desarrollo |

## Arquitectura y entrenamiento

SilentVision-4B no introduce un entrenamiento nuevo: hereda los pesos de Qwen/Qwen3-4B y anade una capa de empaquetado y ejecucion. La arquitectura subyacente es un transformer decoder-only con 36 capas, dimension oculta de 2560, dimension FFN de 9728, 32 cabezas de atencion y 8 cabezas KV (GQA), con vocabulario original de Qwen3 de 151.936 tokens y sin remapeo de tokens. La innovacion esta en el formato de segmentacion: el checkpoint se divide en 36 archivos de capa (unos 64 MB cada uno) mas un archivo compartido `qwen3-4b.seg` de 319 MB que contiene `token_embd`, `output_norm` y `output_weight`.

El runtime de streaming, implementado en `src/ai/inference/streaming.py` con el cargador `src/ai/data/segment_loader.py`, mantiene en memoria solo un segmento de capa a la vez mediante mmap y transmite la proyeccion de vocabulario/salida en bloques de 64 filas. El motor combina GGML hibrido para generacion token a token con NumPy BLAS para el procesamiento por lotes del prompt. La politica de ejecucion para Raspberry Pi (`configs/pi_target.yaml`) fija un limite de contexto de 256 tokens, exige backend GGML nativo (`require_native_ggml: true`), un presupuesto de 512 MiB de RAM y cero paginacion sostenida. No se documentan datos de entrenamiento adicionales, procesos de RLHF/DPO ni ajustes especificos para el modelo, ya que el autor indica que la ruta es solo de inferencia, sin entrenamiento ni LoRA.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Razonamiento y respuesta a preguntas generales (el modelo base Qwen3-4B incorpora modo de pensamiento con etiquetas think, aunque la model card no detalla su comportamiento bajo el runtime edge).
- Generacion de codigo y matematicas, heredada de Qwen3-4B, con la salvedad de que la ventana de 256 tokens limita tareas de codigo extensas.
- Soporte multilingue limitado a ingles y arabe.
- Ejecucion en streaming por capas: solo una capa residente en RAM en cada momento.
- Compatibilidad con el ecosistema Transformers/PyTorch para desarrollo (no para despliegue en Pi).
- No se documenta soporte de tool calling, function calling ni vision en la informacion disponible.

## Casos de uso

- Asistente conversacional bilingue en Raspberry Pi Zero 2 W: el modelo cabe en 512 MiB de RAM con Q4_K_M y cero paginacion sostenida, lo que permite desplegar un chatbot local en ingles y arabe sin conexion a la nube.
- Traduccion y respuesta en pares ingles-arabe en dispositivos IoT: con 256 tokens de contexto, es adecuado para consultas cortas, preguntas frecuentes y respuestas de una o dos frases en kioscos o paneles interactivos.
- Automatizacion de hogar con comandos en lenguaje natural: integrado en un runtime ARM, puede interpretar ordenes breves y devolver respuestas en el idioma del usuario sin depender de servicios externos.
- Educacion y aprendizaje de idiomas en dispositivos de bajo coste: su tamano compacto y su naturaleza bilingue permiten usarlo como tutor de frases cortas en aulas con hardware restringido.
- Prototipado de asistentes en entornos aislados (air-gapped): al no requerir GPU ni conexion, es util en laboratorios, plantas industriales o entornos con requisitos de privacidad estrictos.
- Investigacion sobre inferencia en streaming y modelos segmentados: el layout `.seg` y el runtime `streaming.py` sirven como referencia reproducible para estudiar tecnicas de ejecucion de LLM en menos de 1 GB de RAM.
- Evaluacion comparativa de cuantizacion Q4_K_M en ARM: el repositorio incluye mediciones fisicas en Raspberry Pi Zero 2 W, lo que facilita reproducir experimentos de latencia y consumo de memoria.

## Benchmarks y rendimiento

La model card incluye mediciones fisicas realizadas en una Raspberry Pi Zero 2 W con Debian 12 (Bookworm) 64-bit y 415 MiB de RAM fisica util:

| Modelo / cuantizacion | Parametros | Tamano GGUF | RAM activa | RAM libre | Velocidad | Paginacion |
|---|---|---|---|---|---|---|
| SilentVision-4B Q4_K_M | 4B | 2375,95 MB | <400 MB | >252,9 MB libres | Streaming tokens/s (dependiente del contexto) | Cero paginacion sostenida |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La model card solo reporta metricas de memoria y velocidad de generacion en el dispositivo objetivo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: menos de 400 MB de RAM activa en Raspberry Pi Zero 2 W con Q4_K_M, gracias al streaming por capas; el archivo GGUF completo ocupa 2375,95 MB en disco pero no se carga entero en memoria.
- GPU recomendadas: no se documentan; el diseno esta orientado a CPU ARM. Para el modelo base Qwen3-4B en precision completa o semi, una GPU con 8-10 GB de VRAM (RTX 3060, RTX 4090, A10G, L4) es suficiente, aunque no es el escenario previsto por el autor.
- Cabe en GPU consumer: si, en el modelo base sin segmentar; el paquete segmentado esta pensado para CPU ARM.
- Opciones de despliegue: runtime propio `silentvision` (CLI) sobre ARM Linux; Transformers/PyTorch para desarrollo; el repo incluye artefactos ONNX y GGUF segmentado. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: la model card indica "streaming tokens/sec (context-dependent)" sin cifras concretas; no disponible.
- Requisito de backend: `require_native_ggml: true` en la politica de Raspberry Pi, con contexto maximo de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| SilentVision-4B | 4B | 256 tokens (runtime Pi); base Qwen3-4B con contexto mayor | Apache 2.0 | Hugging Face (srmortal/SilentVision-4B) | Streaming por capas en ARM, bilingue en/ar |
| Qwen/Qwen3-4B | 4B | Mayor que 256 (segun model card de Qwen3) | Apache 2.0 | Hugging Face | Modelo base original, sin segmentacion |
| Llama 3.2 3B | 3B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | Hugging Face / Meta | Multilingue, requiere mas RAM que el presupuesto edge |
| Gemma 2 2B | 2B | 8K | Gemma Terms of Use | Hugging Face / Google | Modelo pequeno generalista, no optimizado para streaming en 512 MiB |

La comparativa directa con Qwen3-4B es la mas relevante: SilentVision-4B es esencialmente el mismo modelo con un empaquetado y un runtime distintos. Frente a Llama 3.2 3B y Gemma 2 2B, la ventaja de SilentVision-4B es el diseno especifico para 512 MiB de RAM, mientras que su desventaja es un contexto mucho mas corto (256 tokens) y un ecosistema de despliegue mas limitado.

## Limitaciones y advertencias

- Ventana de contexto muy reducida en el runtime edge (256 tokens), lo que impide conversaciones largas, analisis de documentos o generacion de codigo extensa.
- Solo dos idiomas (ingles y arabe); no hay soporte documentado para castellano ni otros idiomas.
- El rendimiento en calidad (razonamiento, codigo, matematicas) no esta medido en la model card; solo se reportan metricas de memoria y velocidad.
- La segmentacion por capas y el streaming del vocabulario en bloques de 64 filas implican un coste de E/S y latencia que puede degradar el throughput frente a una carga completa en RAM.
- El runtime es propio (`silentvision`) y no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en pipelines estandar.
- La ruta de ejecucion es solo de inferencia; no se soporta entrenamiento, LoRA ni backend C++ en el repositorio.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al heredar los pesos de Qwen3-4B, arrastra los sesgos y limitaciones del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se presenta como un experimento academico (cita BibTeX incluida).
- El recuento de parametros y el tamano de pesos no estan verificados por el autor en la ficha de Hugging Face; el tamano del repositorio (6,8 GB) incluye artefactos ONNX y GGUF segmentado, no solo el checkpoint Q4_K_M.

## Enlaces

- Hugging Face: https://huggingface.co/srmortal/SilentVision-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del autor (referenciado en la model card): `src/ai/inference/streaming.py`, `src/ai/data/segment_loader.py`, `configs/pi_target.yaml` (rutas internas del proyecto, no se proporciona URL publica)
- Cita BibTeX (incluida en la model card): Youssef Mohamed Aly, "SilentVision: Segmented Streaming Bilingual (Arabic-English) Language Model for 512 MiB Edge ARM Architecture", 2026, Hugging Face Repository.
