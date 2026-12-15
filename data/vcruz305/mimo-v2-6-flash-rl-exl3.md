# vcruz305/MiMo-V2.6-Flash-RL-EXL3

## Resumen

MiMo-V2.6-Flash-RL-EXL3 es un conjunto de cuantizaciones EXL3 (formato de exllamav3) del modelo MiMo-V2.6-Flash de Xiaomi, publicado por el usuario vcruz305. El repositorio contiene cuatro paquetes cuantizados en dos bitrates (2,20 y 2,50 bits por peso) generados a partir de dos checkpoints distintos: el original MiMo-V2.6-Flash-RL y el más reciente MiMo-V2.6-Flash-MOPD, que añade una etapa de destilación multi-profesor (MOPD2) orientada a corregir la repetición de llamadas a herramientas en uso agéntico.

El modelo subyacente es un transformer MoE de 48 capas con atención híbrida, entrenado por Xiaomi para tareas de generación de texto, razonamiento y uso de herramientas. Esta publicación no es un modelo nuevo, sino una redistribución cuantizada pensada para servir en GPUs de 96 GB o 128 GB, con el objetivo declarado de reducir el coste de memoria frente a los pesos originales.

La relevancia de esta ficha radica en que permite evaluar rápidamente una alternativa cuantizada de un modelo MoE grande, con métricas de fidelidad frente al checkpoint original (top-1 y KLD sobre texto reservado) y una receta de despliegue asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 48 capas con atención híbrida (backbone de texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (SAGE, precisión mixta); bitrates de 2,20 y 2,50 bpw; cabeza de salida en 6 bits |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Flash es un MoE de 48 capas con atención híbrida, según describe la model card. El checkpoint MOPD se obtiene aplicando una etapa adicional de destilación multi-profesor on-policy (MOPD2) sobre el modelo RL: profesores especializados por dominio evalúan rollouts autónomos, continuaciones desde prefijos de conversación de profesor y continuaciones desde demostraciones sintéticas, cubriendo dominios abiertos como desarrollo de juegos de largo horizonte, investigación científica y tareas encarnadas. El objetivo práctico de esta etapa es reducir la repetición de llamadas a herramientas observada en el checkpoint RL.

Las cuantizaciones se generan con SAGE, un método de precisión mixta para EXL3 desarrollado por el autor de la publicación. Cada paquete se evalúa frente a su checkpoint de origen (MOPD contra MOPD, RL contra RL) sobre texto reservado no usado para calibrar. El paquete cubre únicamente el modelo de texto: los encoders de visión y audio y el drafter de predicción multi-token de MiMo no están incluidos ni implementados en el loader, por lo que el modelo sirve solo texto.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y uso de herramientas (tool calling / function calling), con especial énfasis en el checkpoint MOPD para flujos agénticos.
- Ejecución de agentes y razonamiento multi-paso; el checkpoint MOPD corrige la repetición de llamadas a herramientas.
- Capacidades multilingües limitadas a los idiomas declarados (en, zh).
- No incluye visión ni audio en esta publicación cuantizada.
- No se menciona un modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Agentes con tool calling en producción: usar los paquetes `-MOPD` para flujos donde el modelo encadena llamadas a herramientas; la etapa MOPD2 reduce la repetición de llamadas que desperdicia contexto y tiempo.
- Asistentes conversacionales en inglés y chino: el modelo sirve texto en ambos idiomas con el tokenizer y la plantilla de chat originales incluidos en cada carpeta.
- Despliegue en servidores con GPU de 96 GB: los paquetes de 2,20 bpw caben en una sola tarjeta de 96 GB con espacio para la caché KV, lo que permite servir el modelo en una única GPU.
- Evaluación comparativa de cuantizaciones: los datos de top-1 y KLD permiten decidir entre 2,20 y 2,50 bpw según la tolerancia a la pérdida de fidelidad frente al original.
- Integración con TabbyAPI o el servidor `/v1` nativo de exllamav3: la receta de servicio publicada incluye el comando exacto y métricas de decode, prefill y TTFT.
- Investigación sobre destilación multi-profesor: comparar los paquetes RL y MOPD permite estudiar el efecto de MOPD2 en la fidelidad y en el comportamiento agéntico.
- Sustitución de pesos completos en entornos con memoria limitada: los paquetes de 2,50 bpw requieren una tarjeta de 128 GB, frente a los requisitos de los pesos sin cuantizar.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente al checkpoint original, no benchmarks de tareas.

| Paquete | bpw | Tamano | Top-1 vs original | KLD medio | KLD p99 | Segunda muestra top-1 / KLD |
|---|---|---|---|---|---|---|
| MOPD 2,20 | 2,20 | 86,94 GB | pendiente de añadir | no disponible | no disponible | no disponible |
| MOPD 2,50 | 2,50 | 98,47 GB | 72,21% (7.394/10.240) | 0,5641 | 6,332 | 77,26% / 0,3796 |
| RL 2,50 | 2,50 | 98,48 GB | 83,76% (8.577/10.240) | 0,2055 | 3,380 | 87,30% / 0,1086 |
| RL 2,20 | 2,20 | 86,94 GB | 82,16% (8.413/10.240) | 0,1926 | 2,241 | 82,64% / 0,1986 |

Referencia de escala: los pesos RL sin cuantizar en el mismo código exllamav3 coinciden con la implementación de Xiaomi en el 96,49% de las posiciones (9.881/10.240) con KLD medio de 0,0070. La referencia es la implementación de Xiaomi (`modeling_mimo_v2.py`) con activaciones fp32 sobre los mismos tokens.

## Requisitos de hardware

- Los paquetes de 2,20 bpw (86,94 GB) caben en una GPU de 96 GB con espacio para la caché KV; las métricas de servicio publicadas se midieron en una tarjeta de 96 GB.
- Los paquetes de 2,50 bpw (98,47–98,48 GB) requieren una GPU de 128 GB.
- No se indica compatibilidad con GPUs de consumo (RTX 4090 u otras); por el tamaño de los paquetes, no caben en tarjetas de 24 GB.
- Despliegue mediante exllamav3 (servidor `/v1` nativo) o TabbyAPI; la receta está en el repositorio `vcruz305/MiMo-V2.6-Flash-RL-EXL3-recipe`, que incluye el arreglo del drafter DFlash.
- Métricas de decode, prefill y TTFT medidas para ambos servidores en la receta; los valores concretos no están en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiMo-V2.6-Flash-RL (original) | no disponible | no disponible | no disponible | Hugging Face (XiaomiMiMo) |
| MiMo-V2.6-Flash-MOPD (original) | no disponible | no disponible | no disponible | Hugging Face (XiaomiMiMo) |
| MiMo-V2.6-Flash-RL-EXL3 (esta ficha) | no disponible (MoE, 48 capas) | no disponible | MIT | Hugging Face (vcruz305) |

No se dispone de datos de parámetros, contexto ni rendimiento de los checkpoints originales en la información proporcionada, por lo que la comparativa se limita a señalar que esta publicación es una versión cuantizada de los mismos con licencia MIT.

## Limitaciones y advertencias

- Solo texto: los encoders de visión y audio y el drafter de predicción multi-token no están incluidos ni implementados en el loader.
- Idiomas limitados a inglés y chino.
- Riesgo de alucinación no cuantificado en la información disponible.
- El paquete MOPD 2,50 muestra una fidelidad notablemente inferior al RL 2,50 (72,21% frente a 83,76% de top-1; KLD medio 0,5641 frente a 0,2055), lo que debe tenerse en cuenta al elegir entre checkpoints.
- El paquete MOPD 2,20 aún no tiene métricas de fidelidad publicadas.
- Las métricas miden fidelidad frente a los pesos originales, no precisión en tareas; no sustituyen a una evaluación propia.
- Requisitos de memoria elevados: 96 GB mínimo para 2,20 bpw y 128 GB para 2,50 bpw, lo que excluye GPUs de consumo.
- La licencia MIT se declara en el repositorio cuantizado; no se detallan restricciones adicionales del modelo base en la información proporcionada.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- https://huggingface.co/vcruz305/MiMo-V2.6-Flash-RL-EXL3
- https://github.com/vcruz305/MiMo-V2.6-Flash-RL-EXL3-recipe
- https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/blob/main/MiMo_V2_6_technical_report.pdf
- https://mimo.xiaomi.com/blog/mimo-v2-6-tool-call-repetition
