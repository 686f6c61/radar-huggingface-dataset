# Veirded/Veir-0.1-2.5M-Base

## Resumen

Veir-0.1-2.5M-Base es un modelo de lenguaje de tipo decoder-only denso con 2.509.504 parametros, desarrollado por Veirded como nivel base de su familia Veir-0.1. Se trata de un modelo preentrenado desde cero con objetivo de prediccion del siguiente token (next-token prediction) sobre texto plano en ingles (web y Wikipedia), entrenado en Apple Silicon con el framework MLX. Su arquitectura emplea pre-RMSNorm, RoPE, FFN con GELU y embeddings atados, con 6 capas, anchura oculta de 192, 3 cabezas de atencion y una ventana de contexto de 2.048 tokens (aunque fue entrenado con ventanas de 256).

No es un modelo de chat ni ajustado a instrucciones: solo continua texto y no responde preguntas ni sigue instrucciones. Su relevancia es experimental y educativa: sirve como punto de partida para fine-tuning (SFT) y para experimentos de modelado de lenguaje a pequena escala, con una licencia MIT permisiva y un proceso de entrenamiento completamente transparente (~13 tokens por parametro, 2 epocas, perdida de validacion de 3.5454).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (pre-RMSNorm, RoPE, FFN con GELU, embeddings atados) |
| Parametros totales | 2.509.504 (~2,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenado con ventanas de 256) |
| Tipos de cuantizacion | no disponible (pesos en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only denso con 6 capas, anchura oculta de 192, 3 cabezas de atencion de 64 dimensiones cada una con atencion causal completa, y anchura de feed-forward de 528. Usa pre-RMSNorm, codificacion posicional rotatoria (RoPE) entrenada a 256 tokens pero con soporte hasta 2.048, y embeddings atados. Incluye un adaptador de modo con 4 codigos de modo aprendidos (64-d) y un adaptador de bajo rango (rank 32), entrenado con `mode_id=1`. El vocabulario es un BPE a nivel de byte de 2.048 tokens, entrenado sobre una muestra del mismo texto de preentrenamiento (3.860 documentos, 12,0M caracteres).

El preentrenamiento utilizo una porcion pequena y solo de texto de dos corpus publicos en ingles: `anaoly/fineweb-cleaned-20B` (80,0 MB, 26.458 documentos) y `Gwanwoo/cleaned_english_wiki` (20,0 MB, 6.645 documentos), sumando ~100 MB de texto UTF-8 crudo, lo que equivale a 33.752.232 tokens de entrenamiento y 347.254 de validacion (split hash del 1%, un `<|endoftext|>` por documento). Los documentos se barajaron (semilla 46), deduplicaron y filtraron (>=200 caracteres, sin caracteres NUL ni de reemplazo, espacios colapsados). El entrenamiento fue de 2 epocas (32.960 pasos, 16.480 pasos/epoca), con batch de 8 secuencias x 256 tokens = 2.048 tokens/paso, optimizador AdamW (beta1=0,9, beta2=0,95, weight decay 0,05), warmup lineal de 500 pasos hasta 6e-4 y decaimiento coseno hasta 6e-5, precision FP32 en pesos maestros y BF16 en computo, con clipping de gradiente a 1,0. Se ejecuto en un Apple M2 MacBook Air (8 GB de memoria unificada) con MLX y GPU Metal. La perdida de validacion paso de 3,6835 en la epoca 1 a 3,5454 en la epoca 2, con perdida final de entrenamiento de 3,39 en el paso 32.960.

## Capacidades

- Generacion de texto por continuacion (next-token prediction): el modelo completa o continua un prompt, no responde preguntas.
- Modelo base sin ajuste a instrucciones: no sigue instrucciones, no mantiene conversaciones y no responde preguntas.
- Vocabulario con tokens especiales reservados para etapas posteriores de SFT: `<|pad|>`, `<|endoftext|>`, `<|user|>`, `<|assistant|>`, `<|instruction|>`, etiquetas think (`<|thinking|>` y `<|/thinking|>`), `<|tool_call|>` y `<|tool_result|>`. Solo el flujo de texto plano y `<|endoftext|>` se vieron durante el preentrenamiento.
- Adaptador de modo con 4 codigos aprendidos y adaptador de bajo rango (rank 32), entrenado con `mode_id=1`.
- Capacidades multilingues: no disponible; solo ingles.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en este modelo base (los tokens existen pero no fueron entrenados).

## Casos de uso

- Punto de partida para fine-tuning (SFT): el modelo esta disenado explicitamente como base para ajuste supervisado; un desarrollador puede partir de estos pesos y entrenar con datos de instrucciones para obtener un modelo de chat pequeno.
- Experimentos de modelado de lenguaje a pequena escala: con 2,5M de parametros y un proceso de entrenamiento documentado, es adecuado para ensenar o investigar el ciclo completo de preentrenamiento (tokenizacion, bucle de entrenamiento, evaluacion de perdida).
- Pruebas de tokenizacion BPE a nivel de byte: el tokenizador de 2.048 tokens entrenado sobre el mismo corpus permite estudiar el comportamiento de tokenizacion en textos en ingles.
- Prototipado de arquitecturas con adaptadores de modo: el adaptador de modo (4 codigos de 64-d + adaptador de bajo rango rank 32) sirve para experimentar con condicionamiento por modo en modelos pequenos.
- Generacion de continuaciones de texto en entornos macOS/Apple Silicon: el modelo se ejecuta localmente con MLX en un MacBook Air de 8 GB, lo que permite demos y pruebas sin GPU dedicada.
- Investigacion sobre escalado y eficiencia de datos: con ~13 tokens por parametro y perdida de validacion documentada, es un caso de estudio reproducible para analizar relaciones entre datos, parametros y perdida.
- Base para explorar el uso de tokens especiales reservados (roles de chat, etiquetas think, tool calling) en etapas posteriores de SFT, ya que el tokenizador los incluye.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son las perdidas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida de validacion (epoca 1) | 3,6835 |
| Perdida de validacion (epoca 2) | 3,5454 |
| Perdida final de entrenamiento (paso 32.960) | 3,39 |
| Tokens de entrenamiento | 33.752.232 |
| Tokens de validacion | 347.254 |
| Tokens por parametro | ~13 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,5M de parametros en BF16 los pesos ocupan aproximadamente 5 MB, por lo que cabe en cualquier GPU consumer y en memoria unificada de Apple Silicon.
- GPU recomendadas: el modelo fue entrenado y se ejecuta con MLX en Apple Silicon (Apple M2 MacBook Air, 8 GB de memoria unificada); no se especifican GPU NVIDIA.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer; el entorno de referencia es un Mac con 8 GB de memoria unificada.
- Opciones de despliegue: MLX (libreria oficial del modelo, con `generate.py` y `veir_model.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos base de ~2,5M de parametros) ni datos de benchmarks para establecer comparaciones.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat ni ajustado a instrucciones: no responde preguntas, no sigue instrucciones y no mantiene conversaciones; solo continua texto.
- Riesgo de alucinacion: no disponible como dato medido, pero al ser un modelo de 2,5M de parametros entrenado con ~33,7M de tokens, la calidad de las continuaciones es limitada y no debe usarse para tareas de precision.
- Limitaciones de contexto: la ventana es de 2.048 tokens, pero fue entrenado con ventanas de 256, por lo que el rendimiento mas alla de 256 tokens no esta validado.
- Limitaciones de idioma: solo ingles; no hay soporte multilingue.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y modificacion.
- Caveats para produccion: el modelo es experimental, con 0 descargas y 1 like en el Hub, creado y actualizado el 25 de diciembre de 2026; no hay datos de cuantizacion ni de despliegue en servidores de produccion; los tokens especiales de chat, think y tool calling existen en el tokenizador pero no fueron entrenados.
- Dependencia de plataforma: el codigo de referencia usa MLX, orientado a Apple Silicon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veirded/Veir-0.1-2.5M-Base
- Organizacion Veirded: https://huggingface.co/Veirded
- Dataset de preentrenamiento: https://huggingface.co/datasets/anaoly/fineweb-cleaned-20B
- Dataset de preentrenamiento: https://huggingface.co/datasets/Gwanwoo/cleaned_english_wiki
