# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen
NVIDIA-Nemotron-Labs-Dory2.0-4B es un modelo de lenguaje de 4B parámetros (4.116.202.816 pesos según metadatos del Hub) desarrollado por NVIDIA y distribuido en versión original BF16. La cuantización reseñada aquí la publica Xylolabs con formato GGUF e imatrix, pensada para ejecutarse en llama.cpp con un número configurable de bucles (loops) por token. El modelo resuelve el problema de obtener razonamiento generalista con una huella de memoria reducida, escalando el cómputo de inferencia en lugar de escalar parámetros.

Su arquitectura es un lenguaje híbrido "looped" basado en Gated Delta Product (GDP) combinado con atención, entrenado con Elastic Latent Recurrence: un bloque de capas compartido se aplica repetidamente entre 1 y 4 veces por token, lo que permite ajustar calidad frente a coste computacional en tiempo de inferencia. Soporta hasta 256K tokens de contexto en BF16 y está orientado a razonamiento de propósito general en inglés.

Es relevante ahora (diciembre de 2026) porque permite ejecutar un modelo de razón con 256K de contexto en GPU de consumo, y porque Xylolabs reporta una divergencia KL media de 0,0082 frente a BF16 en Q4_K_M (2,69 GB) y 96,0 % de coincidencia top-1 con dos bucles, frente a otras cuantizaciones públicas de tamaño similar con KL 0,0174.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion (NVIDIA-Nemotron-Labs-Dory2.0-4B) |
| Parametros totales | 4B (4.116.202.816 según metadatos del Hub) |
| Parametros activos | no disponible (no es un MoE; el cómputo por token se escala con loops) |
| Longitud de contexto | Hasta 256K tokens (BF16 original); el ejemplo de despliegue usa -c 32768 |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ4_XS, IQ3_M, IQ3_XXS (40 archivos en total; IQ4_XS/Q3_K_M/IQ3_M/IQ3_XXS por debajo de 4,5 bpw) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (license_name: openmdw-1.1; tag: other) |
| Formato de pesos | GGUF (original BF16 en safetensors en el repositorio base) |

## Arquitectura y entrenamiento
El modelo original de NVIDIA es un transformer híbrido "looped" con capas GDP (Gated Delta Product) y atención, entrenado con Elastic Latent Recurrence. La innovación central es la recurrencia latente elástica: el bloque de capas compartido se aplica repetidamente al mismo token (parámetro `dory2.num_loops`, entre 1 y 4; por defecto 4, con recomendación de NVIDIA de 2). Más bucles significa más cómputo por token sin aumentar el número de parámetros almacenados.

Sobre la cuantización: Xylolabs reconstruye las versiones IQ3_XXS, IQ3_M, IQ4_XS, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0 con GPTQ e imatrix (aviso del 2026-12-24, ver BENCHMARKS.md). El repo incluye figuras de KL media y top-1 frente a BF16, calculadas sobre WikiText-2, chat y texto held-out en una H200 con el mismo número de bucles. No hay información pública sobre tokens de entrenamiento, composición del dataset ni etapas de alineación (RLHF/DPO) en el material disponible: los campos de fecha de corte de datos figuran sin rellenar en la model card original.

Calidad frente a BF16 (tabla del autor, KL media): Q8_0 (4,39 GB) 0,0010 y 98,5 % top-1; Q6_K (3,39 GB) 0,0022 / 97,7 %; Q5_K_M (3,03 GB) 0,0038 / 97,2 %; Q4_K_M (2,69 GB) 0,0082 / 96,0 %; IQ4_XS (2,40 GB) 0,0190 / 94,0 %; Q3_K_M (2,29 GB) 0,0226 / 93,3 %; IQ3_M (2,05 GB) 0,0402 / 91,0 %; IQ3_XXS (1,83 GB) 0,0754 / 88,1 % (valores a 2 bucles).

