# ThalisAI/solstice-retro-space-poster-lora

## Resumen

Solstice Retro Space Poster LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar cualquier captura de texto en una escena con estetica de poster retro del espacio de los anos 50: cohetes cromados, planetas con anillos, ciudades con cupula y platillos volantes, todo renderizado en colores planos (teal, naranja y crema) sobre un tile completo de 32x32 pixeles.

El adaptador se activa anteponiendo la frase "retro space poster" a la descripcion del sujeto. Mantiene el sujeto centrado con su forma y colores originales, pero sustituye el fondo transparente por una escena de poster opaca a partir de fuerza 0.75. Es relevante porque demuestra un flujo de entrenamiento sintetico completo: los datos se generaron redibujando los propios sprites del modelo base mediante un modelo de imagen (Krea 2 con LoRA de pixel-art) y un posterior reescalado a 32x32, lo que permite crear adaptadores de estilo sin necesidad de un dataset fotografico externo.

El adaptador ocupa 2.5M parametros en rango 16, se distribuye en safetensors (fp32 y bf16) y esta bajo licencia Apache 2.0. No es un modelo autonomo: requiere cargarse sobre los pesos de Solstice 62M (release d62-1211).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M |
| Parametros totales | 2.5M (adaptador); el modelo base tiene 62M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP, ademas de las capas de pixel del modelo base Solstice 62M. El modelo base es un generador de imagenes de 62M de parametros que produce sprites pixel-art de 32x32; el LoRA anade un estilo de poster retro espacial sin modificar la arquitectura subyacente. El adaptador pesa 2.5M de parametros y se entrena con AdamW a tasa 2e-4, batch 16, 1,500 pasos y mirroring activado. La mitad de cada batch es el conjunto prior (los sprites planos sin trigger), lo que limita la deriva del modelo base.

Los datos de entrenamiento se generaron de forma sintetica: se tomaron los propios sprites del modelo base, se ampliaron y redibujaron con Krea 2 usando el LoRA de pixel-art del mismo autor (image-to-image a fuerza 0.9), con prompts que describian el sujeto sobre un poster retro espacial de los anos 50 (cohete cromado, planeta con anillos, ciudad con cupula, platillo sobre colinas rojas), en colores planos teal, naranja y crema y sin texto. Cada imagen redibujada se reescalo de vuelta a 32x32. El LoRA se entreno sobre el sprite redibujado con la captura plana (incluidas las palabras de color) precedida del trigger. Un 10% de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento. Se eligio el checkpoint de 750 pasos por inspeccion visual: llena el tile con una escena completa a fuerza 1.0 y en la mayoria de sujetos a 0.75, con la menor deriva; el checkpoint de 1,500 pasos anade poco.

## Capacidades

- Generacion de imagenes pixel-art de 32x32 con estetica de poster retro espacial (space age de los anos 50) al anteponer "retro space poster" al prompt.
- Transferencia de estilo: mantiene el sujeto centrado con su forma y colores originales mientras sustituye el fondo por una escena de poster.
- Fondos variados segun el sujeto: cielos teal estrellados, platillos volantes, cohetes, planetas con anillos y horizontes de desierto naranja en colores planos de impresion retro.
- Control de fuerza del adaptador: a 0.75 la mayoria de tiles se llenan; a 1.0 se garantiza escena completa en todos los sujetos; por debajo de 0.75 el modelo se mantiene cerca del base.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Funciona sin trigger: los prompts sin "retro space poster" se mantienen cerca del modelo base (sprites transparentes).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas; es un adaptador puramente text-to-image.

## Casos de uso

- Generacion de tarjetas de escena para videojuegos retro: anteponiendo el trigger a la descripcion de un personaje u objeto se obtiene un tile opaco de 32x32 con fondo de poster espacial, util como icono o tarjeta de escena en un juego de pixel-art sin necesidad de disenar el fondo a mano.
- Creacion de fondos de pantalla e iconos tematicos: a fuerza 1.0 el tile se llena por completo, lo que permite generar iconos con fondo de escena para menus, logros o inventarios.
- Prototipado rapido de assets para proyectos de ciencia ficcion: el modelo base produce sprites y este LoRA los contextualiza en una escena retro espacial, acelerando la iteracion de arte conceptual en 32x32.
- Generacion de ilustraciones para merchandising retro: posters de 32x32 ampliables para camisetas, pegatinas o postales con estetica space age, usando prompts con sujetos concretos (gato naranja, seta roja, mago con barba blanca).
- Integracion en pipelines de ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros LoRAs de Solstice 62M en flujos de generacion por lotes.
- Experimentacion en investigacion de adaptadores de estilo: el flujo de entrenamiento sintetico (redibujar sprites del base con un modelo de imagen y reescalar) sirve como referencia reproducible para entrenar LoRAs de estilo con pocos recursos (2.5M de parametros, 1,500 pasos).
- Generacion de conjuntos de datos sinteticos de pixel-art: el LoRA puede producir variaciones de un mismo sujeto con fondos distintos para aumentar datasets de entrenamiento de clasificadores o detectores en 32x32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe evaluaciones cualitativas por inspeccion visual (comparacion de seeds 42 y 43, hojas de muestra con y sin trigger, y eleccion del checkpoint de 750 pasos frente al de 1,500).

## Requisitos de hardware

- VRAM estimada para inferencia: 1.0 a 1.4 GB de GPU si se usa el text encoder alternativo Solstice Prism 60M (--text-encoder prism-60m); el text encoder por defecto esta gated y su requisito de memoria no se detalla en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; por el consumo de 1.0 a 1.4 GB, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs de gama baja con 2 GB o mas.
- Cabe en GPU consumer: si, con el text encoder Prism 60M; el modelo base tiene 62M de parametros y el adaptador 2.5M.
- Opciones de despliegue: script generate.py del repositorio de Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Retro Space Poster LoRA | LoRA de estilo sobre Solstice 62M | 2.5M (adaptador) / 62M (base) | No aplica | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice 62M (base) | Modelo text-to-image pixel-art 32x32 | 62M | No aplica | No disponible en la informacion | Hugging Face (ThalisAI) |
| Krea-2 Pixel Art LoRAs | LoRA de pixel-art sobre Krea 2 | No disponible | No aplica | No disponible en la informacion | Hugging Face (ThalisAI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a tipo, parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador solo es compatible con los pesos de Solstice 62M release d62-1211; no funciona con otras versiones del modelo base.
- A fuerza 0.75 algunos tiles permanecen parcialmente transparentes; para una escena completa en todos los sujetos hay que usar fuerza 1.0.
- A partir de 0.75 no hay fondo transparente: el sprite es un tile opaco, por lo que no sirve como recorte (cut-out) sino como tarjeta de escena o icono con fondo.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado; se recomienda reducir la fuerza del adaptador.
- Los prompts de ejemplo estan en ingles; no hay documentacion sobre soporte de otros idiomas.
- El modelo base y el LoRA son de 62M y 2.5M de parametros respectivamente, con salida fija de 32x32 pixeles; no apto para imagenes de alta resolucion sin post-procesado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de pixel-art de 32x32, los detalles finos y el texto en la imagen no son representables (el entrenamiento excluye explicitamente el texto).
- La licencia Apache 2.0 permite uso comercial, pero el text encoder por defecto esta gated y su licencia no se detalla; la alternativa Prism 60M evita esa descarga.
- El repositorio figura con 0.0 GB de tamano y 0 descargas en el momento de la consulta; los archivos de pesos pueden no estar disponibles o ser de verificacion pendiente.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-retro-space-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel-art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=retro-space-poster
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
