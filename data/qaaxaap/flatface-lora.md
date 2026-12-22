# Qaaxaap/flatface-lora

## Resumen

flatface-lora es un adaptador LoRA de estilo para generacion de imagenes texto-a-imagen, desarrollado por el usuario Qaaxaap sobre el modelo base Illustrious XL v2.0 de OnomaAIResearch. Su proposito es reproducir un estilo concreto de avatar chibi: fondo negro solido, colores planos sin lineart y un rostro minimalista que conserva unicamente ojos ovalados negros y rubor, sin nariz, boca ni cejas. Esta pensado para avatares cuadrados o circulares.

El adaptador se distribuye como un unico archivo safetensors (`flatface_v1.safetensors`) de aproximadamente 0,2 GB, con rango 32 y activado mediante la palabra clave `flatface`. Se entreno con 28 imagenes de 512x512 durante 800 pasos en una RTX 4070 SUPER de 12 GB, en unos 29 minutos, usando el nodo TrainLoraNode integrado en ComfyUI 0.40.0.

Su relevancia es acotada pero practica: permite generar avatares consistentes de estilo plano y sin rasgos faciales detallados con el ecosistema SDXL/Illustrious, encajando en flujos de trabajo de ComfyUI y en pipelines de generacion de imagenes para perfiles, bots o comunidades. No es un modelo generalista, sino un adaptador de nicho con una funcion estetica muy definida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un modelo de difusion latente SDXL (Illustrious XL v2.0); transformer de difusion con codificador de texto CLIP |
| Parametros totales | No disponible (LoRA de rango 32; el repositorio ocupa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; la longitud de prompt depende del codificador CLIP del modelo base) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en bf16 durante el entrenamiento; el archivo distribuido es safetensors) |
| Idiomas soportados | No disponibles (los prompts del autor estan en ingles; el modelo base usa codificador CLIP) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (`flatface_v1.safetensors`) |

## Arquitectura y entrenamiento

flatface-lora es un adaptador de bajo rango (rank 32) aplicado sobre Illustrious XL v2.0, un modelo de difusion latente de la familia SDXL. El adaptador modifica las capas de atencion y proyeccion del UNet y del codificador de texto CLIP del modelo base, de modo que el modelo base debe cargarse por separado: el repositorio no incluye los pesos originales de Illustrious XL v2.0.

El entrenamiento se realizo con 28 imagenes de 512x512 durante 800 pasos, con tasa de aprendizaje 1e-4, tamano de lote 1, acumulacion de gradiente 4 y precision bf16, usando el nodo TrainLoraNode de ComfyUI 0.40.0 sobre una NVIDIA GeForce RTX 4070 SUPER (12 GB de VRAM), un i9-14900k y 64 GB de DDR5. El proceso completo, incluyendo codificacion del dataset y guardado del LoRA, duro unos 29 minutos. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un adaptador de estilo. La palabra clave de activacion es `flatface`.

## Capacidades

