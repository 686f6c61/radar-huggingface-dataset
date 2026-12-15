# solitariusai/solita-jellyfish-497m

## Resumen

Solita Jellyfish 497M es un modelo de lenguaje causal en tailandés desarrollado por SolitariusAI, publicado como checkpoint base experimental para completado de texto plano. Cuenta con 497.088.000 parámetros y una ventana de contexto de solo 128 tokens, lo que lo sitúa como un modelo pequeño y de alcance muy limitado.

El entrenamiento se realizó en JAX, Flax y Optax sobre TPU durante 500.000 pasos, acumulando 4.096 millones de tokens de preentrenamiento. Esta versión redistribuye los pesos en PyTorch con Safetensors en FP32, conservando los nombres de parámetros originales de Flax y la orientación entrada-por-salida de los kernels densos.

Su relevancia es acotada: se trata de un artefacto de investigación sin ajuste por instrucciones ni plantilla de chat, útil para estudiar dinámicas de preentrenamiento en tailandés o como base para continuar el entrenamiento. No está pensado para uso en producción sin un ajuste posterior sustancial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal, pre-norm |
| Parámetros totales | 497.088.000 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (incluyendo `<bos>`, prompt y continuación) |
| Tipos de cuantización | no disponible (pesos publicados en FP32 Safetensors) |
| Idiomas soportados | tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder causal con 20 bloques pre-norm, anchura de 1.536 y 24 cabezas de atención. La atención es causal con RoPE y anchura de cabeza de 64. La red feed-forward usa activación GELU con anchura intermedia de 4.608, la normalización es RMSNorm y los embeddings de entrada y salida están atados. El vocabulario es de 16.384 tokens con tokenizador BPE a nivel de byte.

El entrenamiento original se ejecutó en JAX, Flax y Optax sobre TPU con precisión de cómputo BF16 y parámetros en FP32. El lote global fue de 64 secuencias y 8.192 tokens objetivo por actualización, hasta completar 500.000 pasos y 4.096 millones de tokens. La pérdida de validación reportada en el split original es 1,8698. La tasa de aprendizaje final del schedule es 1e-5. El release incluye los momentos Adam de Optax (`adam_mu.safetensors`, `adam_nu.safetensors`) y un script `resume.py` que los mapea a AdamW de PyTorch por nombre de parámetro, aunque el autor advierte que la continuación en PyTorch puede divergir numéricamente del entrenamiento en TPU y que el corpus original no se distribuye.

## Capacidades

- Generación de texto en tailandés mediante completado de texto plano (causal LM).
- Decodificación por muestreo con temperatura y top-k, o decodificación greedy con temperatura 0.
- Parada por token `<eos>` o por límite de tokens.
- Reanudación del entrenamiento con estado de optimizador y contador de pasos.
- No tiene ajuste por instrucciones ni plantilla de chat.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de razonamiento explícito, visión ni audio.
- Capacidad multilingüe no disponible; solo tailandés según la model card.

## Casos de uso

- Investigación sobre dinámicas de preentrenamiento en tailandés: el checkpoint permite analizar curvas de pérdida, comportamiento de atención o efectos del schedule de learning rate con un modelo pequeño y reproducible.
- Punto de partida para ajuste fino: al incluir momentos Adam y estado del entrenador, es adecuado como base para continuar el preentrenamiento con más datos o para un ajuste supervisado posterior en tareas tailandesas concretas.
- Generación de continuaciones literarias cortas: con 128 tokens de contexto, puede usarse para completar frases o párrafos breves en tailandés en experimentos de escritura asistida controlada.
- Pruebas de tokenización BPE a nivel de byte en tailandés: el vocabulario de 16.384 tokens sirve para evaluar segmentación y cobertura en texto tailandés antes de escalar a modelos mayores.
- Benchmarking de infraestructura PyTorch en CPU o GPU: al ser un modelo de ~497M parámetros en FP32 (1,99 GB de pesos), es útil para medir latencia y throughput de inferencia en distintos entornos.
- Educación y demostraciones: por su tamaño reducido y su licencia permisiva, puede emplearse en talleres o cursos para ilustrar el ciclo completo de preentrenamiento, conversión de pesos Flax a PyTorch y reanudación de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación de 1,8698 en el split de validación del entrenamiento original.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2 GB para los pesos (1,99 GB según la model card), más overhead de activaciones y tokenizador; con contexto de 128 tokens el overhead es pequeño.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre es suficiente; el autor indica que por defecto se ejecuta en CPU y que se puede pasar `--device cuda` para usar CUDA.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida, dado el tamaño reducido.
- Opciones de despliegue: el release proporciona scripts propios (`generate.py`, `model.py`, `resume.py`) con PyTorch y `tokenizers`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no hay despliegue directo con esas herramientas.
- Latencia y throughput estimados: no disponible. El autor señala que el muestreo puede variar según hardware y versión de librerías.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo comparte categoría con otros transformers decoder pequeños de preentrenamiento monolingüe (por ejemplo, modelos base de ~500M parámetros para idiomas de bajos recursos), pero no se han aportado datos de benchmarks ni comparativas que permitan una tabla rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solita Jellyfish 497M | 497.088.000 | 128 tokens | Apache 2.0 | Hugging Face (solitariusai) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni plantilla de chat: no responde a instrucciones, solo completa texto.
- El autor advierte explícitamente de que el texto generado puede repetirse, desviarse del tema o contener errores factuales.
- Contexto muy limitado: 128 tokens en total, incluyendo `<bos>`, prompt y continuación, lo que impide tareas que requieran memoria extensa.
- Entrenamiento con solo 4.096 millones de tokens, insuficiente para un modelo competitivo en calidad de generación.
- Monolingüe en tailandés; no hay soporte declarado para otros idiomas.
- El corpus de entrenamiento no se distribuye, lo que impide reproducir exactamente el entrenamiento.
- La continuación del entrenamiento en PyTorch puede divergir numéricamente del entrenamiento original en TPU.
- El muestreo puede variar según hardware y versión de librerías, lo que afecta a la reproducibilidad.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el estado experimental del modelo desaconseja su uso en producción sin evaluación y ajuste previos.
- Riesgo de sesgos y alucinaciones no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/solitariusai/solita-jellyfish-497m
- Licencia Apache 2.0: https://huggingface.co/solitariusai/solita-jellyfish-497m/blob/main/LICENSE
