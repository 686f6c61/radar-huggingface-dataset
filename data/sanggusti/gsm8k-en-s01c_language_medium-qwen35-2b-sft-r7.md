# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7 es un checkpoint experimental publicado por el usuario sanggusti, resultado de un ajuste fino con LoRA sobre el modelo base Qwen/Qwen3.5-2B. Pertenece a un estudio de "native-preference-tuning" (configuración s01c_language_medium) orientado a medir cómo el entrenamiento en una lengua concreta (en este caso inglés) afecta al rendimiento aritmético sobre el conjunto GSM8K, tanto en inglés como en lenguas de bajos recursos de Indonesia (ban, bjn, id, jv, min, su).

El modelo se ha entrenado con RFT-SFT (LoRA) sobre 914 filas del dataset sanggusti/gsm8k-en-rft y se evalúa con el scorer numeric_match_locale a temperatura 0,0 y 2048 tokens máximos. Su relevancia es metodológica: sirve como artefacto de investigación reproducible para estudiar transferencia entre lenguas en tareas de razonamiento matemático elemental, no como un modelo listo para producción.

El repositorio ocupa 3,9 GB, se distribuye bajo licencia MIT y usa la librería transformers con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (tipo qwen3_5_text), ajustado con LoRA |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se mencionan GGUF ni otras) |
| Idiomas soportados | Ingles (declarado en la model card); evaluado ademas en ban, bjn, id, jv, min y su |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA de rango 16 y alpha 32 sobre todos los modulos lineales (entre ellos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, out_proj y los modulos in_proj_qkv, in_proj_a, in_proj_b, in_proj_z). El entrenamiento se realizó en inglés con 914 filas del dataset sanggusti/gsm8k-en-rft, 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con warmup del 3 %, weight decay 0 y grad clipping a 1,0, con seed 77.

La innovación del trabajo no está en la arquitectura sino en el protocolo experimental: RFT-SFT con evaluación "ancla en inglés" sobre seis lenguas indonesias, más variantes round-trip (rt) que miden la consistencia en la dirección inversa de traducción. Los deltas publicados frente al modelo base se sitúan entre +0,76 y +5,91 puntos de precisión según la lengua y la condición.

## Capacidades

- Generación de texto conversacional en inglés (tag conversational).
- Razonamiento matemático elemental y problemas aritméticos tipo GSM8K.
- Evaluación multilingüe indirecta: el modelo ha sido medido en ban, bjn, id, jv, min y su, aunque solo fue entrenado en inglés.
- Compatible con endpoints de inferencia (tag endpoints_compatible) vía transformers.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre transferencia entre lenguas: usar el checkpoint como punto de comparación frente al base Qwen/Qwen3.5-2B para medir cuánto cambia el rendimiento en GSM8K al ajustar solo en inglés.
- Reproducción de experimentos: el estudio publica configuración de serie, pines de dataset y logs de evaluación, de modo que se puede replicar el entrenamiento con los hiperparámetros indicados (LoRA r=16, lr 2e-4, 3 épocas) y verificar los deltas reportados.
- Evaluación de modelos pequeños en lenguas de bajos recursos: sirve como baseline para estudiar el efecto del idioma de entrenamiento sobre ban, bjn, id, jv, min y su con el scorer numeric_match_locale.
- Análisis de robustez por dirección de traducción: comparar las condiciones "ancla en inglés" y "round-trip" para detectar sesgos de idioma en tareas matemáticas.
- Prototipado docente o de laboratorio: un modelo de 2B ajustado con LoRA es manejable para prácticas de fine-tuning supervisado en asignaturas de NLP.
- Validación de pipelines de evaluación: el conjunto de 1319 ejemplos por lengua y los intervalos de Wilson al 95 % permiten montar tests de significación estadística en un flujo de CI de evaluación de modelos.

## Benchmarks y rendimiento

Precisión con scorer numeric_match_locale, temperatura 0,0, 2048 tokens máximos, n = 1319 por celda. Intervalos de confianza de Wilson al 95 % entre corchetes.

