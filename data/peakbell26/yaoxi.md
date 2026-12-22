# peakbell26/yaoxi

## Resumen

Yao Xi (姚曦) es un LoRA de personaje para modelos de generacion de imagen de la familia Stable Diffusion XL, entrenado sobre el checkpoint base hsUltrahdCG v6.0 (derivado de Illustrious). Lo publica el usuario peakbell26 en Hugging Face y reproduce al personaje homonimo de la serie de animacion 3D *Shrouding the Heavens* (遮天 / Zhe Tian). No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que se aplica sobre un checkpoint SDXL ya existente para condicionar la generacion hacia la apariencia del personaje.

El adaptador se entreno con 58 imagenes etiquetadas al estilo booru y un trigger tag (`yaoxi`), con dimension de red 64 y alpha 32, durante 10 epocas planificadas de las que solo se publico el checkpoint de la epoca 6 (paso 1.218 de 2.030). El repositorio ocupa 0,5 GB y no incluye las imagenes de entrenamiento. Su relevancia es acotada: sirve para quien necesite generar imagenes consistentes de este personaje concreto dentro de un pipeline SDXL/Illustrious, no como herramienta general.

La licencia figura como "unknown" en los metadatos de Hugging Face y el autor declara que es una obra derivada sujeta a los terminos del checkpoint base, ademas de fan-made y no comercial. No hay informacion sobre idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (UNet + text encoder), checkpoint base hsUltrahdCG v6.0 derivado de Illustrious |
| Parametros totales | No disponible (adaptador LoRA; dim 64 / alpha 32 sobre el checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; resolucion de entrenamiento 1024x1024) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | unknown (el autor indica que hereda la licencia del checkpoint base y que es obra fan no comercial) |
| Formato de pesos | Safetensors (archivo LoRA, referenciado como `yaoxi-000006` en los ejemplos de uso) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (`networks.lora`) con rango 64 y alpha 32, aplicado sobre un checkpoint SDXL de estilo CG semirrealista (hsUltrahdCG v6.0, basado en Illustrious). El entrenamiento se realizo con LoRA_Easy_Training_Scripts sobre el backend kohya-ss sd-scripts en una NVIDIA RTX 4070 Ti SUPER, con optimizador AdamW (weight decay 0,1), scheduler cosine_with_restarts sin warmup, learning rate de 2e-4 para el UNet y 5e-5 para el text encoder, min SNR gamma 5, batch size 2 sin acumulacion de gradientes, resolucion 1024x1024, tipo de prediccion epsilon, sin noise offset y con VAE sdxl_vae. El tiempo de entrenamiento hasta el checkpoint publicado fue de 27 minutos.

El dataset consta de 58 imagenes del personaje con 7 repeticiones por epoca, etiquetadas en estilo booru mediante DatasetHelpers usando `yaoxi` como tag de personaje. Se planificaron 10 epocas (2.030 pasos) pero solo se libero el checkpoint de la epoca 6 (paso 1.218). No se documenta ningun proceso de RLHF, DPO ni ajuste por preferencias, algo esperable en un adaptador de difusion. Las imagenes de entrenamiento no se distribuyen con el modelo.

## Capacidades

- Generacion de imagenes text-to-image de un personaje concreto (Yao Xi) mediante el trigger tag `yaoxi`.
- Condicionamiento de apariencia: pelo largo negro, recogido medio, adornos de pelo, ropa china (hanfu crema), labios rojos, pestanas marcadas, segun el prompt de ejemplo.
- Integracion como LoRA en AUTOMATIC1111/Forge (sintaxis `<lora:yaoxi-000006:0.7>`) y en ComfyUI mediante nodo LoraLoader.
- Peso recomendado de 0,7 a 1,0; resolucion 1024x1024 u otras proporciones compatibles con SDXL; clip skip por defecto.
- Soporte de prompt negativo estandar de SDXL (calidad, anatomia, marcas de agua).
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision, audio ni capacidades de agente: es un adaptador de difusion, no un modelo de lenguaje.

## Casos de uso

