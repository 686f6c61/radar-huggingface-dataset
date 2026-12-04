# SlayerLab/Slayer1B-1.12

## Resumen

Slayer1B 1.12 es un modelo de lenguaje causal de tipo decoder-only desarrollado por SlayerLab, resultado de un proceso de preentrenamiento continuado sobre Slayer1B 1.11-GQA. Su principal novedad es la extension de la ventana de contexto de 4.096 a 32.768 tokens, acompanada de un aumento de RoPE theta de 500.000 a 4.000.000. Con 948.083.731 parametros, 20 capas y atencion con query agrupada (GQA, 16 cabezas de consulta y 4 de clave/valor), se posiciona como un modelo compacto orientado a tareas de contexto largo en polaco e ingles.

El entrenamiento se completo el 3 de diciembre de 2026 tras 4.630 actualizaciones, cada una sobre 1.048.576 posiciones, lo que suma 4.854.906.880 posiciones de entrenamiento. Se ejecuto sobre ocho GPU NVIDIA B300 spot, con `torch.compile` desactivado y un optimizador Muon con tasa de aprendizaje 6e-4 y schedule WSD. La perdida de entrenamiento final reportada fue 1,7080 y la de validacion periodica 1,7269 en la actualizacion 4.600.

El modelo es relevante porque demuestra una extension de contexto de 8x sobre un modelo de menos de 1.000 millones de parametros, con resultados de recuperacion de aguja unica practicamente perfectos hasta 32k tokens. Sin embargo, la model card no declara licencia para los pesos, lo que limita su adopcion en produccion hasta que el autor la defina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con GQA (grouped-query attention), RMSNorm, SwiGLU, RoPE, QK-norm y value residual |
| Parametros totales | 948.083.731 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenado); padre 1.11-GQA entrenado a 4.096 |
| Tipos de cuantizacion | no disponible (la model card no especifica cuantizaciones publicadas) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | no disponible (el autor indica explicitamente que no se ha declarado licencia de pesos) |
| Formato de pesos | safetensors (exportacion weights-only en el archivo de checkpoints, paso 4.630); el trainer usa checkpoint PyTorch para `--init-from` |

Otros datos tecnicos: tokenizer Slayer v6 con 32.768 entradas, ID de fin de texto 0; FFN multiplier 2,667; norm-eps 1e-6; attention bias 0; logit-cap 0; z-loss 0.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 20 capas y dimension de embedding 2.048, con 16 cabezas de consulta y 4 cabezas de clave/valor (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings posicionales rotatorios (RoPE) con theta 4.000.000. Incorpora QK-norm y value residual, y usa un tokenizer propio (Slayer v6) de 32.768 entradas. El entrenamiento parte de los pesos de Slayer1B 1.11-GQA en la actualizacion 11.920 y aplica preentrenamiento continuado con un optimizador nuevo (Muon, lr 6e-4, weight decay 0,1, grad-clip 1,0, schedule WSD sin decaimiento).

El run completo abarco 4.630 actualizaciones con batch 32 y acumulacion de gradiente 4, sobre 1.048.576 posiciones por actualizacion. El fichero de entrenamiento contiene un 68,16% de tokens de fuente larga y un 31,84% de fuente corta, con un 33,89% de tokens en polaco y un 6,32% procedente de bloques de tool-call de Slayer1B 1.10. No se mencionan fases de RLHF ni DPO; el proceso es exclusivamente de preentrenamiento continuado. La innovacion principal es la extension de contexto mediante ajuste de RoPE theta y entrenamiento sobre secuencias largas, con verificacion de recuperacion tipo RULER.

## Capacidades

- Generacion de texto causal en polaco e ingles.
- Razonamiento basico y respuesta a preguntas de conocimiento general (evaluado en ARC-Challenge, OpenBookQA, BoolQ, entre otros).
- Recuperacion de informacion en contexto largo: aguja unica fiable hasta 32k tokens.
- Seguimiento de variables y recuperacion de multiples claves en contexto largo, con degradacion a partir de 16k.
- Capacidad de tool calling heredada parcialmente del preentrenamiento con bloques de tool-call (6,32% de tokens).
- Prediccion de texto y modelos de lenguaje a nivel de byte (bits per byte) en ingles y polaco.
- No se documentan capacidades de vision, audio, modo thinking explicito ni agentes multi-paso autonomos.

## Casos de uso

- Recuperacion de documentos largos: el modelo puede localizar un dato concreto (aguja unica) en contextos de hasta 32.768 tokens con 39/40 aciertos, adecuado para busqueda semantica sobre informes extensos en polaco o ingles.
- Analisis de contratos y textos legales en polaco: con 33,89% de tokens de entrenamiento en polaco y ventana de 32k, permite resumir o extraer clausulas de documentos juridicos largos.
- Generacion asistida de codigo y llamadas a herramientas: el 6,32% de tokens de tool-call sugiere utilidad en pipelines donde el modelo debe emitir llamadas estructuradas, aunque sin garantias de produccion por la falta de licencia.
- Procesamiento de historiales de conversacion extensos: la ventana de 32k permite mantener contexto de multiples turnos en atencion al cliente en ingles o polaco.
- Tareas de seguimiento de variables en contextos largos: util para extraer y actualizar estados a lo largo de documentos, con rendimiento decreciente a partir de 16k (17/40 a 16k, 2/40 a 32k).
- Investigacion academica sobre extension de contexto: al ser un modelo pequeno (948M) con receta y codigo de entrenamiento publicados, sirve como banco de pruebas reproducible para estudiar degradacion de contexto largo.
- Clasificacion y etiquetado de texto a nivel de token/byte: los resultados de bits per byte permiten usarlo como modelo base para tareas de modelado de lenguaje en dominios polacos.

## Benchmarks y rendimiento

Panel de benchmarks 0-shot (porcentaje), comparando 1.11 GQA (padre) con 1.12 en la actualizacion 4.630:

| Tarea | Metrica | 1.11 GQA | 1.12 |
|---|---|---:|---:|
| ARC-Challenge | acc_norm | 31,9 | 32,8 |
| HellaSwag | acc_norm | 50,9 | 49,0 |
| PIQA | acc_norm | 69,1 | 68,7 |
| WinoGrande | acc | 55,1 | 55,5 |
| OpenBookQA | acc_norm | 34,2 | 33,8 |
| BoolQ | acc | 62,9 | 62,5 |
| HellaSwag-PL | acc_norm | 47,0 | 45,9 |
| Belebele-PL | acc | 25,1 | 23,9 |
| MMLU-PL | acc | 23,6 | 24,3 |

Bits per byte en contexto corto (menor es mejor; 300 documentos retenidos por conjunto):

| Conjunto | 1.11 GQA | 1.12 |
|---|---:|---:|
| Comprension lectora, ingles | 0,884 | 0,898 |
| Comprension lectora, polaco | 0,824 | 0,837 |
| Web en polaco | 0,774 | 0,796 |
| Problemas matematicos verbales | 0,854 | 0,867 |

Recuperacion en contexto largo (RULER-style, exact match; 40 items por celda, 20 en polaco y 20 en ingles):

| Tarea | 1.11 GQA, 4k | 1.12, 4k | 1.12, 8k | 1.12, 16k | 1.12, 32k |
|---|---:|---:|---:|---:|---:|
| Una clave (aguja unica) | 39/40 | 40/40 | 40/40 | 40/40 | 39/40 |
| Varias claves | 33/40 | 39/40 | 37/40 | 32/40 | 15/40 |
| Seguimiento de variables | 8/40 | 15/40 | 16/40 | 17/40 | 2/40 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 948M parametros, en FP16 se requieren aproximadamente 1,9 GB de pesos mas memoria para KV cache; en cuantizacion de 8 bits, alrededor de 1 GB; en 4 bits, aproximadamente 0,5 GB. La KV cache a 32k tokens con 4 cabezas KV y 20 capas es moderada pero no despreciable.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) puede alojar el modelo en FP16 o cuantizado. Para entrenamiento o fine-tuning se usaron ocho NVIDIA B300.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB y superiores, incluso en FP16.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son viables dado el tamano, aunque la model card no publica pesos en GGUF y la licencia no esta declarada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Slayer1B 1.12 | 948M | 32.768 | no disponible | pesos safetensors en archivo de checkpoints |
| Slayer1B 1.11-GQA (padre) | 948M | 4.096 | no disponible | pesos safetensors publicos |
| Alternativas de ~1B (p. ej. modelos tipo Llama/Qwen de 1B) | ~1B | variable | varian por modelo | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada; la unica comparacion publicada es contra el padre 1.11-GQA.

