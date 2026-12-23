# vurse007/OCC-RAG-0.6B-q4f16_1-MLC

## Resumen

OCC-RAG-0.6B-q4f16_1-MLC es una redistribución cuantizada del modelo occ-ai/OCC-RAG-0.6B, un modelo de 0,6B de parámetros orientado a tareas de generación aumentada por recuperación (RAG). Lo publica el usuario vurse007 como artefacto listo para WebLLM, la librería de MLC AI que permite ejecutar modelos de lenguaje en el navegador mediante WebGPU.

La contribución de esta ficha no es un modelo nuevo, sino un empaquetado específico: los pesos originales se cuantizan a 4 bits en el formato q4f16_1 de MLC y se disponen para que WebLLM los cargue directamente. Según la model card, los pesos no se modifican más allá de la cuantización y el modelo funciona con el archivo de motor de Qwen3-0.6B-q4f16_1-MLC, lo que sugiere que la arquitectura subyacente es compatible con la familia Qwen3 de 0,6B.

Su relevancia radica en que habilita inferencia local en el navegador de un modelo pequeño especializado en RAG, sin servidor ni GPU dedicada, con un repositorio de solo 0,3 GB. Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para desarrolladores que quieran prototipar pipelines RAG íntegramente en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (compatible con el motor de Qwen3-0.6B según la model card) |
| Parametros totales | 0,6B (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16_1 (4 bits, formato MLC) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLC (WebLLM), cuantización q4f16_1 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base occ-ai/OCC-RAG-0.6B. La model card de esta redistribución indica únicamente que los pesos se cuantizan a 4 bits en formato q4f16_1 y se disponen para WebLLM, sin modificar los pesos más allá de la cuantización. El hecho de que el artefacto se ejecute con el archivo de motor de Qwen3-0.6B-q4f16_1-MLC indica compatibilidad estructural con la arquitectura de Qwen3 en su variante de 0,6B parámetros.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo "RAG" en el nombre sugiere un ajuste orientado a tareas de recuperación y generación, pero no hay documentación pública en la información proporcionada que lo confirme.

## Capacidades

- Generación de texto en el navegador mediante WebLLM y WebGPU.
- Orientado a tareas de generación aumentada por recuperación (RAG), según el nombre del modelo base.
- Ejecución íntegramente en cliente, sin backend ni servidor de inferencia.
- Compatibilidad con el formato de prompt descrito en la model card del modelo original occ-ai/OCC-RAG-0.6B.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente documental en navegador: el modelo puede integrarse en una aplicación web que recupere fragmentos de documentos del usuario y genere respuestas citadas, ejecutándose localmente sin enviar datos a un servidor externo.
- Búsqueda semántica con respuesta generativa en intranet: al correr en WebLLM, permite desplegar un chatbot RAG sobre documentación interna sin infraestructura de GPU en el servidor.
- Prototipado rápido de pipelines RAG: desarrolladores pueden validar el flujo completo (recuperación, construcción de prompt, generación) en el cliente antes de migrar a un modelo mayor en producción.
- Educación y demos interactivas: útil para mostrar conceptos de RAG en talleres o tutoriales, ya que el modelo se carga directamente en el navegador con un repositorio de 0,3 GB.
- Privacidad por diseño: escenarios con datos sensibles (historiales, contratos) donde no es aceptable enviar el contexto a una API externa; el modelo procesa todo en el dispositivo del usuario.
- Aplicaciones offline o de bajo ancho de banda: una vez descargado el artefacto, el modelo puede ejecutarse sin conexión en equipos con GPU integrada compatible con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB en cuantización q4f16_1, por lo que la huella en memoria es del orden de unos pocos cientos de MB, más el overhead de WebGPU y el contexto.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome, Edge, Safari recientes). No requiere GPU de datacenter.
- Cabe en GPU de consumo: sí, en GPUs integradas y dedicadas de gama baja con WebGPU habilitado.
- Opciones de despliegue: WebLLM (objetivo principal de este artefacto), MLC AI. No está empaquetado para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles. Al ser un modelo de 0,6B en 4 bits, se espera una latencia baja en GPUs de consumo, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| OCC-RAG-0.6B-q4f16_1-MLC (este) | 0,6B | No disponible | MIT | MLC / WebLLM | Cuantizado q4f16_1, orientado a RAG en navegador |
| occ-ai/OCC-RAG-0.6B | 0,6B | No disponible | MIT | Pesos originales | Modelo base sin cuantizar para WebLLM |
| Qwen3-0.6B-q4f16_1-MLC | 0,6B | No disponible | No disponible | MLC / WebLLM | Motor compatible; modelo generalista de la misma familia |

La comparativa se limita a los artefactos directamente relacionados en la información disponible. No se dispone de datos de rendimiento para contrastar con alternativas.

## Limitaciones y advertencias

- Modelo de 0,6B parámetros: capacidad de razonamiento y conocimiento factual muy limitada en comparación con modelos de mayor tamaño; el riesgo de alucinación es alto en preguntas abiertas.
- La cuantización a 4 bits (q4f16_1) introduce pérdida de precisión adicional respecto al modelo base.
- No hay información sobre sesgos, idiomas soportados ni calidad multilingüe.
- Requiere un navegador con WebGPU; la compatibilidad depende del navegador y del sistema operativo del usuario final.
- Depende del archivo de motor de Qwen3-0.6B-q4f16_1-MLC en WebLLM; cambios en ese motor podrían afectar la compatibilidad.
- Licencia MIT: permite uso comercial, pero conviene verificar los términos del modelo base occ-ai/OCC-RAG-0.6B, también MIT según la model card.
- Repositorio con cero descargas y cero likes: no hay evidencia comunitaria de validación ni mantenimiento continuado.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran invocación de funciones.

## Enlaces

- Hugging Face: https://huggingface.co/vurse007/OCC-RAG-0.6B-q4f16_1-MLC
- Modelo base: https://huggingface.co/occ-ai/OCC-RAG-0.6B
- WebLLM (repositorio): https://github.com/mlc-ai/web-llm
