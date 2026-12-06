# salisai/thermalsight-qwen3vl-4b-thermal

## Resumen

ThermalSight es un adaptador LoRA junto con un proyector multimodal para el modelo base Qwen/Qwen3-VL-4B-Instruct, desarrollado por salisai. Su proposito es especializar un modelo vision-lenguaje de proposito general en el dominio de imagenes termicas (infrarrojo lejano), concretamente en tareas de conteo de personas, localizacion de personas mediante cajas delimitadoras en formato JSON y descripcion de escenas termicas. Resuelve el problema de que los VLM genericos rinden de forma deficiente sobre imagenes termicas, donde la apariencia visual difiere radicalmente del RGB.

El adaptador se entrena sobre el split termico de FLIR ADAS v2, un conjunto de referencia en vision termica para automocion, con 20.372 muestras de entrenamiento y 1.144 de validacion, con splits disjuntos a nivel de video para evitar fuga de informacion. El resultado es un incremento medible frente al modelo base en cero disparos: la exactitud de conteo exacto pasa de 0,452 a 0,522, la exactitud con tolerancia de mas o menos uno sube de 0,697 a 0,863 y el MAE de conteo baja de 1,118 a 0,644.

Es relevante porque demuestra un patron de bajo coste (un adaptador PEFT sobre un VLM de 4B) para llevar modelos multimodales a dominios de sensores especificos sin reentrenar desde cero. La licencia Apache 2.0 y el tamano reducido del repositorio (0,4 GB) facilitan su adopcion, aunque el modelo esta acotado estrictamente al dominio termico y no ha sido entrenado con RGB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA + proyector sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (el adaptador ocupa 0,4 GB; el modelo base Qwen3-VL-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA mas un proyector) montado sobre el VLM Qwen3-VL-4B-Instruct. No se trata de un modelo completo, sino de pesos adicionales que se cargan junto al modelo base mediante la libreria `peft`. El proyector adapta la representacion visual para el dominio termico, mientras que las matrices LoRA ajustan las capas del transformer a las tareas objetivo. La integracion se realiza con `AutoModelForImageTextToText` y `PeftModel.from_pretrained`.

El entrenamiento utiliza el split termico de FLIR ADAS v2, con 20.372 muestras de entrenamiento y 1.144 de validacion, y splits de entrenamiento, validacion y test disjuntos a nivel de video. La definicion de persona contable es una altura minima de 24 pixeles en la entrada redimensionada del modelo. Las tareas cubiertas son conteo de personas, grounding con cajas en coordenadas relativas 0-1000 y descripcion de escenas termicas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Conteo de personas en imagenes termicas, con salida de numero entero.
- Grounding de personas: devuelve cajas delimitadoras en JSON con el formato `[{"bbox_2d": [x1, y1, x2, y2], "label": "person"}]` y coordenadas normalizadas 0-1000 relativas a la imagen.
- Descripcion de escenas termicas.
- Razonamiento multimodal vision-lenguaje heredado del modelo base Qwen3-VL-4B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador (heredable del base, pero no verificado).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: especializacion en infrarrojo lejano (termico), no entrenado en RGB.

## Casos de uso

- Conteo de personas en vigilancia nocturna: el adaptador logra una exactitud exacta de 0,896 en escenas nocturnas del conjunto de test, lo que lo hace adecuado para monitorizar aforo en entornos con poca luz donde las camaras RGB fallan.
- Deteccion de personas en sistemas de automocion y ADAS: con precision de 0,780 y recall de 0,662 a IoU 0,5 sobre FLIR ADAS v2, puede integrarse en pipelines de percepcion para alertar de peatones en condiciones de baja visibilidad.
- Analisis de imagenes de camaras termicas en industria: para inspeccion de presencia humana en zonas restringidas o de riesgo, usando el conteo y el grounding para localizar operarios.
- Descripcion automatica de escenas termicas: generacion de informes textuales de lo observado en una imagen infrarroja, util para documentacion o triaje en centros de control.
- Busqueda y anotacion asistida de datasets termicos: el grounding en coordenadas 0-1000 permite preanotar cajas de personas para revision humana en flujos de etiquetado.
- Prototipado rapido de aplicaciones de vision termica: al ser un adaptador de 0,4 GB sobre un base de 4B con licencia Apache 2.0, permite desplegar un VLM especializado en hardware moderado sin reentrenar desde cero.
- Investigacion en adaptacion de dominio de VLM: sirve como referencia reproducible de como un LoRA mas proyector mejora tareas especificas de sensor frente al modelo base en cero disparos.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo base en cero disparos con ThermalSight sobre el conjunto de test termico.

