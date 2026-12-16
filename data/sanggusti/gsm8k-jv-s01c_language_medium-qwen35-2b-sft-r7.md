# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino (SFT mediante LoRA) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como artefacto de investigación dentro de un estudio de ajuste por preferencias nativas en lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmético en jv (javanés) sobre el conjunto de datos GSM8K traducido, manteniendo al mismo tiempo el rendimiento en inglés como control de olvido catastrófico.

El modelo se entrenó con 395 filas del dataset `sanggusti/gsm8k-jv-rft` durante 3 épocas con LoRA (r=16, alpha=32, todos los módulos lineales) y semilla 77. Es, por tanto, una variante experimental de nicho: no es un modelo base nuevo, sino un adaptador fusionado o un checkpoint de transformers que hereda la arquitectura y el tokenizador de Qwen3.5-2B.

Su relevancia es metodológica más que de producto: sirve para evaluar si el ajuste fino selectivo en una lengua de bajos recursos produce ganancias medibles en tareas de razonamiento matemático sin degradar de forma apreciable el idioma dominante del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only, tag `qwen3_5_text`); detalles internos no disponibles |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; no debe inferirse del tamaño del repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Javanés (jv) como idioma de entrenamiento declarado; inglés (en) evaluado como referencia; resto no disponible |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 con módulos de atención y MLP estándar (los `target_modules` del LoRA incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, lo que sugiere componentes recurrentes o híbridos en la arquitectura base, aunque no se detalla su naturaleza).

El ajuste se realizó con LoRA de rango 16 y alpha 32, dropout 0.05, sobre todos los módulos lineales, con `learning_rate` 2e-4, scheduler coseno con 0.5 ciclos, warmup del 3 %, `batch_size` 4, 3 épocas, `weight_decay` 0 y `max_grad_norm` 1.0. Se entrenó sobre 395 filas de `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`, cobertura 0.395). La metodología declarada es RFT-SFT (rejection fine-tuning seguido de supervisión fina), dentro de un estudio denominado `s01c_language_medium` con semilla 77. No se documenta RLHF, DPO ni datos adicionales de alineación.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas verbales de matemáticas de primaria).
- Resolución de problemas matemáticos en javanés, con mejoras medidas sobre el modelo base en esa lengua.
- Mantenimiento del razonamiento matemático en inglés (con una ligera regresión respecto al base).
- Soporte de generación con `temperature=0.0` y hasta 2048 tokens de salida en la evaluación reportada.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 77, hiperparámetros documentados) para estudios que midan el efecto de RFT-SFT sobre el rendimiento matemático en javanés frente al modelo base.
- Evaluación de olvido catastrófico: el par de métricas en inglés (0.7908 base frente a 0.7786 ajustado) permite cuantificar el coste de especializar un modelo en otro idioma, útil en experimentos de regularización multilingüe.
- Generación de problemas matemáticos escolares en javanés: el modelo puede usarse para producir o resolver ejercicios de aritmética en ese idioma en entornos educativos locales, siempre que se acepte la precisión moderada (~29 % en GSM8K-jv).
- Línea base para comparativas de adaptadores LoRA: al estar documentados rango, módulos objetivo y datos, resulta adecuado como referencia en experimentos que varíen el rango o el conjunto de módulos.
- Prototipado de asistentes educativos en javanés: integrable vía `transformers` para probar flujos de pregunta-respuesta matemática antes de invertir en un modelo mayor o en más datos.
- Análisis de sensibilidad a la re-instantiation de datos: la evaluación sobre `gsm8k-jv-pro1` (0.2707 frente a 0.2085 base) permite estudiar la robustez del ajuste cuando cambia la fuente de evaluación.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 en todos los casos.

| Eval | Condición | Accuracy | Base | Delta (pp) |
|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0.7786 [0.755, 0.800] | 0.7908 | -1.21 |
| jv | Nativo (idioma de entrenamiento y evaluación coinciden) | 0.2949 [0.271, 0.320] | 0.2350 | +5.99 |
| jv (pro1) | Nativo sobre la re-instantiation pro1 | 0.2707 [0.247, 0.295] | 0.2085 | +6.22 |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros no está verificado y el tamaño del repo (3.9 GB) no debe usarse para inferirla.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT) | No disponible | No disponible | 0.2949 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0.2350 | No disponible en esta ficha | Hugging Face |
| Otros modelos de razonamiento en javanés | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al modelo base, que mejora en +5.99 puntos en javanés a costa de -1.21 puntos en inglés.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a informes del estudio para conocer su alcance.
- Precisión baja en la tarea objetivo: ~29 % en GSM8K-jv, insuficiente para uso en producción sin verificación humana.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado; en tareas matemáticas la precisión medida sugiere errores frecuentes de cálculo y de interpretación del enunciado.
- Limitaciones de idioma: solo se declara javanés como idioma de entrenamiento; el resto de capacidades multilingües no está documentado.
- Restricciones de licencia: MIT según la model card, pero la licencia del modelo base Qwen3.5-2B debe verificarse por separado antes de uso comercial.
- Caveat de producción: el entrenamiento usó solo 395 filas y 3 épocas, por lo que el ajuste puede ser inestable fuera de la distribución de GSM8K-jv; la evaluación sobre `pro1` muestra una caída de ~2.4 puntos respecto a la evaluación nativa.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