## Capacidades
- Generación de texto y razonamiento generalista en inglés, con modo de razonamiento activable mediante `--reasoning on` en llama-server.
- Recurrencia elástica: entre 1 y 4 pasadas del bloque compartido por token, ajustable en tiempo de inferencia para equilibrar calidad y coste.
- Ventana de contexto larga: hasta 256K tokens en el modelo original (32K en el ejemplo de servidor de la cuantización).
- Formato conversacional (etiqueta `conversational` en el Hub) con plantilla Jinja (`--jinja` en el ejemplo de arranque).
- Inferencia en llama.cpp; el repositorio se publica con la etiqueta `endpoints_compatible`, aunque no hay evidencia de endpoints activos en la información disponible.
- No se documentan en el material disponible capacidades de visión, audio, tool calling ni uso como agente.

## Casos de uso
- Razonamiento en local con GPU de 8 GB: la versión Q8_0 (4,39 GB) cabe en una GPU de 8 GB con contexto de 32K, lo que permite ejecutar un modelo de razonamiento con contexto largo en hardware de consumo.
- Inferencia en CPU y equipos con poca memoria: los archivos IQ4_XS (2,40 GB) e IQ3_M (2,05 GB) permiten el despliegue en máquinas con 4-6 GB de RAM o VRAM; para estos casos el autor indica que están pensados para "memory-limited setups".
- Ajuste de coste por token frente a calidad: con `dory2.num_loops=2` (recomendación de NVIDIA) se reduce el cómputo frente a 4 bucles; con 1 bucle se puede servir con la menor latencia, útil en tareas de clasificación o completado corto donde la calidad no es crítica.
- Procesamiento de documentos largos en inglés: la ventana de 256K del modelo base (limitada por el presupuesto de memoria) permite resumir, extraer información o hacer QA sobre documentos extensos sin trocear en exceso.
- Integración en un servidor local con API compatible: el ejemplo arranca `llama-server` con puerto 8080 y plantilla Jinja, lo que permite exponerlo a clientes HTTP locales o en red interna como servicio de chat.
- Evaluación de cuantizaciones y despliegues con restricciones de disco: hay 40 archivos entre Q8_0 e IQ3_XXS con KL y top-1 publicados, que permiten comparar el compromiso de tamaño frente a fidelidad antes de elegir versión en un pipeline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. El autor solo publica la fidelidad respecto al BF16.

| Cuantizacion | Tamano | KL, 1 loop | KL, 2 loops | KL, 4 loops | Top-1, 2 loops |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,39 GB | 0,0010 | 0,0010 | 0,0010 | 98,5 % |
| Q6_K | 3,39 GB | 0,0023 | 0,0022 | 0,0022 | 97,7 % |
| Q5_K_M | 3,03 GB | 0,0041 | 0,0038 | 0,0038 | 97,2 % |
| Q4_K_M | 2,69 GB | 0,0087 | 0,0082 | 0,0081 | 96,0 % |
| IQ4_XS | 2,40 GB | 0,0203 | 0,0190 | 0,0175 | 94,0 % |
| Q3_K_M | 2,29 GB | 0,0238 | 0,0226 | 0,0220 | 93,3 % |
| IQ3_M | 2,05 GB | 0,0439 | 0,0402 | 0,0374 | 91,0 % |
| IQ3_XXS | 1,83 GB | 0,0842 | 0,0754 | 0,0695 | 88,1 % |

Medidas sobre WikiText-2, chat y texto held-out en H200; KL media frente a BF16 con el mismo número de bucles. Xylolabs declara KL 0,0082 en Q4_K_M frente a 0,0174 de otras publicaciones de tamaño similar (aunque no identifica el comparador). Tras la reconstrucción con GPTQ, la KL de Q4_K_M en WikiText-2 pasó de 0,0117 a 0,0080.

