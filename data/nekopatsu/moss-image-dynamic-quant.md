# NekoPatsu/MOSS-Image-Dynamic-Quant

## Resumen

MOSS-Image Dynamic Quant es una familia de cuantizaciones dinámicas de precisión mixta publicada por NekoPatsu sobre los checkpoints OpenMOSS-Team/MOSS-Image-Base y OpenMOSS-Team/MOSS-Image-SFT, un modelo de generación de imágenes texto-a-imagen de 5,08 B de parámetros con un DiT de 5 B y un codificador de texto de 9 B. El autor genera las cuantizaciones de forma independiente para cada checkpoint base, sin compartir calibración entre ellos, aplicando rotación Hadamard ConvRot-256, GPTQ calibrado en BF16 con el esquema SafeD008 y una asignación de precisión guiada por la sensibilidad de `Δv_cfg` medida con SDPA extremo a extremo.

El resultado son tres niveles por checkpoint (`int-quality`, `int-balanced`, `int-compact`) que reducen el peso de 9,467 GiB en BF16 a 6,985, 4,686 y 3,860 GiB respectivamente, con una caída de PSNR frente a BF16 de 26,36, 25,63 y 21,31 dB en el checkpoint SFT. Todas las variantes mantienen el `text_embedder` en BF16 puro para preservar la tipografía en chino y en inglés, fijan las 42 capas `ffn_down` en INT8 fusionado y evitan por completo capas W3 y W4A4. El repositorio incluye además ediciones EXL3 Trellis (`moss_image_*-WQ-EXL-Compact.safetensors`, 3,843 GiB) que ofrecen fidelidad de la clase `int-quality` con el tamaño de la clase `int-compact`.

La relevancia práctica de esta publicación está en la reducción de requisitos de memoria: el nivel `int-balanced` de SFT ocupa 4,686 GiB con un pico de VRAM de 5,21 GiB y una aceleración de 2,72× frente a BF16 en una RTX 4070 (22,28 s frente a 60,71 s en 32 pasos a 1024×1024), y el modo EXL3 combinado con un codificador de texto cuantizado y el VAE de Flux2 cabe en 6,85 GiB de VRAM viva, lo que permite ejecutar el modelo completo en GPU de 8 a 12 GB sin intercambio entre codificador de texto y DiT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 5 B + codificador de texto de 9 B + VAE Flux2; cuantización híbrida con rotación Hadamard ConvRot-256 y GPTQ SafeD008 |
| Parametros totales | 5,08 B (checkpoint DiT); el codificador de texto se distribuye como componente aparte |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen) |
| Tipos de cuantizacion | BF16 (referencia y `text_embedder`), INT8/W8A8 SafeD008, W6A8 con grupo 64, W4A8 con grupo 32; EXL3 Trellis de 5 a 8 bpw con MCKP y YAQA |
| Idiomas soportados | no disponible; la model card menciona tipografía en chino y en inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layouts nativos de `comfy-kitchen`; variantes EXL3 para Forge-Neo) |

## Arquitectura y entrenamiento

El modelo base es un DiT de 5,08 B de parámetros que se distribuye con un codificador de texto de 9 B y el VAE de Flux2. Sobre ese DiT, NekoPatsu construye cuantizaciones de precisión mixta con asignación por capa: rotación Hadamard ConvRot-256 para suavizar los valores atípicos antes de cuantizar, GPTQ calibrado en BF16 con el esquema SafeD008, y una asignación de precisión derivada de la sensibilidad de `Δv_cfg` calculada con SDPA extremo a extremo. Cada checkpoint (Base y SFT) se cuantiza de forma independiente, sin compartir calibración.

La asignación de precisión es explícita y verificable en la model card. En el nivel `int-quality` de SFT se mantienen en BF16 el 100 % de las capas de atención (42 `o` + 42 `qkv`) y las 20 primeras capas `ffn_down`, con 64 capas W8A8 SafeD008. En `int-balanced`, las 12 primeras `o` quedan en BF16, 30 `o`, 42 `qkv` y las 42 `ffn_down` fusionadas pasan a W8A8, y las 42 `ffn_up_gate` a W6A8 con grupo 64. En `int-compact`, las 42 `o` y las 42 `ffn_down` fusionadas van en W8A8, las 42 `qkv` en W6A8 con grupo 64 y las 42 `ffn_up_gate` en W4A8 con grupo 32. Ningún nivel emplea W3 ni W4A4. Las ediciones EXL3 aplican 181 capas `mul1` con 5–8 bpw, YAQA y MCKP, con protección A16 pura en los bloques de cabeza 0–3 y cola 40–41 incrustada en metadatos.

