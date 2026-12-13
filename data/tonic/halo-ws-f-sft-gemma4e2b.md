# Tonic/halo-ws-f-sft-gemma4e2b

## Resumen

`halo-ws-f-sft-gemma4e2b` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `google/gemma-4-E2B-it`. Lo desarrolla el usuario Tonic (equipo liderado por @Josephrp) en el contexto de la White Circle Halo Competition, en la pista `ft-hf`, con fecha de corte el 10 de diciembre de 2026. El adaptador se entrenó sobre 36.000 filas verificadas del conjunto de datos `Tonic/halo-ws-data-ws4/train.jsonl` y se publica bajo licencia Apache 2.0.

El modelo pertenece a la familia Gemma 4 en su variante E2B (orientada a eficiencia, con un tamaño de parámetros no especificado en la información disponible) y se distribuye como pesos PEFT en formato safetensors, con un tamaño de repositorio de 2,0 GB. No se trata de un modelo autónomo: requiere cargar el modelo base `google/gemma-4-E2B-it` y aplicar el adaptador mediante la librería PEFT.

Su relevancia es acotada y experimental: se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados. Resulta de interés para quienes investiguen técnicas de weight-space fine-tuning y para reproducir el experimento de la competición, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-E2B-it`; arquitectura del base no detallada |
| Parametros totales | No disponible (el adaptador LoRA tiene r=64; el base es Gemma 4 E2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado en bf16 sobre base bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 entrenado mediante SFT con el script `scripts/training/sft.py` del proyecto Halo. El entrenamiento se realizó sobre el modelo base `google/gemma-4-E2B-it` en precisión bf16, con una tasa de aprendizaje de 1e-4 y 1,0 épocas sobre 36.000 filas verificadas del dataset `Tonic/halo-ws-data-ws4/train.jsonl`. El entrenamiento se ejecutó en una GPU RTX 4090 en la plataforma Daytona.

La etiqueta `weight-space` sugiere que el experimento se enmarca en técnicas de manipulación o ajuste en el espacio de pesos, aunque la model card no detalla innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, etc.). No se especifica la composición del dataset de entrenamiento más allá del número de filas ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto y ajuste supervisado sobre el modelo base Gemma 4 E2B-it; las capacidades concretas heredadas del base no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible (depende del base, no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Al ser un adaptador LoRA, requiere el modelo base para funcionar; no es un modelo autónomo.

## Casos de uso

- Reproducción de experimentos de la White Circle Halo Competition: cargar el adaptador sobre `google/gemma-4-E2B-it` con PEFT para replicar el ajuste SFT y comparar resultados dentro de la pista `ft-hf`.
- Investigación en weight-space fine-tuning: usar el adaptador como referencia para estudiar cómo un LoRA de rango 64 modifica el comportamiento del base tras una época sobre 36.000 filas.
- Evaluación de adaptadores de competición: servir como punto de comparación frente a otros adaptadores del mismo track para medir calidad y sobreajuste.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador de 2,0 GB, puede cargarse junto al base en una GPU consumer como la RTX 4090 usada en el entrenamiento, siempre que el base quepa en memoria.
- Estudio de datasets verificados: analizar el efecto de entrenar sobre `Tonic/halo-ws-data-ws4/train.jsonl` para validar la calidad de los datos en tareas de instrucción.
- Base para ajustes posteriores: partir de este adaptador para experimentos de continuación de entrenamiento (por ejemplo, más épocas o RLHF) en lugar de empezar desde el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el adaptador ocupa 2,0 GB y debe sumarse al peso del modelo base `google/gemma-4-E2B-it` (tamaño del base no especificado).
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090; se desconoce si el base en bf16 cabe en 24 GB, por lo que no puede confirmarse.
- ¿Cabe en GPU consumer? Probable en una RTX 4090 si el base E2B es de tamaño reducido, pero no confirmado por la información disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre otros adaptadores o modelos comparables de la misma competición ni de sus métricas.

## Limitaciones y advertencias

- Modelo experimental de competición: cero descargas y cero likes en el momento de la consulta; sin validación externa conocida.
- No es un modelo autónomo: requiere el modelo base `google/gemma-4-E2B-it`, cuyas limitaciones hereda.
- Sin pipeline declarado ni idiomas especificados: no puede garantizarse su comportamiento multilingüe ni su idoneidad para tareas concretas.
- Riesgo de sobreajuste: una única época sobre 36.000 filas con r=64 y lr 1e-4 puede producir un ajuste muy específico al dataset de la competición.
- Riesgo de alucinación: inherente al modelo base; no documentado para este adaptador.
- Sesgos conocidos: no documentados; dependen del base y del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Gemma 4 E2B-it, que puede imponer condiciones adicionales.
- No apto para producción sin evaluación previa: sin benchmarks, sin documentación de capacidades y sin garantías de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-sft-gemma4e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-ws-data-ws4
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados corresponden a entidades no relacionadas: Tonic Radio, Tonic App y agua tónica).
