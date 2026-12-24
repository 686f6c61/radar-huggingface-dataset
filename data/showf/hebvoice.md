# showf/hebvoice

## Resumen

HebVoice es un catalogo de 12 embeddings de estilo de voz (ficheros `voices/*.json`) disenados para el motor de sintesis de voz BlueV3, version 3.0.1, desarrollado por Maxim Melichov a traves de su proyecto BlueTTS. El repo lo mantiene el usuario showf y no es un modelo de texto a voz autonomo: los ficheros de estilo no hacen nada sin el modelo BlueV3 subyacente.

El paquete incluye voces masculinas y femeninas en hebreo, entre ellas `jonathan_pro_dp`, presentada como la voz de produccion del autor. Todas las voces se construyeron mezclando las voces integradas en BlueV3, derivadas de hablantes de LibriTTS-R, sin grabacion ni clonacion propia. El autor advierte de que `jonathan_pro_dp` se ha trasladado al repositorio `kolai-he/KolAI-Voice` (mismo fichero, licencia MIT) y que este catalogo ya no se actualiza.

Su relevancia es practica: ofrece estilos de voz hebreos listos para usar con una pila TTS concreta, lo que ahorra ajustes de prosodia a quien monte un servidor de voz en hebreo. El repo se publico el 18 de diciembre de 2026 y se actualizo el 23 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neural autonomo; son embeddings de estilo de voz (JSON) para el motor TTS BlueV3 / BlueTTS 3.0.1 |
| Parametros totales | No disponible (los ficheros de estilo no aportan parametros de red; los parametros del motor BlueV3 no se indican) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo text-to-speech; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | No disponible (los estilos son JSON; el modelo BlueV3 se distribuye como ONNX segun el enlace `BlueV3-onnx`) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | MIT |
| Formato de pesos | Ficheros JSON de embedding de estilo (`voices/*.json`); el motor base BlueV3 se ofrece en ONNX |

## Arquitectura y entrenamiento

HebVoice no entrena red alguna: empaqueta 12 ficheros JSON con embeddings de estilo de voz mezclados a partir de las voces integradas en BlueV3. El motor de sintesis es BlueTTS / BlueV3, un sistema text-to-speech desarrollado por Maxim Melichov, del que esta ficha no dispone de detalles de arquitectura, numero de parametros ni datos de entrenamiento. Los parametros de sintesis recomendados son `total_step=16`, `cfg_scale=3.5` y `pace_blend=0.15`, con un rendimiento comunicado de aproximadamente 110 ms por frase en GPU CUDA.

El autor indica que las voces integradas en BlueV3 proceden de hablantes de LibriTTS-R (Koizumi et al., 2023, CC BY 4.0) y que la atribucion debe mantenerse al reutilizarlas. No hubo grabacion ni clonacion de hablantes por parte del autor para crear estas mezclas. Para la conversion grafema-fonema y el vocalizado (nikud) en hebreo, el autor recomienda emparejar el paquete con el modelo `kolai-he/KolAI-Nikud`. No se informa de tecnicas de RLHF, DPO, decodificacion especulativa ni atencion lineal.

Las voces incluidas son: masculinas `jonathan_pro_dp`, `jonathan_warm`, `jonathan_radio`, `jonathan_calme`, `daniel_pro`, `david_profond`, `ariel_dynamique` y `michael_narrateur`; femeninas `noa_douce`, `maya_studio`, `shira_claire` y `tamar_pro`.

## Capacidades

- Sintesis de voz en hebreo con 12 estilos de voz distintos, con timbres masculinos y femeninos.
- Mezcla de prosodia y timbre mediante los embeddings JSON, sin reentrenamiento.
- Uso como complemento del motor BlueV3 / BlueTTS 3.0.1, que realiza la inferencia real.
- Integracion con `kolai-he/KolAI-Nikud` para G2P y vocalizado en hebreo, requisito practico para una pronunciacion correcta.
- No se documenta soporte de razonamiento, generacion de texto, codigo, vision, tool calling, agentes, modo de pensamiento, traduccion ni capacidades multilingues.
- No se documenta control de emociones, marcas de estilo SSML ni clonacion de voz por referencia.

## Casos de uso

