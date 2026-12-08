# PotatoForge/moss-image-sft-mini-turbo-loras

## Resumen

MOSS-Image-SFT Mini Turbo LoRAs es una colección de adaptadores LoRA para el modelo de texto a imagen OpenMOSS-Team/MOSS-Image-SFT, publicada por el usuario PotatoForge. Su proposito es acelerar la generacion a 4 pasos manteniendo una calidad visual practicamente identica a la del LoRA turbo original, pero reduciendo el tamano del adaptador de 1,2 GB a 9 MB, es decir, unas 130 veces menos. La tecnica empleada es una truncacion por SVD de cada capa LoRA a rango 1, sin reentrenamiento ni datos de calibracion.

El modelo base es un text-to-image de la familia MOSS-Image, distribuido bajo licencia Apache-2.0. El adaptador se publica en formato safetensors con claves estilo Kohya (lora_down, lora_up, alpha) y es cargable directamente en ComfyUI. La version disponible corresponde al LoRA de 4 pasos (v2.0); el de 8 pasos esta anunciado pero aun no publicado.

La relevancia de esta ficha es doble: por un lado, demuestra que gran parte del efecto de un LoRA turbo se concentra en una unica direccion por capa, lo que permite comprimir adaptadores de forma agresiva; por otro, ofrece un adaptador de menos de 10 MB que reduce el coste de almacenamiento y distribucion en pipelines de generacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image MOSS-Image-SFT |
| Parametros totales | no disponible (adaptador de rango 1; 9,4 MB en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 en los pesos publicados; el modelo base se ha probado en INT8 ConvRot |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (claves estilo Kohya: lora_down / lora_up / alpha) |

## Arquitectura y entrenamiento

El adaptador no introduce una arquitectura nueva: es un LoRA aplicado sobre el modelo de difusion MOSS-Image-SFT. La innovacion tecnica consiste en truncar cada capa del LoRA turbo original a rango 1 mediante una descomposicion en valores singulares (SVD) directa sobre los pesos existentes. El autor justifica esta decision afirmando que casi todo el efecto del LoRA turbo reside en una unica direccion por capa y que los 127 rangos restantes apenas contribuyen. No hubo reentrenamiento, ajuste fino ni uso de datos de calibracion.

El adaptador de 4 pasos se deriva del LoRA original akhaliq/MOSS-Image-SFT-4-steps v2.0, que a su vez se construye sobre el DMD de 8 pasos de lodestones. Los pesos publicados incluyen una version fp32 (9,4 MB) generada directamente desde el LoRA original fp32 y una version bf16 (4,7 MB) que difiere de la fp32 en aproximadamente un 0,3%, diferencia que no se aprecia en las imagenes generadas.

## Capacidades

- Generacion de imagenes a partir de texto en 4 pasos de muestreo, con CFG 1 y fuerza de LoRA 1.0.
- Aceleracion de la inferencia del modelo base MOSS-Image-SFT sustituyendo al LoRA turbo original.
- Compatibilidad con los cargadores de LoRA de ComfyUI.
- Resolucion de trabajo probada de 832 x 1248 (aproximadamente 1 MP, proporcion 2:3) y 1024 x 1024 en las pruebas de similitud.
- Muestreadores compatibles: er_sde / simple y euler / simple.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o video; su funcion es exclusivamente la generacion de imagenes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes en produccion con baja latencia: al requerir solo 4 pasos de muestreo con CFG 1, reduce el coste computacional por imagen frente a un muestreo completo, lo que lo hace adecuado para APIs de generacion a gran escala.
- Despliegue en entornos con almacenamiento limitado: el adaptador de 9 MB (o 4,7 MB en bf16) permite distribuirlo junto con el modelo base sin penalizar el tamano del paquete ni el tiempo de descarga.
- Prototipado rapido en ComfyUI: al cargarse con los loaders estandar de LoRA, se puede integrar en flujos de trabajo existentes sin cambios en el pipeline.
- Generacion de ilustraciones y escenas simples: las pruebas del autor indican que las escenas sencillas salen practicamente identicas al LoRA original, por lo que es adecuado para contenido editorial o ilustracion de articulos.
- Iteracion de prompts con seeds fijas: la similitud alta (PSNR 23,5 dB, SSIM 0,83) permite comparar variaciones de prompt manteniendo coherencia visual respecto al adaptador original.
- Educacion y demostraciones: su tamano reducido facilita incluirlo en cuadernos o demos reproducibles sin depender de descargas grandes.
- Investigacion sobre compresion de adaptadores: sirve como caso de estudio de truncacion SVD a rango 1 en LoRAs de difusion.

## Benchmarks y rendimiento

El autor publica una comparacion contra el LoRA original sobre 8 prompts reservados (4 SFW y 4 NSFW), con las mismas seeds y ajustes, usando MOSS-Image-SFT INT8 a 1024 x 1024, euler / simple y 4 pasos:

| Metrica | Resultado frente al LoRA original |
|---|---|
| Similitud media (PSNR) | 23,5 dB |
| Similitud estructural (SSIM) | 0,83 |
| Contraste, color y saturacion | dentro de ±1,5% |
| Medida de detalle | 2-5% superior (sin suavizado) |
| Brillo medio | aproximadamente 3% mas oscuro |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; estos no aplican a un adaptador de generacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base MOSS-Image-SFT, no del adaptador, cuyo tamano es despreciable (9,4 MB en fp32, 4,7 MB en bf16).
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base se ha probado en configuracion INT8 ConvRot, lo que sugiere despliegue con cuantizacion.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI (probado); otros entornos no confirmados.
- Latencia y throughput: no disponibles; el uso de 4 pasos con CFG 1 reduce el numero de evaluaciones del modelo frente a muestreos mas largos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Pasos | Licencia | Estado |
|---|---|---|---|---|---|
| PotatoForge/moss-image-sft-mini-turbo-loras (4 step) | LoRA truncado a rango 1 | 9,4 MB fp32 / 4,7 MB bf16 | 4 | Apache-2.0 | Publicado |
| akhaliq/MOSS-Image-SFT-4-steps (v2.0) | LoRA turbo original | 1,2 GB | 4 | Apache-2.0 | Publicado |
| lodestones 8-step DMD | LoRA DMD | no disponible | 8 | no disponible | Referenciado como base |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base text-to-image | no disponible | no aplica | Apache-2.0 | Publicado |

La comparativa se limita a los adaptadores de la misma familia; no se dispone de datos de otros modelos de texto a imagen comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha probado sobre MOSS-Image-SFT (INT8 ConvRot); no se ha validado sobre MOSS-Image Base ni sobre fine-tunes.
- En escenas muy cargadas, objetos pequenos pueden aparecer en posiciones ligeramente distintas, porque el muestreo a 4 pasos amplifica diferencias minimas.
- Diferencias conocidas: aproximadamente un 3% mas oscuro de media y posibles cambios en detalles finos (rotulacion, patrones de tela, posicion de dedos).
- Debe usarse en lugar del LoRA turbo original, nunca junto con el.
- El LoRA de 8 pasos esta anunciado pero aun no publicado.
- Riesgo de sesgos y de alucinacion visual inherente al modelo base; no se documentan sesgos especificos del adaptador.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del LoRA original de los que deriva.
- No se han publicado datos de rendimiento en GPUs de consumo ni cifras de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/moss-image-sft-mini-turbo-loras
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA original de 4 pasos: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Civitai: https://civitai.com/models/3077665
