# tiny-random/ideogram-4.6-dev

## Resumen

`tiny-random/ideogram-4.6-dev` es un checkpoint de depuracion de tamano minimo derivado de `ideogram-ai/Ideogram-4.6-dev`, un modelo de difusion de imagen a imagen (image-to-image) desarrollado por Ideogram. No se trata de un modelo funcional para generacion real de imagenes, sino de una replica estructural con pesos inicializados aleatoriamente cuyo unico proposito es validar pipelines de inferencia, probar integraciones de la libreria `diffusers` y verificar la correcta carga de tensores sin incurrir en los costes de computo del modelo completo.

El modelo original es un sistema de difusion basado en transformer (DiT) con flow matching, que combina una torre de texto Qwen3-VL de 36 capas con un transformer de difusion de 34 capas y un VAE tipo Flux2. Este checkpoint reducido conserva la topologia de los tres componentes (torre de texto, transformer y VAE) pero reduce drasticamente sus dimensiones: 4.800 parametros totales frente a los aproximadamente 17.510 millones del modelo fuente en BF16.

Su relevancia es puramente practica para desarrolladores: permite ejecutar la clase `Ideogram46Pipeline` de Diffusers en entornos sin GPU de gama alta, comprobar la compatibilidad de versiones de Transformers (se valida con 5.28.0.dev0) y depurar el flujo de activaciones (activation taps) que alimentan al transformer. No debe confundirse con el modelo de produccion ni usarse para evaluar calidad de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion basada en transformer (DiT) con flow matching y torre de texto Qwen3-VL |
| Parametros totales | 4.800 (2,52M elementos BF16, 64 F32, 1 I64 en tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por la torre de texto Qwen3-VL original) |
| Tipos de cuantizacion | no disponible; pesos serializados en BF16 y F32 (estadisticas BN del VAE) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (3 archivos, 5,12 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la arquitectura del Ideogram 4.6 original en miniatura. Consta de tres componentes serializados: una torre de texto basada en Qwen3-VL con 36 capas (anchura 8, 1 cabeza Q y 1 KV, head dim 8, MLP de 16), que conserva todas las capas porque el pipeline extrae activaciones de 13 indices fijos (capas 0, 3, ..., 33, 35); un transformer de difusion Ideogram46 con 2 capas, 1 cabeza, head dim 8, MLP de 16 y AdaLN de anchura 8; y un VAE Flux2 con bloques de 32, 64, 64 y 64 canales, 1 capa por bloque y 8 latentes. El layout de entrada empaquetado usa 32 canales de entrada y 128 de referencia, frente a los 128 y 512 del modelo fuente.

No hay entrenamiento real: los pesos se inicializan aleatoriamente. La model card documenta que el repositorio se genero con un modelo denominado GPT-6.1-Sol y que el checkpoint conserva el vocabulario y tokenizador Qwen3-VL (151.936 tokens). Los archivos de `magic_prompt_lora` del modelo fuente no forman parte de este checkpoint. La innovacion tecnica que se puede verificar es la estructura de activation taps (13 capas fijas con 104 caracteristicas en total, 13 x 8) que alimentan el layout empaquetado de texto, referencia e imagen del transformer.

## Capacidades

- Generacion de imagen a imagen a resoluciones de prueba (256x256 en el ejemplo de la model card), con salida verificada por asercion de tamano.
- Edicion de imagen guiada por prompt y una imagen de referencia (`reference_images`), por ejemplo cambiar el color de una forma manteniendo el resto.
- Ejecucion del pipeline `Ideogram46Pipeline` de Diffusers con soporte de activation taps en Transformers recientes.
- Compatibilidad con el tokenizador y vocabulario Qwen3-VL (151.936 tokens).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un LLM de proposito general.
- Capacidades multilingues: no disponibles; el tokenizador es el de Qwen3-VL, pero no se documenta comportamiento linguistico.
- No dispone de modo thinking, vision de entrada real ni audio; la "vision" del componente Qwen3-VL es estructural, no funcional con pesos aleatorios.

## Casos de uso

- Pruebas de integracion de Diffusers: validar que `Ideogram46Pipeline.from_pretrained` carga los tres submodelos (text_encoder, transformer, vae) y ejecuta el forward sin errores en un entorno de CI con CPU o GPU modesta.
- Depuracion de activation taps: comprobar que las 13 capas fijas de la torre de texto emiten las 104 caracteristicas esperadas y que el layout empaquetado texto/referencia/imagen se construye correctamente.
- Verificacion de versiones: confirmar la compatibilidad con Transformers 5.28.0.dev0 y con la rama main de Diffusers antes de actualizar dependencias en produccion.
- Desarrollo de herramientas de edicion de imagen: prototipar la logica de `reference_images` y el flujo image-to-image sin consumir VRAM del modelo completo.
- Pruebas de serializacion: validar la carga de safetensors con precisiones mixtas (BF16, F32 para estadisticas BN del VAE e I64 para contadores) en pipelines de conversion.
- Benchmarking de infraestructura: medir tiempos de carga, latencia de inicializacion y overhead del pipeline en distintos entornos (Docker, Kubernetes, entornos serverless) usando un modelo de 5,12 MB como sustituto del de 35 GB.
- Educacion y demos: ilustrar la anatomia de un pipeline de difusion multimodal (torre de texto + DiT + VAE) en talleres o documentacion tecnica sin necesidad de hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con pesos aleatorios, cualquier metrica de calidad de generacion (FID, CLIP score, etc.) carece de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 5,12 MB y el ejemplo de la model card usa 256x256 con `dtype=torch.bfloat16`.
- GPU recomendadas: cualquier GPU con soporte CUDA y bf16; tambien funciona en CPU para pruebas de humo.
- Cabe en cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: Diffusers (rama main) con Transformers 5.28.0.dev0 o superior; se recomienda `USE_HUB_KERNELS=0` para evitar la dependencia opcional `kernels` en la ruta de referencia.
- Latencia y throughput: no disponibles de forma oficial; por el tamano (4.800 parametros) la inferencia es practicamente instantanea y el cuello de botella sera la sobrecarga de Python y la carga del pipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Proposito |
|---|---|---|---|---|---|
| tiny-random/ideogram-4.6-dev | 4.800 | no disponible | no disponible | Hugging Face | Depuracion y pruebas de pipeline |
| ideogram-ai/Ideogram-4.6-dev (fuente) | ~17,51B (BF16) | no disponible | no disponible | Hugging Face | Generacion y edicion de imagen en produccion |
| Otros checkpoints tiny-random de Diffusers | variable (miles a millones) | no disponible | normalmente Apache 2.0 | Hugging Face | Pruebas de integracion de pipelines |

La comparativa con alternativas de la misma categoria (modelos de difusion de imagen a imagen en produccion) no es significativa porque este checkpoint no genera imagenes utiles. Frente al modelo fuente, la diferencia es de aproximadamente tres ordenes de magnitud en parametros (4.800 frente a 17.510 millones) y de cuatro ordenes en tamano de pesos (5,12 MB frente a 35,02 GB).

## Limitaciones y advertencias

- Los pesos son aleatorios: las imagenes generadas no tienen coherencia visual ni relacion con el prompt; no debe usarse para evaluar calidad.
- No es un sustituto del modelo `ideogram-ai/Ideogram-4.6-dev`; cualquier metrica de rendimiento obtenida aqui no es extrapolable.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Requiere versiones muy recientes de Diffusers (rama main) y Transformers (5.28.0.dev0), lo que puede romper en entornos con versiones estables.
- El ejemplo de la model card fija `USE_HUB_KERNELS=0`; sin esta variable la carga puede fallar si el paquete `kernels` no esta instalado.
- Los archivos `magic_prompt_lora` del modelo fuente no estan incluidos, por lo que no se puede reproducir ese flujo.
- Riesgo de confusion: el nombre incluye "ideogram-4.6-dev" y puede llevar a error si se busca el modelo de produccion; conviene etiquetarlo claramente como checkpoint de prueba.
- No hay garantias de soporte ni mantenimiento; el repositorio se genero automaticamente y tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/ideogram-4.6-dev
- Modelo base: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
- Codigo de creacion: `.meta/create_model.py` (dentro del repositorio)
- Estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno: `.meta/env.json` (dentro del repositorio)
- Diffusers: https://github.com/huggingface/diffusers
- Transformers: https://github.com/huggingface/transformers
