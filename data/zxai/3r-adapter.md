# zxAi/3R-Adapter

## Resumen

3R-Adapter es un método de ajuste fino eficiente en parámetros (PEFT) para adaptar modelos de reconstrucción 3D congelados a escenarios donde la apariencia cambia entre vistas, como condiciones de baja iluminación. Lo desarrollan Zixiang Ai, Zhenyu Cui, Xu Zou y Jiahuan Zhou (laboratorio PKU-OV3-LAB) y se ha presentado como spotlight en NeurIPS 2026. La idea central es que, cuando la apariencia entre vistas varía, el modelo congelado pierde correspondencias fiables para la geometría; 3R-Adapter lo compensa mediante tres componentes: recuperación deformable (Deformable Retrieval), recableado relacional (Relational Rewiring) y refinamiento de consistencia (Consistency Refinement).

El repositorio de Hugging Face (zxAi/3R-Adapter) es una ficha de documentación del método y su estado de publicación: no aloja ningún binario de pesos. Los pesos base y las instrucciones de entrenamiento se distribuyen a través del repositorio de código en GitHub, y el manifiesto de pesos del proyecto lista ficheros seleccionados por validación con sus hashes.

Es relevante para investigadores que necesitan reutilizar modelos de reconstrucción 3D preentrenados sin reentrenarlos por completo cuando cambian las condiciones de captura, manteniendo bajo coste de adaptación. No se han publicado en la información disponible datos sobre arquitectura del backbone, número de parámetros ni longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adapter PEFT sobre un modelo de reconstrucción 3D congelado (backbone concreto no disponible) |
| Parámetros totales | No disponible (el tamaño de los adaptadores no se detalla en la información disponible) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (etiqueta de la ficha; el uso es visión/geometría, no texto) |
| Licencia | No disponible |
| Formato de pesos | No disponible; no se aloja ningún binario en el repositorio de Hugging Face (se remite a los pesos base y al manifiesto del proyecto en GitHub) |

## Arquitectura y entrenamiento

3R-Adapter no introduce un backbone nuevo: adapta mediante PEFT un modelo de reconstrucción 3D congelado. Sus tres módulos son Deformable Retrieval, que localiza evidencia candidata entre vistas para recuperar correspondencias; Relational Rewiring, que ajusta las interacciones entre características; y Consistency Refinement, que consolida las correspondencias actualizadas. El entrenamiento se realiza con la base congelada, y los autores advierten que la variante del modelo, la inicialización, los bloques del decodificador y el régimen de datos influyen en el resultado.

El artículo asociado es "3R-Adapter: Retrieval, Rewiring, and Refinement for Efficient Adaptation of 3D Reconstruction Model" (arXiv 2611.11964, cs.CV). No se ha publicado en la información disponible el volumen de tokens, la composición del dataset, ni si se empleó RLHF o DPO. La evaluación documentada se centra en recuperación de correspondencias nocturnas (Night cross-view Match@1 con tolerancia espacial 3×3) por bloques del decodificador.

## Capacidades

- Recuperación de correspondencias entre vistas en condiciones de apariencia cambiante (baja iluminación, escenas nocturnas).
- Reconstrucción 3D y geometría multi-vista sobre un modelo base congelado.
- Ajuste fino eficiente en parámetros (adapter) sin actualizar los pesos del backbone.
- Refinamiento de consistencia para consolidar correspondencias.
- Evaluación orientada a geometría conjunta humano-escena con distancias normalizadas.
- No hay información sobre capacidades de texto, código, tool calling, agentes o multimodalidad textual.

## Casos de uso

- Reconstrucción 3D en condiciones nocturnas o de baja iluminación: aplicar el adaptador sobre un modelo base congelado para recuperar correspondencias perdidas por cambios de apariencia, tal y como evalúa la tabla de Match@1 nocturno.
- Adaptación rápida de un modelo de reconstrucción a un nuevo dominio de captura: entrenar los módulos de adaptación manteniendo fijos los pesos base para reducir el coste computacional frente a un reentrenamiento completo.
- Investigación en PEFT para visión geométrica: reutilizar los tres módulos (recuperación deformable, recableado relacional, refinamiento) como referencia reproducible en experimentos propios, con resultados publicados en formato JSON.
- Sistemas de captura multi-vista con hardware heterogéneo: compensar variaciones de exposición o iluminación entre cámaras sin reentrenar el modelo principal.
- Evaluación comparativa de métodos de adaptación: usar las métricas por bloque del decodificador (bloques 19, 21, 23 y 25) como línea base para comparar variantes de adaptación.
- Integración en pipelines de reconstrucción existentes: sustituir la cabeza adaptada por la versión con adaptador manteniendo el resto del pipeline base.

## Benchmarks y rendimiento

Resultados publicados en la model card: Night cross-view Match@1 (%) con tolerancia espacial 3×3.

| Bloque del decodificador | Congelado | Adaptado |
|---|---|---|
| 19 | 2,86 | 3,85 |
| 21 | 14,38 | 19,21 |
| 23 | 26,47 | 33,19 |
| 25 | 36,02 | 44,41 |

Estas puntuaciones miden recuperación de correspondencias, no precisión de pose de cámara ni Chamfer distance. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del backbone de reconstrucción 3D congelado, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el proyecto es de librería PyTorch y no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | 3R-Adapter | Alternativas |
|---|---|---|
| Categoría | Adapter PEFT para reconstrucción 3D | No disponible en la información proporcionada |
| Parámetros | No disponible | No disponible |
| Contexto | No disponible | No disponible |
| Rendimiento | Match@1 nocturno hasta 44,41 (bloque 25 adaptado) | No disponible |
| Licencia | No disponible | No disponible |
| Disponibilidad | Repositorio de código y manifiesto de pesos en GitHub; sin binarios en Hugging Face | No disponible |

No se han identificado en la información disponible modelos comparables concretos.

## Limitaciones y advertencias

- No se aloja ningún binario de pesos en el repositorio de Hugging Face; el manifiesto de pesos del proyecto no es un endpoint de descarga y los assets de release en GitHub son material de presentación, no ficheros de pesos para inferencia.
- Los resultados dependen de la variante del modelo, la inicialización, los bloques del decodificador y el régimen de datos; no deben extrapolarse a todos los backbones.
- Las métricas publicadas miden recuperación de correspondencias, no precisión de pose de cámara ni Chamfer distance.
- La licencia no está indicada en la información disponible; antes de uso comercial hay que consultar la licencia del proyecto en GitHub y la del backbone base.
- No se detallan sesgos, riesgos de alucinación ni limitaciones idiomáticas (el modelo es de visión y no genera texto).
- Al ser un método de adaptación sobre un backbone congelado, su rendimiento está acotado por la capacidad del modelo base elegido.

## Enlaces

- Hugging Face: https://huggingface.co/zxAi/3R-Adapter
- Artículo arXiv: https://arxiv.org/abs/2611.11964
- Proyecto: https://azx030512.github.io/papers/3r-adapter/
- Código en GitHub: https://github.com/PKU-OV3-LAB/3R-Adapter
- Manifiesto de pesos: https://github.com/PKU-OV3-LAB/3R-Adapter/blob/main/results/release_weights.json
- Resultados legibles por máquina: https://github.com/PKU-OV3-LAB/3R-Adapter/blob/main/results/public_results.json
- Pesos base e instrucciones de entrenamiento: https://github.com/PKU-OV3-LAB/3R-Adapter#pretrained-weights
- Inicio rápido y configuración: https://github.com/PKU-OV3-LAB/3R-Adapter#quick-start
