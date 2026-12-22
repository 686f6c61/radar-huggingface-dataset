# shimatti0303/rino-wan-v2-low-temp-20261222-k7m2qx

## Resumen

`shimatti0303/rino-wan-v2-low-temp-20261222-k7m2qx` es un LoRA (adaptador de bajo rango) para el modelo de generacion de video imagen-a-video Wan-AI/Wan2.2-I2V-A14B, publicado por el usuario shimatti0303 el 22 de diciembre de 2026. No es un modelo independiente: es un adaptador de ~0,9 GB que se aplica sobre los pesos base de Wan 2.2 I2V A14B para inducir un concepto concreto, activado mediante la palabra clave `RINO`.

El adaptador se entreno con kohya-ss/musubi-tuner (v0.3.6) sobre Runpod Serverless, con 800 pasos, rango y alpha de 16/16, tasa de aprendizaje de 0,0002, resolucion 480x832 y 81 fotogramas objetivo, alcanzando una perdida media final (`avr_loss`) de 0,0405. Su relevancia es acotada: se trata de un ajuste personalizado de un solo concepto sobre un modelo de video de codigo abierto con licencia Apache-2.0, sin metricas de calidad publicadas y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-I2V-A14B; el modelo base es un transformer de difusion para generacion de video imagen-a-video |
| Parametros totales | No disponible (el LoRA tiene rango 16 y alpha 16; el tamano del repo es de 0,9 GB) |
| Parametros activos | No disponible (el modelo base A14B es de tipo mezcla de expertos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | No aplica (modelo de generacion de video); fotogramas objetivo de entrenamiento: 81 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt de instancia es `RINO`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (formato kohya / musubi); conversion a ComfyUI con `convert_lora.py --target other` |

## Arquitectura y entrenamiento

El artefacto es un LoRA entrenado sobre el modelo Wan 2.2 I2V A14B usando musubi-tuner v0.3.6 con la tarea `--task i2v-A14B`. El entrenamiento se ejecuto en Runpod Serverless mediante el repositorio prilojject/runpod-video-lora-trainer. Los hiperparametros documentados son: 800 pasos, rango/alpha 16/16, learning rate 0,0002, resolucion 480x832, 81 fotogramas objetivo y una perdida media final de 0,0405.

La model card no documenta la composicion del dataset, el numero de imagenes o videos de entrenamiento, ni si se aplicaron tecnicas adicionales como regularizacion o aumento de datos. El sufijo `low-temp` del nombre del repositorio sugiere un ajuste orientado a baja temperatura de muestreo, pero no se aporta ninguna explicacion tecnica al respecto. La palabra clave de activacion es `RINO`.

## Capacidades

- Generacion de video imagen-a-video: el LoRA modifica el comportamiento del modelo base Wan 2.2 I2V A14B para producir videos a partir de una imagen de entrada, condicionado por la palabra clave `RINO`.
- Induccion de un concepto especifico: el adaptador esta entrenado para activar un concepto concreto (RINO) mediante prompt textual.
- Compatibilidad con flujos de musubi-tuner y ComfyUI: los pesos se pueden convertir con `convert_lora.py --target other` para su uso en ComfyUI.
- Generacion de secuencias de 81 fotogramas a resolucion 480x832 en el regimen de entrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision adicional ni audio.

## Casos de uso

- Generacion de clips de video de un concepto concreto: aplicar el LoRA sobre Wan 2.2 I2V A14B con la palabra clave `RINO` en el prompt para producir videos de 81 fotogramas a 480x832 que reproduzcan el concepto aprendido a partir de una imagen de partida.
- Prototipado creativo en ComfyUI: convertir el adaptador con `convert_lora.py --target other` e integrarlo en un flujo de trabajo de ComfyUI para experimentar con imagen-a-video sin reentrenar el modelo base.
- Pruebas de investigacion sobre LoRA de video: usar este adaptador como referencia de un entrenamiento de 800 pasos con rango 16 y perdida final de 0,0405 para comparar configuraciones de ajuste fino.
- Reproduccion de experimentos en Runpod: el entrenamiento se realizo con prilojject/runpod-video-lora-trainer en Runpod Serverless, por lo que el flujo es reproducible en esa infraestructura.
- Generacion de material audiovisual de baja resolucion para previsualizacion: 480x832 y 81 fotogramas son adecuados para borradores antes de un render de mayor calidad.
- Evaluacion de adaptadores de bajo rango en pipelines de difusion de video: permite medir el impacto de un LoRA de 0,9 GB sobre el modelo base sin modificar los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de entrenamiento es la perdida media final (`avr_loss`) de 0,0405 tras 800 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Wan 2.2 I2V A14B, no del LoRA (0,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: musubi-tuner (entrenamiento e inferencia) y ComfyUI tras convertir el LoRA con `convert_lora.py --target other`; el entrenamiento se ejecuto en Runpod Serverless.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA ni modelos comparables de la misma categoria con datos que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un LoRA, no un modelo autonomo: requiere descargar y cargar el modelo base Wan-AI/Wan2.2-I2V-A14B para funcionar.
- Sin metricas de calidad publicadas: no hay benchmarks ni evaluaciones cualitativas que respalden el rendimiento del adaptador.
- Cero descargas y cero likes en el momento de la consulta: no existe evidencia de uso o validacion por parte de la comunidad.
- Entrenamiento de un solo concepto: el adaptador esta especializado en la palabra clave `RINO` y no se documenta su comportamiento fuera de ese concepto.
- Dataset no documentado: se desconoce la composicion, el tamano y la procedencia de los datos de entrenamiento, lo que impide evaluar sesgos.
- Riesgo de sobreajuste: 800 pasos con rango 16 sobre un concepto unico pueden degradar la diversidad de las generaciones.
- Restricciones de licencia: el LoRA y el modelo base son Apache-2.0, lo que permite uso comercial, pero deben respetarse las condiciones de atribucion de dicha licencia.
- El sufijo `low-temp` no viene acompanado de explicacion tecnica, por lo que se desconoce si implica requisitos especificos de muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/shimatti0303/rino-wan-v2-low-temp-20261222-k7m2qx
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- musubi-tuner: https://github.com/kohya-ss/musubi-tuner
- runpod-video-lora-trainer: https://github.com/prilojject/runpod-video-lora-trainer
