# olnnn/NemoChonk-Nano-95B-EMEANS

## Resumen

NemoChonk-Nano-95B-EMEANS es un paquete de cuantizaciones GGUF en formato E-Means del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario olnnn. Se trata de un modelo de mezcla de expertos (MoE) con 95.193.471.631 parámetros totales y 6,7B activos por token, organizado en 512 expertos con 10 activos por paso. La propuesta de esta publicación no es un modelo nuevo, sino tres recortes de peso de un solo archivo que reducen el tamaño en disco y en VRAM entre 13,5 y 20,2 GB respecto a la versión oficial de 58,02 GB.

La relevancia práctica reside en que permite ejecutar un modelo de casi 95B parámetros en GPUs de consumo o de gama profesional media, con degradación de calidad medida y documentada. El paquete exige un motor de inferencia específico, Roland (olsn-bit/roland-engine), porque los tipos de cuantización E-Means no están soportados por el llama.cpp estándar. La licencia heredada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); 28 capas MoE, 512 expertos totales, 10 activos por token |
| Parámetros totales | 95.193.471.631 (95,2B) |
| Parámetros activos | 6,7B |
| Longitud de contexto | No disponible en la información; los ejemplos de despliegue usan `-c 32768` y `-c 16384` |
| Tipos de cuantización | E-Means: EM-Q3, EM-Q2_L, MXFP4 (capas sensibles); capas de atención, densas, expertos compartidos y latentes en Q8_0; embeddings y salida en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres archivos: EM-MX8, EM-SMP, EM-Compact) |

Detalle de los tres archivos:

| Archivo | Tamaño | Mezcla de precisión | Uso recomendado |
|---|---:|---|---|
| NemoChonk-Nano-95B-EM-MX8.gguf | 44,55 GB | Top-8 capas MoE sensibles en MXFP4 nativo + 20 capas EM-Q3 | Mayor calidad, GPUs de 24-48 GB o más |
| NemoChonk-Nano-95B-EM-SMP.gguf | 41,33 GB | Las 28 capas MoE en EM-Q3 | Mejor equilibrio calidad/velocidad/tamaño (recomendado) |
| NemoChonk-Nano-95B-EM-Compact.gguf | 37,81 GB | 14 capas EM-Q3 + 14 capas EM-Q2_L | Alternativa ligera para VRAM/RAM ajustada |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de Mistral de 95,2B parámetros totales con 6,7B activos y 512 expertos de los cuales se activan 10 por token, repartidos en 28 capas MoE. Las cuantizaciones E-Means conservan en Q8_0 las capas de atención, las densas, los expertos compartidos y las capas latentes, y en Q4_0 los embeddings y la capa de salida; solo se cuantizan agresivamente las matrices de expertos. En el nivel EM-MX8, las 8 capas MoE más sensibles mantienen MXFP4 nativo y las 20 restantes bajan a EM-Q3.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicó RLHF o DPO en la información proporcionada. Tampoco se detalla si la cuantización E-Means emplea calibración con datos específicos ni el método exacto de asignación de centroides por capa. El autor documenta únicamente que la cuantización se evaluó en PyTorch con vocabulario completo de 262K y capas no MoE en BF16, frente a resultados publicados de terceros en end-to-end con KLD sobre top-64 logits.

## Capacidades

- Generación de texto conversacional: la publicación está etiquetada como `conversational` y `text-generation`, con compatibilidad con endpoints de tipo OpenAI (`/v1`).
- Razonamiento y código: las métricas de la model card incluyen perplejidad y divergencia KL sobre WikiText-2 y sobre un corpus de código, lo que indica uso habitual en tareas de texto general y programación.
- Enrutamiento de expertos funcional: la tabla comparativa reporta un "Router Match" del 93,52% (EM-MX8), 92,64% (EM-SMP) y 91,85% (EM-Compact) respecto al modelo oficial, lo que implica preservación del comportamiento de enrutamiento.
- Compatibilidad con clientes OpenAI: el servidor `llama-server` de Roland expone `http://127.0.0.1:8080/v1`.
- Despliegue en GPU y CPU: el motor incluye binarios para Windows y Linux, con soporte de AMD y NVIDIA y reserva en CPU.
- Cache automático de expertos en GPU para GPUs de 12 GB o más.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 95B en una GPU de 24 GB: usando EM-SMP con `-ngl 99 -lm none` y el cache automático de expertos, el modelo puede cargarse parcialmente en VRAM con respaldo en RAM, algo inviable con la versión oficial de 58 GB en ese hardware.
- Servicio de chat interno compatible con OpenAI: levantando `llama-server` y apuntando clientes al endpoint `/v1`, se obtiene un servidor conversacional autohospedado sin cambios en la integración.
- Procesamiento por lotes con contexto largo: los ejemplos usan `-c 32768 -fa on`, configuración adecuada para tareas de resumen, extracción de información o análisis de documentos extensos.
- Evaluación de cuantizaciones por parte de investigadores: la publicación ofrece métricas reproducibles (perplejidad, KL, Top-1, Router Match) y scripts de referencia (`llama-perplexity --kl-divergence`, `llama-bench`), por lo que sirve como banco de pruebas de métodos de cuantización de MoE.
- Sustitución de la versión oficial en entornos con disco limitado: reduce 13,5-20,2 GB de huella, lo que permite cachear varias variantes o mantener el modelo en contenedores con almacenamiento restringido.
- Generación de código asistida: las capas de expertos en Q3 con capas densas y de atención en Q8_0 preservan el comportamiento sobre corpus de código con KLD de 0,014-0,028 según el nivel elegido.
- Despliegue en Windows con AMD: el motor罗兰 publica binarios para AMD en Windows con controladores estándar, algo poco común en stacks de GGUF de MoE.

