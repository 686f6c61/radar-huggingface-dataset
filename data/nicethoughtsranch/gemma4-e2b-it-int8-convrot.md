# NiceThoughtsRanch/gemma4-e2b-it-int8-convrot

## Resumen

`gemma4-e2b-it-int8-convrot` es un espejo de preservación subido por el usuario NiceThoughtsRanch el 20 de diciembre de 2026. Contiene un text encoder de la familia Gemma, en su variante e2b instruction-tuned, cuantizado a int8 con una transformación denominada ConvRot. El artefacto procede de un banco de preservación gobernado de ComfyUI (primo `~/.local/share/preservation/p-home-phaedrus-comfyui`) y, según la model card, ocupaba la posición de encoder "enhancer" dentro del árbol de partición de LTX-2.5 en una prueba de ComfyUI de diciembre de 2026.

El repositorio no incluye documentación técnica propia: no hay pipeline declarado, ni licencia, ni idiomas, ni parámetros de arquitectura o contexto. La única información verificable es el fichero de pesos `gemma4_e2b_it_int8_convrot.safetensors` (5.199.997.904 bytes, sha256 `efeca0fcad2f863e5ed0a75e3af952b72bc963604c1dda6d20aee87a32b17566`) y su clasificación censal como COMFYUI-REFERENCE.

Su relevancia es, por tanto, de archivo y trazabilidad: permite reproducir un artefacto concreto usado en un flujo de ComfyUI con LTX-2.5, no sustituir a un modelo publicado oficialmente. Cualquier uso más allá de la preservación exige consultar los términos del publicador original de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma, variante e2b instruction-tuned; el sufijo "e2b" sugiere aproximadamente 2.000 millones de parámetros, no confirmado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con transformación ConvRot (única variante incluida) |
| Idiomas soportados | no disponible |
| Licencia | no disponible; la model card indica que no hay licencia registrada en el artefacto ni en los registros del banco y remite a los términos del publicador original |
| Formato de pesos | safetensors (`gemma4_e2b_it_int8_convrot.safetensors`, 5.199.997.904 bytes) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna en la model card. El nombre del artefacto indica que se trata de un modelo de la familia Gemma en variante instruction-tuned ("it") con etiqueta "e2b" y cuantización int8 aplicada mediante ConvRot. No se detalla si ConvRot es una rotación de pesos previa a la cuantización, una técnica de calibración o un esquema de cuantización concreta, ni qué precisión efectiva conserva respecto al modelo original.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo ajuste por instrucciones con RLHF o DPO, ni innovaciones técnicas asociadas. La model card se limita a documentar la procedencia del espejo, el hash del fichero y su clasificación censal como COMFYUI-REFERENCE.

## Capacidades

- Generación de texto en modo instruction-tuned, inferida de la etiqueta "it" del nombre del artefacto; no hay ejemplos ni evaluación publicados en el repositorio.
- Uso como text encoder dentro de un flujo de ComfyUI, en concreto como encoder "enhancer" en el árbol de LTX-2.5 según la model card.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de flujos ComfyUI con LTX-2.5: el artefacto permite reconstruir exactamente el encoder "enhancer" usado en la prueba de diciembre de 2026, verificando la integridad mediante el sha256 documentado.
- Auditoría de preservación digital: el hash y el tamaño del fichero permiten comprobar que una copia local coincide byte a byte con el artefacto bancado.
- Archivo de referencia para investigación sobre cuantización int8: el fichero sirve como muestra concreta de una cuantización ConvRot aplicada a un modelo Gemma instruction-tuned, aunque sin documentación del método.
- Integración en pipelines de generación de vídeo con ComfyUI: al proceder de un árbol de LTX-2.5, encaja en flujos que esperan un text encoder de la familia Gemma en formato int8.
- Comparación de artefactos cuantizados: útil para contrastar el tamaño (5,2 GB) frente a versiones en otras precisiones del mismo modelo base, si se dispone de ellas.
- Base para experimentos de inferencia en entornos con VRAM limitada: la cuantización int8 reduce el espacio de pesos respecto a fp16, aunque no se publican requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero de pesos ocupa 5,2 GB en int8, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, más el espacio de activaciones y KV cache, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos podría caber en GPU con 8 GB o más de VRAM, pero no hay datos de arquitectura ni de contexto que permitan asegurarlo.
- Opciones de despliegue: el artefacto está etiquetado para ComfyUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la familia Gemma u otros text encoders para ComfyUI.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explícitamente que no hay licencia en el artefacto ni en los registros del banco, y remite a los términos del publicador original. No debe asumirse uso comercial permitido.
- Es un espejo de preservación, no una publicación oficial: no hay garantía de soporte, actualizaciones ni documentación técnica.
- Ausencia total de datos de arquitectura, contexto, idiomas y evaluación: impide estimar calidad, sesgos o comportamiento en producción.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible.
- El método ConvRot no está documentado en la model card; se desconoce su impacto en la precisión respecto al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- La fecha de creación (diciembre de 2026) y la referencia a LTX-2.5 deben tratarse como datos de la model card, no verificados de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NiceThoughtsRanch/gemma4-e2b-it-int8-convrot
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
