# yyuanuw/PEAR-LIBERO-objrel-L48-SplusF-s1235-epoch2

## Resumen

PEAR-LIBERO-objrel-L48-SplusF-s1235-epoch2 es un checkpoint de investigación publicado en Hugging Face por el usuario yyuanuw. Se trata de una política (policy) PEAR para el benchmark LIBERO, afinada con pérdidas de predicción de observación y muestreo por rechazo (rejection sampling), y exportada en formato de pesos de Hugging Face. El nombre del run (`objrelL48_s1235`) y del checkpoint (`epoch2`) indica que corresponde a un entrenamiento de 48 capas en la variante objrel, con semilla 1235 y en la segunda época.

El modelo se apoya en la arquitectura `qwen3_5` según las etiquetas del Hub, con 27.356.728.560 parámetros de pesos completos y un repositorio de 54,7 GB en safetensors. Su propósito es la evaluación en LIBERO-Plus/PRO (ext3500_p3k) mediante el arnés de PEAR con esfuerzo de razonamiento bajo. Es relevante ahora como artefacto reproducible de investigación en robótica y agentes encarnados, no como modelo listo para producción.

La información pública disponible es muy limitada: no se indica licencia, idiomas ni pipeline, y el repositorio no incluye estado del optimizador (solo pesos). Cualquier uso fuera del marco de evaluación descrito debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según etiqueta del Hub); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de la familia `qwen3_5` según la etiqueta del repositorio, con 27.356.728.560 parámetros totales. El checkpoint corresponde al run `objrelL48_s1235`, que sugiere una configuración de 48 capas y una variante orientada a relaciones de objetos (objrel), en la segunda época de entrenamiento. El sufijo `SplusF` aparece en el nombre del checkpoint, pero su significado no está documentado en la información disponible.

El procedimiento de entrenamiento se describe como un ajuste fino de una política PEAR para LIBERO, combinando pérdidas de predicción de observación con muestreo por rechazo. No se especifican el número de tokens o episodios de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El repositorio contiene únicamente los pesos, sin estado del optimizador, lo que limita la reanudación exacta del entrenamiento.

## Capacidades

- Política de control para tareas de manipulación en el benchmark LIBERO, evaluada según la model card en LIBERO-Plus/PRO (ext3500_p3k).
- Evaluación con el arnés de PEAR configurado a esfuerzo de razonamiento bajo.
- Generación de acciones u observaciones predichas en el marco de la política afinada; no se documentan otras capacidades concretas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible fuera del marco PEAR.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación reproducible en LIBERO-Plus/PRO: el checkpoint se carga con el arnés de PEAR a esfuerzo de razonamiento bajo para comparar resultados frente a otros checkpoints del mismo run o de runs relacionados.
- Investigación en aprendizaje por refuerzo y rejection sampling: sirve como artefacto de referencia para analizar el efecto de las pérdidas de predicción de observación en políticas de manipulación.
- Ablaciones de arquitectura y profundidad: el identificador `L48` permite comparar configuraciones de 48 capas frente a variantes de distinta profundidad dentro de la misma familia PEAR.
- Reproducción de experimentos académicos: al publicarse solo los pesos, facilita la verificación de resultados de evaluación sin necesidad de reproducir el pipeline de entrenamiento completo.
- Estudio de la variante objrel: el sufijo `objrel` sugiere entrenamiento centrado en relaciones de objetos, útil para investigar representaciones espaciales en tareas de manipulación.
- Base para ajuste fino posterior en robótica: los pesos pueden servir como punto de partida para experimentos propios en LIBERO u otros entornos de manipulación, siempre que se resuelva la ausencia de licencia explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32, ~27,36 mil millones de parámetros): del orden de 100-110 GB, lo que exige múltiples GPU o nodos.
- En BF16/FP16: aproximadamente 55 GB de pesos, más memoria para activaciones y el contexto de observación; se recomienda al menos 80 GB de VRAM.
- En cuantización de 8 bits: en torno a 27-30 GB de pesos, viable en una A100 80 GB o H100 80 GB; en 4 bits, aproximadamente 14-16 GB, lo que podría permitir su uso en una RTX 4090 de 24 GB, aunque no se ha verificado compatibilidad con el arnés PEAR.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para precisión completa; consumer GPU solo con cuantización agresiva y no confirmada.
- Opciones de despliegue: el repositorio contiene safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La evaluación prevista es mediante el arnés de PEAR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-SplusF-s1235-epoch2 | 27.356.728.560 | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros checkpoints PEAR-LIBERO del mismo autor | no disponible | no disponible | no disponible | no disponible | no verificado en la información disponible |
| Modelos base de la familia qwen3_5 | no disponible | no disponible | no disponible | no disponible | no verificado en la información disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Checkpoint de investigación: la model card lo etiqueta explícitamente como "research checkpoint", no como modelo de producción.
- Solo se publican pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento de forma exacta.
- Evaluación restringida: los resultados solo son válidos con el arnés de PEAR a esfuerzo de razonamiento bajo en LIBERO-Plus/PRO (ext3500_p3k); otros entornos no están verificados.
- Sin datos de idiomas, contexto, cuantizaciones ni benchmarks publicados.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser una política de manipulación, los fallos se manifestarían como acciones incorrectas más que como texto alucinado.
- Repositorio sin descargas ni likes: no hay evidencia comunitaria de validación independiente.
- Tamaño de 54,7 GB y 27,36 mil millones de parámetros: requiere hardware de gama alta o cuantización no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-SplusF-s1235-epoch2
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
