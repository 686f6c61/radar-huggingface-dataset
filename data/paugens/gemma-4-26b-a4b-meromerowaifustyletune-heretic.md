# Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic

## Resumen

Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic es un modelo de generacion de texto de tipo merge, derivado de un finetune previo del mismo autor (Gemma-4-26B-A4B-MeroMeroWaifuStyleTune) y orientado a escritura creativa, conversacion y estilo "waifu". El nombre indica una arquitectura basada en Gemma 4 con 26B de parametros totales y aproximadamente 4B activos (patron MoE, segun la nomenclatura A4B), lo que sugiere un modelo de mezcla de expertos con coste de inferencia reducido respecto a su tamano total.

El modelo esta etiquetado como "heretic", termino que en la comunidad suele asociarse a variantes con salvaguardas reducidas o modificadas, aunque no se proporciona documentacion tecnica que lo confirme. Su licencia declarada es Apache 2.0 y los idiomas soportados son japones e ingles. El acceso esta restringido (gated) en Hugging Face, por lo que requiere aceptar condiciones antes de la descarga.

La relevancia practica es limitada en el momento de redactar esta ficha: el repositorio registra 0 descargas y 0 likes, y no incluye informacion detallada de arquitectura, datos de entrenamiento ni benchmarks. Debe tratarse como un modelo experimental de nicho, no como una opcion de produccion contrastada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (nombre sugiere MoE derivado de Gemma 4) |
| Parametros totales | 26B (segun nombre del modelo) |
| Parametros activos | Aproximadamente 4B (segun nomenclatura A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un merge de dos variantes o de un finetune con otro checkpoint, segun las etiquetas `merge` y `base_model:finetune`. El checkpoint base es Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune, que a su vez deriva de la familia Gemma 4. La nomenclatura "26B-A4B" es consistente con un transformer de mezcla de expertos (MoE) con 26 mil millones de parametros totales y unos 4 mil millones activos por token, aunque la model card no detalla la configuracion de expertos, el numero de capas ni la dimension del modelo.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El sufijo "Heretic" sugiere una modificacion de las capas de seguridad o alineamiento, pero no hay documentacion que lo verifique. El finetune "MeroMeroWaifuStyleTune" apunta a un ajuste de estilo conversacional y creativo orientado a personajes de tipo waifu, probablemente con datos en japones e ingles.

## Capacidades

- Generacion de texto en japones e ingles.
- Escritura creativa y conversacion de estilo "waifu", segun la denominacion del finetune.
- Generacion conversacional multi-turno (etiqueta `conversational`).
- Capacidad de instrucciones (etiqueta `instruct`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades de codigo ni matematicas.

## Casos de uso

- Escritura creativa y narrativa en japones: el finetune esta orientado a estilo waifu y conversacion, por lo que encaja en generacion de dialogos y ficcion en japones, siempre que se acepte la falta de benchmarks publicados.
- Prototipos de personajes conversacionales: puede usarse para experimentar con bots de personaje en japones e ingles, aprovechando la etiqueta `conversational`, aunque sin garantias de calidad medible.
- Investigacion sobre merges de modelos: el checkpoint es util como caso de estudio de tecnicas de merge y de modificaciones "heretic" sobre modelos base Gemma 4.
- Experimentos de estilizacion de modelos MoE: permite evaluar como un finetune de estilo afecta a un modelo de 26B con 4B activos en terminos de fluidez y coherencia.
- Generacion de texto en entornos de bajo presupuesto de computo: si la arquitectura MoE se confirma, la inferencia activa de ~4B permite desplegarlo en GPU de gama media, aunque no hay datos de VRAM publicados.
- Base para nuevos finetunes comunitarios: al estar bajo Apache 2.0, puede servir como punto de partida para ajustes adicionales en japones o ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa para un MoE de 26B totales, la carga completa en FP16 rondaria los 52 GB, y en cuantizacion de 4 bits unos 13-15 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamano, un A100 80GB o H100 permitirian cargar los pesos completos en precision alta; una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva si el formato lo permite.
- Cabe en GPU de consumo: probablemente si con cuantizacion de 4 bits, pero no hay formatos GGUF ni cuantizaciones publicadas.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic | 26B totales / ~4B activos | No disponible | Apache 2.0 | Gated en Hugging Face |
| Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune | 26B totales / ~4B activos | No disponible | No disponible | Hugging Face |
| Familia Gemma 4 (modelos oficiales) | No disponible en esta ficha | No disponible | Terminos de Gemma | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el finetune de estilo waifu y la etiqueta "heretic" sugieren posibles sesgos de estilo y una reduccion o alteracion de salvaguardas.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni evaluaciones de seguridad publicadas.
- Limitaciones de contexto e idioma: solo se declaran japones e ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y el modelo base Gemma 4 puede imponer terminos adicionales que deben revisarse antes de uso comercial.
- Caveats para produccion: 0 descargas y 0 likes, sin documentacion tecnica ni benchmarks; no se recomienda su uso en produccion sin evaluacion propia.
- El termino "heretic" implica posiblemente una modificacion de las capas de seguridad; debe auditarse antes de cualquier despliegue publico.

## Enlaces

- Hugging Face: https://huggingface.co/Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune-Heretic
- Modelo base: https://huggingface.co/Paugens/Gemma-4-26B-A4B-MeroMeroWaifuStyleTune