- Narracion automatizada de contenido en hebreo: el estilo `jonathan_narrateur` (`michael_narrateur`) y los estilos `jonathan_radio` o `david_profond` permiten generar locuciones de audiolibros, boletines o podcast con una voz estable y consistente.
- Asistentes de voz y atencion al cliente en hebreo: los estilos `noa_douce`, `maya_studio` o `tamar_pro` aportan voces femeninas suaves o de estudio adecuadas para respuestas de IVR y agentes conversacionales que se sirvan por API.
- Locucion de noticias y contenidos informativos: `jonathan_radio` y `ariel_dynamique` estan pensados para un registro informativo y dinamico, utiles en boletines generados periodicamente.
- Doblaje y videos corporativos: `jonathan_pro_dp` se presenta como la voz de produccion del autor, combinando timbre y prosodia consensuada, y sirve para narraciones de marca con calidad de produccion.
- Accesibilidad y lecturas de documentos: conversores de texto a audio para lectores de pantalla, articulos web o PDF en hebreo, usando un estilo calmo (`jonathan_calme`) para escucha prolongada.
- Aprendizaje de idiomas y biblicos: generacion de materiales de escucha en hebreo con distintos hablantes virtuales para practicar comprension auditiva, siempre acompasado del modelo de nikud para una pronunciacion correcta.
- Demos y prototipos: el notebook de Colab permite evaluar los 12 estilos sin infraestructura propia antes de desplegar el servidor GPU en Docker o Vast.ai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento comunicado por el autor es una latencia aproximada de 110 ms por frase en GPU CUDA con los parametros recomendados (`total_step=16`, `cfg_scale=3.5`, `pace_blend=0.15`). No se ofrecen MOS, WER, CER ni metricas comparativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM: no disponible; depende del motor BlueV3, cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: no disponibles; el autor solo menciona ejecucion en GPU CUDA para la latencia comunicada.
- Consumer GPU: no disponible; no se indica si cabe en GPU de consumo.
- Despliegue: servidor GPU mediante Docker, Vast.ai o API (repo `showf68/hebvoice`), demo en Google Colab y enlace a BlueV3 en ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un TTS.
- Latencia y throughput: aproximadamente 110 ms por frase en CUDA; el throughput por frases por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HebVoice (este repo) | 12 embeddings de estilo JSON para BlueV3 | No disponible | No aplica | 110 ms/frase en CUDA (dato del autor) | MIT | HF, 0 descargas, 0 likes |
| BlueV3 / BlueTTS 3.0.1 | Motor TTS base sobre el que funcionan los estilos | No disponible | No aplica | No disponible | No disponible | Repo `notmax123/BlueV3-onnx`, GitHub y bluetts.com |
| KolAI-Voice | Repositorio que aloja la voz `jonathan_pro_dp` | No disponible | No aplica | No disponible | MIT | HF `kolai-he/KolAI-Voice` |
| KolAI-Nikud | Modelo auxiliar de G2P / nickud en hebreo | No disponible | No aplica | No disponible | No disponible | HF `kolai-he/KolAI-Nikud` |

## Limitaciones y advertencias

- Los ficheros de estilo no son autonomos: sin el motor BlueV3 instalado no producen voz alguna.
- Catalogo sin mantenimiento activo segun el propio autor; `jonathan_pro_dp` se ha movido a `kolai-he/KolAI-Voice` (mismo fichero byte a byte, MIT) y este repo no se actualiza.
- Cobertura linguistica limitada al hebreo (`he`), con dependencia practica de un modelo externo de nikud para una pronunciacion fiable.
- Las voces derivan de hablantes de LibriTTS-R (CC BY 4.0): es obligatorio mantener la atribucion al reutilizarlas.
- Licencia MIT declarada, pero los derechos de las voces de origen deben respetarse; no constan restricciones adicionales de uso comercial en la informacion proporcionada.
- Sin documentacion sobre sesgos, acento o dialecto de las voces, ni sobre estabilidad ante textos largos.
- Con 0 descargas y 0 likes, no hay evidencia publica de calidad en produccion mas alla de la afirmacion del autor.
- No se han publicado benchmarks objetivos que permitan comparar la fidelidad o naturalidad con otros sistemas TTS.

## Enlaces

- Hugging Face: https://huggingface.co/showf/hebvoice
- Repositorio del servidor GPU: https://github.com/showf68/hebvoice
- Demo en Google Colab: https://colab.research.google.com/github/showf68/hebvoice/blob/main/colab/HebVoice_demo.ipynb
- Portal de modelos de IA en hebreo: https://showf68.github.io/hebstt/
- BlueTTS en GitHub: https://github.com/maxmelichov/BlueTTS
- BlueV3 (ONNX): https://huggingface.co/notmax123/BlueV3-onnx
- Web de BlueTTS: https://bluetts.com
- Autor de BlueTTS en Hugging Face: https://huggingface.co/notmax123
- KolAI-Voice: https://huggingface.co/kolai-he/KolAI-Voice
- KolAI-Nikud: https://huggingface.co/kolai-he/KolAI-Nikud
- LibriTTS-R (OpenSLR): https://www.openslr.org/141/