No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo original; esta publicación se limita a la cuantización de checkpoints ya entrenados por OpenMOSS-Team.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 y resoluciones similares.
- Reproducción de texto y tipografía en la imagen, con énfasis en chino e inglés gracias al `text_embedder` mantenido en BF16.
- Dos checkpoints con perfiles distintos: Base (generación general) y SFT (ajustado para seguir instrucciones de prompt con mayor fidelidad).
- Cuantización dinámica en tres niveles de compromiso tamaño-fidelidad y ediciones EXL3 adicionales.
- Ejecución nativa en ComfyUI mediante `comfy-kitchen` y en Forge-Neo junto con el plugin `sd-forge-neo-EXL-Loader` (kernels Triton y alternativa en PyTorch puro).
- No requiere plugins extra de runtime ni `bitsandbytes`.
- No dispone de tool calling, modo thinking, visión de entrada ni capacidades de agente: es un modelo generativo de imágenes.

## Casos de uso

- Despliegue en GPU de 8 GB: el nivel `int-compact` de SFT ocupa 3,860 GiB y alcanza un pico de 4,34 GiB de VRAM con 22,29 s por imagen a 1024×1024 en una RTX 4070, lo que permite generar en tarjetas de gama media.
- Generación interactiva en RTX 4070 o superiores: el nivel `int-balanced` (4,686 GiB) reduce el tiempo de 32 pasos de 60,71 s a 22,28 s, es decir, 2,72×, con 25,63 dB de PSNR frente a BF16, adecuado para prototipado de prompts con muchas iteraciones.
- Producción con cartelería y texto en imagen: mantener el `text_embedder` en BF16 y usar `int-quality` (6,985 GiB, 26,36 dB) conserva la legibilidad tipográfica en chino e inglés, escenario en el que la cuantización agresiva degrada más la salida.
- Flujos de ComfyUI: los archivos safetensors con layouts de `comfy-kitchen` se cargan como checkpoints nativos sin plugins adicionales, integrándose en pipelines de nodos existentes.
- Despliegue en Forge-Neo con presupuesto de VRAM muy estricto: la edición EXL3 Compact (3,843 GiB) combinada con un codificador de texto EXL3 (2,55 GiB) y el VAE de Flux2 (0,16 GiB) mantiene el modelo completo en 6,85 GiB de pico, sin intercambiar codificador y DiT en GPU de 8–12 GB.
- Servicios de generación por lotes: la reducción de 2,72× en latencia frente a BF16 en el nivel `int-balanced` multiplica el rendimiento por hora de GPU sin cambiar el resto del pipeline.
- Evaluación de robustez de cuantizaciones: los niveles con PSNR y similitud latente documentados (coseno 0,9685 en `int-quality`, 0,9500 en `int-balanced`, 0,9065 en `int-compact`) sirven de referencia reproducible para comparar esquemas de cuantización en difusión.

## Benchmarks y rendimiento

Datos publicados por el autor para MOSS-Image-SFT a 1024×1024, 32 pasos Euler, CFG 4,0, shift 5,0, en una RTX 4070. PSNR medido sobre 20 semillas frente a la referencia BF16.

| Variante | Tamano | % de BF16 | Tiempo 32 pasos | Pico VRAM | PSNR 20 semillas (vistas / no vistas) | Std / Min | Coseno latente |
|---|---|---|---|---|---|---|---|
| SFT BF16 (referencia) | 9,467 GiB | 100 % | 60,71 s | ~10,4 GiB | referencia | no disponible | 1,0000 |
| `moss_image_sft-int-quality` | 6,985 GiB | 73,79 % | 31,54 s (1,92×) | 7,69 GiB | 26,36 dB (26,35 / 26,37) | 5,41 / 20,07 | 0,9685 |
| `moss_image_sft-int-balanced` | 4,686 GiB | 49,50 % | 22,28 s (2,72×) | 5,21 GiB | 25,63 dB (25,28 / 25,98) | 5,19 / 17,33 | 0,9500 |
| `moss_image_sft-int-compact` | 3,860 GiB | 40,77 % | 22,29 s (2,72×) | 4,34 GiB | 21,31 dB (20,85 / 21,78) | 4,98 / 11,76 | 0,9065 |

Edición EXL3 de SFT (`moss_image_sft-WQ-EXL-Compact.safetensors`, 3,843 GiB; referencia BF16 de 57,69 s en el mismo equipo):