| Eval | Condicion | Precision | Base | Delta |
|---|---|---|---|---|
| en | nativo (entrenamiento y evaluacion en ingles) | 0,8074 [0,785-0,828] | 0,7908 | +1,67 |
| en (pro1) | nativo sobre reinstanciacion pro1 | 0,7536 [0,730-0,776] | 0,7460 | +0,76 |
| id | ancla en ingles | 0,6929 [0,668-0,717] | 0,6619 | +3,11 |
| id (rt) | split round-trip | 0,7309 [0,706-0,754] | no disponible | no disponible |
| bjn | ancla en ingles | 0,3723 [0,347-0,399] | 0,3450 | +2,73 |
| bjn (rt) | split round-trip | 0,6482 [0,622-0,674] | no disponible | no disponible |
| min | ancla en ingles | 0,3116 [0,287-0,337] | 0,2775 | +3,41 |
| min (rt) | split round-trip | 0,6497 [0,624-0,675] | no disponible | no disponible |
| jv | ancla en ingles | 0,2942 [0,270-0,319] | 0,2350 | +5,91 |
| jv (rt) | split round-trip | 0,6816 [0,656-0,706] | no disponible | no disponible |
| su | ancla en ingles | 0,2790 [0,255-0,304] | 0,2441 | +3,49 |
| su (rt) | split round-trip | 0,6770 [0,651-0,702] | no disponible | no disponible |
| ban | ancla en ingles | 0,2085 [0,187-0,231] | 0,1827 | +2,58 |
| ban (rt) | split round-trip | 0,5641 [0,537-0,591] | no disponible | no disponible |

No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica cifras y el recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería transformers; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia estándar. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7 | no disponible (base 2B declarado en el nombre) | no disponible | 0,8074 (1319 ejemplos) | MIT | Hugging Face, 98 descargas, 0 likes |
| Qwen/Qwen3.5-2B (modelo base) | no disponible | no disponible | 0,7908 (mismo split) | no disponible | Hugging Face |
| Otras variantes del estudio s01c_language_medium | no disponible | no disponible | no disponible | MIT segun metadata del autor | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor indica que es un "research artifact" y remite a los informes del estudio para delimitar su alcance.
- Riesgo de alucinación no medido: no hay evaluaciones de fidelidad ni de toxicidad; el ajuste se limita a 914 filas de GSM8K en inglés.
- Rendimiento muy bajo en lenguas de bajos recursos: precisiones del 0,20 al 0,37 en ban, bjn, jv, min y su bajo la condición de ancla en inglés, muy lejos del 0,81 en inglés.
- Ventaja limitada en la lengua de entrenamiento: el delta en inglés es de +1,67 puntos, dentro de la franja de variación esperable con n=1319.
- No se documenta la longitud de contexto del modelo base en esta ficha; puede no ser adecuado para entradas largas.
- Licencia MIT en la metadata del autor; conviene verificar las condiciones de la licencia del modelo base Qwen3.5-2B antes de cualquier uso comercial.
- El repositorio ocupa 3,9 GB; el almacenamiento y la transferencia pueden ser considerables para un modelo de 2B ajustado con LoRA.
- Descargas y popularidad mínimas (98 descargas, 0 likes) y sin validación por parte de terceros.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Splits de evaluación citados en la model card: sanggusti/gsm8k-en@675872dd, sanggusti/gsm8k-en-pro1@aea87643, sanggusti/gsm8k-ban@cfd6043c, sanggusti/gsm8k-ban-rt@cfcd296e, sanggusti/gsm8k-bjn@87328ed9, sanggusti/gsm8k-bjn-rt@48154ba2, sanggusti/gsm8k-id@4123fdb5, sanggusti/gsm8k-id-rt@8f456925, sanggusti/gsm8k-jv@2b92d78b, sanggusti/gsm8k-jv-rt@7412f485, sanggusti/gsm8k-min@d468efb6, sanggusti/gsm8k-min-rt@32a21140, sanggusti/gsm8k-su@f1708e79, sanggusti/gsm8k-su-rt@83cd9ad4 (todos bajo huggingface.co/datasets/)
- Configuración de serie y logs del estudio: archivos internos del repositorio (configs/series/s01c_language_medium.yaml, data/dataset_revisions.json, docs/experiments.md sección 3).
