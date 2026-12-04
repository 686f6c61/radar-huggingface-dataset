# xingguangcuican6666/MeowNawaNya-v2

## Resumen

MeowNawaNya-v2 es un paquete de inferencia de imagen a texto (text-to-image) orientado a la generación de personajes anime y tipografía integrada, construido sobre el modelo de difusión Z-Image-Turbo de Tongyi-MAI. No es un modelo entrenado desde cero, sino una distribución empaquetada que combina un backbone de difusión cuantizado (Z-Image-Turbo en GGUF Q5_0), un codificador de texto Qwen3-4B-Instruct en Q4_K_M, un VAE en safetensors y un LoRA fusionado que aporta consistencia de personaje y un estilo de fuente manuscrita. Lo publica el usuario xingguangcuican6666 bajo licencia Apache 2.0.

El paquete resuelve un problema concreto: desplegar un pipeline de generación de ilustración anime con identidad de personaje estable y renderizado de texto en una GPU de 8 GB de VRAM, sin necesidad de cambiar de pesos ni de añadir disparadores de fuente adicionales. Incluye un script `run.sh` que implementa un flujo de dos pasadas (composición rápida en 8 pasos y refinado con `strength=0.35`) y una protección dinámica de VRAM basada en `nvidia-smi`.

El dato de parámetros totales reportado en safetensors (6.154.908.736) corresponde al conjunto de pesos del paquete, no a un único transformer. La relevancia actual reside en la integración de un codificador de texto de la familia Qwen3 dentro de un pipeline de difusión y en la optimización explícita para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion (Z-Image-Turbo) con codificador de texto Qwen3-4B-Instruct y VAE; LoRA fusionado sobre el backbone |
| Parametros totales | 6.154.908.736 (pesos del paquete en safetensors) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q5_0 (backbone de difusion), GGUF Q4_K_M (codificador de texto); LoRA y VAE en safetensors |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en chino; el renderizado de texto se documenta con caracteres chinos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (difusion y text encoder), safetensors (VAE y LoRA) |

## Arquitectura y entrenamiento

El paquete se apoya en Z-Image-Turbo como backbone de difusion, cuantizado a Q5_0 en formato GGUF, y emplea Qwen3-4B-Instruct-2507 en Q4_K_M como codificador de texto. El VAE se distribuye como `ae.safetensors`. Sobre el backbone se aplica un LoRA fusionado (`meowarch_ceo_xiaolai_v2.safetensors`) que combina dos funciones en un único peso: la fijacion de un personaje concreto (cabello largo blanco plateado, ojos con degradado azul hielo, orejas de gato blancas, horquillas laterales de gato negro y cinta) y un estilo de caligrafia manuscrita denominado "Xiaolai". El disparador de personaje es `meowarch_ceo` y el peso recomendado del LoRA es 1.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO para el backbone base. La innovacion tecnica documentada por el autor no esta en el entrenamiento sino en el empaquetado y el flujo de inferencia: un esquema de dos pasadas con calculo automatico de la escala segura de VRAM (hasta 1.25x), una segunda pasada de refinado con `strength=0.35` para corregir artefactos en manos y afinar detalle de pelo y ropa, y una reserva fija del 7% de la VRAM fisica consultada via `nvidia-smi` para evitar el recargado lento de capas por `ggml_graph_cut`. Los parametros de muestreo recomendados son `steps=8`, `cfg-scale=1.0`, sampler `euler` y scheduler `discrete`/`simple`; la segunda pasada usa `steps=10`.

## Capacidades

- Generacion de ilustracion anime text-to-image con identidad de personaje consistente mediante el disparador `meowarch_ceo`.
- Renderizado de tipografia manuscrita integrada en la imagen cuando el prompt especifica un contenedor de texto (burbujas de dialogo, carteles, portadas, etiquetas) y el contenido entre comillas chinas.
- Fusion de personaje y fuente en un unico peso LoRA, sin necesidad de cambiar de pesos ni de anadir disparadores de fuente.
- Salida de ilustracion limpia sin texto cuando el prompt solo describe escena o personaje.
- Flujo de refinado en dos pasadas con escalado controlado por VRAM disponible.
- Soporte de img2img para refinado de imagenes existentes (variables `INIT_IMG` y `SCALE`).
- Compatibilidad con `stable-diffusion.cpp` (CLI y servidor) y con ComfyUI.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.

