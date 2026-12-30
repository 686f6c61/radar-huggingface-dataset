# turkishai/modernbert-tr-massive-intent

## Resumen

`turkishai/modernbert-tr-massive-intent` es un espejo (mirror) del modelo `ytu-ce-cosmos/modernbert-tr-massive-intent`, un clasificador de texto en turco basado en la arquitectura ModernBERT y entrenado por YTÜ COSMOS para la tarea de deteccion de intenciones (intent classification) sobre el conjunto de datos MASSIVE en turco. El modelo distingue entre 60 intenciones diferentes, como demuestra el ejemplo de la model card donde separa correctamente las etiquetas `alarm_set` y `alarm_remove` en peticiones con la misma hora pero distinta accion.

El repositorio `turkishai/modernbert-tr-massive-intent` no ha sido entrenado por Turkish AI: se trata de una copia publicada con una model card en turco, un experimento documentado y material adicional, mientras que los pesos son identicos a los de la version original. El modelo cuenta con 149.374.524 parametros, esta publicado bajo licencia Apache 2.0 y su unico idioma soportado es el turco.

Su relevancia practica reside en que ofrece una solucion ligera y especifica para clasificacion de intenciones en turco, un idioma con menos recursos que el ingles, util para construir asistentes conversacionales, sistemas de enrutamiento de peticiones o pipelines de agentes que necesitan interpretar la intencion del usuario antes de ejecutar una accion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.374.524 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX (cuantizado); el modelo base aparece referenciado como `base_model:quantized` |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien disponible en ONNX) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT, un encoder transformer de la familia BERT con mejoras de eficiencia introducidas en 2024 (entre ellas rotatory positional embeddings y atencion con ventana deslizante y atencion global alternadas, aunque los detalles concretos de configuracion no estan disponibles en la informacion proporcionada). El modelo tiene una cabeza de clasificacion de texto configurada para 60 etiquetas de intencion.

Segun la model card, el entrenamiento fue realizado por YTÜ COSMOS utilizando la familia de datos de `mrbesher/massive-tr`, un conjunto derivado de MASSIVE en turco con anotaciones de intencion. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El repositorio de Turkish AI es un mirror: los archivos de pesos no se han modificado respecto al modelo original.

## Capacidades