| Benchmark | Metrica | Base (zero-shot) | ThermalSight |
|---|---|---|---|
| test_count_thermal | Exact count accuracy | 0,452 | 0,522 |
| test_count_thermal | Within ±1 accuracy | 0,697 | 0,863 |
| test_count_thermal | Count MAE (menor es mejor) | 1,118 | 0,644 |
| test_detect_thermal | Precision@0.5 | 0,612 | 0,780 |
| test_detect_thermal | Recall@0.5 | 0,526 | 0,662 |
| test_detect_thermal | F1@0.5 | 0,565 | 0,716 |
| test_detect_thermal | Mean IoU | 0,702 | 0,784 |

Desglose de conteo por numero de personas (test_count_thermal, n=900):

| Rango de conteo | n | Exactitud exacta | Exactitud ±1 |
|---|---|---|---|
| 0 | 150 | 0,740 | 0,973 |
| 1 | 200 | 0,875 | 0,980 |
| 2 | 200 | 0,370 | 0,985 |
| 3-5 | 200 | 0,425 | 0,755 |
| 6-9 | 150 | 0,167 | 0,580 |

Desglose de deteccion por momento del dia (test_detect_thermal, IoU 0,5):

| Momento | Precision | Recall | F1 |
|---|---|---|---|
| Noche | 0,990 | 0,990 | 0,990 |
| Dia | 0,840 | 0,849 | 0,845 |
| Amanecer/atardecer | 0,702 | 0,589 | 0,640 |
| Desconocido | 0,808 | 0,341 | 0,480 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al montar sobre Qwen3-VL-4B-Instruct, el consumo depende del modelo base y de la cuantizacion elegida. El adaptador en si ocupa 0,4 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; un modelo base de 4B es candidato a ejecutarse en GPUs de consumo con cuantizacion, pero no se aportan datos verificados.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y `peft` (`PeftModel.from_pretrained`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros adaptadores termicos comparables ni de resultados de modelos alternativos sobre el mismo conjunto de evaluacion. La comparacion directa disponible es con el propio modelo base en cero disparos (ver seccion de benchmarks).

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThermalSight (este) | Adaptador sobre base 4B | No disponible | Conteo, grounding, descripcion termica | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4B | No disponible | VLM general | No disponible en esta ficha | Hugging Face |
| Alternativas termicas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Adaptador exclusivamente termico: no ha sido entrenado con imagenes RGB, por lo que su uso en RGB no esta garantizado.
- El conteo excluye por diseno a personas muy pequenas o lejanas (altura inferior a 24 px en la entrada redimensionada).
- El grounding se aprende a partir de datos de instruccion, no de un detector denso, lo que limita su precision frente a detectores especializados.
- Rendimiento desigual segun el momento del dia: el F1 de deteccion cae a 0,640 en amanecer/atardecer y el recall a 0,341 en escenas de momento desconocido.
- Baja exactitud en conteos altos: 0,167 de exactitud exacta en el rango 6-9 personas.
- Riesgo de alucinacion inherente a los VLM: las descripciones de escena y las cajas pueden no corresponder a objetos reales.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct y del dataset FLIR ADAS v2.
- Para produccion: validar el adaptador sobre el dominio concreto, dado que la evaluacion se limita a FLIR ADAS v2.

## Enlaces

- Hugging Face: https://huggingface.co/salisai/thermalsight-qwen3vl-4b-thermal
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento: FLIR ADAS v2 (split termico), referencia no enlazada en la informacion disponible
- Demo: Gradio Space companion mencionado en la model card (URL no proporcionada)