## Benchmarks y rendimiento

Evaluación end-to-end con `llama-perplexity --kl-divergence` (5×1024 WikiText-2, 3×512 Code) y `llama-bench` sobre NVIDIA A100 80GB, motor v0.6.1, frente a la versión oficial MXFP4 + BF16:

| Modelo (.gguf) | Tamaño | WT2 PPL ↓ | WT2 KLD ↓ | WT2 Top-1 ↑ | Code PPL ↓ | Code KLD ↓ | Code Top-1 ↑ | pp512 (tok/s) | pp2048 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Oficial MXFP4 + BF16 (ref.) | 58,02 GB | 6,9333 | 0,00000 | 100,00% | 5,1981 | 0,00000 | 100,00% | 1.838,8 | 1.838,3 | 87,78 |
| EM-MX8 | 44,55 GB | 7,0534 | 0,03137 | 90,84% | 5,1840 | 0,02804 | 92,55% | 1.628,9 | 1.645,6 | 91,74 |
| EM-SMP | 41,33 GB | 7,0970 | 0,03909 | 90,84% | 5,2041 | 0,03524 | 90,85% | 2.055,9 | 2.057,4 | 90,30 |
| EM-Compact | 37,81 GB | 7,2263 | 0,05052 | 89,04% | 5,3373 | 0,04275 | 92,16% | 1.545,9 | 1.558,6 | 92,69 |
| ISTA GSQ-RCO IQ3_XXS | 37,01 GB | 7,1766 | 0,05382 | 88,22% | 5,3226 | 0,04360 | 90,33% | no disponible | 1.901,5 | 98,34 |

Comparación con cuantizaciones publicadas (E-Means e ISTA evaluados en PyTorch con vocab completo y capas no MoE en BF16; Strata con resultados end-to-end KLD sobre top-64 logits):

| Modelo | Tamaño | WT2 KLD ↓ | WT2 Top-1 ↑ | Code KLD ↓ | Code Top-1 ↑ | Router Match ↑ |
|---|---:|---:|---:|---:|---:|---:|
| EM-MX8 | 44,55 GB | 0,0254 | 93,00% | 0,0140 | 96,42% | 93,52% |
| EM-SMP | 41,33 GB | 0,0342 | 92,32% | 0,0200 | 95,27% | 92,64% |
| EM-Compact | 37,81 GB | 0,0476 | 91,65% | 0,0282 | 93,71% | 91,85% |
| ISTA IQ3_XXS | 37,01 GB | 0,0488 | 90,28% | 0,0280 | 94,46% | 90,98% |
| Strata Ultra | 50,70 GB | 0,0264 | 91,89% | 0,0036 | 98,44% | no disponible |
| Strata Compact | 38,15 GB | 0,1421 | 82,13% | 0,0399 | 93,13% | no disponible |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K o similares) en la información disponible; todas las cifras anteriores son de perplejidad, divergencia KL y velocidad de inferencia.

## Requisitos de hardware

- VRAM estimada para carga completa: 44,55 GB (EM-MX8), 41,33 GB (EM-SMP) y 37,81 GB (EM-Compact), a los que hay que sumar el overhead de contexto KV; el ejemplo del autor para carga completa usa 48 GB o más.
- GPU recomendadas para carga completa: A100 80GB (donde están medidas todas las cifras de rendimiento), H100, o cualquier GPU de 48 GB o más.
- GPUs de 24-48 GB: el autor indica que EM-MX8 está pensado para GPUs de 24-48 GB o más, apoyándose en los mecanismos del motor para alojar parte de los expertos fuera de la VRAM.
- GPUs de consumo: con 12 GB o más funciona mediante el cache automático de expertos en GPU (`-ngl 99 -lm none -b 512 -ub 512 -c 16384 -fa on`), con el resto de pesos en RAM del sistema.
- Soporte de CPU: el motor罗兰 publica binarios con reserva en CPU.
- Opciones de despliegue: únicamente Roland (olsn-bit/roland-engine), etiqueta v0.6.4-emeans; no se puede usar llama.cpp estándar. El servidor es `llama-server` con API compatible con OpenAI.
- Plataformas del motor: Windows NVIDIA, Windows AMD y Linux NVIDIA con controladores estándar; Linux AMD requiere ROCm 10.2 del sistema.
- Latencia y throughput medidos en A100 80GB: prefill de 1.445 a 2.058 tok/s y decodificación de 90,3 a 92,7 tok/s según el nivel, con la referencia oficial en 87,78 tok/s de decodificación. La variante ISTA IQ3_XXS alcanza 98,34 tok/s de decodificación y 1.901,5 tok/s de prefill en pp2048.

