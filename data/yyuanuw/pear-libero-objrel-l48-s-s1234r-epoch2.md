# yyuanuw/PEAR-LIBERO-objrel-L48-S-s1234r-epoch2

## Resumen

PEAR-LIBERO-objrel-L48-S-s1234r-epoch2 es un checkpoint de investigacion publicado en Hugging Face por el usuario yyuanuw, correspondiente al segundo epoch de la ejecucion `objrelsuccL48_s1234r`. Segun la model card, se trata de una politica PEAR entrenada sobre LIBERO (una suite de manipulacion robotica) mediante fine-tuning con perdidas de prediccion de observacion y rejection sampling. Los pesos estan exportados en formato safetensors bajo la arquitectura etiquetada como `qwen3_5`, con 27.356.728.560 parametros totales almacenados y un tamano de repositorio de 54,7 GB.

El modelo esta orientado exclusivamente a investigacion y debe evaluarse con el harness de PEAR a bajo esfuerzo de razonamiento sobre los entornos LIBERO-Plus y LIBERO-PRO (configuracion `ext3500_p3k`). No incluye estado del optimizador, solo los pesos, lo que lo hace directamente cargable para inferencia o continuacion del entrenamiento, pero no permite reanudar la optimizacion tal cual.

Su relevancia actual es acotada: se trata de un artefacto experimental sin documentacion publica extensa, sin licencia declarada y sin resultados de benchmark publicados en la informacion disponible. Es util como referencia para quien reproduzca el flujo PEAR sobre LIBERO y necesite comparar checkpoints bajo el mismo protocolo de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; etiqueta de libreria `qwen3_5` (transformer de la familia Qwen) |
| Parametros totales | 27.356.728.560 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documenta GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como una politica PEAR fine-tuned para la suite LIBERO, entrenada con perdidas de prediccion de observacion y rejection sampling dentro de la ejecucion `objrelsuccL48_s1234r`, en su epoch 2. Los metadatos del Hub la etiquetan con el identificador de libreria `qwen3_5`, lo que sugiere que el backbone pertenece a la familia Qwen con un tamano de aproximadamente 27,3 mil millones de parametros, aunque el modelo no publica detalle sobre capas, atencion, numero de cabezas ni configuracion de contexto.

No se documentan en la informacion disponible el numero de tokens o episodios de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni innovaciones tecnicas concretas mas alla del uso de rejection sampling y perdidas de prediccion de observacion. El checkpoint exportado contiene unicamente pesos, sin estado del optimizador, y solo guarda el estado del segundo epoch, por lo que no sirve para reanudar el proceso de optimizacion de forma exacta.

## Capacidades

- Generacion de acciones dentro del dominio de manipulacion robotica de LIBERO, segun el rol de politica PEAR descrito en la model card.
- Prediccion de observaciones durante el entrenamiento mediante las perdidas indicadas.
- Evaluacion bajo el harness de PEAR en LIBERO-Plus y LIBERO-PRO (configuracion `ext3500_p3k`), explicitamente a bajo esfuerzo de razonamiento.
- Almacenamiento de pesos en safetensors compatible con la libreria `qwen3_5` del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso generico, visión ni audio.
- No se documentan capacidades multilingues.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Evaluacion reproducible en LIBERO-Plus: cargar el checkpoint con el harness de PEAR y la configuracion `ext3500_p3k` a bajo esfuerzo de razonamiento para obtener metricas directamente comparables con otros checkpoints de la misma ejecucion.
- Comparacion de checkpoints dentro de `objrelsuccL48_s1234r`: confrontar el epoch 2 con epochs posteriores o con variantes `objrel` para verificar el efecto del rejection sampling y de las perdidas de prediccion de observacion sobre la tasa de exito en tareas de manipulacion.
- Reproduccion experimental de PEAR: usar los pesos como punto de partida o como referencia de control en experimentos de investigadores que reimplementen el entrenamiento con perdidas de prediccion de observacion.
- Analisis de investigacion en politica de robot: estudiar el comportamiento de una politica de ~27,3 mil millones de parametros sobre tareas de LIBERO, con los pesos en un formato directo de carga mediante safetensors.
- Ablacion de esfuerzo de razonamiento: el checkpoint esta pensado para evaluarse a bajo esfuerzo de razonamiento, por lo que puede usarse como una de las condiciones de una comparativa de esfuerzos en el mismo harness.
- Reutilizacion del backbone para adaptacion con dominio obra: si el fin del proyecto es el procesamiento generico de texto, el backbone Qwen puede reutilizarse tras revisar la licencia, pero no se garantiza ningun rendimiento fuera del entorno LIBERO en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma publicada. Con 27.356.728.560 parametros y pesos safetensors en precision de 16 bits, la carga completa ronda los 54,7 GB (coincide con el tamano del repositorio), por lo que no cabe en GPU de consumo sin cuantizacion o sharding.
- GPU recomendadas: A100 de 80 GB o H100 de 80 GB para carga completa en 16 bits; multipley varios procesadores para repartir 27,3 B de parametros.
- Gama de consumo: no cabe en una RTX 4090 de 24 GB ni en una RTX 5090 tipica sin cuantizar; no se dispone de cuantizaciones publicadas por el autor.
- Opciones de despliegue: el autor indica el harness de PEAR; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint en concreto. Su carga en vLLM o equivalentes depende de la implementacion del modelo `qwen3_5`, no confirmada en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-S-s1234r-epoch2 | ~27,3 B | No disponible | No disponible | Pesos safetensors (solo epoch 2) |
| Otros checkpoints PEAR-LIBERO del mismo autor | No disponible | No disponible | No disponible | No disponible |
| LIBERO-Plus / LIBERO-PRO harness | No aplica | No disponible | No disponible | No disponible (se menciona en la model card) |

No disponible informacion sobre modelos comparables de la misma categoria (politicas PEAR entrenadas en LIBERO) en los datos proporcionados.

## Limitaciones y advertencias

- Es un checkpoint de investigacion y de un unico epoch de entrenamiento, sin garantia de convergencia ni de calidad en tareas fuera de LIBERO.
- No se publica licencia, por lo que el uso comercial no puede presumirse permisivo y debe consultarse al autor del repositorio.
- No se documentan idiomas soportados, contexto ni comportamiento fuera del dominio robótico.
- No se documentan sesgos conocidos ni informacion sobre alucinaciones; al ser una politica sobre un entorno simulado, esos riesgos se refieren al entorno LIBERO y no estan medidos aqui.
- El entrenamiento usa rejection sampling y perdidas de prediccion de observacion; cualquier extrapolacion a entornos reales requiere evaluacion propia.
- El flujo de evaluacion indicado por el autor es el harness PEAR con `ext3500_p3k` y bajo esfuerzo de razonamiento; no existe documentacion sobre otros protocolos.
- No hay cuantizaciones publicadas y los 54,7 GB de pesos completos exigen memoria de GPU significativa o sharding.
- Los metadatos no confirman pipeline, download status ni likes; el repositorio figura sin descargas publicas registradas.

## Enlaces

- https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-S-s1234r-epoch2
