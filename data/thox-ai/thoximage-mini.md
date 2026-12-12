# Thox-ai/ThoxImage-Mini

## Resumen

ThoxImage-Mini es un paquete de despliegue para generación de imágenes texto-a-imagen publicado por Thox-ai dentro de su ecosistema THOX Media. No es un modelo entrenado desde cero: empaqueta los pesos GGUF upstream del pipeline Qwen-Image-2.1-Turbo (un denoiser DiT destilado de 7B en 8 pasos, un VAE y un encoder de texto Qwen3-VL-8B-Instruct) y los perfila para una única clase de dispositivo, la ThoxMini (P4, 4 GB). El repositorio contiene únicamente el denoiser cuantizado y el VAE; el encoder de texto se sirve desde un par MeshStack o un host ThoxKey.

El interés técnico está en la receta de despliegue: cuantización agresiva del denoiser a Q2_K (2,55 GB), VAE en bf16 (0,68 GB) y un perfil de ejecución legible por máquina (`thox-profile.json`) que fija resolución máxima de 768x768, 8 pasos, CFG 1.0, sampler Euler y una lista de sigmas fija. Se ejecuta con stable-diffusion.cpp (`sd-cli`), no con Diffusers, y los pesos son byte-idénticos a los upstream según los hashes sha256 declarados.

Ahora bien, el propio autor lo marca como EXPERIMENTAL: el perfil de dispositivo no se ha verificado de extremo a extremo en hardware de esa clase, y el pipeline completo no cabe en 4 GB (el build más pequeño del encoder solo ya ocupa 3,34 GB; el conjunto completo mínimo, 6,57 GB). Además, la licencia del denoiser y del VAE es la Qwen Research License (solo uso no comercial), lo que bloquea su distribución comercial en dispositivos THOX hasta que exista una licencia comercial aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion texto-a-imagen: denoiser DiT destilado en pasos (Turbo) + VAE + encoder de texto Qwen3-VL-8B-Instruct |
| Parametros totales | 7.115.124.736 (denoiser, segun safetensors); el encoder de texto no se incluye en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Denoiser en GGUF Q2_K (variante AD); VAE en bf16 (safetensors); encoder servido aparte en builds ThoxImage-Key o ThoxImage-Clip |
| Idiomas soportados | No disponible (prompts en lenguaje natural; sin listado de idiomas) |
| Licencia | Qwen Research License Agreement (2026-09-20), solo uso no comercial; encoder Apache-2.0; el repo declara `license: other` |
| Formato de pesos | GGUF (denoiser) y safetensors bf16 (VAE) |
| Resolucion maxima | 768x768 |
| Pasos de muestreo | 8 (schedule Turbo), CFG 1.0, sampler Euler, lista de sigmas fija |
| Huella local | 3.228.843.160 B (3,23 GB) |
| Motor de inferencia | stable-diffusion.cpp (`sd-cli`), build 2026-10-06 o posterior |

## Arquitectura y entrenamiento

El pipeline sigue la composicion upstream de Qwen-Image-2.1-Turbo: un denoiser transformer de difusion (DiT) destilado para generar en 8 pasos con CFG 1.0, un VAE que decodifica el latente a imagen y un encoder de texto basado en Qwen3-VL-8B-Instruct que produce el condicionamiento. La decodificacion usa atencion flash para difusion (`--diffusion-fa`) y una lista de sigmas fija propia del checkpoint Turbo, que sustituye al scheduler por defecto. Thox no ha entrenado, afinado, editado ni recuantizado los pesos: los GGUFs del denoiser son conversiones de AtomicChat del checkpoint en formato Diffusers de Qwen, y los del encoder son una edicion por abliteracion de Qwen3-VL-8B-Instruct, tambien de AtomicChat.

