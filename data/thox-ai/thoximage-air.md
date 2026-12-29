# Thox-ai/ThoxImage-Air

## Resumen

ThoxImage-Air es un paquete de despliegue experimental publicado por Thox-ai dentro de su familia THOX Media (categoria Graphics & Images). No contiene pesos del denoisificador ni del codificador de texto: el repositorio (0,68 GB) incluye unicamente el VAE en formato safetensors (`v1/qwen_image_2.1_vae_bf16.safetensors`, 675.509.688 bytes), seleccionado y perfilado para el nivel de dispositivo ThoxAir (E2, 2 GB).

El paquete esta construido sobre la tuberia texto-a-imagen Qwen-Image-2.1-Turbo (modelo base Qwen/Qwen-Image-2.1-Turbo y Qwen/Qwen3-VL-8B-Instruct como codificador de texto), que el autor ejecuta con stable-diffusion.cpp (`sd-cli`) siguiendo el esquema Turbo: 8 pasos, CFG 1.0, muestreador Euler y una lista fija de sigmas del checkpoint. Thox declara haber realizado solo seleccion de cuantizacion por componente, empaquetado, perfil de ejecucion (`thox-profile.json`) y documentacion; los pesos son byte a byte identicos a los de origen.

Su relevancia es limitada pero ilustrativa: documenta una arquitectura de servicio hibrida en la que el dispositivo ligero actua solo como punto de decodificacion latente, mientras el denoisificador y el codificador corren en un nodo de render o en un par de MeshStack. El propio autor marca la variante como EXPERIMENTAL y no verificada de extremo a extremo en hardware de esa clase, y advierte que los materiales Qwen estan bajo Qwen Research License, solo para fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion texto-a-imagen (denoisificador de 7B destilado por pasos + codificador Qwen3-VL-8B + VAE); en este repo solo se incluye el VAE |
| Parametros totales | No disponible para el paquete; el denoisificador upstream es de 7B. El repositorio pesa 0,68 GB (solo VAE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles por componente definidos en `thox-profile.json`); el VAE incluido esta en bf16 |
| Idiomas soportados | No disponible (prompts de texto; idioma no declarado) |
| Licencia | `other` / qwen-research (Qwen Research License Agreement, 2026-09-20): solo no comercial; el codificador de texto es Apache-2.0 |
| Formato de pesos | safetensors (VAE en este repo); GGUF para denoisificador y codificador en los repositorios de origen; perfil de ejecucion JSON |

## Arquitectura y entrenamiento

ThoxImage-Air no es un modelo entrenado, sino una variante empaquetada por dispositivo de la tuberia Qwen-Image-2.1-Turbo. La cadena completa se compone de tres piezas: un denoisificador de difusion de 7B destilado por pasos (esquema Turbo de 8 pasos), un codificador de texto basado en Qwen3-VL-8B-Instruct y un VAE. En este repositorio solo se distribuye el VAE, procedente de Comfy-Org/Qwen-Image-2.1 (revision aacf31a6d48e), con sha256 verificado contra los hashes LFS de origen al empaquetar; los valores completos estan en `thox-profile.json`.

Los pesos GGUF del denoisificador son conversiones de AtomicChat del checkpoint en formato Diffusers de Qwen. Los GGUF del codificador son una edicion de abliteracion de Qwen3-VL-8B-Instruct realizada por AtomicChat y cuantizada por ellos: la direccion de rechazo se elimina por proyeccion, sin LoRA y sin necesidad de entorno Diffusers. Thox no ha entrenado, ajustado, editado ni recuantizado los pesos. La ejecucion se realiza con stable-diffusion.cpp (`sd-cli`, compilacion de 2026-10-06 o posterior; las listas personalizadas de sigmas exigen el commit c150a6b o posterior, y el upstream se valido en 36f1b1a) con atencion de difusion (`--diffusion-fa`), lista de sigmas fija y resolucion de 1024x1024 cuando el render se delega en host o malla.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante la tuberia Qwen-Image-2.1-Turbo en esquema Turbo: 8 pasos, CFG 1.0, Euler, lista de sigmas fija.
- Decodificacion latente en el dispositivo: ThoxAir recibe los latentes del host y decodifica y muestra la imagen con el VAE incluido.
- Modo cliente ligero alternativo: recibe el PNG final ya generado.
- Edicion de imagen e entrada de vision: los proyectores mmproj existen en el repositorio del codificador, pero no se incluyen en este paquete.
- Generacion asistida por host o malla (ThoxKey o MeshStack): ninguna parte de la difusion se ejecuta en el dispositivo.
- Sin filtro de contenido en el pipeline de Qwen-Image; el codificador incorpora la edicion de abliteracion de AtomicChat (efecto medido nulo en su sonda de 45 prompts de imagen).
- Capacidades conversacionales o de razonamiento: no aplican a este paquete (el codificador se usa como codificador de texto de difusion, no como modelo de chat).

## Casos de uso

