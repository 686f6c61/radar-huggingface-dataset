# sebmue/Ming-Image-0.2-Design-Layer-GGUF

## Resumen

Ming-Image-0.2-Design-Layer-GGUF es una cuantizacion GGUF del codificador de texto del modelo inclusionAI/Ming-Image-0.2-Design-Layer, publicada por el usuario sebmue. El modelo original, desarrollado por inclusionAI, es un Ling-mini-2.0 afinado para descomposicion de imagenes en capas, que incorpora la torre de vision de Qwen2.5-VL. La funcion principal es dividir una imagen en una composicion y N capas RGBA transparentes, rellenando las partes ocultas y el fondo de forma automatica o guiada por cajas delimitadoras por capa.

Esta version concreta no es un modelo generativo autonomo: es un artefacto de inferencia pensado para stable-diffusion.cpp, en el que el codificador de texto actua como motor de descomposicion por capas. Se distribuye como un unico fichero GGUF de 12,3 GB con cuantizacion mixta Q4_K_M/Q5_K/Q6_K/Q8_0, derivado del safetensors bf16 original de 36,7 GB alojado en Comfy-Org/Ming-Image.

Su relevancia actual radica en que permite ejecutar el pipeline de descomposicion por capas en hardware de consumo (probado en una RTX 3090) con una perdida de precision inferior a 0,6 sobre 255 por pixel de media respecto al codificador en bf16. El modelo base cuenta con 18.332.708.864 parametros y esta publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Ling-mini-2.0) con torre de vision Qwen2.5-VL, afinado para descomposicion por capas |
| Parametros totales | 18.332.708.864 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla: expertos enrutados q4_K (gate/up) y q5_K (down), atencion y expertos compartidos q6_K, torre de vision, conector y proyecciones q8_0, normas, gates del router y query tokens f32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero unico `ming_image_0.2_ling_mini_2.0_layer_Q4_K_M.gguf`, 12,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un Ling-mini-2.0 (arquitectura transformer con mezcla de expertos, MoE) afinado especificamente para la tarea de descomposicion de imagenes en capas. Incorpora la torre de vision de Qwen2.5-VL, un conector y proyecciones que permiten procesar la imagen de referencia y generar la descomposicion en capas RGBA. El pipeline completo de capas (imagen de referencia, eje de frame y torre de vision) reside en un fork del motor de Kokon, en la rama `ming-layer` de sebmue78/stable-diffusion.cpp; el stable-diffusion.cpp upstream solo ejecuta la generacion texto-a-imagen de Ming-Image.

La cuantizacion se realizo con la herramienta de conversion de stable-diffusion.cpp partiendo del safetensors bf16 de 36,7 GB, aplicando reglas de tipo por tensor para preservar en precision alta (f32) las normas, los gates del router, los query tokens y el patch embed, y en q8_0 la torre de vision, el conector y las proyecciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Descomposicion de imagenes en capas: divide una imagen en una composicion completa y N capas RGBA transparentes, con relleno de las partes ocultas y del fondo.
- Descomposicion automatica o guiada: puede operar sin indicaciones o con una caja delimitadora por capa para controlar el reparto.
- Procesamiento de vision: integra la torre de vision de Qwen2.5-VL para interpretar la imagen de entrada.
- Generacion de multiples salidas: la primera salida es la imagen completa y despues una imagen RGBA por capa, de delante hacia atras con el fondo al final.
- Integracion con pipelines de difusion: disenado para funcionar junto al modelo de difusion y el VAE de Comfy-Org/Ming-Image.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Edicion grafica por capas: descomponer una ilustracion o fotografia en capas separadas para retocar cada elemento de forma independiente en un editor de imagen, aprovechando la generacion de RGBA con fondo relleno.
- Preparacion de assets para animacion: separar personajes, objetos y fondo de un frame para animarlos por capas en un pipeline de motion graphics, usando la opcion de cajas delimitadoras para asignar cada elemento a su capa.
- Prototipado de interfaces y diseno: extraer los elementos de un mockup (botones, textos, imagenes) en capas editables para reutilizarlos en herramientas de diseno.
- Reconstruccion de oclusiones: recuperar las partes ocultas de objetos en una imagen (por ejemplo, un personaje tras otro) gracias al relleno automatico de las zonas tapadas, util en restauracion o en composicion.
- Automatizacion en pipelines de difusion: integrar el codificador GGUF en stable-diffusion.cpp o en Kokon Modal (modo "Layer+") para generar capas de forma desatendida en flujos de produccion de contenido.
- Despliegue en hardware de consumo: ejecutar la descomposicion por capas en una unica GPU de gama alta de consumo (probado en RTX 3090) con una fidelidad cercana al bf16, lo que permite incorporar la funcion a estaciones de trabajo sin infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor aporta una comparacion de fidelidad de la cuantizacion frente al codificador bf16:

