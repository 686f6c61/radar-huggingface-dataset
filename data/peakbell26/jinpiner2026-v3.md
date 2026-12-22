# peakbell26/jinpiner2026-v3

## Resumen

Jin Ping'er (金瓶儿) – Jade Dynasty 3D | Character LoRA es un adaptador LoRA de personaje para generacion de imagen texto-a-imagen, entrenado sobre checkpoints SDXL de la familia Illustrious. Lo publica el usuario peakbell26 en Hugging Face y representa al personaje Jin Ping'er de la serie de animacion 3D *Jade Dynasty* (诛仙 / Zhu Xian). El repositorio ocupa 0,5 GB y contiene pesos LoRA, no un modelo base completo.

El modelo resuelve un problema acotado: reproducir de forma consistente la apariencia de un personaje concreto (pelo largo negro, recogido medio, joyeria, ojos verdes, hanfu amarillo) mediante una etiqueta de activacion (`jinpinger`) y un peso LoRA recomendado de 0,7 a 1,0. Se entreno el 11 de junio de 2026 con 36 imagenes y se publico en diciembre de 2026, con un dataset pequeno que limita su generalizacion a otros vestuarios y estilos.

Es relevante para desarrolladores y artistas que construyen pipelines de generacion de personajes consistentes con SDXL/Illustrious (AUTOMATIC1111, Forge, ComfyUI), pero su licencia es desconocida y el autor la declara como obra derivada no comercial, lo que impide asumir uso comercial sin aclaracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (red `networks.lora`) sobre checkpoint SDXL de la familia Illustrious (base: hsUltrahdCG v6.0) |
| Parametros totales | No disponible (adaptador LoRA, dim 64 / alpha 32; no se indica numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | unknown (declarada como obra derivada del checkpoint base, no comercial) |
| Formato de pesos | No disponible explicitamente; archivo LoRA compatible con A1111/Forge/ComfyUI (nombre de ejemplo `jinpiner2026-v3-000012`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 32 entrenado sobre un checkpoint SDXL Illustrious (hsUltrahdCG v6.0). El entrenamiento se realizo con LoRA_Easy_Training_Scripts (backend kohya-ss sd-scripts) en una NVIDIA RTX 4070 Ti SUPER durante 1 hora y 24 minutos. Se uso AdamW con weight decay 0,1, scheduler cosine_with_restarts sin warmup, learning rate de 2e-4 para UNet y 5e-5 para el text encoder, min SNR gamma 5, batch size 2 sin acumulacion de gradientes, resolucion 1024x1024, prediction type epsilon, sin noise offset y VAE sdxl_vae.

El dataset consta de 36 imagenes del personaje con 10 repeticiones por epoca y etiquetas estilo booru generadas con DatasetHelpers, usando `jinpinger` como etiqueta de personaje. Se entrenaron 15 epocas, pero el checkpoint publicado corresponde a la epoca 12 (paso 2.160 de 2.700). Las imagenes de entrenamiento no se distribuyen con el modelo.

## Capacidades

- Generacion de imagenes texto-a-imagen de un personaje concreto (Jin Ping'er) mediante la etiqueta `jinpinger`.
- Control de rasgos del personaje: pelo largo negro, recogido medio, joyeria, adorno de pelo, pendientes, ojos verdes y hanfu amarillo con abertura en el hombro.
- Compatibilidad con flujos SDXL: resolucion 1024x1024 y otros buckets de aspecto SDXL, clip skip por defecto.
- Integracion con AUTOMATIC1111/Forge (sintaxis `<lora:jinpiner2026-v3-000012:0.8>`) y ComfyUI (nodo `LoraLoader` tras el checkpoint loader).
- Peso LoRA ajustable entre 0,7 y 1,0 para modular la fidelidad al personaje frente al estilo del checkpoint base.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video.

## Casos de uso

- Ilustracion de personajes para proyectos de fan art: generar variaciones de Jin Ping'er en poses y escenas distintas con la etiqueta `jinpinger` y un peso LoRA de 0,8 sobre un checkpoint Illustrious.
- Creacion de hojas de personaje consistentes: producir varias imagenes con los mismos rasgos (pelo, ojos, joyeria) para fichas de referencia o storyboards de animacion.
- Prototipado visual en pipelines ComfyUI: insertar el nodo `LoraLoader` en un grafo SDXL para generar lotes de imagenes de personaje con resolucion 1024x1024.
- Generacion de key art y portadas para contenido de fans de *Jade Dynasty*: usar el LoRA junto a prompts descriptivos de vestuario y escenario, ajustando el peso para equilibrar estilo y fidelidad.
- Experimentacion con tecnicas de entrenamiento LoRA: el repositorio documenta hiperparametros completos (dim, alpha, scheduler, LR, min SNR gamma), lo que sirve como referencia reproducible para entrenar LoRAs de personaje con datasets pequenos.
- Integracion en herramientas de edicion creativa basadas en A1111/Forge: aplicar el LoRA en flujos de img2img o inpainting para retocar imagenes del personaje manteniendo su identidad.
- Docencia y demostraciones de SDXL: ejemplo de adaptador de bajo coste (0,5 GB, entrenamiento de 1 h 24 min en una GPU de consumo) para explicar el flujo LoRA sobre SDXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imagenes de muestra generadas, pero no metricas cuantitativas (FID, CLIP score, similitud de personaje u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint SDXL base (tamano completo) mas el LoRA de 0,5 GB. Un checkpoint SDXL en fp16 requiere del orden de 8-12 GB de VRAM en funcion de la optimizacion.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en una NVIDIA RTX 4070 Ti SUPER, lo que indica que el flujo de entrenamiento cabe en una GPU de consumo de gama alta.
- Cabe en GPU de consumo: si, segun la evidencia del entrenamiento en RTX 4070 Ti SUPER; para inferencia se requiere ademas cargar el checkpoint SDXL base.
- Opciones de despliegue: AUTOMATIC1111 WebUI, Forge y ComfyUI (documentados en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| peakbell26/jinpiner2026-v3 | LoRA de personaje sobre SDXL Illustrious | No disponible (dim 64 / alpha 32) | No aplica | Sin benchmarks publicados | unknown (no comercial segun el autor) | Hugging Face, 0 descargas, 0 likes |
| Checkpoint base hsUltrahdCG v6.0 | Checkpoint SDXL Illustrious | No disponible | No aplica | No disponible | No disponible | Referenciado como base, no enlazado en la informacion |
| Otros LoRA de personaje SDXL/Illustrious | LoRA de personaje | Variable | No aplica | No disponible | Variable | No disponible |

No se dispone de datos cuantitativos para establecer una comparativa de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Dataset muy pequeno (36 imagenes): el modelo funciona mejor con el vestuario y peinado principales del personaje; otros atuendos requieren prompts mas fuertes.
- Entrenado sobre un checkpoint CG semirrealista; los resultados pueden variar en checkpoints de anime plano.
- Licencia `unknown`: el autor indica que es una obra derivada del checkpoint base y sigue sus terminos, y la declara como trabajo de fans no comercial. No hay autorizacion explicita para uso comercial.
- Riesgo de derechos de autor: Jin Ping'er y *Jade Dynasty* pertenecen a sus titulares; el proyecto no esta afiliado ni respaldado por ellos.
- El autor pide no crear contenido explicito, danino o enganoso; no hay filtros tecnicos que lo garanticen.
- Riesgo de alucinacion visual y deriva de identidad cuando se usa con pesos LoRA altos o checkpoints incompatibles.
- Sin datos de benchmarks ni de cuantizacion; no se ha validado su comportamiento fuera del flujo A1111/Forge/ComfyUI descrito.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/peakbell26/jinpiner2026-v3
- LoRA_Easy_Training_Scripts: https://github.com/derrian-distro/LoRA_Easy_Training_Scripts
- DatasetHelpers: https://github.com/Particle1904/DatasetHelpers
