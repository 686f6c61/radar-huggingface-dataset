# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

Checkpoint de ajuste fino del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo identificado como s01c_language_medium. El modelo parte del backbone Qwen3.5 en su variante de 2 mil millones de parámetros y se ha especializado mediante RFT-SFT con LoRA en tareas de razonamiento matemático en idioma su (sondanés), un idioma de bajos recursos, a partir del dataset sanggusti/gsm8k-su-rft (390 filas).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación, no de un modelo de producción. Su interés reside en que documenta experimentalmente cómo un ajuste LoRA de rango 16 sobre un modelo base de 2B puede mejorar la precisión en un idioma de bajos recursos (+3,26 puntos en su nativo y +5,61 en una reinstanciación pro1) a costa de una pérdida de 2,50 puntos en inglés, lo que ilustra el compromiso típico entre especialización multilingüe y olvido catastrófico.

El tamaño del repositorio es de 3,9 GB, coherente con un checkpoint completo en safetensors del backbone de 2B y no con un simple adaptador LoRA. No hay información pública sobre arquitectura interna detallada ni sobre la longitud de contexto efectiva del modelo ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen/Qwen3.5-2B (tipo qwen3_5_text); no disponible el detalle de atención ni la longitud de contexto del backbone |
| Parametros totales | 2B en el modelo base; el tamaño exacto del checkpoint no disponible (recuento de parámetros sin verificar en la información proporcionada) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Su (sondanés) como idioma de entrenamiento y evaluación; el base se evalúa también en inglés |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer de tipo decoder-only, y se ajusta mediante RFT-SFT (supervised fine-tuning tras rejection sampling fine-tuning) con LoRA. Los hyperparámetros registrados son: rango LoRA 16, alpha 32, dropout 0,05, módulos objetivo todos los lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj), learning rate 2e-4 con scheduler coseno, warmup ratio 0,03, batch size 4, 3 épocas, weight decay 0 y grad norm máxima 1,0. La evaluación se realizó con decodificación greedy (temperatura 0,0), máximo 2048 tokens y el scorer numeric_match_locale.

Los datos de entrenamiento provienen del dataset sanggusti/gsm8k-su-rft, revisión aea949aa550a4a515552406caf98c40807848b02, con 390 filas y una cobertura del 39 % respecto al conjunto de evaluación (1319 ejemplos). El estudio sigue un protocolo de linaje documentado en configs/series/s01c_language_medium.yaml, data/dataset_revisions.json y docs/experiments.md (sección 3), con seed 77. No se especifica en la información disponible si hubo etapas adicionales de RLHF o DPO más allá del RFT-SFT.

## Capacidades

- Generación de texto y razonamiento matemático de tipo aritmético/multi-paso sobre problemas GSM8K, evaluados con el scorer numeric_match_locale.
- Resolución de problemas en formato conversacional (la model card declara la etiqueta conversational).
- Capacidad multilingüe limitada: entrenamiento y evaluación nativa en su (sondanés), con evaluación de regresión en inglés.
- El modelo base Qwen3.5 soporta razonamiento, código y tool calling, pero la información disponible no confirma que estas capacidades se preserven tras el ajuste; no hay evaluación de función calling ni de código en este checkpoint.
- No se documentan capacidades de visión, audio, agentes multi-paso ni modo de pensamiento extendido específicas de este checkpoint.

## Casos de uso

- Investigación sobre ajuste eficiente en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible del efecto de LoRA r=16 sobre un modelo base de 2B, con deltas medidos frente al base en tres condiciones (sondanés, sondanés pro1, inglés).
- Evaluación del olvido catastrófico: la métrica de regresión en inglés (0,7657 frente a 0,7908 del base) permite cuantificar el coste del ajuste monolingüe, útil en estudios de alineamiento y curriculum.
- Generación de soluciones de problemas GSM8K en sondanés para construcción de datasets ampliados: el modelo puede utilizarse para proponer soluciones candidatas sobre las que aplicar filtrado por coincidencia numérica.
- Punto de partida para ajuste continuo: al estar disponible en safetensors y con licencia MIT, puede cargarse con la librería transformers y continuar el entrenamiento con más filas del dataset gsm8k-su-rft.
- Benchmarking local de adaptadores LoRA: su pequeño tamaño (2B) permite evaluar en una única GPU de gama media configuraciones de RFT frente a SFT puro con el mismo recurso computacional.
- Análisis de robustez entre instanciaciones: la comparación entre gsm8k-su y gsm8k-su-pro1 documenta la varianza de la evaluación cuando se reconstruye el conjunto de pruebas, algo útil para diseñar protocolos de evaluación en idiomas pocos representados.