| Metrica | Q4_K_M (este repo) | Q8_0 | Referencia bf16 |
|---|---|---|---|
| Diferencia media por pixel en las capas (escala 0-255) | inferior a 0,6 | inferior a 0,5 | 0 |
| Reparto con cajas delimitadoras | identico | identico | identico |
| Reparto sin cajas | pequenas diferencias en que elemento se une a cada capa | no disponible | no disponible |

Prueba realizada con la misma semilla, prompt e imagen (muestra de habitacion de LayerGen, 576 x 416, 12 pasos, CFG 2) en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 12,3 GB, por lo que se necesita al menos esa cantidad de VRAM para cargar el codificador, mas la memoria del modelo de difusion y del VAE que se ejecuten en el mismo pipeline.
- GPU recomendadas: probado en RTX 3090; por tamano, cabe en GPUs de consumo con 24 GB o mas (RTX 3090, 4090). Para pipelines completos con difusion y VAE conviene disponer de margen adicional o de GPUs de centro de datos (A100, H100).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM para el codificador; el pipeline completo depende del modelo de difusion y del VAE elegidos.
- Opciones de despliegue: stable-diffusion.cpp (herramienta `sd-cli`), con el fork `ming-layer` de sebmue78 para el pipeline de capas; integracion con Kokon Modal (modo "Layer+"). El stable-diffusion.cpp upstream solo soporta texto-a-imagen de Ming-Image.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos de descomposicion por capas en la informacion proporcionada. Como referencia del propio ecosistema, se compara el artefacto cuantizado con su fuente:

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer-GGUF (este repo) | 18.332.708.864 | no disponible | GGUF Q4_K_M (12,3 GB) | MIT |
| inclusionAI/Ming-Image-0.2-Design-Layer (base) | 18.332.708.864 | no disponible | safetensors bf16 | MIT |
| Comfy-Org/Ming-Image text encoder (bf16) | no disponible | no disponible | safetensors bf16 (36,7 GB) | no disponible |

## Limitaciones y advertencias

- No es un modelo de proposito general: es un codificador de texto cuantizado para una tarea concreta (descomposicion por capas) y no debe usarse para generacion de texto, codigo o razonamiento.
- Dependencia de un fork: el pipeline de capas requiere la rama `ming-layer` de sebmue78/stable-diffusion.cpp; el stable-diffusion.cpp upstream no soporta esta funcionalidad.
- Perdida de fidelidad por cuantizacion: sin cajas delimitadoras pueden aparecer pequenas diferencias en que elemento se asigna a cada capa, aunque la diferencia media por pixel es inferior a 0,6 sobre 255.
- Riesgo de reparto incorrecto: la asignacion automatica de elementos a capas puede fallar en imagenes complejas; se recomienda el uso de cajas delimitadoras para resultados controlados.
- Idiomas y contexto: no se dispone de informacion sobre idiomas soportados ni longitud de contexto, lo que limita la evaluacion de su uso multilingue.
- Licencia: MIT, igual que el modelo original de inclusionAI; Kokon no esta afiliado a inclusionAI, por lo que la garantia de soporte recae en el autor del fork.
- Estado del repositorio: el modelo registra 0 likes y 3.592 descargas, y no se han publicado resultados de benchmarks estandar, por lo que su validacion en produccion depende de pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sebmue/Ming-Image-0.2-Design-Layer-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Pesos fuente (Comfy-Org/Ming-Image): https://huggingface.co/Comfy-Org/Ming-Image
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Fork de stable-diffusion.cpp (rama `ming-layer`): https://github.com/sebmue78/stable-diffusion.cpp
- Kokon Modal: https://github.com/sebmue78/kokon-modal
