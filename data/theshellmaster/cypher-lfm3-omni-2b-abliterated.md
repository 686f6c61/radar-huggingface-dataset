# TheShellMaster/cypher-LFM3-Omni-2B-abliterated

## Resumen

cypher-LFM3-Omni-2B-abliterated es una publicación de pesos GGUF del modelo LFM3-Omni-2B en su variante "abliterated", es decir, con las direcciones de rechazo eliminadas mediante la técnica de abliteration. El autor de esta republicación es TheShellMaster, que lo distribuye como el modelo que emplea su agente OpenCode llamado Cypher sobre entornos con GPU T4 (Kaggle y Colab) usando llama-server. No se trata de un entrenamiento nuevo: la model card indica explícitamente que es una republicación sin modificación de los GGUF de JonusNattapong/LFM3-Omni-2B-abliterated-GGUF, y que todo el mérito corresponde a los autores originales.

El modelo base pertenece a la familia LFM3-Omni de 2B, con aproximadamente 1.728 millones de parámetros en formato safetensors y un tamaño de repositorio de 2,1 GB. La nomenclatura "Omni" y la presencia de un fichero de proyección multimodal (mmproj) sugieren capacidades de entrada de imagen además de texto, aunque la información disponible no detalla la arquitectura interna ni la composición del entrenamiento original.

Su relevancia práctica es acotada: se trata de una publicación de nicho con cero descargas en el momento de la consulta, orientada a ejecución local en GPU de gama consumer o en GPUs en la nube de bajo coste mediante llama.cpp. La licencia es "other" y se remite a la licencia del modelo original, lo que exige verificar las condiciones de uso comercial antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3-Omni; transformer multimodal segun nomenclatura, sin detalle en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (aprox. 1,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo principal) y Q4_K_M (proyector multimodal mmproj) |
| Idiomas soportados | no disponible |
| Licencia | other (se aplica la licencia del modelo original) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna en los datos proporcionados. La familia LFM3-Omni de 2B, de la que deriva, se distribuye con un componente de proyección multimodal (fichero mmproj en formato GGUF), lo que indica que el modelo acepta entradas de imagen además de texto. El tamaño de 1,73 mil millones de parámetros y el peso del repositorio (2,1 GB) son coherentes con una cuantización Q8_0 de un modelo de ese orden.

Respecto al entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no se dispone de datos. La modificación "abliterated" consiste en la eliminación de las direcciones de activación asociadas al rechazo, una técnica de post-procesado que no requiere reentrenamiento completo y que altera el comportamiento del modelo ante peticiones que el modelo original rechazaría. Esta publicación concreta no añade entrenamiento adicional: es una republicación de los GGUF ya generados por JonusNattapong.

## Capacidades

- Generación de texto conversacional en formato multi-turno, según la etiqueta "conversational" del repositorio.
- Procesamiento de entrada multimodal: la presencia del fichero mmproj-LFM3-Omni-2B-Q4_K_M.gguf habilita el uso de imágenes junto con texto en llama.cpp.
- Comportamiento "uncensored": la abliteration reduce los rechazos del modelo base ante contenido sensible.
- Compatibilidad con endpoints de llama.cpp (etiqueta endpoints_compatible).
- Soporte de plantillas de chat mediante la opción --jinja de llama-server.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el autor lo emplea como modelo de un agente OpenCode, pero no se documentan las capacidades específicas.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Ejecución local de un agente de código en GPU T4: el autor lo usa con llama-server en Kaggle y Colab (2x T4 y T4 respectivamente) para alimentar el agente OpenCode Cypher. El tamaño de 2B y la cuantización Q8_0 permiten cargarlo en una GPU de 16 GB de VRAM sin problemas.
- Prototipado de asistentes conversacionales sin restricciones de contenido: útil para investigar el comportamiento de modelos abliterated en tareas de red teaming y evaluación de sesgos, comparando respuestas frente al modelo base.
- Experimentación multimodal ligera en hardware modesto: con el proyector mmproj en Q4_K_M, se pueden probar flujos de descripción de imágenes o extracción de información visual en una sola GPU consumer.
- Despliegue en entornos con llama.cpp: la compatibilidad con endpoints permite integrarlo en servicios HTTP locales mediante llama-server con --jinja y --fa on para atención con Flash Attention.
- Educación e investigación sobre abliteration: sirve como caso de estudio reproducible de cómo la eliminación de direcciones de rechazo afecta a las respuestas de un modelo de 2B.
- Pruebas de pipelines de CI para agentes: al ser un modelo pequeño y rápido de cargar, se puede usar como sustituto barato en tests automatizados de integración de agentes antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 de un modelo de 1,73B ocupa aproximadamente 1,8-2 GB; con el proyector mmproj Q4_K_M y el contexto adicional, el consumo total se sitúa en torno a 3-4 GB de VRAM.
- GPU recomendadas: T4 (16 GB), RTX 3060/4060 en adelante; el autor lo ejecuta en T4 de Kaggle y Colab.
- Cabe en GPU consumer: sí, en cualquier GPU con 6 GB o más de VRAM; también es viable en CPU con llama.cpp gracias al tamaño reducido.
- Opciones de despliegue: llama.cpp / llama-server (comando documentado: `llama-server -m <fichero>.gguf --jinja -ngl 99 -fa on`), Ollama y otros frontends compatibles con GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cypher-LFM3-Omni-2B-abliterated | 1,73B | no disponible | other | GGUF | Republicación abliterated con soporte multimodal |
| LFM3-Omni-2B (original) | 1,73B | no disponible | no disponible | safetensors/GGUF | Modelo base sin abliteration; rechaza contenido sensible |
| JonusNattapong/LFM3-Omni-2B-abliterated-GGUF | 1,73B | no disponible | no disponible | GGUF | Fuente directa de esta republicación; mismos pesos |
| Modelos abliterated de 2B de otras familias (p. ej. Qwen2.5-1.5B abliterated) | ~1,5B | variable | variable | GGUF | Alternativas de tamaño comparable para experimentación sin restricciones |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inexacto sin salvaguardas; no es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación elevado por el tamaño reducido (1,73B) y por la falta de datos sobre el entrenamiento original.
- No se documentan idiomas soportados ni longitud de contexto; no se debe asumir un contexto largo sin verificarlo empíricamente.
- Licencia "other": las condiciones exactas dependen de la licencia del modelo original, que no se detalla; es obligatorio revisarla antes de cualquier uso comercial.
- Publicación de nicho con cero descargas y sin pipeline declarado; no hay garantías de mantenimiento ni soporte.
- El autor indica que es una republicación sin modificación: cualquier problema de calidad o seguridad proviene del modelo original y de la cuantización previa.
- El uso de contenido "uncensored" puede incumplir las políticas de las plataformas donde se despliegue (Kaggle, Colab u otros proveedores).

## Enlaces

- Hugging Face: https://huggingface.co/TheShellMaster/cypher-LFM3-Omni-2B-abliterated
- Fuente original de los GGUF: https://huggingface.co/JonusNattapong/LFM3-Omni-2B-abliterated-GGUF
- llama.cpp (repositorio del runtime): https://github.com/ggml-org/llama.cpp
