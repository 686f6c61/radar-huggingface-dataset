# vancoder1/asuka-voice

## Resumen

Asuka-voice es un conjunto de ficheros de voz para Pocket TTS, el motor de sintesis de voz (text-to-speech) de Kyutai. No se trata de un modelo de lenguaje ni de un modelo TTS completo, sino de un paquete de embeddings o voces preentrenadas en formato safetensors que se cargan sobre Pocket TTS para dotar al asistente AsukaAI de distintas "emociones" o estados de animo (feliz, burlona, suave, molesta y sonrojada). El autor es vancoder1 y el repositorio tiene un tamano de aproximadamente 0,1 GB.

El problema que resuelve es concreto: permitir que un asistente conversacional cambie el tono de su voz segun el contexto emocional sin necesidad de reentrenar el motor TTS. Cada variante se genero leyendo unas lineas con la emocion deseada mediante Chatterbox (de Resemble AI, licencia MIT) usando la voz "jane", y despues se convirtio la grabacion resultante en una voz compatible con Pocket TTS.

Es relevante por su caracter practico y su licencia permisiva (CC BY 4.0), pero conviene subrayar que su alcance es muy limitado: no es un modelo autonomo, depende por completo de Pocket TTS, no declara idiomas soportados y no publica benchmarks. Su interes es, por tanto, el de un recurso complementario para proyectos de asistentes de voz, no el de un modelo evaluable por rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ficheros de voz para el motor Pocket TTS de Kyutai) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`jane/<mood>.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo con arquitectura propia, sino un conjunto de ficheros de voz en formato safetensors que se cargan del mismo modo que las voces nativas de Pocket TTS. Cada fichero corresponde a una variante emocional de la voz "jane": una por cada estado de animo (feliz, burlona, suave, molesta y sonrojada).

El proceso de creacion descrito en la model card es el siguiente: se leyeron unas lineas con la emocion correspondiente usando Chatterbox (MIT) con la voz "jane", y la grabacion resultante se transformo en una voz de Pocket TTS. La voz "jane" procede del corpus VCTK (hablante p339, CC BY 4.0). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Sintesis de voz expresiva: proporciona cinco variantes emocionales (feliz, burlona, suave, molesta y sonrojada) de una misma voz para Pocket TTS.
- Integracion directa con Pocket TTS: los ficheros se cargan igual que las voces propias del motor.
- Uso previsto en el asistente AsukaAI, que selecciona la variante segun el contexto conversacional.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingues: no disponibles (no se declara idioma alguno).

## Casos de uso

- Asistente conversacional con voz emocional: AsukaAI puede alternar entre las cinco variantes para reflejar el tono adecuado en cada turno de la conversacion, aprovechando que los ficheros se cargan como voces nativas de Pocket TTS.
- Prototipado de interfaces de voz: un desarrollador puede integrar las variantes en un prototipo de Pocket TTS para evaluar como percibe el usuario los cambios de emocion sin grabar locuciones propias.
- Demos de TTS expresivo: util para mostrar en articulos o videos la diferencia entre estados de animo con una unica voz de referencia.
- Pruebas de interaccion persona-agente: permite estudiar el efecto de la prosodia emocional en la percepcion del asistente en entornos controlados.
- Recurso educativo sobre TTS: sirve para ilustrar el flujo Chatterbox -> Pocket TTS descrito en la model card.
- Base para variantes propias: dado que la licencia es CC BY 4.0, un equipo puede reutilizar los ficheros como punto de partida de sus propias voces emocionales, respetando la atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del motor Pocket TTS, no de este repositorio (0,1 GB de pesos).
- GPU recomendadas: no disponibles; deben consultarse los requisitos de Pocket TTS.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria pocket-tts; no se documentan otros runners (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vancoder1/asuka-voice | Ficheros de voz para Pocket TTS | no disponible | no aplica | CC BY 4.0 | Hugging Face |
| kyutai/pocket-tts | Motor TTS de Kyutai | no disponible | no aplica | CC BY 4.0 | Hugging Face |
| Voces nativas de Pocket TTS | Voces de referencia del motor | no disponible | no aplica | CC BY 4.0 | Hugging Face |
| resemble-ai/chatterbox | Modelo TTS usado para generar las grabaciones | no disponible | no aplica | MIT | GitHub |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Pocket TTS para funcionar y no puede evaluarse de forma aislada.
- No se declaran idiomas soportados; el uso en castellano no esta garantizado por la documentacion.
- No hay benchmarks ni metricas objetivas de calidad o naturalidad de las voces.
- Al derivar de la voz "jane" del corpus VCTK, hereda las condiciones de atribucion de dicho corpus (CC BY 4.0).
- Se aplican los terminos de uso prohibido de Pocket TTS: prohibida la suplantacion de voz sin consentimiento, el engano, el fraude y cualquier uso ilegal o danino.
- Riesgo de uso indebido en sintesis de voz: aunque la licencia es permisiva, la clonacion o imitacion de personas reales sin consentimiento queda expresamente excluida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- No se documenta el proceso de control de calidad de las grabaciones originales ni de las conversiones a Pocket TTS.

## Enlaces

- Hugging Face: https://huggingface.co/vancoder1/asuka-voice
- Pocket TTS (Kyutai): https://huggingface.co/kyutai/pocket-tts
- Repositorio Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- AsukaAI: https://github.com/vancoder1/AsukaAI
- Chatterbox (Resemble AI): https://github.com/resemble-ai/chatterbox
- Corpus VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Terminos de uso prohibido de Pocket TTS: https://huggingface.co/kyutai/pocket-tts#prohibited-use