- Clasificacion de intenciones en turco entre 60 etiquetas distintas (por ejemplo `alarm_set`, `alarm_remove`).
- Generacion de logits por clase para seleccionar la intencion mas probable.
- Procesamiento de texto en turco de una sola frase o turno corto.
- Compatibilidad con la libreria `transformers` y con `text-embeddings-inference`.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Exportacion a ONNX para inferencia en CPU o entornos sin GPU.
- No soporta tool calling, agentes multi-paso, vision ni audio, dado que es un modelo de clasificacion pura.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- **Enrutamiento de peticiones en asistentes de voz o chat en turco**: el modelo clasifica cada turno del usuario en una de las 60 intenciones y el sistema dirige la peticion al modulo o skill correspondiente. Es adecuado porque la clasificacion es rapida y barata en comparacion con un LLM generativo.
- **Deteccion de comandos en aplicaciones de dispositivo (alarma, recordatorio, calendario)**: tal como demuestra la model card con `alarm_set` y `alarm_remove`, el modelo puede distinguir acciones muy parecidas sobre un mismo objeto, lo que permite mapear la intencion a una funcion concreta.
- **Pipelines de agentes que requieren seleccion previa de herramienta**: antes de invocar un LLM grande, el clasificador puede determinar la intencion y reducir el numero de herramientas candidatas, disminuyendo coste y latencia.
- **Analisis de conversaciones y etiquetado masivo en turco**: se puede procesar en lote historicos de tickets o mensajes de atencion al cliente para asignar intenciones y construir estadisticas de demanda.
- **Microservicio de inferencia en CPU**: al estar disponible en ONNX y con 149 millones de parametros, puede desplegarse en un contenedor sin GPU para clasificar peticiones de baja latencia en produccion.
- **Filtrado previo en chatbots multilingues**: para la rama turca, el clasificador decide si la consulta corresponde a una intencion soportada antes de delegar en un modelo generativo, evitando respuestas fuera de dominio.
- **Validacion de prototipos academicos sobre MASSIVE-tr**: investigadores que quieran reproducir o comparar experimentos pueden usar este mirror y el dataset `mrbesher/massive-tr` como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un experimento cualitativo con dos peticiones (crear y borrar una alarma a la misma hora) que el modelo clasifica correctamente, pero el propio autor advierte explicitamente de que esa prueba no refleja la tasa de exito general.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 300 MB para los pesos (149,4 M de parametros), mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en int8 u ONNX cuantizado: por debajo de 200 MB, apto para CPU.
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A10, L4, A100, H100). El modelo no requiere GPU dedicada.
- Cabe en GPU consumer y en CPU: si, incluso en portatiles modestos.
- Opciones de despliegue: `transformers` (pipeline de text-classification), ONNX Runtime, `text-embeddings-inference` (etiqueta oficial del repositorio) y endpoints gestionados compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkishai/modernbert-tr-massive-intent` | 149,4 M | no disponible | Clasificacion de intenciones (60 clases, turco) | Apache 2.0 | Hugging Face |
| `ytu-ce-cosmos/modernbert-tr-massive-intent` | 149,4 M | no disponible | Igual (modelo original) | Apache 2.0 | Hugging Face |
| `mBERT` (bert-base-multilingual-cased) | ~178 M | 512 | Clasificacion general; no especifico de MASSIVE | Apache 2.0 | Hugging Face |
| `XLM-RoBERTa-base` | ~278 M | 512 | Clasificacion multilingue; no especifico de MASSIVE | MIT | Hugging Face |

No hay modelos comparables con resultados publicados en la informacion disponible para esta tarea concreta en turco.

## Limitaciones y advertencias

- El modelo esta especializado unicamente en turco; no se ha entrenado ni evaluado para otros idiomas.
- Solo clasifica entre las 60 intenciones definidas en MASSIVE-tr; cualquier peticion fuera de ese conjunto se asignara igualmente a una de las clases disponibles.
- Sesgos: no se ha publicado un analisis de sesgos en la informacion disponible. Al derivar de MASSIVE-tr, puede heredar los sesgos y la distribucion del dataset original.
- Riesgo de alucinacion: no aplica en sentido generativo (no produce texto libre), pero puede producir falsos positivos asignando una intencion incorrecta cuando la entrada es ambigua.
- Es un mirror: no debe citarse como trabajo propio de Turkish AI. Las citas y atribuciones deben referirse a `ytu-ce-cosmos/modernbert-tr-massive-intent`.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; revisar los terminos del dataset `mrbesher/massive-tr` para usos derivados.
- El ejemplo cualitativo de la model card no constituye una evaluacion formal; se recomienda validar el modelo sobre el split de test del dataset antes de llevarlo a produccion.
- No se especifican la longitud maxima de contexto ni el procedimiento de cuantizacion aplicado; verificar en la configuracion del modelo original.

## Enlaces

- Repositorio del mirror: https://huggingface.co/turkishai/modernbert-tr-massive-intent
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-massive-intent
- Revision concreta del modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-massive-intent/tree/43f590d11a8fd3cfad84613de3ad91509fa2fc34
- Dataset MASSIVE en turco: https://huggingface.co/datasets/mrbesher/massive-tr
- Licencia: https://huggingface.co/turkishai/modernbert-tr-massive-intent/blob/main/LICENSE
- Recurso `KAYNAK.json` (versiones, hashes y fuentes): https://huggingface.co/turkishai/modernbert-tr-massive-intent/blob/main/KAYNAK.json
- Tarjeta web: https://turkishai-blog.static.hf.space/kartlar/modernbert-tr-massive-intent.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-arac-secimi.html
- Indice de modelos Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
