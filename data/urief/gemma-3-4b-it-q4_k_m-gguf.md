# Urief/gemma-3-4b-it-Q4_K_M-GGUF

## Resumen

Esta ficha describe la cuantizacion GGUF Q4_K_M del modelo google/gemma-3-4b-it, publicada en el Hub por el usuario Urief bajo el identificador Urief/gemma-3-4b-it-Q4_K_M-GGUF. Se trata de una conversion del checkpoint oficial de Google Gemma 3 en su variante instructiva de 4.000 millones de parametros al formato GGUF, realizada con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai. El modelo conserva la modalidad image-text-to-text del original, es decir, acepta entradas de imagen y texto y genera texto.

Gemma 3 es la tercera generacion de la familia Gemma de Google DeepMind, una linea de modelos abiertos derivados de la investigacion de Gemini. La variante 4B-it esta pensada para despliegue en hardware modesto manteniendo capacidades multimodales y conversacionales. Esta cuantizacion concreta reduce el peso del checkpoint a aproximadamente 2,5 GB de repositorio, lo que permite ejecutarlo en GPUs de consumo y en CPU.

La relevancia de esta publicacion es practica: ofrece una version lista para llama.cpp, Ollama u otros motores compatibles con GGUF, con la ventaja de que el formato Q4_K_M equilibra tamano y fidelidad respecto al modelo original en safetensors. No obstante, la model card es generica y remite integramente a la ficha del modelo base, sin documentacion adicional propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (hereda la de google/gemma-3-4b-it); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 3.880.099.328 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de la model card usa -c 2048, pero no define el maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este repositorio) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base declara soporte multilingue amplio, pero esta ficha no detalla la lista) |
| Licencia | gemma (Gemma Terms of Use de Google) |
| Formato de pesos | GGUF (fichero gemma-3-4b-it-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3 con capacidad multimodal de entrada (imagen y texto) y salida de texto. Esta publicacion no entrena ni ajusta el modelo: unicamente aplica la cuantizacion Q4_K_M de llama.cpp sobre los pesos oficiales, por lo que la arquitectura, los datos de entrenamiento y las tecnicas de alineacion son los del checkpoint de Google, no los de esta conversion.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas especificas de esta variante. La unica transformacion realizada es la conversion a GGUF con cuantizacion de 4 bits en modo K_M, que mantiene determinadas capas en mayor precision para preservar calidad.

## Capacidades

- Generacion de texto conversacional en modo instructivo (pipeline image-text-to-text).
- Comprension de imagenes combinadas con texto como entrada, heredada del modelo base multimodal.
- Razonamiento y respuesta a instrucciones en formato chat.
- Capacidades multilingues heredadas de Gemma 3 (lista concreta de idiomas no disponible en esta ficha).
- Compatibilidad con motores llama.cpp, tanto en CLI (llama-cli) como en servidor (llama-server).
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada para esta variante.

## Casos de uso

- Prototipado local de asistentes multimodales: permite probar en un portatil o estacion de trabajo con GPU de consumo la combinacion de imagen y texto sin depender de APIs, gracias al peso reducido del GGUF Q4_K_M.
- Descripcion de imagenes en flujos internos: se puede integrar llama-server con el fichero GGUF para generar descripciones o etiquetas de imagenes en pipelines de catalogacion.
- Chatbots de soporte en entornos sin conectividad: al ejecutarse en local con llama.cpp, sirve para asistentes conversacionales en escenarios con requisitos de privacidad o sin acceso a internet.
- Educacion y experimentacion: util para cursos y talleres donde se necesita un modelo instructivo pequeno y multimodal que quepa en hardware asequible.
- Evaluacion comparativa de cuantizaciones: sirve como referencia Q4_K_M frente al checkpoint original en safetensors para medir perdida de calidad en tareas concretas.
- Pruebas de integracion con llama.cpp: util para validar despliegues con llama-cli y llama-server antes de escalar a variantes mayores de Gemma 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3,5 GB con Q4_K_M, considerando pesos y cache KV para contextos moderados (estimacion orientativa; no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. En entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, incluidas muchas integradas y portatiles con GPU discreta modesta; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y otros motores compatibles con GGUF. vLLM y TGI no son la via natural para este fichero GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Urief/gemma-3-4b-it-Q4_K_M-GGUF (esta ficha) | 3,88 B | No disponible | Imagen + texto | Gemma | GGUF Q4_K_M |
| google/gemma-3-4b-it (original) | 3,88 B | No disponible en esta ficha | Imagen + texto | Gemma | Safetensors |
| Otras cuantizaciones GGUF de gemma-3-4b-it | 3,88 B | No disponible | Imagen + texto | Gemma | GGUF (distintos niveles Q) |

La comparacion con alternativas de otros fabricantes (por ejemplo, modelos pequenos multimodales de otras familias) no se puede completar con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es generica y remite al modelo base; no documenta el proceso de cuantizacion ni posibles degradaciones de calidad respecto al original.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos en safetensors; el impacto concreto en tareas multimodales no esta medido en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones especificas para esta variante.
- Sesgos conocidos del modelo base no documentados en esta ficha.
- La licencia Gemma impone condiciones de uso (terminos de Google) y requiere aceptacion del acceso restringido en el Hub; conviene revisar las restricciones para uso comercial antes de desplegar.
- El repositorio no incluye informacion sobre idiomas soportados ni sobre el contexto maximo; el ejemplo de la model card usa -c 2048, que no debe interpretarse como limite del modelo.
- El identificador del repositorio en la model card (gsxrchris/...) no coincide con el del Hub (Urief/...), lo que puede generar confusion al descargar; verificar siempre la ruta correcta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Urief/gemma-3-4b-it-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
