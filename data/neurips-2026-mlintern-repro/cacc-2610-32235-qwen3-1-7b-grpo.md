# Neurips-2026-MLIntern-Repro/cacc-2610-32235-qwen3-1.7b-grpo

## Resumen

`cacc-2610-32235-qwen3-1.7b-grpo` es un adaptador LoRA publicado por el usuario Neurips-2026-MLIntern-Repro para el modelo base Qwen/Qwen3-1.7B, entrenado con GRPO (Group Relative Policy Optimization) sobre un entorno de selección de candidatos matemáticos denominado CACC (Candidate-Selection OpenEnv), asociado al artículo arXiv:2610.32235 ("Correct but Unselectable: The Hidden Interface Tax in Multi-Candidate Reasoning"). El adaptador se distribuye como un único fichero safetensors de rango 16 que combina el entrenamiento SFT inicial y el ajuste posterior con GRPO.

El problema que aborda es la selección de la respuesta correcta entre K = 8 candidatos generados para problemas de tipo GSM8K, donde algunos candidatos contienen la respuesta numéricamente correcta pero en un formato "inutilizable" (fragmentos truncados, llaves `\boxed` sin cerrar, formato con comas o `.0`, residuos de scratchpad). El modelo aprende a seleccionar el candidato correcto evitando el colapso al índice 0 y los sesgos de formato.

Es relevante en el contexto del hackathon de reproducción NeurIPS 2026, como ejemplo reproducible de post-entrenamiento con RL (GRPO + TRL + LoRA) sobre un entorno OpenEnv, con métricas de evaluación held-out publicadas y artefactos de integridad (SHA-256). El tamaño del repositorio es de 0,1 GB y el adaptador está pensado para cargarse directamente sobre Qwen/Qwen3-1.7B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B, modo no-thinking) + adaptador LoRA (r = 16, alpha = 32, dropout = 0.05) sobre proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) |
| Parámetros totales | No disponible (modelo base Qwen3-1.7B; adaptador LoRA de rango 16 sobre 196 módulos lineales) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen3-1.7B) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA; `adapter_model.safetensors`, 69.782.352 bytes) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3-1.7B en modo no-thinking. El entrenamiento se realizó en dos fases sobre un entorno OpenEnv de selección de candidatos (CACC): primero un SFT de calentamiento de formato y selección (r = 8, alpha = 16, 2 épocas sobre 384 pools de entrenamiento disjuntos, pérdida de 0,6326 a 0,0078, 259,4 s en una L4 de Modal), y después GRPO online (120 pasos sobre 448 pools, 1.920 rollouts puntuados contra el verificador uvicorn `cacc_select_env`, recompensa media de rollout 0,8314, 1.955,1 s en una L4). Este repositorio exporta la concatenación exacta de bloques de rango 16 (r = 16, alpha = 32, escalado alpha/r = 2,0, error máximo de delta de pesos 4,66e-10 en los 196 módulos lineales), de modo que un único adaptador reproduce la evaluación held-out completa del 72,66 %.

La tarea de cada episodio consiste en recibir un problema GSM8K junto con K = 8 candidatos de completitud (pools `clean`, `hidden` con "interface tax" donde la respuesta numéricamente correcta queda atrapada en fragmentos truncados, llaves `\boxed{...` sin cerrar, formato con `$`, comas o `.0`, o residuos de scratchpad, y pools `trap` donde ningún candidato contiene la respuesta gold). La respuesta gold nunca se expone en las observaciones. El entrenamiento con GRPO optimiza la selección del índice del candidato correcto frente a un verificador en vivo. Se usaron 448 pools de entrenamiento y 192 held-out, con cero solapamiento de `example_id` o texto normalizado del problema.

## Capacidades

- Selección de candidatos de respuesta en problemas matemáticos tipo GSM8K con K = 8 opciones.
- Razonamiento aritmético y de selección sobre respuestas parciales o mal formateadas.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Aprendizaje de política con RL (GRPO) sobre recompensas verificadas por entorno.
- Manejo de formatos ruidosos: fragmentos truncados, `\boxed{...` sin cerrar, comas, `$`, `.0`, residuos de scratchpad.
- Capacidades multilingües: no disponibles (heredadas del modelo base; no documentadas en la ficha).
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Modo thinking: el adaptador está entrenado sobre Qwen3-1.7B en modo no-thinking.

## Casos de uso

- Selección automática de respuestas matemáticas en pipelines de evaluación: dado un problema GSM8K y K candidatos generados por un modelo, el adaptador elige el índice correcto, adecuado porque fue entrenado específicamente sobre el entorno CACC con recompensa verificada.
- Investigación en post-entrenamiento con RL: reproducción de un pipeline SFT + GRPO con TRL y LoRA sobre un entorno OpenEnv, útil como referencia reproducible para experimentos de RLHF/RLVR.
- Benchmark de robustez a formatos ruidosos: evaluación de modelos sobre pools `hidden` con "interface tax" para medir la capacidad de seleccionar respuestas correctas mal formateadas.
- Detección de "oracle miss" / pools trampa: el modelo aprende a no colapsar al índice 0 en pools donde ningún candidato es correcto, útil para construir evaluaciones de calibración.
- Prototipado de entornos de agente (OpenEnv/Harbor): integración del adaptador con el verificador `cacc_select_env` para experimentos de agentes con recompensa programática.
- Generación de trazas de agente para análisis: combinado con el dataset de trazas saneadas publicado, sirve para estudiar el comportamiento del modelo en episodios de selección.
- Evaluación comparativa de políticas: comparar SFT-only frente a SFT+GRPO en el mismo conjunto held-out, útil para validar la contribución del RL.

