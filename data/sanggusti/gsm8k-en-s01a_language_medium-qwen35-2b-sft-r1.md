# sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1

## Resumen

El checkpoint `sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1` es un ajuste fino mediante LoRA y SFT (RFT-SFT) del modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" (configuración `s01a_language_medium`, semilla 11). El modelo está orientado a la resolución de problemas matemáticos de primaria del conjunto GSM8K en inglés, con un enfoque declarado de investigación sobre lenguas de bajos recursos y ajuste por preferencias.

Se trata de un checkpoint de investigación sin evaluaciones publicadas: la propia model card indica que no se ejecutaron las celdas de evaluación previstas. El repositorio ocupa 7,7 GB y se distribuye en formato safetensors bajo licencia MIT, con la arquitectura `qwen3_5_text` de la familia Qwen 3.5. Su relevancia es limitada fuera del contexto del estudio que lo origina, ya que no hay resultados de benchmarks ni comparativas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (familia Qwen 3.5), ajuste LoRA sobre modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | Inglés (`en`, según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | sanggusti/gsm8k-en-rft (revisión `5c8d0bac...`, 914 filas) |
| Metodo | RFT-SFT con LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Epocas | 3 |
| Learning rate | 2e-4, scheduler coseno, warmup 0.03 |
| Seed | 11 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5, y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, además de los módulos de proyección internos `in_proj_a`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`). El entrenamiento usa SFT con `train_on_inputs=True`, batch size 4, 3 épocas, learning rate 2e-4 con scheduler coseno y warmup del 3 %, y `max_grad_norm` de 1,0.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-en-rft` en su revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`, con 914 filas y una cobertura declarada de 0,914. No se documenta el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases adicionales de RLHF o DPO más allá del esquema RFT-SFT declarado. El autor no reporta innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información disponible.

## Capacidades

- Generación de texto en inglés, orientada a la resolución de problemas matemáticos de primaria (GSM8K).
- Razonamiento paso a paso en problemas aritméticos de varios pasos, presumiblemente entrenado con trayectorias de razonamiento del dataset RFT.
- Capacidad multilingüe: no disponible; la model card solo declara inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste se limita a SFT sobre GSM8K.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de investigación sobre ajuste por preferencias: el checkpoint sirve como punto de comparación dentro del estudio `s01a_language_medium` para medir el efecto de RFT-SFT con LoRA sobre un modelo de 2B en tareas matemáticas.
- Reproducción de experimentos de ajuste fino: al estar documentados los hiperparámetros, el dataset y la semilla, permite reproducir el entrenamiento en un entorno de investigación con GPU de consumo.
- Resolución de problemas aritméticos de primaria en inglés: el modelo está ajustado específicamente sobre GSM8K, por lo que puede usarse como baseline en pipelines de evaluación de razonamiento matemático en inglés.
- Generación de trayectorias de razonamiento para destilación: las salidas del modelo pueden servir como datos sintéticos para entrenar modelos más pequeños en tareas aritméticas.
- Estudio de olvido catastrófico: al ser un ajuste LoRA sobre un modelo base generalista, permite analizar cuánto se degradan capacidades generales tras el SFT en un dominio concreto.
- Prototipado de asistentes educativos en inglés: con las debidas advertencias por la falta de evaluación, podría emplearse en demos de resolución guiada de problemas matemáticos escolares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint está sin evaluar ("Unevaluated: matrix cells planned but never run").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros del repositorio no está verificado y el tamaño del repo (7,7 GB) incluye pesos y posibles artefactos de entrenamiento, por lo que no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinada; el modelo base es de 2B parámetros, lo que en principio sugeriría viabilidad en GPU de consumo, pero no hay datos verificados en la información proporcionada.
- Opciones de despliegue: el repo declara `transformers` como librería; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1 | No disponible | No disponible | Sin evaluar | MIT | Hugging Face (283 descargas) |
| Qwen/Qwen3.5-2B (modelo base) | 2B (según nombre) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio s01a_language_medium | No disponible | No disponible | Sin evaluar | MIT (según la card) | No disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint sin evaluar: no existen resultados de benchmarks que respalden su rendimiento, ni siquiera en GSM8K.
- Sesgos conocidos: no documentados, pero al entrenarse solo con datos en inglés de GSM8K, el modelo puede degradar su comportamiento en otros idiomas y dominios.
- Riesgo de alucinación: no cuantificado; en tareas matemáticas fuera de la distribución de GSM8K el riesgo es alto por el ajuste estrecho.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial, aunque el modelo base Qwen tiene su propia licencia que debe verificarse por separado.
- Caveat para producción: es un artefacto de investigación con 283 descargas y sin evaluaciones; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- El tamaño del repositorio (7,7 GB) no debe interpretarse como indicador del tamaño del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01a_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
