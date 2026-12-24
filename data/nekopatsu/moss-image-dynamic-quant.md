# NekoPatsu/MOSS-Image-Dynamic-Quant

## Resumen

MOSS-Image Dynamic Quant es un conjunto de checkpoints cuantizados del modelo de generacion de imagenes texto-a-imagen MOSS-Image, en sus variantes Base y SFT, publicado por el usuario NekoPatsu. Se trata de una cuantizacion mixta de precision disenada por el autor (no una conversion oficial) que reduce el peso nativo en BF16 de 9,467 GiB a entre 3,860 GiB y 6,985 GiB segun el nivel de compresion elegido, manteniendo el modulo de codificacion de texto en BF16 puro para preservar la legibilidad de tipografia en chino e ingles.

El problema que resuelve es el coste de inferencia del modelo original: los checkpoints cuantizados aceleran la generacion de 32 pasos en una RTX 4070 entre 1,92x y 2,72x respecto al BF16 nativo y reducen el pico de VRAM hasta 4,34 GiB, lo que permite ejecutar el modelo en GPU de 8 GB. Su relevancia actual radica en que combina rotacion Hadamard (ConvRot-256), GPTQ calibrado con BF16 (SafeD008) y una asignacion de precision por capa sensible a la configuracion, sin requerir plugins adicionales ni bitsandbytes.