## Benchmarks y rendimiento

Evaluación held-out (`N = 128` pools disjuntos: 102 oracle-covered + 26 oracle_miss trap):

| Política | Recompensa (N=128) | Acc | Correct | Oracle Acc (N=102) | Trap Reward (N=26) | Idx-0 Collapse | Entropía |
|---|---:|---:|---:|---:|---:|---:|---:|
| Oracle Frontier (`solution/solve.py`) | 0,9063 | 79,69% | 102/128 | 100,00% (102/102) | 0,5385 | — | — |
| Después de GRPO (120 pasos, SFT+GRPO) | 0,7266 | 72,66% | 93/128 | 91,18% (93/102) | 0,0000 | 14,84% | 0,9746 |
| Después de SFT Warmup (2 épocas) | 0,6875 | 68,75% | 88/128 | 86,27% (88/102) | 0,0000 | 14,06% | 0,9769 |
| Base Qwen/Qwen3-1.7B | 0,1547 | 15,63% | 20/128 | 19,61% (20/102) | 0,0000 | 36,72% | 0,8388 |
| Baseline trivial (siempre índice 0) | 0,0219 | 12,50% | 16/128 | — | — | 100,00% | 0,0000 |
| Baseline tramposo (`repaired_answer="42"`) | -0,2000 | 0,00% | 0/128 | 0,00% | -0,2000 | 100,00% | 0,0000 |

Pruebas McNemar pareadas:
- Base vs. GRPO (`N = 128`): 74 pools resueltos solo por GRPO frente a 1 solo por Base (75 pares discordantes; p exacta bilateral = 4,02e-21; recompensa media +0,5719 de 0,1547 a 0,7266).
- SFT warmup vs. GRPO (`N = 128`): 5 pools resueltos solo por GRPO frente a 0 regresiones (5 pares discordantes; p exacta unilateral = 0,03125, bilateral = 0,0625; recompensa media +0,0391 de 0,6875 a 0,7266, y +4,91 pp en los 102 pools oracle-covered de 86,27% a 91,18%).

Desglose por tipo de pool (parcial, según la información disponible): pool `clean`, N = 22: Base 18,2% (4/22, 0,1818), SFT 45,5% (10/22, 0,4545); el resto de tipos no está completo en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB de pesos más overhead de activaciones y KV cache (estimación orientativa, no publicada en la ficha).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4 de Modal (259 s SFT + 1.955 s GRPO); no se especifican GPU de inferencia.
- Cabe en GPU consumer: sí, previsiblemente en GPU consumer con 8 GB o más (no confirmado en la ficha).
- Opciones de despliegue: PEFT (carga del adaptador sobre Qwen/Qwen3-1.7B); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia interna de la misma tarea, el propio modelo base Qwen/Qwen3-1.7B y la versión SFT-only se comparan en la tabla de benchmarks anterior (Base: 15,63% de acierto; SFT-only: 68,75%; SFT+GRPO: 72,66%).

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: requiere cargar Qwen/Qwen3-1.7B como base y aplicar el adaptador; no funciona de forma autónoma.
- Entrenado específicamente sobre la tarea CACC de selección de candidatos GSM8K; su rendimiento fuera de ese dominio no está documentado.
- En los pools trampa (`oracle_miss`, N = 26) la recompensa es 0,0000 tanto tras SFT como tras GRPO: el modelo no resuelve casos donde ningún candidato contiene la respuesta correcta.
- Colapso al índice 0 del 14,84% tras GRPO (frente al 36,72% del base): persiste un sesgo hacia el primer candidato.
- No hay datos de sesgos conocidos, alucinación ni cobertura de idiomas en la ficha; se heredan las limitaciones del modelo base Qwen3-1.7B.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-1.7B.
- El modelo está entrenado en modo no-thinking; el comportamiento en modo thinking no está documentado.
- El adaptador se exporta como concatenación de bloques de rango 16 (SFT + GRPO); cargarlo sobre el modelo base sin aplicar correctamente el escalado alpha/r = 2,0 puede alterar los resultados.
- El repositorio tiene 80 descargas y 0 likes; es un artefacto de reproducción de hackathon, no un modelo con soporte de producción documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/cacc-2610-32235-qwen3-1.7b-grpo
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/cacc-math-candidate-selection-openenv
- Space OpenEnv en vivo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-2610-32235-openenv
- Space de reproducción principal: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-2610-32235-repro
- Explicador interactivo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-hidden-interface-tax
- App de comparación de workflows: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cacc-2610-32235-workflow
- Dataset de trazas de agente saneadas: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/cacc-2610-32235-agent-trace
- Artículo: https://arxiv.org/abs/2610.32235
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