- Ilustraciones y borradores creativos internos: generacion de imagenes de 1024x1024 con la tuberia Turbo delegando el render al host o a un par de malla y decodificando en ThoxAir; adecuado porque el dispositivo solo necesita memoria para el VAE.
- Graficos de producto y recursos de interfaz dentro del ecosistema THOX: imagenes para documentacion, pantallas o materiales de marketing, siempre que se respete la restriccion de uso no comercial de la licencia qwen-research.
- Evaluacion interna de perfiles de servicio de difusion en dispositivos pequenos: estudios de cuantizacion, pesos transmitidos por flujo y enrutado de peticiones completas sobre MeshStack, que es el proposito declarado del perfil `thox-profile.json`.
- Arquitectura de cliente ligero para terminales con 2 GB: el dispositivo recibe latentes de un nodo de render y decodifica localmente con el VAE bf16, evitando almacenar denoisificador o codificador en el terminal.
- Prototipado de despliegue con stable-diffusion.cpp: validacion de scripts `sd-cli` con lista de sigmas personalizada, atencion de difusion y resolucion fijada, replicable en nodos de render con GPU.
- Integracion en cadena de herramientas de generacion bajo demanda: el paquete documenta los hashes y el perfil de ejecucion necesarios para reproducir exactamente la misma composicion que el upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion aportada por el autor es la sonda de AtomicChat sobre el codificador abliterado: en 45 prompts de imagen, cero prompts cambiaron de resultado respecto al codificador estandar; como modelo de chat, los rechazos a prompts daninos pasan de 88,9 % a 1,2 % con MMLU sin cambios.

## Requisitos de hardware

- Huella local en el dispositivo ThoxAir (E2, 2 GB): 675.509.688 bytes (0,68 GB), unicamente el VAE.
- El denoisificador de 7B y el codificador Qwen3-VL-8B no caben en un terminal de 2 GB y se ejecutan en un host ThoxKey o en un par de MeshStack.
- VRAM estimada para el denoisificador y el codificador: no disponible en la informacion proporcionada; depende del nivel de cuantizacion GGUF de esos componentes, definido en `thox-profile.json` del ecosistema THOX.
- GPU recomendadas: no disponible; Thox declara que la generacion no se ejecuta en el dispositivo y no especifica el hardware del nodo de render.
- Motores de despliegue: stable-diffusion.cpp (`sd-cli`) con `--diffusion-fa`; ejecucion asistida por host o malla segun `thox-profile.json`.
- Latencia y rendimiento: no disponibles. La variante esta marcada como EXPERIMENTAL y no verificada de extremo a extremo en hardware de clase dispositivo.

## Comparativa con modelos similares

| Modelo | Denoisificador | Parametros totales | Longitud de contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxImage-Air (este paquete) | Qwen-Image-2.1-Turbo, 8 pasos | Solo VAE en repo; denoisificador 7B en origen | No disponible | qwen-research (no comercial) + codificador Apache-2.0 | Publico en Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen-Image-2.1-Turbo | Denoisificador 7B destilado por pasos | 7B (denoisificador) | No disponible | Qwen Research License | Upstream en Hugging Face |
| Comfy-Org/Qwen-Image-2.1 | Tuberia Qwen-Image 2.1 en formato Diffusers para Comfy | No disponible | No disponible | Qwen Research License | Publico en Hugging Face |
| ThoxImage-Key / ThoxImage-Clip | Variantes THOX con el codificador de texto | No disponible | No disponible | No disponible | Referenciadas en esta model card como paquetes hermanos |

## Limitaciones y advertencias

- Estado experimental: el perfil de dispositivo no se ha verificado de extremo a extremo en hardware de clase dispositivo; el autor pide no tratarlo como una compilacion cualificada.
- No hay generacion en el dispositivo: el terminal solo decodifica latentes; requiere un host ThoxKey o un par de MeshStack para el denoisificador y el codificador.
- Licencia: el denoisificador y el VAE estan bajo Qwen Research License Agreement (2026-09-20), solo para uso no comercial; el uso comercial exige una licencia comercial de Qwen. No estan autorizados para lanzamiento comercial en dispositivos THOX.
- El paquete no incluye denoisificador ni codificador, por lo que no es ejecutable por si solo: solo aporta el VAE y el perfil de ejecucion.
- Los proyectores mmproj (edicion y vision) no estan incluidos; se encuentran en el repositorio del codificador.
- El codificador lleva una edicion de abliteracion que elimina la direccion de rechazo: en uso de chat, los rechazos ante prompts daninos caen del 88,9 % al 1,2 %, lo que supone un riesgo de generacion de contenido no filtrado.
- Riesgo de alucinacion y sesgos: no disponibles; no hay evaluaciones reportadas del pipeline completo.
- Idiomas soportados y comportamiento multilingue: no declarados.
- Requisitos de version del motor: compilacion de stable-diffusion.cpp de 2026-10-06 o posterior; las listas de sigmas personalizadas requieren el commit c150a6b o posterior.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia externa de uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxImage-Air
- Licencia Qwen Research (Qwen-Image-2.1): https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Modelo base (denoisificador): https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo base (codificador): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Origen del VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1 (revision aacf31a6d48e, carpeta `vae/`)
- Proyectores mmproj (no incluidos): repositorio del codificador en Hugging Face
- Motor de inferencia: stable-diffusion.cpp (`sd-cli`, commits c150a6b y 36f1b1a)