La innovacion del paquete es de despliegue, no de modelado: seleccion de tier de cuantizacion por componente segun el suelo de memoria del dispositivo, empaquetado con perfil de ejecucion en JSON, topes de resolucion y pasos, y particionado del pipeline entre dispositivo y malla (el encoder se ejecuta en un peer MeshStack o host ThoxKey y devuelve el condicionamiento). No hay LoRA en la cadena ni se requiere runtime Diffusers. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural, con resolucion de hasta 768x768.
- Generacion en 8 pasos con CFG 1.0, lo que reduce el coste computacional frente a schedules de 20-50 pasos.
- Ilustracion, graficos de producto, imagenes de interfaz y borradores creativos, segun el uso previsto declarado.
- Edicion de imagen y entrada de vision: los proyectores mmproj existen upstream en el repo del encoder, pero no se incluyen en este paquete.
- Condicionamiento por encoder remoto: el encoder de texto puede servirse desde un peer de malla, habilitando despliegues con memoria muy limitada en el dispositivo.
- Modelo de chat (via el encoder Qwen3-VL-8B-Instruct abliterado), con rechazos a prompts daninos reducidos del 88,9 % al 1,2 % y MMLU sin cambios segun la medicion de AtomicChat.
- No se declaran capacidades de tool calling, agentes, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de imagenes en dispositivo de gama baja: el paquete cabe en 3,23 GB locales (denoiser Q2_K + VAE) y permite producir imagenes de 768x768 en un ThoxMini de 4 GB con el encoder en la malla, lo que habilita demostraciones y prototipos sin GPU dedicada.
- Graficos de producto y UI imagery: el uso previsto declarado incluye imagenes para interfaces y materiales de producto dentro del ecosistema THOX, con el schedule Turbo de 8 pasos para iteracion rapida.
- Borradores creativos e ilustracion: la generacion en 8 pasos con CFG 1.0 permite producir varias propuestas por prompt en poco tiempo, adecuado para exploracion de conceptos antes de un render de mayor calidad.
- Evaluacion de perfiles de servicio de difusion en dispositivos pequenos: el repo esta pensado para I+D interno sobre cuantizacion, pesos transmitidos por streaming y enrutado de peticiones completas sobre MeshStack.
- Banch de pruebas de cuantizacion Q2_K en difusion: util para medir la degradacion de calidad de un denoiser DiT a 2 bits frente a builds de mayor precision en el mismo dispositivo.
- Servicio de generacion asistido por malla: en despliegues donde el dispositivo solo ejecuta denoiser y VAE, el encoder remoto permite atender peticiones de imagen sin almacenar localmente los 3,34 GB minimos del encoder.
- Pruebas de integracion con stable-diffusion.cpp: el perfil JSON y la linea de comandos documentada sirven como referencia para validar builds del motor y listas de sigmas personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una medicion del encoder de AtomicChat sobre 45 prompts de imagen, en la que cero prompts cambiaron de resultado respecto al encoder original, y cifras de comportamiento como modelo de chat (rechazos 88,9 % a 1,2 %, MMLU sin cambios). No hay datos de FID, CLIP score, throughput ni latencia.

## Requisitos de hardware

- Huella local del repo: 3,23 GB (denoiser Q2_K de 2,55 GB + VAE bf16 de 0,68 GB).
- Pipeline completo local: no cabe en 4 GB; el build mas pequeno del encoder ocupa 3,34 GB y el conjunto completo minimo 6,57 GB.
- Dispositivo objetivo: ThoxMini (P4, 4 GB), con encoder servido desde un peer MeshStack o un host ThoxKey.
- GPU recomendadas: no disponibles en la informacion proporcionada; el perfil declarado es de dispositivo de 4 GB, no de GPU de servidor.
- Cabe en GPU de consumo: previsiblemente si para el par denoiser+VAE (3,23 GB), pero no se aportan mediciones ni modelos concretos verificados.
- Opciones de despliegue: stable-diffusion.cpp (`sd-cli`), build 2026-10-06 o posterior (las listas de sigmas personalizadas requieren el commit c150a6b o posterior; upstream validado en 36f1b1a).
- Latencia y throughput: no disponibles; el perfil no se ha verificado de extremo a extremo en hardware de la clase objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxImage-Mini | 7,1B (denoiser) | 768x768, 8 pasos | Qwen Research (no comercial) | GGUF Q2_K + safetensors | Paquete de despliegue per-dispositivo, encoder remoto, experimental |
| Qwen-Image-2.1-Turbo (upstream) | 7B (denoiser) | No disponible | Qwen Research | Diffusers / GGUF | Modelo base; el paquete THOX usa sus pesos sin modificar |
| Qwen3-VL-8B-Instruct | 8B | No disponible | Apache-2.0 | safetensors / GGUF | Encoder de texto del pipeline; la version de AtomicChat aplica abliteracion |

No se dispone de datos de rendimiento comparado (FID, CLIP, throughput) entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el perfil de dispositivo no se ha verificado de extremo a extremo en hardware de la clase ThoxMini; no debe tratarse como un build cualificado para dispositivo.
- Licencia no comercial: el denoiser y el VAE estan bajo la Qwen Research License Agreement (2026-09-20), solo para fines no comerciales. El uso comercial requiere una licencia aparte de Qwen; el autor declara explicitamente que estas variantes no estan autorizadas para envio comercial en dispositivos THOX.
- Dependencia de malla: el pipeline completo no cabe en 4 GB; sin un peer MeshStack o host ThoxKey que sirva el encoder, el dispositivo no puede generar imagenes.
- Cuantizacion agresiva: el denoiser va en Q2_K, lo que puede degradar la calidad frente a builds de mayor precision; no se aportan metricas de esa degradacion.
- Propiedad "uncensored" matizada: el pipeline original de Qwen no incluye filtro de contenido y no se elimino nada del denoiser ni del VAE; la edicion de abliteracion del encoder no cambio el resultado en 45 prompts de imagen segun la medicion upstream. El modelo no genera categorias que el pipeline original no pueda.
- Riesgo de alucinacion visual y de sesgos: no se documentan evaluaciones de sesgo ni de fidelidad prompt-imagen en la informacion disponible.
- Idiomas: no se declara listado de idiomas soportados; el comportamiento multilingue de los prompts no esta documentado.
- Dependencia de version del motor: las listas de sigmas personalizadas requieren una version concreta de stable-diffusion.cpp; builds antiguos pueden producir resultados distintos.
- Proyectores mmproj (edicion y vision) no incluidos: las capacidades de edicion de imagen no estan disponibles con este paquete tal cual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxImage-Mini
- Modelo base (denoiser): https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo base (encoder): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Conversiones GGUF del denoiser: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- VAE upstream: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Motor stable-diffusion.cpp: no disponible en la informacion proporcionada
