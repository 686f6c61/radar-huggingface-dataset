# Specktrum707/wan2.2-video-continuation

## Resumen

`Specktrum707/wan2.2-video-continuation` es un adaptador LoRA para el transformer del modelo Wan2.2 TI2V-5B, orientado a la continuacion de video (video-to-video). El repositorio lo publica el usuario Specktrum707, pero el desarrollo y el codigo asociado pertenecen a TheDenk, y el proyecto se declara explicitamente como una demo en desarrollo. El LoRA permite extender un clip de entrada (tipicamente entre 16 y 64 fotogramas) generando fotogramas adicionales coherentes con el original, en lugar de generar un video nuevo desde cero.

La relevancia de esta pieza es que ataca un problema concreto de los modelos de generacion de video: la extension temporal de clips sin cortes visibles. La aproximacion se inspira en LongCat-Video (Meituan) y modifica principalmente los procesadores de atencion del transformer Wan2.2 para condicionar la generacion en los fotogramas previos. El primer experimento publicado usa rango 64 y alpha 128, entrenado con aproximadamente 10.000 videos.

El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0. No es un modelo autonomo: requiere descargar el modelo base `Wan-AI/Wan2.2-TI2V-5B-Diffusers` y cargar el LoRA sobre su transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer 3D de difusion (Wan2.2 TI2V-5B), con procesadores de atencion modificados para continuacion de video |
| Parametros totales | No disponible (el LoRA se define por rango 64 y alpha 128; no se indica el numero de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; en la practica, ventana de fotogramas de entrada de 16 a 64 y salida de 41 a 81 |
| Tipos de cuantizacion | No disponible (los ejemplos usan bfloat16 para el transformer y float32 para el VAE) |
| Idiomas soportados | Ingles (prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado al transformer de Wan2.2 TI2V-5B, un modelo de difusion para generacion de video con transformer 3D. Segun la model card, el primer test se realizo con rango 64 y alpha 128, y el entrenamiento utilizo aproximadamente 10.000 videos. La formulacion de entrada y salida es: fotogramas de entrada entre 16 y 64, y fotogramas de salida entre 41 y 81. El cambio principal respecto al transformer original afecta a los procesadores de atencion, que se modifican para incorporar la condicion de continuacion a partir de los fotogramas previos.

La idea de continuacion de video esta tomada de LongCat-Video (Meituan). El pipeline de inferencia (`WanContinuousVideoPipeline`) y el transformer adaptado (`WanTransformer3DModel`) viven en el repositorio de GitHub del autor, no en el repositorio de Hugging Face. No se detallan en la informacion disponible la composicion del dataset de entrenamiento, el numero total de pasos, ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Continuacion de video: extiende un clip existente generando fotogramas nuevos condicionados por los fotogramas previos.
- Video-to-video con prompt textual: la generacion se guia por un prompt en ingles y un prompt negativo.
- Control de resolucion: los ejemplos manejan alturas de 480, 512 o 704 y anchuras de 768, 832 o 1280.
- Control de duracion: numero de fotogramas de entrada (16, 24, 32) y de salida (49, 81) configurables.
- Aceleracion por TeaCache: parametro `teacache_treshold` para reducir el coste de inferencia.
- Interfaz Gradio y CLI de inferencia incluidas en el repositorio de codigo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del ingles.

## Casos de uso

- Extension de clips cortos para publicidad y redes sociales: a partir de un plano de 24 fotogramas se generan hasta 81 fotogramas adicionales coherentes, lo que permite alargar una pieza sin volver a rodar ni regenerar desde cero.
- Prototipado de storyboards animados: se parte de un animatic o de un clip de referencia y se continua la accion con un prompt de estilo, util para previsualizar secuencias antes de produccion.
- Creacion de fondos y transiciones en postproduccion: continuar un plano de agua, humo o tela a partir de los ultimos fotogramas para rellenar huecos en el montaje.
- Generacion de material para videojuegos: extender animaciones de fondo o cinematicas a partir de un fragmento base, con control de resolucion hasta 704x1280.
- Investigacion en generacion de video: el codigo modificado de atencion y el pipeline continuo sirven como base para experimentar con condicionamiento temporal en transformers de difusion.
- Demostraciones interactivas: el demo de Gradio permite cargar un video, fijar fotogramas de entrada y salida y comparar resultados con distintos prompts y semillas.
- Aumento de datos para entrenamiento de modelos de video: generar continuaciones plausibles de clips existentes para ampliar datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base es Wan2.2 TI2V-5B, con unos 5.000 millones de parametros; el LoRA anade una carga minima sobre el transformer.
- El ejemplo oficial usa `torch.bfloat16` para el transformer y `float32` para el VAE, con `enable_model_cpu_offload()`, lo que indica que el autor asume VRAM limitada y descarga capas a CPU.
- VRAM estimada: no disponible de forma explicita; con el modelo base de 5B en bfloat16 y el VAE en float32, se requiere una GPU con al menos 16-24 GB para inferencia comoda, aunque no es un dato confirmado por el autor.
- GPU recomendadas: no disponible. El codigo fija `CUDA_VISIBLE_DEVICES` y usa CUDA, pero no se enumeran modelos de GPU concretos.
- Cabe en GPU de consumo: no confirmado; el uso de offload a CPU sugiere que puede ejecutarse en GPUs de gama alta de consumo, pero no hay datos publicados.
- Opciones de despliegue: el repositorio usa `diffusers` (instalado desde el repositorio de GitHub) con el pipeline `WanContinuousVideoPipeline`, ademas de un demo Gradio y una CLI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponibles. El unico parametro de eficiencia documentado es `teacache_treshold`, con valores de ejemplo 0.4 y 0.5.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / fotogramas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Specktrum707/wan2.2-video-continuation | LoRA de continuacion de video sobre Wan2.2 TI2V-5B | No disponible (base de 5B) | Entrada 16-64, salida 41-81 fotogramas | Apache 2.0 | Hugging Face y GitHub |
| Wan2.2 TI2V-5B | Modelo base texto/imagen a video | 5B | No disponible en esta ficha | Apache 2.0 (segun el repo base) | Hugging Face (`Wan-AI/Wan2.2-TI2V-5B-Diffusers`) |
| LongCat-Video (Meituan) | Modelo de generacion y continuacion de video | No disponible | No disponible | No disponible | Hugging Face (`meituan-longcat/LongCat-Video`) |

La comparativa se limita a estos tres porque la informacion proporcionada no incluye otros adaptadores de continuacion de video ni sus metricas.

## Limitaciones y advertencias

- Proyecto en desarrollo: la propia model card advierte de que el proyecto sigue en desarrollo y que se trata de una demo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Requiere el modelo base Wan2.2 TI2V-5B y codigo externo (repositorio de GitHub) para funcionar; no es autocontenido.
- Solo soporta prompts en ingles.
- No se publican benchmarks ni evaluaciones cuantitativas de calidad o coherencia temporal.
- Riesgo de artefactos y deriva temporal en continuaciones largas: no hay datos sobre el maximo de fotogramas antes de que aparezcan inconsistencias.
- El entrenamiento se realizo con aproximadamente 10.000 videos; no se documenta la composicion del dataset, por lo que pueden existir sesgos de dominio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo de terceros pueden tener condiciones propias que conviene revisar.
- Los parametros de inferencia (resolucion, fotogramas, teacache) tienen rangos recomendados por el autor; salirse de ellos puede degradar el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/Specktrum707/wan2.2-video-continuation
- Repositorio de codigo: https://github.com/TheDenk/wan2.2-video-continuation
- Modelo base Wan2.2 TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Wan2.2 (codigo original): https://github.com/Wan-Video/Wan2.2
- LongCat-Video (referencia de la aproximacion): https://huggingface.co/meituan-longcat/LongCat-Video
- Version alternativa del LoRA citada en la model card: https://huggingface.co/TheDenk/wan2.2-video-continuation
