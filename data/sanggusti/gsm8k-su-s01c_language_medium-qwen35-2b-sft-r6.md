# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino mediante LoRA de tipo RFT-SFT (rejection sampling fine-tuning con supervisión) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti el 9 de diciembre de 2026. Forma parte de un estudio de investigación denominado *native-preference-tuning* (configuración de serie `s01c_language_medium`), cuyo objetivo es evaluar cómo se comporta el ajuste fino cuando el idioma de entrenamiento es una lengua de bajos recursos, en este caso el sundanés (`su`).

El modelo aborda un problema concreto y acotado: mejorar la precisión aritmética de razonamiento numérico (estilo GSM8K) en sundanés sin degradar gravemente la capacidad en inglés. Sobre el split de evaluación nativo, el checkpoint pasa de un 0,2441 de precisión del modelo base a un 0,2714 (+2,73 puntos), a costa de una caída de 1,74 puntos en inglés (de 0,7908 a 0,7733).

Se trata de un artefacto de investigación con 154 descargas y sin valoraciones de la comunidad, entrenado sobre únicamente 390 filas del dataset `sanggusti/gsm8k-su-rft`, con semilla 66, 3 épocas y adaptadores LoRA de rango 16. Su relevancia radica en documentar empíricamente el *olvido catastrófico* y la transferencia lingüística en un modelo pequeño, más que en ofrecer un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tipo `qwen3_5_text`), con adaptadores LoRA fusionados en el checkpoint (módulos lineales: q/k/v/o_proj, gate/up/down_proj, in_proj_qkv, in_proj_a, in_proj_b, in_proj_z, out_proj) |
| Parametros totales | No disponible. El tag indica "2B" en el nombre del modelo base, pero el recuento de parámetros del checkpoint no está verificado |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanés (`su`, idioma de entrenamiento) e inglés (evaluado como control de olvido) |
| Licencia | MIT |
| Formato de pesos | Safetensors (biblioteca `transformers`, pipeline `text-generation`; tamaño del repositorio 3,9 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-2B mediante LoRA (r=16, alpha=32, dropout=0,05) aplicado a todos los módulos lineales de Qwen3.5. El entrenamiento usó la técnica RFT-SFT (rejection sampling fine-tuning con supervisión) sobre 390 filas de `sanggusti/gsm8k-su-rft` (revisión `aea949aa`), que cubren un 0,390 del dataset. Hiperparámetros: batch size 4, tasa de aprendizaje 2e-4, planificador coseno con 0,5 ciclos, warmup ratio 0,03, 3 épocas, grad clipping en 1,0, decay de pesos nulo y `train_on_inputs=True`.

La innovación metodológica no reside en la arquitectura, sino en el protocolo experimental: se evalúa el mismo checkpoint en tres condiciones (inglés como regresión, sundanés nativo y sundanés sobre una re-instanciación llamada `pro1`) con intervalos de confianza Wilson al 95% y una métrica `numeric_match_locale` a temperatura 0,0 y máximo de 2048 tokens. El nombre `s01c_language_medium` corresponde al eje experimental en que el idioma del conjunto de entrenamiento se mantiene en un idioma de bajos recursos de forma consistente. No se documentan datos de RLHF, DPO ni preentrenamiento propio.

## Capacidades

- Generación de texto conversacional (tag `conversational`) en tareas de razonamiento matemático de tipo GSM8K.
- Resolución de problemas aritméticos de varios pasos en sundanés, con cadena de razonamiento, siempre que el formato de prompt se ajuste al usado en entrenamiento.
- Evaluación de recuperación numérica con la métrica `numeric_match_locale` sobre respuestas finales.
- Mantenimiento parcial de capacidades en inglés, aunque con pérdida medible de 1,74 puntos.
- Compatibilidad con el ecosistema `transformers` y con endpoints compatibles mediante la librería `transformers` (tag `endpoints_compatible`).
- Capacidad de ser reutilizado como base para más ajuste fino LoRA dado que los adaptadores están incluidos en el checkpoint.
- No se documentan capacidades de visión, audio, tool calling, agentes, ni modo de razonamiento extendido; su presencia no puede confirmarse ni descartarse con la información disponible.

## Casos de uso

- Investigación sobre olvido catastrófico y transferencia interlingüística: el modelo está pensado para replicar el experimento de ajuste fino en un idioma de bajos recursos y medir el compromiso entre precisión nativa e inglés, usando los tres splits de evaluación publicados.
- Evaluación de técnicas de ajuste LoRA en modelos de ~2B parámetros: al documentarse todos los hiperparámetros (rango, alpha, módulos, épocas, semilla), sirve de referencia reproducible para comparar configuraciones de ajuste.
- Benchmarking de aritmética en sundanés: los splits `gsm8k-su` y `gsm8k-su-pro1` permiten construir un punto de referencia numérico con intervalos de confianza Wilson.
- Generación de conjuntos sintéticos de problemas matemáticos en sundanés a partir de plantillas, con control de temperatura 0,0 para respuestas deterministas.
- Estudio de re-instanciación de conjuntos de evaluación (`pro1`): la condición `su (pro1)` muestra una ganancia de +4,62 puntos, por lo que este checkpoint ayuda a analizar la sensibilidad del ajuste a la forma del conjunto de evaluación.
- Auditoría de licencia y trazabilidad en un contexto educativo: al ser MIT y estar completamente documentada la ascendencia (serie, pines de datasets, exportaciones de evaluación y libro de experimentos), puede incluirse en entornos docentes de IA sin restricciones de uso comercial.

## Benchmarks y rendimiento

El autor publica evaluaciones propias con el scorer `numeric_match_locale` (temperatura 0,0, máximo 2048 tokens), intervalos Wilson al 95%, n=1319 en todos los casos y delta en puntos de precisión respecto del modelo base fijado:

| Eval | Condición | Precisión | Intervalo Wilson 95% | Base | Delta | Dataset de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7733 | [0,750, 0,795] | 0,7908 | −1,74 | `sanggusti/gsm8k-en@675872dd` |
| su | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2714 | [0,248, 0,296] | 0,2441 | +2,73 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo sobre la re-instanciación pro1 | 0,2563 | [0,233, 0,280] | 0,2100 | +4,62 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K convencional) en la información disponible. Los intervalos de confianza se solapan parcialmente entre sí y con la referencia, por lo que las diferencias deben interpretarse como indicativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base se etiqueta como Qwen/Qwen3.5-2B, pero el tamaño de pesos del checkpoint no está verificado (el repositorio ocupa 3,9 GB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; con una etiqueta "2B" del nombre sería plausible en GPU con 8-12 GB de VRAM en precisión reducida, pero no se han verificado pesos ni cuantizaciones.
- Opciones de despliegue: `transformers` (pipeline `text-generation`); el tag `endpoints_compatible` indica compatibilidad con endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Cuantizaciones GGUF, AWQ, GPTQ, bitsandbytes: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en `su` (nativo, según el autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6 (este) | Etiqueta 2B (no verificado) | No disponible | 0,2714 (n=1319; base 0,2441) | MIT | Hugging Face, 154 descargas |
| Qwen/Qwen3.5-2B (modelo base) | Etiqueta 2B | No disponible | 0,2441 en el mismo split | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` (otras semillas o configuraciones) | No disponible | No disponible | No disponible | MIT (según el patrón del estudio) | No disponibles en la información |

No se han encontrado en la información proporcionada modelos comparables externos de razonamiento aritmético en sundanés; el único punto de referencia documentado es el propio modelo base.

## Limitaciones y advertencias

- Precisión absoluta baja en sundanés: 0,2714 en la condición nativa y 0,2563 en la re-instanciación pro1, muy por debajo de la precisión en inglés (0,7733). No apto para aplicaciones reales de resolución de problemas matemáticos en producción.
- Olvido catastrófico medible: la precisión en inglés cae 1,74 puntos respecto del modelo base, lo que conviene considerar si el modelo se reutiliza en flujos multilingües.
- Los intervalos de confianza al 95% de las tres condiciones se solapan; las ganancias observadas no son concluyentemente distintas de cero.
- Ajuste realizado sobre solo 390 filas, con 3 épocas, sin validación documentada fuera de los splits del autor.
- Artefacto de investigación explícitamente declarado como tal en la model card ("Research artifact; see the study reports for scope"), sin garantías de uso en producción.
- Risgo de alucinación numérica propio de un modelo de 2B ajustado sobre datos limitados; no se documentan mitigaciones.
- La longitud de contexto, los parámetros activos y el tamaño real de pesos no están verificados; el recuento de parámetros no debe inferirse del nombre del modelo base.
- Licencia MIT: permite uso comercial, atribución y redistribución sin restricciones adicionales documentadas; conviene conservar el aviso de copyright.
- El único idioma de entrenamiento es el sundanés (`su`); el comportamiento en otros idiomas no está evaluado.
- No se ha encontrado documentación externa, paper ni repositorio del estudio fuera de la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (sundanés): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (re-instanciación pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
- Resultado de búsqueda web difuminado (sin relación con el modelo): https://support.google.com/drive/answer/2563044