## Casos de uso

- Generacion de ilustraciones de personaje para ficcion seriada: el disparador `meowarch_ceo` mantiene rasgos fijos (pelo, ojos, orejas, accesorios) entre imagenes, lo que permite producir un conjunto coherente de ilustraciones para una misma obra sin reentrenar.
- Creacion de tiras comicas y viñetas con dialogo: al especificar una burbuja y el texto entre comillas chinas, el LoRA renderiza el texto en caligrafia manuscrita dentro de la propia imagen, evitando un paso posterior de composicion tipografica.
- Diseno de carteles y portadas con rotulacion: el modelo puede integrar etiquetas y titulos en la escena (por ejemplo, carteles o portadas de libro) con el mismo estilo de fuente, util para mockups y material promocional.
- Prototipado rapido en equipos con GPU de 8 GB: el empaquetado en GGUF y la proteccion dinamica de VRAM permiten ejecutar el pipeline completo en tarjetas de consumo sin gestion manual de memoria.
- Refinado de bocetos o imagenes existentes: el modo img2img con `SCALE` y `strength` permite elevar resolucion y corregir manos o detalle de tela sobre una composicion previa.
- Integracion en ComfyUI para flujos de produccion: el paquete expone los componentes por separado (difusion, text encoder, VAE y LoRA), lo que facilita insertarlos en grafos de nodos con preprocesado y postprocesado propios.
- Generacion de assets para juegos o novelas visuales: la consistencia de personaje y la salida a resoluciones tipo 896x1152 o 1344x768 encajan con sprites y fondos de formato fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM objetivo: GPUs de 8 GB, segun declara el autor; el script reserva un 7% de la VRAM fisica para el entorno de escritorio.
- El backbone de difusion se ejecuta en Q5_0 y el codificador de texto en Q4_K_M, lo que reduce el peso en memoria frente a pesos completos.
- GPU recomendadas: no se especifican modelos concretos; el diseno apunta a tarjetas de consumo de 8 GB. Para mayor margen se puede usar cualquier GPU con mas VRAM, aunque el autor no documenta configuraciones de gama alta.
- Despliegue: `stable-diffusion.cpp` (CLI `sd-cli` y modo servidor) y ComfyUI. El script `run.sh` busca por defecto el binario en `~/下载/stable-diffusion.cpp/build/bin/sd-cli` y permite sobrescribirlo con la variable `SD_CLI`.
- Latencia y throughput: no disponibles. El flujo usa 8 pasos en la primera pasada y 10 pasos con `strength=0.35` en la segunda, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeowNawaNya-v2 | 6.154.908.736 (paquete) | No disponible | Difusion anime + LoRA de personaje y fuente, empaquetado GGUF | Apache 2.0 | Hugging Face |
| Z-Image-Turbo (Tongyi-MAI) | No disponible | No disponible | Backbone de difusion base sobre el que se construye este paquete | No disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B (aproximado por nombre) | No disponible | Codificador de texto usado dentro del pipeline | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete registra 0 descargas y 0 likes en el momento de la ficha; es un artefacto reciente y sin validacion externa documentada.
- No hay informacion sobre sesgos del backbone ni del LoRA; al ser un modelo de ilustracion anime, puede reproducir estereotipos visuales del dataset de origen.
- Riesgo de alucinacion tipografica: el autor advierte que mencionar conceptos de texto en el prompt positivo (por ejemplo, "sin texto" o "sin marca de agua") activa la generacion de texto no deseado, porque los prompts negativos no funcionan con `cfg-scale=1.0`.
- El renderizado de texto se documenta para caracteres chinos y frases de hasta unos 15 caracteres; no hay evidencia de soporte fiable para otros alfabetos.
- La ventana de contexto del codificador de texto no esta documentada, lo que limita la planificacion de prompts largos.
- Dependencia de un binario externo (`stable-diffusion.cpp`) compilado por el usuario y de rutas por defecto en chino; requiere ajuste manual en entornos distintos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Z-Image-Turbo y del codificador Qwen3 antes de un uso comercial, ya que la informacion disponible no detalla sus terminos.
- El flujo de dos pasadas y la proteccion de VRAM estan disenados para 8 GB; en configuraciones distintas el calculo automatico de escala puede no ser optimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xingguangcuican6666/MeowNawaNya-v2
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
