# vanshh15/vanshh15

## Resumen

El repositorio `vanshh15/vanshh15` de Hugging Face no contiene un modelo de inteligencia artificial entrenado, sino una model card utilizada como pagina de perfil profesional de Vansh Agarwal, ingeniero de sistemas de IA y arquitecturas de recuperacion. El contenido describe tres proyectos de software (Veristead, SpatialMind AI y Call-using-Agents) construidos sobre modelos de terceros como Claude 3 Haiku, Llama 3 y GPT-4o, no un modelo propio con pesos publicados.

La ficha se ha elaborado a partir de la informacion disponible en el repositorio, que carece de arquitectura, parametros, tokenizador, datasets de entrenamiento o resultados de evaluacion. Cualquier dato tecnico de inferencia, cuantizacion o rendimiento debe considerarse no disponible.

Es relevante unicamente como referencia documental del perfil del autor y de sus proyectos de codigo abierto, no como un artefacto desplegable en pipelines de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No se ha publicado ninguna arquitectura de red neuronal en este repositorio. La model card describe proyectos de software que integran modelos de terceros: Claude 3 Haiku (`anthropic.claude-3-haiku-20240307-v1:0`) a traves de Amazon Bedrock en el proyecto Veristead, Llama 3 y GPT-4o en SpatialMind AI, y `sentence-transformers` junto con K-Means de scikit-learn en Call-using-Agents.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de arquitectura propias. Los unicos detalles tecnicos presentes se refieren a los sistemas que envuelven a esos modelos: un servidor MCP con 18 herramientas, bucle atomico `Dispatch → Re-Read → Verify`, autenticacion OAuth 2.1 con PKCE, recibos de auditoria SHA-256 en CloudWatch, y un motor WebGL de 3D Gaussian Splatting con 4,8 millones de splats a 60 FPS y 32 bytes por splat en memoria.

## Capacidades

- No aplica: el repositorio no publica un modelo con capacidades de inferencia propias.
- Los proyectos descritos en la model card si documentan capacidades de sistemas construidos sobre modelos de terceros:
  - Ejecucion agentica verificada con bucle de relectura y verificacion por accion.
  - Recuperacion aumentada espacial (Spatial RAG) con ChromaDB y Neo4j.
  - Analisis de conversaciones y transcripciones de reuniones (Zoom, Teams).
  - Orquestacion de herramientas mediante Model Context Protocol (MCP).
  - Renderizado 3D Gaussian Splatting en WebGL con modos multiespectrales (satelite, LiDAR, termico, rayos X).
- No hay soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues atribuibles a un modelo propio.

## Casos de uso

- Referencia de portafolio profesional: consultar la model card para conocer la trayectoria y los proyectos de Vansh Agarwal en sistemas de IA de produccion.
- Documentacion de arquitecturas agenticas verificadas: el proyecto Veristead sirve como ejemplo de diseno de un servidor MCP con verificacion post-accion y auditoria encadenada.
- Estudio de Spatial RAG: SpatialMind AI puede revisarse como caso practico de recuperacion vectorial combinada con grafos de escena y renderizado 3D en WebGL.
- Analisis de reuniones empresariales: el proyecto Call-using-Agents documenta un pipeline de diarizacion, normalizacion de hablantes y clustering con sentence-transformers y K-Means.
- Base para integraciones con Amazon Bedrock: el codigo de Veristead muestra el uso de Bedrock Converse con Claude 3 Haiku para intenciones ambiguas.
- Ejemplo de autenticacion OAuth 2.1 con PKCE en FastMCP: el repositorio ilustra como asegurar un servidor MCP con `GitHubProvider`.
- No es adecuado como modelo para generacion de texto, codigo, matematicas, vision ni ninguna tarea de inferencia, ya que no publica pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este repositorio.
- Latencia y throughput estimados: no disponibles.
- Nota: los proyectos descritos en la model card dependen de servicios externos (Amazon Bedrock, APIs de Llama 3 y GPT-4o) y de un motor WebGL en navegador, cuyos requisitos de hardware no se detallan.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo comparable con otros de su categoria; es una model card de perfil profesional.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador ni configuracion de modelo; no puede descargarse ni ejecutarse como modelo de IA.
- La licencia MIT se aplica al contenido del repositorio, pero no aclara el uso de los modelos de terceros mencionados (Claude 3 Haiku, Llama 3, GPT-4o), que tienen sus propias condiciones.
- Los datos de descargas (0) y likes (0) indican que el repositorio no ha sido adoptado ni validado por la comunidad.
- La model card incluye afirmaciones de rendimiento de los proyectos (por ejemplo, 191 tests en verde, 60 FPS con 4,8 millones de splats) que no han sido verificadas de forma independiente en la informacion disponible.
- No hay informacion sobre sesgos, alucinacion, limitaciones de contexto o idioma porque no existe un modelo subyacente propio.
- El contenido de la model card esta orientado a marketing profesional y mezcla descripciones de proyectos con enlaces externos; no debe interpretarse como documentacion tecnica de un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanshh15/vanshh15
- GitHub del autor: https://github.com/Vapa1510
- LinkedIn: https://www.linkedin.com/in/vansh-agarwal-6a9901262
- Correo de contacto: vanshagarwal151003@gmail.com
- Space Veristead: https://huggingface.co/spaces/vanshh15/veristead-agent-verification
- Codigo Veristead: https://github.com/Vapa1510/amazon_veristead_mcp
- Space SpatialMind AI: https://huggingface.co/spaces/vanshh15/spatialmind-spatial-rag
- Codigo SpatialMind AI: https://github.com/Vapa1510/SpatialMind-AI
- Space Call-using-Agents: https://huggingface.co/spaces/vanshh15/meeting-intelligence-copilot
- Codigo Call-using-Agents: https://github.com/Vapa1510/Call-using-Agents