- Ilustracion de fan art del personaje: generar imagenes consistentes de Yao Xi con el trigger `yaoxi` y el peso recomendado 0,7-1,0 sobre el checkpoint base, util para comunidades de la serie *Shrouding the Heavens*.
- Creacion de variaciones de vestuario y pose: manteniendo el tag de personaje y ajustando el prompt positivo, aunque el autor advierte que con solo 58 imagenes el modelo rinde mejor con el atuendo principal.
- Produccion de assets para proyectos derivados no comerciales (fanzines, mods, fondos de pantalla) donde se necesite coherencia visual del personaje entre imagenes.
- Prototipado de pipelines de generacion de imagen en ComfyUI: el LoRA se carga con un nodo LoraLoader tras el checkpoint loader, lo que permite encadenarlo con otros adaptadores y flujos de postprocesado.
- Experimentacion en investigacion sobre adaptadores de bajo rango: el repositorio documenta hiperparametros completos (rango, alpha, learning rates, scheduler, min SNR gamma), lo que lo hace util como caso de estudio reproducible de entrenamiento LoRA en SDXL.
- Generacion por lotes con scripts de AUTOMATIC1111/Forge: la sintaxis de invocacion en el prompt facilita automatizar tandas de imagenes con el peso del LoRA ajustado por parametro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparativas), solo imagenes de muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SDXL, los requisitos son los del checkpoint base SDXL (tipicamente 8-12 GB en fp16 segun resolucion y optimizaciones).
- GPU de entrenamiento documentada: NVIDIA RTX 4070 Ti SUPER (27 minutos hasta el checkpoint publicado).
- GPU recomendadas para inferencia: no disponibles en la informacion; cualquier GPU capaz de ejecutar SDXL a 1024x1024.
- Cabe en GPU de consumo: si, siempre que el checkpoint base SDXL quepa en la GPU; el adaptador anade una sobrecarga minima (repositorio de 0,5 GB).
- Opciones de despliegue: AUTOMATIC1111, Forge y ComfyUI (documentadas por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| peakbell26/yaoxi | LoRA de personaje SDXL | hsUltrahdCG v6.0 (Illustrious) | No disponible (dim 64 / alpha 32) | No aplica | unknown | Hugging Face, 0 descargas, 0 likes |
| Otros LoRA de personaje SDXL/Illustrious | LoRA de personaje SDXL | Varios checkpoints Illustrious | Variable | No aplica | Variable | No disponible en la informacion |
| Checkpoint base hsUltrahdCG v6.0 | Checkpoint SDXL completo | Illustrious | No disponible | No aplica | Sujeta a sus propios terminos | No disponible en la informacion |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeno (58 imagenes): el autor advierte que funciona mejor con el atuendo y estilo principales del personaje; otros vestuarios pueden requerir prompts mas fuertes.
- Entrenado sobre un checkpoint CG semirrealista: los resultados sobre checkpoints de anime plano pueden variar.
- Licencia "unknown": el autor indica que el LoRA hereda los terminos del checkpoint base, por lo que el uso comercial queda sujeto a una licencia no verificada y potencialmente restrictiva.
- Obra fan no comercial: Yao Xi y *Shrouding the Heavens* pertenecen a sus titulares de derechos; el proyecto no esta afiliado ni respaldado por ellos.
- El autor solicita no usar el modelo para contenido explicito, danino o enganoso.
- Checkpoint publicado incompleto respecto al plan de entrenamiento: solo se libero la epoca 6 de 10 (paso 1.218 de 2.030), lo que puede limitar la fidelidad frente a un entrenamiento completo.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o de vestuario incoherentes, de ahi el prompt negativo recomendado.
- Sin informacion sobre idiomas: los prompts de ejemplo estan en ingles y no hay evidencia de soporte para otros idiomas.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/peakbell26/yaoxi
- DatasetHelpers: https://github.com/Particle1904/DatasetHelpers
- LoRA_Easy_Training_Scripts: https://github.com/derrian-distro/LoRA_Easy_Training_Scripts