## Benchmarks y rendimiento

Evaluación con scorer numeric_match_locale, temperatura 0,0, máximo 2048 tokens; intervalos de confianza Wilson al 95 %. Base de referencia es Qwen/Qwen3.5-2B evaluado sobre el mismo split; delta en puntos de precisión.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7657 [0,742, 0,788] | 1319 | 0,7908 | -2,50 |
| su | Nativo (idioma de entrenamiento y evaluacion coincide) | 0,2767 [0,253, 0,301] | 1319 | 0,2441 | +3,26 |
| su (pro1) | Nativo sobre la reinstanciacion pro1 | 0,2661 [0,243, 0,291] | 1319 | 0,2100 | +5,61 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con un backbone de 2B, las estimaciones habituales rondarían los 4-5 GB en FP16 y 1,5-2 GB en cuantizaciones de 4 bits, pero el alcance del recuento de parámetros no está verificado y no se debe inferir de él.
- GPU recomendadas: no disponible. No se documenta ninguna GPU de referencia.
- Cabe en GPU de consumo: no confirmado por la documentación; no se indica modelo concreto.
- Opciones de despliegue: compatibles con la librería transformers y con endpoints (etiqueta endpoints_compatible); el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no está documentado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7 | 2B (base) | No disponible | GSM8K su: 0,2767; en: 0,7657 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | GSM8K su: 0,2441; en: 0,7908 | No disponible | Hugging Face |
| Otros checkpoints del estudio (s01c_language_medium, distintas semillas/configuraciones) | 2B (base) | No disponible | No disponible | MIT | Referenciados en la información disponible como serie de experimentos |

La comparativa más informativa es la del propio modelo frente a su base, que muestra el intercambio entre una ganancia de 3,26 puntos en sondanés y una pérdida de 2,50 puntos en inglés.

## Limitaciones y advertencias

- Rendimiento absoluto bajo en tareas matemáticas: 0,2767 de precisión en GSM8K-su, lejos del nivel esperable en producción; el muestreo Wilson 95 % indica un intervalo de 0,253 a 0,301.
- Olvido catastrófico parcial: pérdida de 2,50 puntos en la evaluación de regresión en inglés, lo que sugiere que el ajuste degrada capacidades generales del base.
- Dataset de entrenamiento muy reducido (390 filas, cobertura del 39 % del set de evaluación), lo que limita la generalización y aumenta la varianza entre instanciaciones (diferencia de 1,06 puntos entre su y su-pro1 en el propio checkpoint).
- Artefacto declarado explícitamente como de investigación; no apto para uso en producción sin validación adicional.
- Sesgos: no documentados en la información disponible; al ser un ajuste sobre un modelo base no auditado aquí, los sesgos del base se heredan.
- Riesgo de alucinación en razonamiento: no cuantificado en la información disponible; los problemas GSM8K requieren cadenas de razonamiento y un 27 % de precisión implica mayoría de respuestas incorrectas.
- Idiomas: solo se evaluó el par su/en; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Licencia MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que no se detalla en la información disponible y debe verificarse antes de un despliegue comercial.
- El alcance del recuento de parámetros no está verificado; no se debe derivar de él el tamaño en disco ni la VRAM necesaria.
- Longitud de contexto no disponible: no se sabe si las capacidades de contexto largo de Qwen3.5 se conservan tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft (revisión aea949aa550a4a515552406caf98c40807848b02)
- Dataset de evaluación nativo: https://huggingface.co/datasets/sanggusti/gsm8k-su (revisión f1708e79)
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1 (3dfc5940)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (675872dd)
- Papel y repositorio del estudio: no disponibles en la información proporcionada