El modelo base tiene 5,08B de parametros y un pipeline de generacion de imagenes a 1024x1024 con 32 pasos Euler. La informacion disponible no detalla arquitectura interna, longitud de contexto o idiomas soportados del modelo base, mas alla de la mencion a tipografia china e inglesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion texto-a-imagen; el autor menciona capas `o`, `qkv`, `ffn_down` y `ffn_up_gate`, sin especificar la arquitectura completa) |
| Parametros totales | 5,08B (heredados del modelo base MOSS-Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (W8A8, SafeD008 GPTQ), W6A8 (grupo 64), W4A8 (grupo 32); ConvRot-256 (rotacion Hadamard); sin capas W3 ni W4A4 |
| Idiomas soportados | No disponibles (la model card menciona tipografia china e inglesa en los prompts de evaluacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (layout nativo de comfy-kitchen) |

## Arquitectura y entrenamiento

El paquete contiene cuantizaciones independientes de dos checkpoints de origen: MOSS-Image-Base y MOSS-Image-SFT, ambos de OpenMOSS-Team y con 5,08B de parametros y 9,467 GiB en BF16. Cada checkpoint se cuantiza aplicando ConvRot-256 (rotacion Hadamard) seguida de GPTQ calibrado en BF16 (SafeD008), con una asignacion de precision mixta guiada por la sensibilidad end-to-end de `Δv_cfg` usando SDPA exacto. El modulo `text_embedder` se mantiene en BF16 en todos los niveles, y las 42 capas `ffn_down` se fijan en INT8 fusionado con `situ` (SafeD008 INT8) para maximizar la velocidad.

Se ofrecen tres niveles por checkpoint: `int-quality` (proximo a BF16, con capas de atencion y parte de las `ffn_down` en BF16), `int-balanced` (recomendado para uso diario, con las capas superiores `o` en BF16 y el resto en W8A8/W6A8) e `int-compact` (orientado a GPU de 8 GB, con `ffn_up_gate` en W4A8 grupo 32). No se han publicado datos sobre el entrenamiento del modelo base original (tokens, composicion del dataset o si hubo RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 con muestreo Euler de 32 pasos (CFG 4.0, Shift 5.0).
- Reproduccion de tipografia en chino e ingles gracias al `text_embedder` en BF16.
- Dos variantes funcionales: Base (modelo generativo base) y SFT (ajustado para uso general).
- Compatibilidad con layouts nativos de comfy-kitchen para su uso en ComfyUI y Forge-Neo.
- Ejecucion sin plugins adicionales ni bitsandbytes.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento, al tratarse de un modelo de generacion de imagenes.

## Casos de uso

- Generacion de ilustraciones en equipos con GPU de 8 GB: el tier `int-compact` ocupa 3,860 GiB y reduce el pico de VRAM a 4,34 GiB, permitiendo generar a 1024x1024 en una RTX 4070 a 22,29 s por imagen de 32 pasos.
- Diseno de carteles y material grafico con texto en chino o ingles: el `text_embedder` en BF16 preserva la legibilidad de la tipografia, algo que se degrada habitualmente en cuantizaciones agresivas.
- Prototipado de flujos en ComfyUI: el paquete usa layouts nativos de comfy-kitchen, por lo que se integra en nodos de ComfyUI y Forge-Neo sin configuracion adicional.
- Servicios de generacion de imagenes en produccion con requisitos de latencia: el tier `int-balanced` ofrece 22,28 s en SFT (2,72x frente a BF16) con un PSNR de 25,63 dB, equilibrando calidad y velocidad.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye comparativas detalladas por capa y metricas (PSNR, similitud coseno de latentes, varianza y minimo) sobre 20 semillas, utiles para investigacion sobre cuantizacion de modelos de difusion.
- Retroadaptacion de pipelines existentes de MOSS-Image: sustituir el checkpoint BF16 por un tier cuantizado reduce el consumo de memoria a la mitad sin cambiar la API ni anadir dependencias.
- Generacion local sin conexion: los tiers `int-balanced` e `int-compact` caben en VRAM de consumo (5,21 GiB y 4,34 GiB), lo que permite ejecutar el modelo en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor en 1024x1024, 32 pasos Euler (CFG 4.0, Shift 5.0), 20 semillas (10 vistas y 10 no vistas), frente al BF16 nativo de cada checkpoint:

| Modelo | Tamano | Velocidad (RTX 4070) | VRAM pico | PSNR 20 semillas | Latent cos |
|---|---|---|---|---|---|
| SFT BF16 nativo | 9,467 GiB | 60,71 s | ~10,4 GB | referencia | 1,0000 |
| SFT int-quality | 6,985 GiB | 31,54 s (1,92x) | 7,69 GiB | 26,36 dB | 0,9685 |
| SFT int-balanced | 4,686 GiB | 22,28 s (2,72x) | 5,21 GiB | 25,63 dB | 0,9500 |
| SFT int-compact | 3,860 GiB | 22,29 s (2,72x) | 4,34 GiB | 21,31 dB | 0,9065 |
| Base BF16 nativo | 9,467 GiB | 51,07 s | ~10,4 GB | referencia | 1,0000 |
| Base int8 ConvRot oficial | 5,042 GiB | 27,64 s (1,85x) | ~5,4 GB | 24,18 dB | 0,9578 |
| Base int-quality | 6,122 GiB | 24,91 s (2,05x) | 6,39 GiB | 26,49 dB | 0,9762 |
| Base int-balanced | 4,686 GiB | 22,54–23,77 s | 4,98 GiB | 24,94 dB | 0,9620 |
| Base int-compact | 3,860 GiB | 22,95 s (2,23x) | 4,34 GiB | 19,12 dB | 0,8903 |

Las metricas se comparan frente al baseline oficial `int8_convrot` (5,042 GiB, 27,64 s, 24,18 dB): el tier `int-balanced` de Base es 365 MB mas pequeno, entre 3,9 y 5,1 s mas rapido y obtiene +0,76 dB de PSNR y +1,96 dB en el peor caso. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible, al tratarse de un modelo de generacion de imagenes.

## Requisitos de hardware

- VRAM pico medida con espacio de trabajo `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=4096`: 7,69 GiB (`int-quality` SFT), 6,39 GiB (`int-quality` Base), 5,21 GiB (`int-balanced` SFT), 4,98 GiB (`int-balanced` Base) y 4,34 GiB (`int-compact` en ambas variantes).
- GPU de consumo: los tiers `int-compact` e `int-balanced` caben en GPU de 8 GB (mencion explicita a GPU de 8 GB); la evaluacion se realizo en una RTX 4070 con SageAttention 2.
- GPU de mayor VRAM: `int-quality` necesita entre 6,39 y 7,69 GiB, por lo que encaja en GPU de 12 GB en adelante.
- No se documentan requisitos especificos para A100, H100 u otras GPU de datacenter.
- Despliegue: entornos ComfyUI y Forge-Neo mediante los layouts nativos de comfy-kitchen; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia de referencia en RTX 4070 a 32 pasos: 22,28 s (SFT en `int-balanced` y `int-compact`), 22,54–23,77 s (Base en `int-balanced`), 31,54 s (SFT `int-quality`) y 24,91 s (Base `int-quality`).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Velocidad (RTX 4070) | PSNR vs BF16 | Licencia |
|---|---|---|---|---|---|
| MOSS-Image-Base BF16 nativo | 5,08B | 9,467 GiB | 51,07 s | referencia | Apache 2.0 |
| MOSS-Image-Base int8_convrot oficial | 5,08B | 5,042 GiB | 27,64 s | 24,18 dB | Apache 2.0 |
| MOSS-Image-Base int-balanced | 5,08B | 4,686 GiB | 22,54–23,77 s | 24,94 dB | Apache 2.0 |
| MOSS-Image-SFT int-balanced | 5,08B | 4,686 GiB | 22,28 s | 25,63 dB | Apache 2.0 |

La comparativa con modelos externos de generacion de imagenes (por ejemplo, modelos difusion de tamano similar de otros ecosistemas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas proceden del propio autor del paquete y evalúan frente al BF16 de cada checkpoint; no se dispone de validacion independiente.
- El tier `int-compact` baja hasta 19,12 dB de PSNR en Base y 21,31 dB en SFT, con minimos de 5,86 y 11,76 dB respectivamente, lo que implica degradacion apreciable en algunas semillas.
- No se documentan sesgos conocidos, pero como modelo de difusion texto-a-imagen hereda los sesgos y riesgos de alucinacion visual del modelo base original.
- No se detallan los idiomas soportados ni la longitud de contexto; la model card solo menciona tipografia en chino e ingles.
- La licencia Apache 2.0 se aplica al paquete y al modelo base segun las etiquetas, pero conviene verificarla en los repositorios de origen antes de un uso comercial.
- Son cuantizaciones independientes por checkpoint: los archivos de Base y SFT no son intercambiables y cada uno debe emparejarse con su modelo de origen.
- El pico de VRAM depende del parametro `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N`; valores mayores aumentan el consumo de memoria.
- La informacion disponible no incluye detalles del dataset de entrenamiento, por lo que no se pueden evaluar riesgos de contaminacion ni cobertura de dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/MOSS-Image-Dynamic-Quant
- Modelo base Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- README en chino: ./README_zh.md (relativo al repositorio)
