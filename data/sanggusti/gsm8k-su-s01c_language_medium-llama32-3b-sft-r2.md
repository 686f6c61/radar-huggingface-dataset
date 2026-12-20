# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como parte de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`). El modelo está especializado en razonamiento aritmético en lengua sundanés (`su`), un idioma de bajos recursos, y se entrena sobre el conjunto `sanggusti/gsm8k-su-rft` (390 filas), una adaptación al sundanés del benchmark GSM8K.

El problema que aborda es la brecha de rendimiento de los modelos multilingües en tareas matemáticas para idiomas con pocos datos: en lugar de preentrenar desde cero, se parte de un modelo instructivo de 3.000 millones de parámetros y se aplica SFT con LoRA (r=16, alpha=32, todos los módulos lineales) durante 3 épocas. La relevancia actual es metodológica: documenta de forma reproducible un pipeline de ajuste de bajo coste para un idioma de bajos recursos, con hiperparámetros, revisión exacta del dataset y evaluación con intervalos de confianza de Wilson.

Es un artefacto de investigación, no un modelo de producción: la model card lo declara explícitamente y no incluye referencia base en la matriz de evaluación. El repo ocupa 6,5 GB y acumula 130 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajustado con adaptadores LoRA |
| Parametros totales | No disponible (el recuento de parámetros del Hub aparece sin verificar y no debe inferirse de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Sundanés (`su`) como idioma de entrenamiento; el modelo base Llama 3.2 3B Instruct soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | MIT (según la model card; el modelo base tiene su propia licencia Llama 3.2 Community License) |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención causal estándar y RoPE. Sobre él se aplica un ajuste fino supervisado (SFT) con LoRA de rango 16 y alpha 32, dropout 0,05, sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, weight decay 0,0, max_grad_norm 1,0 y `train_on_inputs=True`. La semilla es 22.

Los datos provienen de `sanggusti/gsm8k-su-rft`, revisión `aea949aa550a4a515552406caf98c40807848b02`, con 390 filas y cobertura 0,390. La metodología se etiqueta como "RFT-SFT" (rejection fine-tuning seguido de SFT) dentro de un estudio de "native preference tuning". La evaluación se realizó con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens, sobre `sanggusti/gsm8k-su@f1708e79` con n=1319. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto conversacional en sundanés, heredada del ajuste instructivo del modelo base.
- Resolución de problemas aritméticos de nivel escolar (GSM8K) en sundanés, tarea objetivo del ajuste.
- Razonamiento paso a paso en formato de cadena de pensamiento, implícito en el formato de GSM8K.
- Capacidad multilingüe residual del modelo base Llama 3.2 3B Instruct (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la información disponible.
- No se documentan capacidades de visión, audio ni multimodales (Llama 3.2 3B Instruct es un modelo solo de texto).

## Casos de uso

- Evaluación de metodologías de ajuste para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible en estudios sobre SFT con LoRA en sundanés, gracias a la fijación exacta de revisiones de dataset y semilla.
- Investigación en razonamiento matemático multilingüe: permite medir la transferencia de capacidades aritméticas del inglés al sundanés con el scorer `numeric_match_locale` y comparar contra el modelo base.
- Generación de datos sintéticos de entrenamiento en sundanés: el modelo puede producir soluciones paso a paso de problemas aritméticos que luego se filtran y se usan para ampliar datasets de idiomas de bajos recursos.
- Prototipado de tutores educativos en sundanés: para experimentos académicos de asistencia en problemas de matemáticas de primaria, con la advertencia de que la precisión medida es del 32,22 %.
- Línea base para ablaciones de hiperparámetros: al variar rango LoRA, learning rate o épocas, este checkpoint actúa como referencia de la configuración `s01c_language_medium` con semilla 22.
- Estudio de preferencias nativas: el modelo forma parte de una matriz de experimentos sobre preference tuning, útil para analizar cómo interactúan SFT y preferencias en modelos pequeños.
- No se recomienda su uso en producción orientada a usuarios finales por su naturaleza de artefacto de investigación y su precisión limitada.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3222 [0,298; 0,348] (Wilson 95 %) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

El scorer utilizado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. La model card indica que no hay referencia base disponible porque las evaluaciones de desarrollo quedan fuera de la matriz del estudio. No se publican resultados de MMLU, HumanEval ni otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (6,5 GB) incluye adaptadores y artefactos de entrenamiento, y no debe usarse para inferir el tamaño de los pesos.
- GPU recomendadas: no disponible. Al tratarse de un ajuste sobre un modelo de la familia Llama 3.2 3B, cabría esperar que quepa en GPU de consumo, pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: la model card etiqueta `text-generation-inference` y `endpoints_compatible`, además de `transformers`. No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r2` | No disponible (base 3B) | No disponible | GSM8K-su: 0,3222 [0,298; 0,348] | MIT (model card) | Hugging Face, 130 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128k tokens (según documentación oficial de Llama 3.2) | No disponible en la matriz del estudio | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (según la serie) | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, más allá del propio checkpoint y su base.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente y remite a los informes del estudio para conocer su alcance.
- Precisión limitada: 32,22 % en GSM8K en sundanés, con intervalo de confianza del 95 % entre 0,298 y 0,348; no es adecuado para uso en producción sin validación adicional.
- Sin referencia base en la matriz de evaluación: no se puede cuantificar la mejora respecto al modelo base con los datos publicados.
- Riesgo de alucinación: inherente a un modelo de 3B ajustado con solo 390 filas de entrenamiento; el ajuste puede degradar capacidades generales del modelo base.
- Cobertura de datos reducida: 390 filas con cobertura 0,390, lo que limita la generalización a dominios distintos de GSM8K.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada; el modelo hereda los sesgos del modelo base y del corpus de entrenamiento.
- Restricciones de licencia: la model card declara MIT, pero el modelo base Llama 3.2 tiene su propia licencia comunitaria con condiciones de uso comercial y atribución; conviene verificar la compatibilidad antes de un uso comercial.
- Idiomas: el ajuste se limita al sundanés; el rendimiento en otros idiomas no está medido y puede haberse degradado respecto al base.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
