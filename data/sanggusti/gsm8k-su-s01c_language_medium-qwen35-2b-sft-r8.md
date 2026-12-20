# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

Este checkpoint es un ajuste fino con LoRA del modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de preference tuning nativo (configuración `s01c_language_medium`, semilla 88). El objetivo del ajuste es mejorar el rendimiento en tareas de razonamiento matemático (formato GSM8K) en el idioma `su` (sundanés), un idioma de bajos recursos, partiendo del dataset `sanggusti/gsm8k-su-rft` con 390 filas de entrenamiento.

El modelo se entrenó mediante RFT-SFT con LoRA (rango 16, alpha 32) sobre todos los módulos lineales, con 3 épocas, learning rate 2e-4 y scheduler coseno. Los resultados reportados por el autor muestran una mejora en precisión de +2,65 puntos en el idioma nativo `su` respecto al modelo base (0,2707 frente a 0,2441), a costa de una regresión de -1,44 puntos en inglés (0,7763 frente a 0,7908), lo que evidencia un compromiso entre especialización y olvido catastrófico.

Es relevante como artefacto de investigación reproducible sobre adaptación de modelos pequeños a idiomas de bajos recursos mediante SFT con LoRA, y por su licencia MIT que facilita su reutilización experimental. No obstante, su precisión absoluta en `su` (27 %) sigue siendo baja y está pensado como material de estudio, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, adaptador LoRA sobre Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `su` (sundanés) como idioma de entrenamiento; evaluación de regresión en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre el modelo base Qwen/Qwen3.5-2B, que pertenece a la familia Qwen3.5 de arquitectura transformer. El ajuste se realizó con la técnica RFT-SFT (SFT con LoRA) sobre los módulos lineales `in_proj_z`, `k_proj`, `in_proj_qkv`, `out_proj`, `o_proj`, `up_proj`, `v_proj`, `in_proj_b`, `down_proj`, `in_proj_a`, `q_proj` y `gate_proj`, con rango LoRA 16, alpha 32 y dropout 0,05.

Los hiperparámetros de entrenamiento fueron: batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, max grad norm 1,0, weight decay 0,0 y 3 épocas, con `train_on_inputs` activado. El dataset de entrenamiento es `sanggusti/gsm8k-su-rft` (revisión `aea949aa...`), con 390 filas y cobertura 0,390. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de esas cifras.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático en formato GSM8K, evaluado con el scorer `numeric_match_locale`.
- Capacidad multilingüe limitada: entrenado para `su` (sundanés) y evaluado en inglés como control de olvido.
- Soporte de ajuste fino con LoRA sobre el modelo base Qwen3.5-2B.
- Orientado a investigación en preference tuning y adaptación a idiomas de bajos recursos.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en adaptación de modelos pequeños a idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo el SFT con LoRA afecta el rendimiento en `su` frente al inglés, gracias a las métricas de regresión reportadas.
- Evaluación de olvido catastrófico: el autor incluye una evaluación de regresión en inglés (`gsm8k-en`) que permite medir el compromiso entre especialización y retención de capacidades generales, útil en estudios comparativos de técnicas de ajuste.
- Experimentos de preference tuning con RFT-SFT: la configuración de hiperparámetros documentada (LoRA r=16, alpha=32, scheduler coseno) permite replicar o variar el pipeline en nuevos idiomas o datasets.
- Prototipado de asistentes matemáticos en sundanés: para entornos experimentales donde se acepte una precisión moderada (~27 %) y se necesite un modelo de 2B parámetros con licencia MIT.
- Generación de datos sintéticos o aumentación en `su`: el modelo puede usarse para producir borradores de problemas y soluciones que luego se filtren manualmente, dado su bajo coste computacional.
- Estudio de transferencia entre idiomas: comparar el delta de precisión en `su` (+2,65) y en inglés (-1,44) para analizar cómo se distribuye la capacidad del modelo base tras el ajuste.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7763 [0,753, 0,798] | 1319 | 0,7908 | -1,44 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativo (entrenamiento y evaluación en `su`) | 0,2707 [0,247, 0,295] | 1319 | 0,2441 | +2,65 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo en la reinstanciación pro1 | 0,2638 [0,241, 0,288] | 1319 | 0,2100 | +5,38 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

Los intervalos son Wilson al 95 %. El scorer utilizado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo es compatible con `transformers` (tag `endpoints_compatible`), por lo que puede servirse con frameworks estándar de la librería; no se documentan configuraciones específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia explícito es el modelo base Qwen/Qwen3.5-2B, frente al cual el checkpoint mejora +2,65 puntos en `su` y empeora -1,44 puntos en inglés según la tabla de evaluación del autor.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como `research` y advierte que su alcance debe consultarse en los informes del estudio.
- Precisión absoluta baja en el idioma objetivo: 27,07 % en `su`, lo que limita su uso en producción sin validación adicional.
- Regresión en inglés: -1,44 puntos respecto al modelo base, indicativo de olvido parcial de capacidades generales.
- Cobertura de entrenamiento limitada: solo 390 filas del dataset `gsm8k-su-rft` (cobertura 0,390), lo que restringe la generalización.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta explícitamente, pero es esperable en un modelo de 2B ajustado con pocos datos; conviene validar las salidas numéricas.
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantías; no obstante, el carácter de investigación del artefacto desaconseja su despliegue directo en producción.
- Idiomas: solo se documenta `su` como idioma de entrenamiento y evaluación; el resto de idiomas no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
