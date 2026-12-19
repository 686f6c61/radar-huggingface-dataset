# underlotus/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2-oQ4e

## Resumen

`underlotus/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2-oQ4e` es una cuantización de precisión mixta en formato MLX (oQ4e) de un modelo Gemma 4 MoE de 26B con 4B de parámetros activos, previamente "descensurado" mediante la técnica Heretic v2. El modelo original es `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, sobre el que el autor `OS-Software` aplicó una ablación selectiva para eliminar los mecanismos de rechazo, y que `underlotus` ha vuelto a cuantizar con la herramienta oMLX (v0.8.6rc2) para su uso en Apple Silicon.

La relevancia de esta variante reside en tres factores: conserva la torre de visión intacta (entrada de imagen y texto), reduce el peso total a 15,15 GiB (16,27 GB), lo que permite ejecutarlo en Macs con 24 GB o más de memoria unificada, y elimina las restricciones de contenido del modelo base, lo que lo hace útil para aplicaciones que requieren respuestas sin filtros editoriales. La arquitectura subyacente es un transformer MoE con 30 capas, 128 expertos (top-8 más 1 compartido) y una ventana de contexto nativa de 256K tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), multimodal texto + imagen |
| Parámetros totales | 25,2B (25,806B en el checkpoint cuantizado) |
| Parámetros activos | 3,8B |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantización | Precisión mixta oQ4e: 4-bit affine (grupo 64), 5-bit affine, 8-bit affine y BF16; media efectiva 5,043 bits/peso |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 (Gemma 4 License) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 MoE: 30 capas, 128 expertos con enrutamiento top-8 más un experto compartido, y 25,2B de parámetros totales de los que 3,8B están activos por token. Incorpora una torre de visión de 0,57B de parámetros en BF16 que se ha preservado íntegra durante la cuantización, lo que permite entrada de imagen y texto (el modelo no tiene soporte de audio). El contexto nativo es de 256K tokens.

Sobre el modelo base de Google se aplicó primero una cuantización QAT q4_0 y después una "descensuración" Heretic v2.0.0.dev0+custom mediante transporte gaussiano: LoRA de rango 128 sobre `attn.o_proj` y `mlp.down_proj` en las capas 12 a 20, con rango 4 en la intervención. El resultado reportado es de 0/100 rechazos frente a 100/100 del modelo base, con una divergencia KL de 0,0101. La cuantización final oQ4e se calibró con `oqe_code_multilingual` (tokens adaptativos 384 × 512, 325 entradas de imatrix, cobertura de expertos del 99,95%). La distribución de bits es: 88,499% de los pesos en 4-bit affine (11,964 GiB), 2,861% en 5-bit (0,473 GiB), 6,389% en 8-bit (1,631 GiB) y 2,252% en BF16 (1,082 GiB).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Comprensión de imagen (image-text-to-text) gracias a la torre de visión preservada.
- Capacidad multilingüe, con énfasis en inglés y chino.
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos.
- Modo conversacional instruido (variante `-it`).
- Comportamiento sin rechazos (abliterated/uncensored), orientado a contenido sin filtros editoriales.
- No dispone de soporte de audio.
- No se documenta en la información disponible soporte explícito de tool calling ni de agentes multi-paso.

## Casos de uso

- Análisis de documentos extensos: con 256K tokens de contexto, el modelo puede procesar informes, contratos o libros completos en una sola pasada sin troceado, lo que simplifica pipelines de extracción y resumen.
- Procesamiento de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o formularios escaneados combinados con texto, útil en automatización de back-office.
- Investigación y redacción sin filtros editoriales: para proyectos que requieren respuestas sobre temas sensibles sin rechazos, el modelo ofrece comportamiento abliterated con divergencia KL baja (0,0101) respecto al base.
- Desarrollo local en Apple Silicon: al ocupar 15,15 GiB, cabe en Macs de 24 GB o más, lo que permite prototipado offline con MLX sin depender de la nube.
- Asistente conversacional multilingüe: soporte de inglés, chino y multilingüe para atención al usuario en entornos con mezcla de idiomas.
- Evaluación de técnicas de cuantización: la distribución mixta de bits (4/5/8/BF16) y la calibración con imatrix lo convierten en un caso de estudio para investigar el impacto de la cuantización selectiva en modelos MoE.
- Generación de código y texto técnico: aunque no se documenta tool calling, el modelo puede usarse para generación de código y documentación técnica en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de la descensuración (0/100 rechazos frente a 100/100 del base, KL 0,0101) y de la cuantización (5,043 bits/peso efectivos, 15,151 GiB de almacenamiento), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria estimada: 15,15 GiB (16,27 GB) totales en el checkpoint, de los cuales 14,09 GiB corresponden al backbone de lenguaje y 1,06 GiB a la torre de visión.
- Cabe en Apple Silicon con 24 GB de memoria unificada o más; el autor lo indica explícitamente.
- GPU recomendadas: no disponible para CUDA; el formato es MLX, orientado a Apple Silicon. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Opciones de despliegue: oMLX (`omlx serve --model ...`) y mlx-vlm (`mlx_vlm.load`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| underlotus/gemma-4-26B-A4B-...-oQ4e (este) | 25,2B totales / 3,8B activos | 256K | Texto + imagen | Apache 2.0 | MLX, Apple Silicon |
| OS-Software/gemma-4-26B-A4B-...-heretic-v2 (upstream) | 25,2B / 3,8B activos | 256K | Texto + imagen | Apache 2.0 | Formato sin cuantizar oQ4e |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized (base) | 25,2B / 3,8B activos | 256K | Texto + imagen | Apache 2.0 | Pesos base de Google |
| underlotus/gemma-4-26B-A4B-...-heretic-ara-oQ4e (variante hermana) | 25,2B / 3,8B activos | 256K | Texto + imagen | Apache 2.0 | MLX, técnica Heretic v1.2 ARA |

La diferencia principal frente al base de Google y al upstream de OS-Software es la cuantización oQ4e de precisión mixta para MLX, que reduce el peso a 15,15 GiB manteniendo la torre de visión en BF16. Frente a la variante hermana (Heretic v1.2 ARA), cambia la técnica de descensuración aplicada (Heretic v2 frente a v1.2 ARA).

## Limitaciones y advertencias

- El modelo está descensurado (abliterated): no aplica los filtros de seguridad del base de Google, lo que implica riesgo de generar contenido inapropiado o dañino sin rechazo. No es adecuado para aplicaciones de cara al público sin moderación adicional.
- La descensuración puede degradar ligeramente la calidad en tareas generales; la divergencia KL reportada es 0,0101, pero no hay benchmarks que cuantifiquen el impacto.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- La cuantización de precisión mixta introduce pérdida de precisión adicional respecto a los pesos BF16 originales, aunque la calibración con imatrix busca minimizarla.
- El formato es exclusivamente MLX: no es directamente ejecutable en CUDA, vLLM, llama.cpp ni Ollama sin conversión.
- La licencia Apache 2.0 se hereda del upstream, pero el enlace de licencia apunta a la Gemma 4 License de Google; conviene verificar las condiciones de uso comercial de Gemma 4 antes de desplegar.
- La información sobre soporte de tool calling, agentes y rendimiento en benchmarks no está disponible, por lo que no debe asumirse en producción.
- El modelo no tiene soporte de audio.

## Enlaces

- Hugging Face: https://huggingface.co/underlotus/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2-oQ4e
- Modelo base (Google): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Upstream Heretic v2 (OS-Software): https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Variante hermana (Heretic v1.2 ARA): https://huggingface.co/underlotus/gemma-4-26B-A4B-it-qat-q4_0-unquantized-heretic-ara-oQ4e
- Herramienta de cuantización oMLX: https://github.com/jundot/omlx
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
