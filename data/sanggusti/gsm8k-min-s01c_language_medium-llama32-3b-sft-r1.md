# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`gsm8k-min-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino publicado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Se trata de un adaptador LoRA entrenado con la metodología RFT-SFT (rejection sampling fine-tuning supervisado) dentro de un estudio de preference tuning nativo, con el objetivo de mejorar el rendimiento en tareas aritméticas de GSM8K en idioma minangkabau (`min`), una lengua regional de Indonesia con muy pocos recursos digitales.

El modelo se entrenó sobre 427 filas del conjunto `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con LoRA de rango 16 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), 3 épocas, learning rate 2e-4 y decodificación greedy en evaluación. La precisión reportada con el scorer `numeric_match_locale` es 0,3935 (intervalo de Wilson 95 %: [0,367, 0,420]) sobre 1319 ejemplos.

Es relevante como artefacto de investigación reproducible para el estudio de ajuste fino en lenguas de bajos recursos, no como modelo de producción. El repositorio ocupa 6,5 GB y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA |
| Parametros totales | No disponible (modelo base: Llama-3.2-3B-Instruct, 3B declarados por el nombre; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) según la model card; el modelo base soporta multilingüe, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Dataset de entrenamiento | sanggusti/gsm8k-min-rft (427 filas) |
| Tamaño del repositorio | 6,5 GB |
| Descargas / likes | 95 descargas, 0 likes |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención causal estándar. Sobre él se aplicó un ajuste fino con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales de atención y MLP (`gate_proj`, `v_proj`, `up_proj`, `q_proj`, `k_proj`, `down_proj`, `o_proj`). El entrenamiento usó batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, weight decay 0,0, max_grad_norm 1,0 y 3 épocas sobre las 427 filas del dataset `sanggusti/gsm8k-min-rft`.

La metodología declarada es RFT-SFT (rejection sampling fine-tuning), una variante de SFT en la que se filtran las trayectorias generadas por el modelo base antes de entrenar, dentro de un estudio más amplio de preference tuning nativo (serie `s01c_language_medium`, seed 11). No se proporcionan detalles sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset más allá del recuento de filas y la revisión fijada.

## Capacidades

- Generación de texto conversacional en minangkabau (`min`), heredada del ajuste sobre Llama-3.2-3B-Instruct.
- Resolución de problemas aritméticos de tipo GSM8K en minangkabau, evaluada con el scorer `numeric_match_locale`.
- Razonamiento multi-paso básico orientado a problemas matemáticos de primaria (el formato GSM8K).
- Capacidades del modelo base (tool calling, function calling, agentes, multilingüismo amplio) potencialmente preservadas, pero no verificadas en este checkpoint.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en ajuste fino de lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar metodologías RFT-SFT frente a SFT estándar o DPO en minangkabau, con hiperparámetros y revisión de dataset documentados.
- Evaluación de aritmética en minangkabau: útil para medir la precisión de modelos pequeños en problemas GSM8K traducidos a una lengua regional, usando el scorer `numeric_match_locale` y el conjunto `sanggusti/gsm8k-min@d468efb6`.
- Línea base para estudios de preference tuning: al formar parte de la serie `s01c_language_medium`, permite comparar contra otros checkpoints de la misma matriz (métodos, seeds, configuraciones de idioma).
- Prototipado de asistentes educativos en minangkabau: para experimentar con tutores de matemáticas elementales en esta lengua, siempre con supervisión humana dado el rendimiento moderado (39,35 % de precisión).
- Generación de datos sintéticos en minangkabau: el modelo puede producir problemas y soluciones en esta lengua para ampliar datasets de entrenamiento, filtrando posteriormente con verificadores numéricos.
- Análisis de transferencia multilingüe: útil para estudiar cuánto conocimiento matemático del modelo base en inglés se transfiere a una lengua de bajos recursos tras un ajuste LoRA ligero.
- Reproducción de experimentos: los pines de dataset, hiperparámetros y ledger (`docs/experiments.md`, sección 3) permiten replicar el entrenamiento en entornos de investigación.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| min | native, contrast base | 0,3935 [0,367, 0,420] | 1319 | No disponible | No disponible |

Scorer: `numeric_match_locale` (principal), temperatura de decodificación 0,0, máximo 2048 tokens. Intervalos de confianza de Wilson al 95 %. No hay referencia del modelo base en la matriz de evaluación ("dev evals outside the matrix"). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es de 3B parámetros y el repositorio ocupa 6,5 GB, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir del tamaño de pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base Llama-3.2-3B-Instruct es de tamaño pequeño, pero no se aportan datos de despliegue para este checkpoint.
- Opciones de despliegue: compatible con `transformers` y `text-generation-inference` (tags `text-generation-inference` y `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-llama32-3b-sft-r1 | 3B (base, no verificado) | No disponible | 0,3935 (n=1319) | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | No disponible | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | No disponible | No disponible | No disponible | MIT | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Rendimiento moderado: 39,35 % de precisión en GSM8K en minangkabau, lejos de un uso fiable sin verificación.
- Sesgos conocidos: no se documentan sesgos específicos; al heredar del modelo base Llama-3.2-3B-Instruct, arrastra los sesgos del mismo, no evaluados aquí.
- Riesgo de alucinación: no cuantificado; en tareas aritméticas en lenguas de bajos recursos el riesgo es alto dado el bajo rendimiento medido.
- Cobertura de idioma limitada: el ajuste se centra en `min`; el comportamiento en otros idiomas no está evaluado.
- Restricciones de licencia: la licencia declarada es MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License) cuyos términos pueden aplicar al uso derivado; conviene revisarlos antes de uso comercial.
- Recuento de parámetros no verificado: el tamaño de pesos no debe usarse para inferir parámetros ni VRAM.
- Sin datos de cuantización ni de contexto: no hay información sobre longitudes de contexto efectivas tras el ajuste.
- Dataset pequeño: 427 filas de entrenamiento, lo que limita la generalización.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
