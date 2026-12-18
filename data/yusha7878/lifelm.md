# Yusha7878/LifeLM

## Resumen

LifeLM v0.2 es un modelo de lenguaje autoregresivo de pequeño tamaño (99.631.744 parámetros) desarrollado de forma independiente por Yusha Ali y entrenado desde cero en PyTorch. Se trata de un Transformer decoder-only con arquitectura convencional (RoPE, RMSNorm, SwiGLU), tokenizador byte-level BPE propio de 16.384 tokens y una ventana de contexto nativa de 2.048 tokens. El repositorio distribuye 17 checkpoints históricos de la línea de desarrollo v0.2, tanto en Safetensors de precisión original como en 68 variantes ONNX (FP32, FP16, INT8 e INT4) para inferencia en CPU y navegador con ONNX Runtime.

El proyecto nace como un ejercicio de investigación y educación para comprender el modelado del lenguaje desde primeros principios: tokenización, atención causal, entrenamiento, análisis de checkpoints, evaluación controlada e interpretabilidad mecanicista. No es un asistente ajustado por instrucciones ni un modelo de producción; su valor reside en la reproducibilidad de sus etapas de entrenamiento y en la colección de checkpoints que permite estudiar la evolución del modelo.

El checkpoint principal de inferencia es FCL03 Final (`final`), etiquetado como etapa de post-entrenamiento. La relevancia actual es limitada fuera del ámbito de investigación: el modelo no compite en benchmarks con modelos de su tamaño entrenados a gran escala, pero sí ofrece un caso de estudio completo y auditable de un Transformer entrenado íntegramente desde cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autoregresivo |
| Parámetros totales | 99.631.744 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | FP32, FP16, INT8, INT4 (variantes ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (precisión original) y ONNX (con datos externos `.onnx.data`) |

Detalles adicionales de arquitectura: 16 bloques Transformer, 10 cabezas de atención por bloque (160 en total), dimensión oculta de 640, dimensión de cabeza de 64, dimensión intermedia SwiGLU de 1.706, vocabulario de 16.384 tokens, token EOS con ID 0 (`<|endoftext|>`) y cabeza de salida sin atar (untied) y con sesgo.

## Arquitectura y entrenamiento

LifeLM v0.2 es un Transformer decoder-only estándar con atención causal multi-cabeza, codificación posicional rotatoria (RoPE), normalización RMSNorm y red feed-forward SwiGLU. El tokenizador es un byte-level BPE propio de 16.384 tokens compartido por todos los checkpoints. El objetivo de entrenamiento es la predicción autoregresiva del siguiente token, implementado en PyTorch. El proyecto evolucionó desde modelos estadísticos a nivel de carácter (v0.1: unigram, bigram, modelos de orden superior y atención causal en NumPy) hasta modelos entrenables en PyTorch con embeddings, MLP, BPE, atención multi-cabeza y un Transformer decoder-only completo (v0.2).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona experimentos de post-entrenamiento (etapas SFT, FCL-01 a FCL-04, exportaciones foundation y signed-quantity), pero no detalla sus hiperparámetros ni sus datos. Los 17 checkpoints corresponden a distintas etapas y ramas experimentales de una misma arquitectura, no a 17 diseños distintos, y no están ordenados por calidad. La verificación de identidad se realizó mediante hashes SHA-256 de identidad tensorial contra un manifiesto de evaluación congelado (17/17 superados), aunque esto no garantiza que los 17 conjuntos de pesos sean distintos entre sí.

## Capacidades

- Generación de texto autoregresiva en inglés con contexto nativo de 2.048 tokens.
- Razonamiento básico y continuación de texto, limitado por el tamaño y la ausencia de ajuste por instrucciones.
- Capacidad multilingüe: no disponible; el modelo está declarado únicamente en inglés.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.
- Inferencia en CPU y navegador mediante las variantes ONNX (FP32, FP16, INT8, INT4) con ONNX Runtime.
- Uso como artefacto de investigación para interpretabilidad mecanicista y comparación entre etapas de entrenamiento.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo, con 16 bloques y dimensión oculta de 640, es lo bastante pequeño para inspeccionar activaciones y pesos en detalle, y la colección de 17 checkpoints permite estudiar cómo evolucionan circuitos y representaciones a lo largo del entrenamiento.
- Educación en modelado del lenguaje: sirve para ilustrar de extremo a extremo el pipeline completo (tokenización BPE, atención causal, RoPE, RMSNorm, SwiGLU) con un modelo entrenado desde cero y auditable.
- Inferencia en navegador: las 68 variantes ONNX (incluidas INT8 e INT4) permiten ejecutar generación de texto en el cliente con ONNX Runtime sin servidor, útil para demos interactivas y pruebas de latencia en dispositivos sin GPU.
- Reproducibilidad de experimentos: los checkpoints históricos (pretraining, SFT, FCL-01 a FCL-04) permiten repetir comparaciones entre etapas y validar resultados de evaluación controlada.
- Prototipado de pipelines de generación de texto en CPU: con un modelo de ~100 M de parámetros y contexto de 2.048 tokens, es viable integrarlo en pruebas de infraestructura de serving (tokenización, batching, cuantización) antes de escalar a modelos mayores.
- Estudio de cuantización: la disponibilidad simultánea de FP32, FP16, INT8 e INT4 para cada checkpoint facilita medir el impacto de la reducción de precisión en perplejidad y calidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (99,6 M de parámetros × 4 bytes), ~0,2 GB en FP16, ~0,1 GB en INT8 y ~0,05 GB en INT4, sin contar activaciones ni caché KV.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 o incluso en iGPU. En entornos de servidor, A100 o H100 no aportan ventaja significativa dado el tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y navegador) es la vía documentada; PyTorch para los Safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LifeLM v0.2 | 99,6 M | 2.048 | Apache 2.0 | Hugging Face (Safetensors + ONNX) | Entrenado desde cero, sin ajuste por instrucciones, solo inglés |
| GPT-2 (124 M) | 124 M | 1.024 | MIT | Hugging Face | Referencia histórica; entrenado a gran escala, multilingüe parcial |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face | Entrenado con datos a gran escala; orientado a uso práctico |
| Pythia-70M | 70 M | 2.048 | Apache 2.0 | Hugging Face | Suite de investigación con checkpoints intermedios |

