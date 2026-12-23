# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste de preferencias nativo (serie `s01c_language_medium`). El modelo está especializado en razonamiento aritmético de tipo GSM8K en banjar (código `bjn`), una lengua de Indonesia con recursos limitados, y se entrena sobre el dataset `sanggusti/gsm8k-bjn-rft` (529 filas, revisión fijada).

El propósito es mejorar el rendimiento del modelo base en problemas matemáticos de nivel escolar planteados en banjar sin degradar en exceso su capacidad en inglés. Según la evaluación del autor, el checkpoint gana 9,63 puntos de precisión en banjar nativo respecto al base (0,4412 frente a 0,3450) con una pérdida de 2,58 puntos en inglés (0,7650 frente a 0,7908), lo que lo convierte en un caso de estudio sobre ajuste eficiente en lenguas de bajos recursos.

El modelo se distribuye como adaptador LoRA en formato safetensors, con licencia MIT, y está pensado para investigación y experimentación, no para despliegue en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, módulo de texto `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible (el recuento del repo no está verificado; no inferir del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Banjar (`bjn`); el modelo base soporta multilingüe, pero la ficha solo declara `bjn` |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen/Qwen3.5-2B) |
| Tamano del repo | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | sanggusti/gsm8k-bjn-rft (revisión 790e44303f8a5037b866f7778e9dc1cc19cb59fa, 529 filas) |
| Metodo | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, all-linear) |
| Semilla | 22 |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 orientado a texto, y aplica un ajuste fino supervisado con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales, incluyendo proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), MLP (`gate_proj`, `up_proj`, `down_proj`) y módulos de estado (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que sugiere una arquitectura híbrida con componentes de tipo SSM o atención lineal en el modelo base.

El entrenamiento se realizó durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup del 3 %, weight decay 0 y `train_on_inputs=True`. El dataset `gsm8k-bjn-rft` contiene 529 filas con cobertura 0,529, y la evaluación se hizo con el scorer `numeric_match_locale` a temperatura 0,0 y máximo 2048 tokens, con intervalos de confianza Wilson al 95 %. No se documenta RLHF ni DPO; el método declarado es RFT-SFT (rejection fine-tuning seguido de SFT).

## Capacidades

- Generación de texto y razonamiento aritmético de nivel escolar (GSM8K) en banjar.
- Resolución de problemas matemáticos paso a paso con verificación numérica por coincidencia exacta local.
- Conversación multi-turno (etiqueta `conversational` en la model card).
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B, aunque solo se evalúa banjar e inglés.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el razonamiento matemático de GSM8K implica cadenas de pasos, pero no se declara soporte de agentes.
- Modo thinking: no documentado.
- Visión y audio: no disponibles en este checkpoint (módulo de texto).

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para medir el impacto del ajuste LoRA en banjar frente al base Qwen3.5-2B, con intervalos de confianza Wilson ya calculados.
- Tutoría matemática en banjar: el modelo puede resolver problemas aritméticos de primaria planteados en banjar, útil para prototipos de asistencia educativa en comunidades donde el banjar es lengua vehicular.
- Estudio de olvido catastrófico: la evaluación en inglés (0,7650 frente a 0,7908 del base) permite analizar el compromiso entre mejora en la lengua objetivo y degradación en la lengua de entrenamiento original.
- Generación de datos sintéticos en banjar: el modelo puede producir soluciones paso a paso que sirvan para ampliar datasets de razonamiento en esta lengua.
- Benchmark de métodos de ajuste: al formar parte de una serie (`s01c_language_medium`) con configuración fija, permite comparar RFT-SFT con otras variantes del estudio bajo las mismas condiciones.
- Prototipado de asistentes conversacionales en banjar: la etiqueta `conversational` y el formato de chat permiten integrarlo en demos con `transformers` para validar calidad de respuesta antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos Wilson al 95 %:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | nativo (entrenamiento y evaluación en la misma lengua) | 0,4412 [0,415; 0,468] | 1319 | 0,3450 | +9,63 |
| bjn (pro1) | nativo sobre la reinstanciación pro1 | 0,4132 [0,387; 0,440] | 1319 | 0,3161 | +9,70 |
| en | regresión en inglés (control de olvido) | 0,7650 [0,741; 0,787] | 1319 | 0,7908 | -2,58 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros del repo no está verificado y no se debe inferir del tamaño de pesos (3,9 GB incluye el adaptador y artefactos).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; depende del tamaño real del modelo base Qwen3.5-2B, que no se detalla.
- Opciones de despliegue: `transformers` (librería declarada); el checkpoint es un adaptador LoRA que requiere cargar el base Qwen/Qwen3.5-2B. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento bjn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | No disponible | No disponible | 0,4412 (GSM8K bjn) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,3450 (GSM8K bjn) | No disponible en la ficha | Hugging Face |
| Alternativas de ajuste en lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La lengua de entrenamiento `bjn` es provisional: el autor indica que queda por debajo del umbral de 0,90 de identificación de lengua (LID) y se excluyó del pool (`pool_exclude`).
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de GSM8K; la precisión en banjar es del 44,12 %, lejos de ser fiable para uso en producción.
- Regresión en inglés de 2,58 puntos, lo que indica cierto olvido de la lengua original del base.
- Es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3.5-2B y aplicar el adaptador; no es un modelo autónomo.
- Licencia MIT permite uso comercial, pero el modelo está etiquetado como `research` y no se ha validado para producción.
- No se documentan sesgos específicos, pero hereda los del modelo base, no evaluados en esta ficha.
- El recuento de parámetros no está verificado; no se deben inferir requisitos de VRAM a partir del tamaño del repo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
