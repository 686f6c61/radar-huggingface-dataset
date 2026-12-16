# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigación dentro de un estudio de ajuste de preferencias nativo para lenguas de bajos recursos, en concreto el javanés (`jv`), con semilla 33 y configuración de serie `s01c_language_medium`.

El objetivo del checkpoint es mejorar el rendimiento en aritmética de nivel escolar (GSM8K) en javanés sin degradar el rendimiento en inglés. Según la evaluación del autor, el modelo pasa de 0,2350 a 0,2805 de exactitud en el split javanés (+4,55 puntos) manteniendo intacta la exactitud en inglés (0,7908). Se trata, por tanto, de un experimento de alineamiento multilingüe con LoRA sobre un modelo de 2B de parámetros, no de un modelo de propósito general listo para producción.

Su relevancia radica en que documenta de forma reproducible (revisión de dataset, hiperparámetros, intervalos de confianza Wilson) cómo el ajuste de preferencias con datos escasos (325 filas) puede mover métricas en una lengua de bajos recursos. El repositorio ocupa 3,9 GB y se distribuye en formato safetensors bajo licencia MIT declarada en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tipo `qwen3_5_text`; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento del Hub no está verificado; el nombre indica base de 2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` de 3072) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; inglés evaluado como regresión |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors |
| Biblioteca | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a`, 325 filas) |
| Método de ajuste | KTO con LoRA (r=16, alpha=32, dropout=0,05, todos los módulos lineales) |
| Semilla | 33 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 orientado a texto. Sobre él se aplica un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05` y módulos objetivo que incluyen proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) además de módulos específicos del bloque (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere componentes de atención lineal o híbrida en la arquitectura base.

El entrenamiento emplea KTO (`loss_type: kto`) con `beta=0,1`, `learning_rate=5e-6`, programación coseno con `warmup_ratio=0,03`, `weight_decay=0,0`, `max_grad_norm=1,0`, `batch_size=4` efectivo (`per_device_batch_size=2`, `gradient_accumulation_steps=2`), 3 épocas y `max_length=3072`. Se activa `train_on_inputs=True`. El dataset tiene 325 filas con cobertura 0,325, lo que indica un subconjunto pequeño del corpus de pares de preferencia generado por RFT sobre GSM8K en javanés. No se documenta RLHF adicional, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en javanés e inglés, orientada a resolución de problemas aritméticos de estilo GSM8K.
- Razonamiento matemático de nivel escolar (el checkpoint se evalúa con el scorer `numeric_match_locale`).
- Capacidad multilingüe limitada: el entrenamiento se centra en `jv` y la evaluación de regresión en `en`.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.
- El ajuste es de preferencias (KTO), por lo que el modelo está optimizado para seguir preferencias del par elegido/rechazado más que para instrucciones generales.

## Casos de uso

- Investigación en alineamiento multilingüe: reproducir el estudio `s01c_language_medium` comparando checkpoints KTO frente al base en javanés e inglés, usando el ledger `docs/experiments.md`.
- Evaluación de métodos de preferencia en lenguas de bajos recursos: servir como punto de comparación para KTO frente a DPO o RLHF con datasets de menos de 500 filas.
- Generación de datos sintéticos en javanés: usar el modelo para producir soluciones aritméticas que luego se filtran con `numeric_match_locale` y se incorporan a un corpus mayor.
- Benchmarking de regresión multilingüe: medir si el ajuste en `jv` degrada el rendimiento en `en` (el autor reporta delta 0,00) y validar metodologías de evaluación con intervalos Wilson.
- Prototipado de tutores matemáticos en javanés: aunque la exactitud es baja (0,2805), el modelo puede usarse en entornos de investigación para estudiar errores típicos y diseñar mejores datos de entrenamiento.
- Estudio de calibración y preferencias: analizar cómo KTO con `beta=0,1` y 325 filas afecta a la distribución de respuestas en un modelo de 2B, como paso previo a escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, intervalos de confianza Wilson al 95 %:

| Eval | Condición | Exactitud | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7908 [0,768; 0,812] | 1319 | 0,7908 | +0,00 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | KTO nativo | 0,2805 [0,257; 0,305] | 1319 | 0,2350 | +4,55 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El nombre del checkpoint indica base de 2B; en fp16 serían aproximadamente 4 GB de pesos más overhead de activaciones, y en cuantización de 4 bits del orden de 1,5-2 GB, pero el recuento de parámetros del Hub no está verificado y no se debe inferir tamaño de pesos a partir de él.
- GPU recomendadas: no disponible. Para un modelo de esta escala, GPU consumer tipo RTX 3090/4090 serían suficientes en fp16, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí para un modelo de 2B, aunque no está confirmado en la documentación.
- Opciones de despliegue: `transformers` (biblioteca declarada). No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. No hay configuración de vLLM ni TGI documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + KTO jv) | Base 2B (no verificado) | No disponible | 0,2805 | MIT | Hugging Face, safetensors |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0,2350 | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B | No disponible | No disponible | MIT (según model card) | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como "research artifact" y remite a los informes del estudio para delimitar su alcance.
- Exactitud baja en javanés (0,2805): no es adecuado para uso en producción como resolutor matemático.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación; con exactitud del 28 % en la tarea objetivo, la probabilidad de respuestas incorrectas es alta.
- Sesgos: no se documentan análisis de sesgo ni de composición del dataset de preferencias.
- Restricciones de licencia: la model card declara MIT, pero el Hub no expone licencia en los metadatos; conviene verificar antes de uso comercial.
- Cobertura de datos reducida: 325 filas con cobertura 0,325 implican un entrenamiento parcial sobre el corpus de pares, lo que limita la generalización.
- Sin cuantizaciones publicadas: el despliegue en entornos con poca VRAM requiere generar GGUF o AWQ por cuenta propia.
- Idiomas: solo se evalúan `jv` y `en`; el comportamiento en otras lenguas es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
