# RBXLSP/TextureLux-DoRAN

## Resumen

TextureLux-DoRAN es un adaptador de estilo (adapter) para el modelo de difusion de imagenes MOSS-Image-Base, desarrollado por el usuario RBXLSP. No es un modelo generativo autonomo, sino un conjunto de pesos de bajo rango que se aplica sobre el modelo base para potenciar la representacion de texturas, materiales y calidad de iluminacion en ilustraciones de estilo anime. El adaptador se ha entrenado con 403 ilustraciones anime durante 1.500 pasos y se distribuye en formato safetensors para su uso en ComfyUI mediante un nodo personalizado.

La innovacion tecnica del adaptador reside en la combinacion de dos variantes de LoRA: NaRA (Noise-aware Rank Adaptation), que modula el nucleo de bajo rango en funcion del nivel de ruido sigma del proceso de difusion, y DoRA (Weight-Decomposed Low-Rank Adaptation), que descompone los pesos en magnitud y direccion. Esta hibridacion, denominada DoRAN por el autor, permite que el adaptador ajuste su efecto de forma dinamica a lo largo del muestreo, en lugar de aplicar una perturbacion estatica como un LoRA convencional.

El modelo resulta relevante para la comunidad de generacion de imagenes anime que trabaja con el ecosistema MOSS-Image, ya que proporciona una mejora de texturas sin requerir un ajuste fino completo del modelo base. Su licencia Apache 2.0 y su reducido tamano (0,4 GB de repositorio) lo hacen facil de integrar en flujos de trabajo existentes, aunque su uso esta condicionado a una herramienta de inferencia especifica y no es compatible con los cargadores nativos de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRAN (LoRA + NaRA + DoRA) sobre modelo de difusion MOSS-Image-Base |
| Parametros totales | no disponible (rank 32, alpha 32; repo de 0,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; token batching de 12288 en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos de adaptador en bf16; el modelo base se probo en int8 convrot) |
| Idiomas soportados | no disponible (prompts en lenguaje natural; la model card esta en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos archivos: pesos finales y EMA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre los modulos de atencion (`proj_q`, `proj_k`, `proj_v`, `proj_o`) y de la MLP (`proj_ffn_up_gate`, `proj_ffn_down`) del modelo base MOSS-Image-Base en precision bf16. La componente NaRA introduce una hiperred basada en codificacion Fourier de sigma (dimension 64, escala 16) con capas ocultas de 256 y 512 y un factor `c_scale` de 0,1, que genera una modulacion dependiente del nivel de ruido en cada paso de denoising. La componente DoRA descompone los pesos en magnitud y direccion, normalizando la magnitud en fp32 tras la operacion en vivo BA·C(sigma). El entrenamiento empleo 403 ilustraciones anime con resoluciones de lado largo entre 980 y 10.704 px (mediana de 2.466), redimensionadas a 0,25 MP manteniendo la relacion de aspecto, y descripciones en prosa de 289 a 1.024 caracteres (mediana de 711).

El proceso de entrenamiento duro 1.500 pasos con el optimizador AdamW (LR 1e-4, weight decay 1e-4, scheduler cosine, warmup de 90 pasos, grad clip 1.0), dropout de modulo y de texto de 0.05, y EMA con decay 0.98. Se utilizo el scheduler de tiempos de MOSS con parametros `mu` -1.09, `s` 0.95, `shift` 1.0, `cutoff` 0.95 y `uniform_mix` 0.01. El text encoder fue Qwen3.5-9B en int8 convrot y el entrenador fue KohakuMossTrainer con integracion de NaRA. El adaptador no emplea palabra de activacion (trigger word) y se recomienda usarlo con strength 1.0.

## Capacidades

- Generacion de imagenes text-to-image sobre el modelo base MOSS-Image-Base, con enfasis en la mejora de texturas de tela, piel e iluminacion.
- Modulacion dinamica del efecto del adaptador segun el nivel de ruido del proceso de difusion, gracias a la componente NaRA.
- Compatibilidad con estilos anime y con generacion de imagenes del mundo real con impacto reducido, segun el autor.
- Mejora en la representacion de elementos textuales en algunos escenarios (diagramas de fuerzas, barras de HP/MP en interfaces JRPG), aunque con degradacion en escenas complejas de texto y fusion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de vision o audio: es exclusivamente un adaptador de generacion de imagenes.
- No dispone de capacidades multilingues declaradas; los prompts se procesan mediante el text encoder Qwen3.5-9B del modelo base.

## Casos de uso

- Ilustracion de personajes anime: el adaptador incrementa el detalle en piel, cabello y ropa, adecuado para retratos de personajes con prompts descriptivos en prosa y CFG entre 3 y 4.
- Creacion de fondos y escenarios con enfasis en materiales: escenas de playa, interiores o entornos naturales donde la textura de arena, agua o tela resulta critica, usando el muestreador euler.
- Generacion de assets para videojuegos estilo JRPG: la model card muestra mejoras en barras de estado HP/MP y elementos de interfaz, lo que lo hace util para prototipado de UI de juegos.
- Material didactico o cientifico con diagramas: segun el autor, el adaptador mejora la representacion de flechas de fuerza en examenes de fisica, aunque requiere prompts restrictivos para evitar alucinaciones.
- Ilustracion editorial y posters: util para carteles con texto moderado, con la advertencia de que escenas complejas de texto y fusion pueden degradarse y requerir reduccion de strength.
- Prototipado rapido en ComfyUI: al integrarse mediante el nodo comfyui-moss-nara, permite iterar sobre estilos visuales sin reentrenar el modelo base, con dos variantes de pesos (final y EMA) para comparar resultados.
- Generacion de imagenes del mundo real con bajo impacto estilistico: el autor indica que el adaptador mantiene una influencia reducida en fotografia realista, lo que permite usarlo en flujos mixtos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye comparaciones visuales cualitativas entre el modelo base, la variante DoRAN y la variante EMA en escenarios como retratos, playas, posters, etiquetas de producto e interfaces JRPG, sin metricas numericas (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base MOSS-Image-Base y del text encoder Qwen3.5-9B en int8 convrot. El adaptador en si ocupa 0,4 GB.
- GPU recomendadas: no disponible. El modelo base probado es MOSS Image SFT int8 convrot, lo que sugiere que se puede ejecutar en GPUs con capacidad para modelos de difusion de gran tamano.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; depende de los requisitos del modelo base.
- Opciones de despliegue: ComfyUI mediante el nodo personalizado RBkreb/comfyui-moss-nara. No es compatible con los cargadores nativos de ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TextureLux-DoRAN | Adaptador DoRAN sobre MOSS-Image-Base | no disponible (rank 32) | no aplica | Apache 2.0 | Hugging Face, ComfyUI via nodo externo |
| LoRA convencional sobre MOSS-Image | Adaptador LoRA estatico | variable | no aplica | segun autor | Hugging Face |
| MOSS-Image-Base | Modelo de difusion base | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento cuantitativos para establecer una comparacion objetiva con alternativas. La principal diferencia frente a un LoRA convencional es la modulacion dependiente de sigma (NaRA) y la descomposicion de magnitud/direccion (DoRA), que el autor presenta como ventajas cualitativas en texturas y en ciertos elementos textuales.

## Limitaciones y advertencias

- En escenas complejas de texto y fusion, el adaptador puede producir alucinaciones y generacion autonoma no deseada; el autor recomienda usar prompts restrictivos y reducir el strength o prescindir del adaptador si el texto se degrada.
- No se ha verificado la compatibilidad con otros adaptadores ni la combinacion de multiples instancias de NaRA, aunque teoricamente sea compatible a nivel matematico.
- No funciona con los cargadores nativos de ComfyUI; requiere el nodo comfyui-moss-nara, lo que limita su portabilidad a otros entornos.
- El adaptador tiene una "iniciativa" subjetiva elevada segun el autor, lo que puede desviar el resultado del prompt original.
- No se dispone de informacion sobre sesgos demograficos, culturales o de estilo del dataset de entrenamiento (403 ilustraciones anime sin caracteristicas documentadas).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MOSS-Image-Base puede tener condiciones propias que deben verificarse por separado.
- No se documentan limitaciones de idioma en los prompts; el text encoder Qwen3.5-9B determina el soporte linguistico real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RBXLSP/TextureLux-DoRAN
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio del nodo ComfyUI: https://github.com/RBkreb/comfyui-moss-nara
- Implementacion de NaRA: https://github.com/generaldi/NaRA