| Modo | Tiempo 32 pasos | Media 10 no vistas | Media / mínimo de 7 no vistas | Media 6-killer / V4 |
|---|---|---|---|---|
| `--exl 0` (INT8 TC espacial) | 37,38 s (1,54×) | 24,46 dB | 26,14 / 18,90 dB | 22,07 / 32,63 dB |
| `--exl 1` (cabeza 4 y cola 2 en A16) | 36,96–39,61 s (1,46–1,56×) | 23,96 dB | 25,50 / 20,50 dB | 22,82 / 32,34 dB |
| `--exl 2` (A16 puro) | 47,20–55,70 s (1,04–1,22×) | 25,10 dB | 27,11 / 23,74 dB | 23,01 / 32,49 dB |

Para MOSS-Image-Base, la model card compara `moss_image_base-int-balanced` (4,686 GiB) con el INT8 `convrot` oficial (5,042 GiB, 27,64 s, 24,18 dB), y cita para la edición EXL3 una horquilla de 25,46–26,09 dB en 6 pruebas difíciles, un suelo de 18,70 dB y 30,42 dB en un póster en inglés.

## Requisitos de hardware

- VRAM de inferencia para el DiT según variante: 10,4 GiB en BF16, 7,69 GiB en `int-quality`, 5,21 GiB en `int-balanced` y 4,34 GiB en `int-compact`.
- Pila completa con codificador de texto y VAE: 6,85 GiB de pico con EXL3 Compact (DiT 3,84 GiB + te 2,55 GiB + VAE 0,16 GiB), sin intercambio entre componentes.
- GPU recomendadas: RTX 4070 como referencia medida por el autor; cabe en GPU de consumo de 8 GB con `int-compact` o EXL3 y en 12 GB con `int-balanced`.
- Aceleración: las capas INT8 usan núcleos de tensor de 8 bits; EXL3 dispone de kernels Triton fusionados y alternativa en PyTorch puro a través de `sd-forge-neo-EXL-Loader`.
- Opciones de despliegue: ComfyUI con `comfy-kitchen`, Forge-Neo con el cargador EXL3, y carga directa de safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: 22,28 s por imagen de 1024×1024 y 32 pasos en RTX 4070 con `int-balanced`, frente a 60,71 s en BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT int-balanced (esta publicación) | 5,08 B (DiT) | no disponible | 25,63 dB PSNR frente a BF16; 22,28 s en RTX 4070 | apache-2.0 | Hugging Face |
| MOSS-Image-SFT int-compact | 5,08 B (DiT) | no disponible | 21,31 dB PSNR; 22,29 s; 4,34 GiB de pico | apache-2.0 | Hugging Face |
| MOSS-Image-SFT EXL3 Compact | 5,08 B (DiT) | no disponible | 25,10 dB (A16 puro), 23,96 dB (modo 1); 3,843 GiB | apache-2.0 | Hugging Face (requiere cargador EXL3) |
| MOSS-Image Base INT8 ConvRot oficial | 5,08 B (DiT) | no disponible | 24,18 dB; 27,64 s; 5,042 GiB | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandarizados (FID, CLIP score o similares) ni de comparativas con otros modelos texto-a-imagen en la información proporcionada, por lo que la comparación se limita a las variantes del propio MOSS-Image.

## Limitaciones y advertencias

- La cuantización introduce deriva de calidad medible: la caída frente a BF16 es de 26,36 dB en `int-quality`, 25,63 dB en `int-balanced` y 21,31 dB en `int-compact`; el nivel compacto pierde cerca de 5 dB respecto al de calidad.
- El coseno latente de `int-compact` (0,9065) indica cambios apreciables en la estructura de la imagen frente al original, no solo ruido de píxel.
- `int-compact` y `int-balanced` usan W6A8 y W4A8 en las capas de proyección; el autor advierte de que no emplea W3 ni W4A4, que degradarían en exceso la salida.
- Las ediciones EXL3 requieren el plugin `NekoPatsu/sd-forge-neo-EXL-Loader`; sin él no cargan en ComfyUI ni en Forge-Neo.
- Los PSNR y tiempos publicados proceden de una única RTX 4070 con una configuración concreta (1024×1024, 32 pasos, CFG 4,0, shift 5,0); no hay garantía de que se reproduzcan en otras GPU, samplers o resoluciones.
- El repositorio pesa 55,8 GB por acumular varias variantes y checkpoints; la descarga de un solo archivo es necesaria en la práctica.
- No se documentan sesgos del modelo base ni su comportamiento en idiomas distintos del chino y el inglés.
- No hay datos publicados sobre el dataset de entrenamiento del modelo base, lo que impide evaluar riesgos de memorización o contenido no deseado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el codificador de texto asociados deben verificarse de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/MOSS-Image-Dynamic-Quant
- Modelo base (no cuantizado): https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Checkpoint SFT (no cuantizado): https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Plugin EXL3 para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- README en chino: ./README_zh.md (relativo al repositorio)