## Limitaciones y advertencias

- Licencia no declarada: el autor indica explicitamente que no se ha declarado licencia de pesos, lo que impide el uso comercial sin autorizacion.
- Degradacion en contexto largo: la recuperacion de multiples claves cae de 39/40 a 4k hasta 15/40 a 32k, y el seguimiento de variables se desploma a 2/40 a 32k; no es fiable para tareas multi-hecho en ventanas muy largas.
- Rendimiento corto ligeramente peor: los bits per byte empeoran tras la extension de contexto en todos los conjuntos evaluados.
- Benchmarks de conocimiento limitados: MMLU-PL 24,3 y Belebele-PL 23,9 indican conocimiento y comprension limitados, coherentes con un modelo de menos de 1.000 millones de parametros.
- Sin intervalos de confianza: las diferencias pequenas entre 1.11 y 1.12 deben leerse como ruido estadistico.
- Riesgo de alusionacion: no se documentan evaluaciones de factualidad ni mitigaciones; el modelo es de preentrenamiento puro sin RLHF.
- Idiomas limitados a polaco e ingles; no se garantiza comportamiento en castellano.
- Solo se publica la model card en el repositorio principal; los pesos estan en un archivo de checkpoints separado y el formato de entrenamiento no es safetensors directamente.
- Sin datos sobre sesgos, toxicidad ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.12
- Archivo de checkpoints: https://huggingface.co/SlayerLab/Slayer1B-1.12-checkpoints
- Exportacion en el paso 4.630: https://huggingface.co/SlayerLab/Slayer1B-1.12-checkpoints/tree/main/step-04630
- Modelo padre 1.11-GQA: https://huggingface.co/SlayerLab/Slayer1B-1.11-GQA-checkpoints
- Actualizacion 11.920 del padre: https://huggingface.co/SlayerLab/Slayer1B-1.11-GQA-checkpoints/tree/37ae526f141c319f6c730bcde80798308ff71501/step-11920
- Dataset de entrenamiento 32k: https://huggingface.co/datasets/SlayerLab/Slayer1B-1.12-32k-data
- Curva y metricas en Fabryka Track: https://track.fabryka.ai/run/5e94bede-8a87-5e64-bb8d-0d019370939e
- Codigo del trainer r24.3: https://huggingface.co/SlayerLab/Slayer1B-1.10/blob/66484bd845ec8a95f1c9735c14e6341248c06768/code/train_gpt_ref_r24_3.py
