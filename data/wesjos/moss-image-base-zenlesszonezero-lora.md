# wesjos/MOSS-Image-Base-ZenlessZoneZero-LoRA

## Resumen

MOSS-Image-Base-ZenlessZoneZero-LoRA es un adaptador LoRA de estilo para el modelo de generacion de imagen MOSS-Image-Base (OpenMOSS), que reproduce la estetica visual del videojuego *Zenless Zone Zero*: colores saturados y vivos, renderizado limpio de trazos gruesos, escenarios urbanos con rotulacion y personajes estilizados junto a criaturas tipo Bangboo. Lo publica el usuario wesjos en Hugging Face el 26 de diciembre de 2026, con licencia Apache-2.0 y un tamano de repositorio de 1,4 GB que incluye nueve checkpoints.

El adaptador se entrena solo sobre el DiT del modelo base (el codificador de texto Qwen3.5-9B permanece congelado), con rango 32 y alpha 32, y se distribuye en safetensors de 149 MB por checkpoint. Su relevancia practica es que permite transferir un estilo de arte de videojuego concreto a un pipeline de difusion moderno sin reentrenar el modelo completo, y ofrece checkpoints intermedios cada 250 pasos para ajustar la intensidad del estilo.

La activacion se realiza con la palabra clave `zenlesszonezero_style`, aunque el autor indica que no es estrictamente obligatoria. El entrenamiento completo (3000 pasos, unas 37 epocas sobre 80 imagenes) se ejecuto en 1 hora y 49 minutos en una unica RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT denso (MOSS-Image-Base, 5.1B) con codificador de texto Qwen3.5-9B |
| Parametros totales | No disponible (adaptador de 149 MB en fp16, 504 tensores; rango 32, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible (pesos del LoRA en fp16; el modelo base se distribuye en bf16) |
| Idiomas soportados | No disponible (prompts en lenguaje natural; captions de entrenamiento en lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con diffusers y ComfyUI) |

## Arquitectura y entrenamiento

El LoRA se aplica exclusivamente al DiT denso de 5.1B parametros de MOSS-Image-Base; el codificador de texto Qwen3.5-9B queda congelado durante el entrenamiento. El adaptador tiene rango 32 y alpha 32, con 504 tensores en fp16 y un peso de 149 MB por checkpoint. El objetivo de entrenamiento es flow matching (flowmatch), en bf16, con AdamW8bit y una tasa de aprendizaje de 1e-4.

El dataset consta de 80 imagenes curadas en el estilo de Zenless Zone Zero, con captions en lenguaje natural prefijados con la palabra clave y un dropout de caption de 0,05. Se entreno en una unica resolucion (1024, un solo bucket), con batch size 1, durante 3000 pasos (aproximadamente 37 epocas), en 1 hora y 49 minutos sobre una RTX 4090 (unos 2,06 s por iteracion). La perdida final (media de los ultimos 300 pasos) fue de 0,409. El autor publica checkpoints cada 250 pasos desde el paso 1000; la desviacion media absoluta en RGB frente al modelo base sobre tres prompts de muestra a 512 px cuadrados es de 22,6 en el paso 500, 30,4 en el 1000, 29,0 en el 1500, 31,9 en el 2000, 31,3 en el 2500 y 31,1 en el 3000, lo que indica una meseta desde el paso 1000 y estabilidad estructural hasta el final.

## Capacidades

- Generacion de imagenes text-to-image con el estilo visual de Zenless Zone Zero mediante el modelo base MOSS-Image-Base.
- Transferencia de estilo: colores saturados y vivos, renderizado limpio con trazos gruesos, escenarios urbanos con rotulacion y personajes estilizados.
- Generacion de criaturas tipo Bangboo y elementos de arte de videojuego.
- Control de intensidad del estilo mediante la fuerza del LoRA (el autor recomienda empezar en 1.0 y bajar a 0.8 si resulta demasiado marcado).
- Control fino de la mezcla mediante seleccion de checkpoint (pasos 1000 a 3000).
- Activacion opcional mediante la palabra clave `zenlesszonezero_style` al inicio del prompt.
- Compatibilidad con ComfyUI y con la libreria diffusers.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador puramente de generacion de imagen.

## Casos de uso

- Prototipado de arte conceptual para videojuegos: generar variaciones de personajes y escenarios en un estilo urbano y satelizado concreto antes de producir assets finales, usando prompts con `zenlesszonezero_style` y resoluciones de 768x1024 o 1024x1024.
- Creacion de ilustraciones de fans y contenido para redes: el LoRA reproduce el estilo del juego con 80 imagenes de entrenamiento, suficiente para piezas de uso personal y no comercial, siempre respetando la propiedad intelectual de miHoYo.
- Generacion de fondos urbanos con rotulacion y comercios: el estilo entrenado incluye escenarios de tiendas y carteles, util para fondos de interfaz, banners o arte de marketing estilizado.
- Diseno de criaturas y mascotas estilizadas tipo Bangboo: util para ilustraciones de productos derivados o conceptos de merchandising.
- Integracion en flujos de trabajo ComfyUI: el LoRA se carga sobre los archivos ComfyUI del modelo base (DiT bf16, codificador de texto Qwen3.5-9B bf16 y VAE) con 50 pasos, guidance 3.0 y shift 5, los valores por defecto oficiales de MOSS-Image.
- Generacion de variaciones de estilo con control de intensidad: los checkpoints intermedios (pasos 1000 a 3000) permiten elegir entre un estilo mas suave (checkpoints tempranos) y uno mas marcado (checkpoints tardios) sin cambiar el prompt.
- Investigacion sobre adaptacion de estilo en modelos de difusion: el LoRA sirve como caso reproducible de ajuste fino con 80 imagenes y 3000 pasos en una sola GPU de consumo, con metricas de desviacion RGB publicadas por checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la perdida de entrenamiento (0,409 en la media de los ultimos 300 pasos) y la desviacion media absoluta en RGB frente al modelo base en tres prompts de muestra a 512 px cuadrados, por checkpoint:

| Checkpoint | Pasos | Desviacion RGB media absoluta frente al base |
|---|---|---|
| step500 | 500 | 22,6 |
| step1000 | 1000 | 30,4 |
| step1500 | 1500 | 29,0 |
| step2000 | 2000 | 31,9 |
| step2500 | 2500 | 31,3 |
| step3000 (final) | 3000 | 31,1 |

## Requisitos de hardware

- El LoRA pesa 149 MB por checkpoint en fp16; el requisito real de VRAM lo determina el modelo base MOSS-Image-Base (DiT de 5.1B y codificador de texto Qwen3.5-9B en bf16), cuya huella concreta de VRAM no esta disponible en la informacion proporcionada.
- El entrenamiento del adaptador se completo en una unica RTX 4090 en 1 hora y 49 minutos (unos 2,06 s por iteracion), lo que confirma que el ajuste fino cabe en una GPU de consumo de 24 GB.
- No se indica la VRAM necesaria para inferencia ni el rendimiento (latencia o throughput) en GPU concretas como A100, H100 o RTX 4090.
- Opciones de despliegue: ComfyUI (con los archivos del modelo base: `moss-image-base-bf16.safetensors`, `moss-image-qwen3.5-9b-bf16.safetensors` y `moss-image-vae.safetensors`) y la libreria diffusers.
- Ajustes recomendados de inferencia: 50 pasos, guidance 3.0, shift 5, fuerza de LoRA 1.0 (o 0.8 si resulta excesiva), resolucion 768x1024 o 1024x1024.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/MOSS-Image-Base-ZenlessZoneZero-LoRA | LoRA de estilo sobre DiT 5.1B + Qwen3.5-9B | Adaptador de 149 MB (rango 32) | No aplica | Apache-2.0 | Hugging Face, diffusers, ComfyUI |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base text-to-image | 5.1B (DiT) + 9B (codificador de texto) | No aplica | No disponible en la informacion proporcionada | Hugging Face, ModelScope, ComfyUI |
| Otros LoRA de estilo para modelos de difusion | Adaptadores de estilo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros LoRA de estilo comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El LoRA se entrena con solo 80 imagenes, por lo que la cobertura de poses, composiciones y elementos especificos del estilo es limitada y puede degradar la fidelidad en prompts alejados de la distribucion de entrenamiento.
- Se entreno en una unica resolucion de 1024 (un solo bucket); resoluciones muy distintas de 768x1024 o 1024x1024 pueden producir artefactos.
- Riesgo de alucinacion visual y de mezcla de estilos: al forzar el estilo con fuerzas altas del LoRA se pueden perder detalles solicitados en el prompt; el autor recomienda bajar a 0.8 si el estilo domina en exceso.
- Sesgos conocidos: no disponibles.
- La licencia del adaptador es Apache-2.0, pero el modelo esta entrenado con capturas de pantalla publicas de *Zenless Zone Zero*, marca registrada de miHoYo/HoYoverse; el autor declara que el uso previsto es de investigacion y creacion personal, sin afiliacion ni respaldo oficial, lo que supone un riesgo legal para uso comercial.
- La licencia del modelo base MOSS-Image-Base no se detalla en la informacion proporcionada; conviene verificarla antes de desplegar en produccion.
- Los idiomas soportados no estan disponibles; los captions de entrenamiento estan en lenguaje natural, pero no se especifica el idioma.
- No se han publicado metricas objetivas de calidad (FID, CLIP score u otras) ni comparativas con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/MOSS-Image-Base-ZenlessZoneZero-LoRA
- Modelo base en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base en ModelScope: https://modelscope.cn/models/openmoss/MOSS-Image-Base
- Ejemplos de salida (relativos al repositorio): examples/moss_00481_.png, examples/moss_00514_.png, examples/moss_00530_.png, examples/moss_00536_.png, examples/moss_00572_.png, examples/moss_00601_.png, examples/moss_00667_.png, examples/moss_00672_.png, examples/moss_00677_.png