## Comparativa con modelos similares

| Modelo | Tamaño | Arquitectura | Calidad (WT2 KLD) | Velocidad decode (A100) | Licencia | Motor |
|---|---:|---|---:|---:|---|---|
| NemoChonk-Nano-95B EM-MX8 | 44,55 GB | MoE 95B/6,7B activos | 0,03137 | 91,74 tok/s | Apache 2.0 | Roland (E-Means) |
| NemoChonk-Nano-95B EM-SMP | 41,33 GB | MoE 95B/6,7B activos | 0,03909 | 90,30 tok/s | Apache 2.0 | Roland (E-Means) |
| NemoChonk-Nano-95B EM-Compact | 37,81 GB | MoE 95B/6,7B activos | 0,05052 | 92,69 tok/s | Apache 2.0 | Roland (E-Means) |
| NemoChonk-Nano-95B oficial MXFP4+BF16 | 58,02 GB | MoE 95B/6,7B activos | 0 (referencia) | 87,78 tok/s | Apache 2.0 | llama.cpp compatible |
| ISTA GSQ-RCO IQ3_XXS | 37,01 GB | Cuantización estándar GGUF | 0,05382 | 98,34 tok/s | Apache 2.0 | llama.cpp |
| Strata Ultra | 50,70 GB | Cuantización GGUF | 0,0264 (top-64 KLD) | no disponible | no disponible | no disponible |
| Strata Compact | 38,15 GB | Cuantización GGUF | 0,1421 (top-64 KLD) | no disponible | no disponible | no disponible |

Advertencia de comparabilidad: las cifras de E-Means e ISTA provienen de una evaluación en PyTorch con vocabulario completo, mientras que las de Strata son resultados end-to-end con KLD sobre los 64 logits más probables, lo que subestima la divergencia real.

## Limitaciones y advertencias

- Requisito de motor propietario: los archivos no funcionan en llama.cpp estándar; dependen de Roland, lo que limita el despliegue en infraestructuras que solo admiten llama.cpp, vLLM, Ollama o TGI.
- Estado de desarrollo del motor: la documentación indica que el motor se actualiza con frecuencia; las cifras de rendimiento corresponden a la versión etiquetada internamente como v0.6.1 del motor, no a la última publicada.
- Pérdida de calidad medible: la cuantización introduce divergencia KL de 0,031 (EM-MX8) a 0,051 (EM-Compact) y reduce la coincidencia Top-1 respecto al modelo oficial al 89-91%, además de degradar el enrutamiento de expertos (Router Match 91,85-93,52%).
- Datos no disponibles relevantes para producción: no consta la longitud de contexto nativa del modelo base, la lista de idiomas soportados, ni resultados en benchmarks de tarea estándar, por lo que la calidad en tareas específicas (código seguro, matemáticas, seguimiento de instrucciones) no está verificada.
- Licencia: Apache 2.0 heredada del modelo base; no se especifican restricciones adicionales por parte del cuantizador, pero conviene revisar las condiciones del proyecto罗兰 (MIT) y de los pesos base Mistral.
- Riesgo de alucinación inherente a modelos de lenguaje de 95B cuantizados; la información no incluye evaluación de alucinación ni de seguridad.
- Reputación de la publicación: la ficha de Hugging Face registra 0 likes y una antigüedad de dos días, con un solo autor como cuantizador; el proyecto罗兰 es independiente del repositorio oficial de llama.cpp, lo que introduce un riesgo de mantenimiento.
- Soporte de Linux AMD dependiente de ROCm 10.2 del sistema, una versión no estándar que puede complicar el despliegue en clústeres.
- No se dispone de datos de latencia ni throughput en GPUs de consumo, donde el cache de expertos provoca transferencias constantes entre VRAM y RAM.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/olnnn/NemoChonk-Nano-95B-EMEANS
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor罗兰: https://github.com/olsn-bit/roland-engine
- Releases del motor罗兰: https://github.com/olsn-bit/roland-engine/releases/tag/v0.6.4-emeans
- Últimas releases del motor: https://github.com/olsn-bit/roland-engine/releases/latest
- llama.cpp (base del motor): https://github.com/ggml-org/llama.cpp
- Pesos EM-MX8: https://huggingface.co/olnnn/NemoChonk-Nano-95B-EMEANS/resolve/main/NemoChonk-Nano-95B-EM-MX8.gguf
- Pesos EM-SMP: https://huggingface.co/olnnn/NemoChonk-Nano-95B-EMEANS/resolve/main/NemoChonk-Nano-95B-EM-SMP.gguf
- Pesos EM-Compact: https://huggingface.co/olnnn/NemoChonk-Nano-95B-EMEANS/resolve/main/NemoChonk-Nano-95B-EM-Compact.gguf