La comparación es cualitativa: no hay benchmarks publicados para LifeLM v0.2 que permitan contrastar rendimiento numérico con estas alternativas. La principal diferencia de LifeLM es su carácter de artefacto de investigación con checkpoints auditados y variantes ONNX para navegador, frente a modelos entrenados a escala mucho mayor.

## Limitaciones y advertencias

- No es un asistente ajustado por instrucciones: las salidas no deben usarse como respuestas fiables ni para información factual.
- Riesgo alto de alucinación y de texto incoherente dado el tamaño (99,6 M) y la ausencia de datos documentados sobre el corpus de entrenamiento.
- Solo inglés; no hay soporte multilingüe declarado.
- Contexto nativo limitado a 2.048 tokens.
- Sesgos conocidos: no disponibles; al no documentarse la composición del dataset, no es posible evaluar sesgos de origen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor advierte que el modelo es un artefacto de investigación y educación, no un producto de producción.
- Los 17 checkpoints no están ordenados por calidad y un checkpoint posterior no es necesariamente mejor que uno anterior; además, la verificación de identidad no garantiza que todos los conjuntos de pesos sean distintos.
- El estado de publicación indica que el informe científico, la liberación del código fuente y los enlaces al Playground están pendientes, por lo que la reproducibilidad completa aún no está disponible.
- El repositorio ocupa 19,7 GB, lo que puede ser un coste relevante para descargas y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Yusha7878/LifeLM
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
