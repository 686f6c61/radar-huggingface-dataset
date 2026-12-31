# Strive-ai/Yawo-V07-2B-Instruct-GGUF

## Resumen

Yawo-V07-2B-Instruct-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de Strive-ai/Yawo-V07-2B-Instruct, un modelo de lenguaje de 2.614.341.888 parametros derivado de Gemma 2 2B Instruct y ajustado para el idioma ewe (codigo ISO `ee`), una lengua hablada en Ghana, Togo y Benin. Lo publica la organizacion Strive AI, que aporta los datos en ewe, el entrenamiento y la publicacion del modelo base.

El archivo GGUF ocupa 1,71 GB y se distribuye sin modificaciones respecto al fichero original `strive-ewe-v7-final-merged-q4_k_m.gguf`, procedente del repositorio jojonocode/Strive-Ewe-V7-Final-Merged-Q4_K_M-GGUF. La relevancia practica del modelo radica en que pone a disposicion de llama.cpp y Ollama un modelo conversacional en un idioma de bajos recursos, empaquetado en una cuantizacion de 4 bits que cabe en hardware muy modesto.

Esta ficha describe exclusivamente la cuantizacion Q4_K_M: el autor no publica datos de evaluacion (perplejidad ni ÈwéBench) para esta version cuantizada, por lo que el rendimiento respecto al modelo base no esta documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 2 2B Instruct (no se detalla la configuracion interna) |
| Parametros totales | 2.614.341.888 (2,61 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion incluida en el repositorio) |
| Idiomas soportados | Ewe (`ee`); hereda el soporte multilingue de Gemma 2 segun la arquitectura base, sin datos especificos en la model card |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF (`yawo-v07-2b-instruct-q4_k_m.gguf`, 1,71 GB) |

## Arquitectura y entrenamiento

El modelo es una derivacion de Gemma 2 2B Instruct, el modelo de Google DeepMind de 2.000 millones de parametros. La model card no detalla la arquitectura interna, la longitud de contexto, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Se indica unicamente que el modelo base es Strive-ai/Yawo-V07-2B-Instruct, con relacion `quantized`, y que Strive AI aporto los datos en ewe junto con el entrenamiento, mientras que Unsloth se utilizo para las herramientas de entrenamiento y la conversion a GGUF.

La innovacion tecnica de este repositorio es la cuantizacion en si: la conversion a Q4_K_M de los pesos originales, realizada con las utilidades de Unsloth y sin reentrenamiento posterior. No se ha publicado ninguna tecnica adicional como decodificacion especulativa, atencion lineal u otro mecanismo de optimizacion.

## Capacidades

- Generacion de texto conversacional en ewe, con plantilla de chat propia de la familia Instruct.
- Razonamiento y respuesta a instrucciones heredados de Gemma 2 2B Instruct.
- Generacion de codigo y matematicas: no documentado para esta version en ewe.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara `ee`; el resto de idiomas depende de lo que conserve el modelo base.
- Capacidad especial: ninguna adicional; el modelo no tiene vision ni audio.

## Casos de uso

- Demo local de conversacion en ewe: el fichero Q4_K_M de 1,71 GB se ejecuta con `llama-cli -hf Strive-ai/Yawo-V07-2B-Instruct-GGUF -p "Afi de ?" -n 128`, lo que permite probar el modelo en una portatil sin GPU dedicada.
- Integracion en aplicaciones con Ollama: configurando un Modelfile que apunte al GGUF descargado, el modelo se expone como servicio local para prototipos de asistente en ewe.
- Investigacion linguistica y conservacion de lenguas: generacion y correccion de textos en ewe para documentar vocabulario y frases de ejemplo, con revision humana de las salidas.
- Educacion en comunidades ewe-hablantes: asistente de practica de conversacion o de tareas escolares en ewe, siempre con verificacion del contenido por el riesgo de errores del modelo.
- Traduccion asistida como punto de partida: borradores de traduccion del ewe y hacia el ewe que despues revisa un hablante nativo, aprovechando que el modelo base de Gemma 2 maneja varios idiomas.
- Clasificacion y etiquetado de textos cortos en ewe: el tamano de 2B permite procesar lotes en CPU o en un solo GPU consumer para tareas de moderacion o tipificacion de mensajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que el deposito no aporta evaluaciones de perplejidad ni puntuacion ÈwéBench para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8-2,2 GB para inferencia completa en GPU con el fichero Q4_K_M de 1,71 GB mas la cache KV; el uso en CPU depende de la longitud de contexto.
- GPU recomendadas: no se especifican en la documentacion; cualquier GPU con 3 GB o mas de VRAM puede alojar la cuantizacion, y el modelo cabe con holgura en RTX 4090, RTX 3060, L4, T4 o A100.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con 3 GB o mas; incluso puede ejecutarse solo en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (comando documentado en la model card) y Ollama mediante Modelfile. No se mencionan vLLM ni TGI para formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Notas |
|---|---|---|---|---|---|---|
| Yawo-V07-2B-Instruct-GGUF | 2,61 mil millones | No disponible | GGUF Q4_K_M | Gemma Terms of Use | Sin benchmarks publicados | Derivado de Gemma 2 2B Instruct para ewe |
| Gemma 2 2B Instruct (modelo base de la familia) | 2,6 mil millones (cifra no detallada en la model card) | No disponible | safetensors, GGUF (convertido) | Gemma Terms of Use | Publicado por Google para el modelo original; no aplicable a esta cuantizacion | Multilingue general, no especializado en ewe |
| Strive-ai/Yawo-V07-2B-Instruct | 2,61 mil millones | No disponible | safetensors (probable) | Gemma Terms of Use | Sin benchmarks publicados | Modelo base en precision completa del que procede esta cuantizacion |

## Limitaciones y advertencias

- La model card advierte de que el modelo puede producir errores, repeticiones y respuestas incompletas; las salidas deben verificarse antes de cualquier uso relevante.
- No hay evaluaciones cuantitativas (perplejidad, ÈwéBench) de esta version cuantizada, por lo que la perdida de calidad frente al modelo base es desconocida.
- La licencia Gemma Terms of Use no es Apache 2.0 ni CC BY-NC 4.0: se aplican las restricciones de la seccion 3.2 y la politica de usos prohibidos de Google (https://ai.google.dev/gemma/prohibited_use_policy), que deben revisarse antes de un uso comercial.
- El idioma declarado es unicamente el ewe (`ee`); el comportamiento en castellano u otros idiomas no esta garantizado ni documentado.
- La longitud de contexto, la composicion del dataset de entrenamiento y los sesgos conocidos no se documentan.
- El repositorio tiene 0 descargas en el momento de la consulta y el fichero proviene de una republicacion de un tercero (jojonocode), lo que complica la trazabilidad de la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Strive-ai/Yawo-V07-2B-Instruct-GGUF
- Modelo base: https://huggingface.co/Strive-ai/Yawo-V07-2B-Instruct
- Organizacion Strive AI: https://huggingface.co/Strive-ai
- Sitio del proyecto Yawo: https://yawo.ai.strivenew.com
- Repositorio original de la cuantizacion: https://huggingface.co/jojonocode/Strive-Ewe-V7-Final-Merged-Q4_K_M-GGUF
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
