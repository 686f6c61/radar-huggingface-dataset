# Retro-Diffusion/rd-flow-64

## Resumen

RD Flow 64 es un modelo de texto a imagen especializado en generar pixel art autentico de 64 x 64 pixeles, desarrollado por Retro Diffusion. A diferencia de otros modelos que generan imagenes de alta resolucion y las reducen, RD Flow 64 opera directamente sobre la rejilla de 64 x 64 pixeles y selecciona cada pixel de una paleta que genera junto con la imagen, produciendo sprites con transparencia binaria real y paletas limitadas (unas 37 entradas de media por imagen).

El modelo de dibujo tiene 270,9 millones de parametros (fichero de 542 MB en fp16) y emplea una arquitectura de flow transformer con forma de reloj de arena, entrenada con flow matching. Se complementa con un codificador de texto de 3,1 mil millones de parametros derivado de Qwen3-VL-4B-Instruct (embeddings, primeras 27 de 36 capas del decodificador y normalizacion final, congeladas), incluido en el repositorio bajo licencia Apache 2.0.

Su relevancia radica en que ofrece una calidad de pixel art limpia con un coste computacional minimo: el modelo de dibujo cabe en una GPU de 2 GB y la pipeline completa se ejecuta en la CPU de un portatil convencional. Una RTX 4090 genera 4 imagenes en 0,7 segundos. Esta pensado para la generacion de assets para videojuegos, sprites y escenas retro, con un enfasis claro en prompts descriptivos largos (120-200 palabras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow transformer con forma de reloj de arena (modelo de dibujo) + codificador de texto Qwen3-VL-4B-Instruct truncado |
| Parametros totales | 270,9 M (modelo de dibujo) + 3,1 B (codificador de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (pesos publicados), bf16 y fp32 (ejecucion) |
| Idiomas soportados | Ingles (en) |
| Licencia | rd-flow-64-model-license (other); el codificador de texto se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo de dibujo es un flow transformer con forma de reloj de arena que opera directamente sobre la rejilla de 64 x 64 pixeles. Utiliza flow matching con 16 pasos de Euler y classifier-free guidance de 4. La salida es una imagen RGBA de 64 x 64 con una paleta exacta (los pixeles apuntan a entradas de paleta) y transparencia binaria. El modelo de dibujo tiene 270,9 M de parametros en fp16 (542 MB) y puede ejecutarse en bf16 o fp32.

El codificador de texto es una version truncada de Qwen3-VL-4B-Instruct: conserva los embeddings, las primeras 27 de 36 capas del decodificador y la normalizacion final, congelados y sin modificar, sumando 3,1 B de parametros en bf16 (6,2 GB). Se incluye en el subdirectorio `text_encoder/` del repositorio bajo Apache 2.0.

El entrenamiento utilizo 525.430 imagenes completas de 64 x 64: el 67 % generadas por los propios modelos de Retro Diffusion y el 33 % pixel art e ilustraciones hechas a mano reducidas a 64 x 64. Cada imagen fue descrita en detalle por un modelo de vision. El modelo esta entrenado para responder a descripciones largas y cuidadosas de 120-200 palabras que detallan el sujeto, cada parte con sus colores y posicion, la pose, la vista, el encuadre, el fondo y el contorno y sombreado.

## Capacidades

- Generacion de texto a imagen de pixel art autentico a 64 x 64 pixeles con canal alfa (RGBA).
- Transparencia binaria real en sprites, adecuada para assets de videojuegos.
- Generacion de paleta exacta junto con la imagen (unas 37 entradas de media por imagen).
- Generacion de escenas de marco completo y de sprites individuales.
- Comprension de prompts descriptivos largos (120-200 palabras) con estructura detallada de sujeto, partes, colores, pose, encuadre y fondo.
- Expansion de prompts cortos mediante un escritor de leyendas basado en LLM (integrado en el repositorio de inferencia).
- Generacion por lotes (n imagenes por prompt con semilla configurable).
- Integracion con ComfyUI mediante un paquete de nodos (cargador, generador con mascara alfa y paleta, y escritor de leyendas).
- No dispone de tool calling, capacidades de agente, vision de entrada ni audio.

## Casos de uso

- Generacion de sprites para videojuegos: el modelo produce sprites de 64 x 64 con transparencia binaria real y paletas limitadas, listos para importar directamente en motores 2D sin postprocesado de recorte ni reduccion de color.
- Creacion de assets retro para prototipado rapido: un equipo de diseno puede generar lotes de 4 imagenes en 0,7 segundos en una RTX 4090 para explorar variaciones de un personaje u objeto antes de encargar el arte final.
- Generacion de escenas de fondo para juegos: el modelo dibuja escenas de marco completo de 64 x 64, utiles para pantallas de titulo, tiles de fondo o ilustraciones de interfaz en estilo retro.
- Iteracion de diseno en portatiles sin GPU dedicada: la pipeline completa se ejecuta en la CPU de un portatil convencional, lo que permite a disenadores sin hardware especializado generar y revisar assets localmente.
- Integracion en pipelines de produccion de contenido: el paquete de nodos para ComfyUI permite encadenar la generacion con otros nodos (escritura de leyendas por LLM, guardado como PNG transparente) dentro de flujos automatizados de creacion de assets.
- Generacion de iconos y elementos de interfaz: la paleta limitada y la transparencia hacen al modelo adecuado para iconos de inventario, objetos de menu y elementos de HUD en resolucion nativa de 64 x 64.
- Ensenanza y demostracion de modelos generativos: su tamano reducido (542 MB el modelo de dibujo) y su ejecucion en CPU lo hacen viable para entornos educativos y demostraciones sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los datos de rendimiento medidos que proporciona el autor son los siguientes (4 imagenes por prompt a 16 pasos; el prompt se lee una vez por leyenda y las imagenes adicionales de la misma leyenda solo cuestan el dibujo):

| Maquina | Lectura del prompt | Dibujo de 4 imagenes | Memoria maxima |
|---|---|---|---|
| RTX 4090 | No disponible en el extracto | 0,7 s | No disponible en el extracto |
| GPU de 2 GB (prompt en CPU) | No disponible en el extracto | Menos de 1 s | No disponible en el extracto |
| Mac mini M2 de 8 GB (GPU integrada) | No disponible en el extracto | 25 s | No disponible en el extracto |

## Requisitos de hardware

- El modelo de dibujo (542 MB en fp16) cabe en una GPU de 2 GB.
- La pipeline completa, incluido el codificador de texto de 3,1 B (6,2 GB en bf16), se ejecuta en la CPU de un portatil convencional.
- En una GPU de 2 GB, el prompt se procesa en la CPU y el dibujo en la GPU, completando 4 imagenes en menos de un segundo.
- Una RTX 4090 dibuja 4 imagenes en 0,7 segundos.
- Un Mac mini M2 de 8 GB dibuja 4 imagenes en 25 segundos usando su GPU integrada.
- Opciones de despliegue: codigo de inferencia propio del repositorio (Windows, Linux, macOS), paquete de nodos para ComfyUI y API de Python (`rdflow.Pipeline`).
- No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RD Flow 64 | 0,27 B (modelo de dibujo) + 3,1 B (codificador de texto) | No disponible | Pixel art nativo 64 x 64 con transparencia; 4 imagenes en 0,7 s en RTX 4090 | rd-flow-64-model-license (other) | Hugging Face, GitHub, demo web, ComfyUI |
| Stable Diffusion 1.5 | 0,86 B | No disponible | Texto a imagen generalista; no especializado en pixel art nativo | No disponible en la informacion | No disponible en la informacion |
| SDXL | 2,6 B | No disponible | Texto a imagen de alta resolucion; no especializado en pixel art nativo | No disponible en la informacion | No disponible en la informacion |
| FLUX.1 | 12 B | No disponible | Texto a imagen de alta resolucion; no especializado en pixel art nativo | No disponible en la informacion | No disponible en la informacion |

Los datos de parametros de los modelos comparados provienen de la tabla de la model card de RD Flow 64, que los presenta como referencia de tamano (3x, 10x y 44x mas grandes respectivamente). No se dispone de datos de rendimiento comparativo ni de contexto para esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; los prompts en otros idiomas no estan contemplados en la model card.
- La resolucion de salida esta fijada a 64 x 64 pixeles; no genera imagenes de mayor resolucion.
- Los prompts cortos funcionan, pero segun el autor el rendimiento es mucho peor; el modelo rinde mejor con descripciones de 120-200 palabras.
- No se han publicado datos de sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia es `rd-flow-64-model-license` (other), con enlace a `LICENSE.md`; no se detallan en la informacion proporcionada las restricciones para uso comercial, por lo que deben consultarse en el fichero de licencia antes de un uso en produccion.
- El codificador de texto se distribuye bajo Apache 2.0, pero el modelo de dibujo queda sujeto a la licencia propia del autor.
- No se dispone de informacion sobre la longitud de contexto del codificador de texto ni sobre limites maximos de prompt en tokens.
- El modelo esta especializado exclusivamente en pixel art; no es adecuado para generacion de imagenes fotorrealistas o de alta resolucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Retro-Diffusion/rd-flow-64
- Demo web: https://retrodiffusion.ai/rd-flow#demo
- Codigo de inferencia (GitHub): https://github.com/Retro-Diffusion/rd-flow-64
- Guia de prompting: https://github.com/Retro-Diffusion/rd-flow-64/blob/main/PROMPTING.md
- Informe tecnico: https://retrodiffusion.ai/blog/rd-flow-64-technical-report
- Flujo de trabajo ComfyUI: https://github.com/Retro-Diffusion/rd-flow-64/blob/main/workflows/rd-flow-64.json
- Codificador de texto base (Qwen3-VL-4B-Instruct): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Sitio del autor: https://retrodiffusion.ai