## Requisitos de hardware
- VRAM: Q8_0 (4,39 GB) cabe en una GPU de 8 GB con contexto de 32K, según el autor; el modelo BF16 original de 4B exige aproximadamente 8-9 GB de VRAM solo en pesos.
- GPU recomendadas: H200 son la referencia de las mediciones del autor; el tamaño de 2-4 GB de pesos permite ejecución en todo el rango consumer que supere el presupuesto de memoria (tarjetas de 8 GB en adelante para Q8_0 con 32K).
- En GPU consumer: las cuantizaciones de 1,83-3,39 GB (IQ3_XXS a Q6_K) caben en GPU de 4-6 GB de pesos; con 32K de contexto hay que sumar el KV cache.
- Despliegue: llama.cpp exclusivamente según la información disponible. El autor advierte de que ninguna release publicada de llama.cpp ejecuta todavía este modelo: hay que compilar la PR 32766 (rama `nemotron-academia` del fork `shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`). No se documenta soporte en vLLM, TGI ni Ollama.
- Parámetros de ejecución: `--jinja --reasoning on --temp 1.0 --top-p 0.95 --top-k 0 --min-p 0 --override-kv dory2.num_loops=int:2`.
- Latencia y throughput: no disponibles en la información proporcionada; solo se indica que aumentar los bucles incrementa el cómputo por token.

## Comparativa con modelos similares
No hay alternativas concretas documentadas en la información disponible; tan solo se cita que Xylolabs obtiene KL 0,0082 en Q4_K_M frente a 0,0174 de "otras publicaciones" no identificadas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (Xylolabs) | 4B | 256K en BF16; ejemplo con 32K | OpenMDW 1.1 | GGUF en el Hub; requiere PR 32766 de llama.cpp |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4B | Hasta 256K | OpenMDW 1.1 | Safetensors en el Hub de NVIDIA; pesos BF16 |
| Alternativas de 4B en GGUF (p. ej. familias Qwen/Llama cuantizadas) | 4B | no disponible | Depende del modelo | No se documentan comparaciones en la información disponible |

## Limitaciones y advertencias
- Solo inglés: la model card indica únicamente `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: modelo de propósito general con modo de razonamiento; no hay benchmarks ni guardrails documentados que garanticen exactitud factual.
- Manejo del contexto: el modelo soporta hasta 256K tokens, pero el repositorio cuantizado se publica con 32K; el KV cache consume memoria y en modelos híbridos GDP/atención el coste a contextos muy largos no está cuantificado.
- Dependencia de herramienta no publicada: ninguna release de llama.cpp ejecuta este modelo; hay que compilar un fork concreto de una PR (32766), lo que implica fragilidad ante cambios.
- Cantidad de bucles: el valor por defecto es 4 y NVIDIA recomienda 2; usar menos reduce calidad y usar 4 multiplica el cómputo por token. Los parámetros de sampler del ejemplo (`temp 1.0`, `top-p 0.95`, `top-k 0`, `min-p 0`) son los sugeridos por el autor, no un valor universal.
- Cuantizaciones de baja precisión: IQ3_XXS, IQ3_M, IQ4_XS y Q3_K_M están por debajo de 4,5 bpw y están destinadas a entornos con memoria limitada; la KL se dispara (0,0695 en IQ3_XXS a 4 bucles) y el autor señala que IQ3_XXS perdió una respuesta del conjunto de evaluación (34/35).
- Archivos reconstruidos: el 2026-12-24 se reconstruyeron con GPTQ e imatrix ocho cuantizaciones; si se descargaron antes de esa fecha hay que volver a bajarlas.
- Licencia: OpenMDW 1.1 ("other"); las condiciones de uso comercial deben revisarse en el texto de la licencia y en NOTICE. No es una licencia permisiva estándar tipo MIT o Apache.
- Sin etiqueta `tool_calling` ni evidencia de que el formato conversacional incluya herramientas; las etiquetas de razonamiento (`think`) no se han documentado en detalle.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-labs-dory2.0-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp 32766: https://github.com/ggml-org/llama.cpp/pull/32766
- Fork con la rama de soporte: https://github.com/shan18/llama.cpp (rama `nemotron-academia`)
- Repositorio de utilidades de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Página de desarrolladores de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- arXiv: https://arxiv.org/abs/2610.12582
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
