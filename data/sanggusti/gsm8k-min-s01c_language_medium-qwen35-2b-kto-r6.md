# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) obtenido mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla el usuario sanggusti dentro de un estudio de "native-preference-tuning" (configuración de serie `s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el idioma `min` (minangkabau, familia de lenguas indonesias). El problema que aborda es la mejora del razonamiento aritmético en ese idioma sin degradar en exceso el rendimiento en inglés.

El entrenamiento se realizó sobre el conjunto `sanggusti/gsm8k-min-rft-pairs` (329 filas, cobertura 0,329) con 3 épocas, LoRA de rango 16 sobre todos los módulos lineales y una longitud máxima de 3072 tokens. El resultado es un adaptador investigador que mejora la precisión en `min` en +5,16 puntos porcentuales frente al base (de 0,2775 a 0,3290) a costa de una caída de -1,97 puntos en inglés (de 0,7908 a 0,7710).

Es relevante ahora porque documenta de forma reproducible el compromiso entre adaptación a lenguas de bajos recursos y olvido catastrófico en un modelo pequeño de 2B, con evaluación numérica y semillas fijas, y porque el modelo base Qwen3.5-2B es una arquitectura reciente y compacta. El repositorio ocupa 3,9 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`); ajuste fino con adaptadores LoRA sobre todas las capas lineales |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (la longitud maxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `min` (minangkabau, familia de lenguas indonesias); evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con arquitectura `qwen3_5_text`. Sobre el se aplico un ajuste fino con LoRA (rango r=16, alpha=32, dropout=0,05) sobre todos los modulos lineales, incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los modulos de atencion lineal `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`. El metodo de optimizacion por preferencias es KTO con beta=0,1 y `loss_type=kto`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0,329. Hiperparametros destacados: batch size 4 (2 por dispositivo con acumulacion 2), learning rate 5e-6, scheduler coseno con `min_lr_ratio=0,0`, `warmup_ratio=0,03`, `max_grad_norm=1,0`, `weight_decay=0,0`, 3 epocas, `max_length=3072`, `train_on_inputs=True` y semilla 66. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, con evaluacion especifica en `min` e ingles.
- Ajuste por preferencias orientado a alinear respuestas en un idioma de bajos recursos.
- Capacidad multilingue limitada: entrenado para `min`, evaluado tambien en `en`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ajuste por preferencias en lenguas de bajos recursos: usar este checkpoint como referencia reproducible para comparar KTO frente a otros metodos (DPO, PPO) sobre el mismo dataset `gsm8k-min-rft-pairs` y la misma semilla.
- Estudio del olvido catastrophico: comparar la caida de -1,97 puntos en ingles frente a la ganancia de +5,16 en `min` para calibrar el coste de adaptar modelos pequenos a un idioma minoritario.
- Tutoria matematica en minangkabau: desplegar el modelo para resolver problemas aritmeticos escolares en `min`, aprovechando su ajuste especifico sobre GSM8K traducido.
- Evaluacion de tecnicas de LoRA: el uso de LoRA sobre todos los modulos lineales (incluidos los de atencion lineal) sirve como caso practico para analizar que modulos aportan mas a la transferencia linguistica.
- Generacion de datos sinteticos en `min`: usar el modelo para producir pares de respuesta en minangkabau que alimenten futuros ciclos de ajuste o destilacion.
- Linea base para modelos Qwen3.5-2B ajustados: servir como punto de comparacion en experimentos con el mismo modelo base antes de escalar a modelos mayores.
- Pruebas de reproducibilidad de pipelines de entrenamiento: los hiperparametros y revisiones de dataset estan fijados, lo que permite replicar el entrenamiento en entornos de investigacion.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (principal), temperatura de decodificacion 0,0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,7710 [0,748; 0,793] | 1319 | 0,7908 | -1,97 |
| min | Checkpoint KTO nativo | 0,3290 [0,304; 0,355] | 1319 | 0,2775 | +5,16 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repo no esta confirmado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base es de la familia Qwen3.5-2B, pero no se aportan datos de despliegue.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6` | no disponible (base Qwen3.5-2B) | no disponible | GSM8K `min`: 0,3290; `en`: 0,7710 | MIT | Hugging Face (98 descargas) |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | GSM8K `min`: 0,2775; `en`: 0,7908 | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | MIT (segun este repo) | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope". No esta pensado para produccion sin validacion adicional.
- Regresion en ingles: pierde 1,97 puntos porcentuales de precision en GSM8K en ingles respecto al base (0,7908 -> 0,7710).
- Precision absoluta baja en `min`: 0,3290, es decir, acierta aproximadamente un tercio de los problemas evaluados.
- Cobertura de datos limitada: solo 329 filas de entrenamiento con cobertura 0,329, lo que restringe la generalizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un ajuste sobre un modelo de 2B orientado a aritmetica, cabe esperar errores de calculo, pero no hay datos especificos.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no obstante, el modelo base Qwen/Qwen3.5-2B puede tener condiciones propias que deben verificarse.
- Idiomas: solo se documenta `min` y evaluacion en `en`; el soporte en otros idiomas no esta verificado.
- Longitud de contexto: no disponible; la longitud maxima de entrenamiento fue 3072 tokens, por lo que contextos mayores no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
