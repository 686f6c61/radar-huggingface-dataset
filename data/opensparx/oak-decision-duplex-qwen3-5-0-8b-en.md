# OpenSparX/OAK-Decision-Duplex-Qwen3.5-0.8B-EN

## Resumen

OAK-Decision-Duplex-Qwen3.5-0.8B-EN es un modelo de la familia Qwen3.5 en su variante de 0,8B de parámetros, publicado por el usuario OpenSparX bajo el identificador `OpenSparX/OAK-Decision-Duplex-Qwen3.5-0.8B-EN`. El nombre sugiere un ajuste orientado a toma de decisiones en modo "duplex" (posiblemente interacción bidireccional o de doble vía), aunque la model card publicada no incluye ninguna descripción técnica, datos de entrenamiento ni instrucciones de uso más allá de la declaración de licencia Apache 2.0.

Se trata, por tanto, de un modelo de muy pequeño tamaño (sub-1B) derivado de la arquitectura Qwen3.5, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPU de consumo. Su relevancia práctica es limitada por ahora: el repositorio no presenta pipeline declarado, no tiene descargas ni likes y la información disponible es mínima, por lo que cualquier evaluación debe hacerse con cautela y verificando el contenido real de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica base Qwen3.5) |
| Parámetros totales | 0,8B (según el nombre del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el sufijo EN sugiere inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo. Por el identificador `Qwen3.5-0.8B` se infiere que parte de un modelo base de la familia Qwen3.5 con aproximadamente 800 millones de parámetros, presumiblemente un transformer decoder-only, pero no se confirma en la model card. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o ajuste supervisado.

El sufijo `Decision-Duplex` y el prefijo `OAK` apuntan a un ajuste específico del autor (OpenSparX) sobre el modelo base, orientado a tareas de decisión y posiblemente a interacción en dos direcciones (entrada/salida simultánea o turnos alternos). Sin embargo, no hay documentación que confirme el método de ajuste, los datos utilizados ni las innovaciones técnicas aplicadas.

## Capacidades

- Generación de texto en inglés (inferido del sufijo EN; no confirmado en la model card).
- Posible orientación a toma de decisiones y razonamiento multi-paso, según el nombre del modelo, sin documentación que lo respalde.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación y enrutamiento de decisiones ligeras: por su tamaño sub-1B, podría emplearse como clasificador o selector de acciones en pipelines donde la latencia y el coste importan más que la precisión máxima, siempre que se valide su comportamiento real.
- Prototipado de agentes conversacionales en local: al caber en hardware modesto, permite experimentar con flujos de decisión en entornos de desarrollo sin depender de APIs externas.
- Filtrado previo en sistemas RAG: un modelo de 0,8B puede actuar como primera etapa para descartar consultas o documentos irrelevantes antes de invocar un modelo mayor.
- Inferencia en el borde (edge) o en CPU: su reducido número de parámetros facilita el despliegue en dispositivos con recursos limitados, siempre que se cuantice y se verifique la calidad.
- Generación de respuestas cortas y estructuradas: útil en tareas de extracción de campos o etiquetado rápido donde no se requiere razonamiento profundo.
- Evaluación comparativa de ajustes: como modelo de referencia para estudiar el efecto de ajustes "Decision-Duplex" frente al base Qwen3.5-0.8B en tareas de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 0,8B en FP16 se estiman aproximadamente 1,6 GB de pesos; en cuantización de 4 bits, alrededor de 0,5 GB, más el overhead de contexto y activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería poder ejecutarlo en FP16; en cuantización 4-bit cabe en GPUs integradas o de gama baja.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 3060, RTX 4060, etc.), aunque no hay datos oficiales.
- Opciones de despliegue: no disponible en la model card; por el formato Qwen3.5 sería esperable compatibilidad con llama.cpp, Ollama, vLLM o TGI, pero debe verificarse.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OAK-Decision-Duplex-Qwen3.5-0.8B-EN | 0,8B (según nombre) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 (presumible) | Hugging Face |
| Otros modelos sub-1B (p. ej., Llama 3.2 1B, Gemma 3 1B) | ~1B | variable | licencias específicas | Hugging Face |

La comparativa detallada no está disponible porque la model card no aporta datos de rendimiento ni de contexto. Cualquier comparación con el modelo base Qwen3.5-0.8B requeriría evaluar ambos en las mismas tareas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un ajuste sobre Qwen3.5, heredaría los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: previsiblemente alto en un modelo de 0,8B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Limitaciones de contexto o idioma: el sufijo EN sugiere uso en inglés; el soporte multilingüe no está confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: el repositorio no tiene descargas ni likes, no declara pipeline y la model card carece de documentación técnica; no se recomienda su uso en producción sin una evaluación exhaustiva previa y verificación de los pesos.
- El nombre del modelo sugiere funcionalidades ("Decision-Duplex") que no están respaldadas por documentación; deben tratarse como no verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSparX/OAK-Decision-Duplex-Qwen3.5-0.8B-EN
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