- Generacion de imagenes texto-a-imagen en el estilo chibi de rostro plano, con fondo negro solido y colores planos.
- Rostro minimalista: ojos ovalados negros verticales y rubor, sin nariz, boca ni cejas.
- Composicion de avatares cuadrados o circulares orientados a cabecera y busto.
- Compatibilidad con LoRAs de personaje apilados: el autor documenta combinaciones con LoRAs de Su, Robin y Elysia ajustando pesos de modelo y CLIP.
- Control fino mediante prompts positivos y negativos con pesos (por ejemplo `(no lineart:1.2)`, `(flat color:1.2)`).
- Integracion con ComfyUI mediante LoraLoader, con `strength_model` y `strength_clip` ajustables.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de vision o audio: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Generacion de avatares para perfiles y comunidades: el LoRA produce directamente cabeceras chibi con fondo negro y colores planos, listas para recortar en cuadrado o circulo, con 1024x1024, 28-32 pasos y cfg 6,5-7,0 como ajustes recomendados.
- Creacion de iconos de bots y asistentes: al eliminar lineart, nariz, boca y cejas, la salida mantiene una estetica uniforme y legible a tamanos pequenos, adecuada para iconos de aplicacion o avatares de chat.
- Ilustracion de personajes de franquicias con LoRA de personaje apilado: el autor documenta combinaciones con LoRAs de Su, Robin y Elysia, ajustando el peso del personaje entre 0,6 y 0,9 y el peso CLIP entre 0,3 y 0,6 para equilibrar estilo y fidelidad.
- Prototipado rapido de identidades visuales en proyectos de videojuego o ficcion: permite explorar variantes de un mismo personaje en estilo plano sin reentrenar, cambiando solo la descripcion del personaje en el prompt.
- Generacion por lotes en pipelines de ComfyUI: al ser un LoRA ligero de 0,2 GB, se puede cargar y descargar dinamicamente en flujos automatizados que alternan estilos sin recargar el modelo base.
- Creacion de material para merchandising o stickers digitales: el estilo de color plano y sin lineart facilita el recorte y la impresion, aunque el autor advierte que el encuadre ajustado puede recortar el pelo en avatares circulares.
- Experimentacion academica o docente con LoRA y difusion: el repositorio documenta todo el proceso de entrenamiento (28 imagenes, 800 pasos, rank 32, 29 minutos en una RTX 4070 SUPER), lo que lo convierte en un caso reproducible para ensenar ajuste fino de SDXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta imagenes comparativas cualitativas (con y sin LoRA) bajo ajustes identicos de prompt, semilla y muestreador, sin metricas cuantitativas como FID, CLIP score o evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base Illustrious XL v2.0 (SDXL), que en precision bf16 ocupa del orden de 6-7 GB de VRAM; con cuantizacion o descarga de componentes puede reducirse.
- GPU recomendadas: cualquier GPU capaz de ejecutar SDXL a 1024x1024, como RTX 3060 12 GB, RTX 4070 SUPER (la usada por el autor para entrenar), RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM ejecutando SDXL en fp16/bf16; el adaptador en si no anade carga apreciable.
- Opciones de despliegue: ComfyUI (flujo documentado por el autor con LoraLoader), Automatic1111/Forge y otros frontends compatibles con SDXL y LoRA; tambien es posible usar bibliotecas de difusion en Python que carguen adaptadores LoRA sobre SDXL.
- Latencia y throughput estimados: no disponibles. El autor solo reporta el tiempo de entrenamiento (unos 29 minutos para 800 pasos en una RTX 4070 SUPER), no tiempos de inferencia.
- Ajustes de muestreo recomendados: 1024x1024, 28-32 pasos, cfg 6,5-7,0, muestreador euler_ancestral, scheduler normal, denoise 1,0 y fuerza del LoRA 1,0-1,2.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flatface-lora (Qaaxaap) | LoRA de estilo sobre Illustrious XL v2.0 | No disponible (rank 32, repo de 0,2 GB) | No aplica | Sin benchmarks; comparativas cualitativas del autor | CreativeML OpenRAIL-M | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Illustrious XL v2.0 (OnomaAIResearch) | Modelo base SDXL | No disponible en la informacion | No aplica | No disponible | CreativeML OpenRAIL-M | Hugging Face |
| LoRAs de estilo chibi para SDXL en la comunidad | Adaptadores LoRA | Variable | No aplica | No disponible | Habitualmente CreativeML OpenRAIL-M | Hugging Face y Civitai |

No se dispone de datos comparativos cuantitativos frente a alternativas concretas; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado a 512x512: el detalle fino es limitado; el autor recomienda hires fix o escalado para salidas de alta resolucion.
- Encuadre ajustado en las imagenes de entrenamiento: el pelo puede quedar recortado en avatares circulares.
- Al apilar con un LoRA de personaje, los rasgos del personaje y el estilo se afectan mutuamente; hay que ajustar pesos por personaje (flatface 1,0-1,2, personaje 0,6-0,9 en modelo y 0,3-0,6 en CLIP).
- Solo cubre el estilo de avatar: no esta pensado para escenas completas, iluminacion compleja ni composiciones con varios personajes.
- Riesgo de alucinacion y artefactos propio de los modelos de difusion: prompts fuera de dominio pueden producir anatomias o detalles inconsistentes.
- Sesgos conocidos: no documentados por el autor; al estar entrenado con 28 imagenes de personajes de franquicias, puede reproducir sesgos esteticos de ese conjunto.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso (prohibiciones de uso malicioso o danino descritas en la licencia); el uso comercial esta permitido con condiciones, pero conviene revisar el texto completo en LICENSE.md.
- El repositorio no incluye los pesos del modelo base; es obligatorio descargar Illustrious XL v2.0 por separado y respetar su licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni soporte documentado.
- No hay informacion sobre idiomas soportados en los prompts; el autor solo documenta prompts en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/Qaaxaap/flatface-lora
- Modelo base: https://huggingface.co/OnomaAIResearch/Illustrious-XL-v2.0
- Licencia CreativeML OpenRAIL-M (referenciada en el repositorio como LICENSE.md): https://huggingface.co/Qaaxaap/flatface-lora/blob/main/LICENSE.md
- ComfyUI (herramienta de entrenamiento e inferencia citada por el autor): https://github.com/comfyanonymous/ComfyUI
