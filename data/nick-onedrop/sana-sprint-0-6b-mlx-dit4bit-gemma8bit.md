# Nick-OneDrop/Sana-Sprint-0.6B-MLX-DiT4bit-Gemma8bit

## Resumen
Sana-Sprint 0.6B MLX (DiT 4bit / Gemma 8bit) es una conversion a MLX del modelo de texto a imagen SANA-Sprint 0.6B de Efficient-Large-Model, publicada por el desarrollador Nick One-Drop. Su proposito es ofrecer generacion local de imagenes de 1024x1024 px en Apple Silicon mediante el framework MLX, sin depender de PyTorch en tiempo de ejecucion. El port nace en Floyd, un visualizador de musica para macOS desarrollado por monore, y se distribuye como un bundle personalizado de runtime `mlx_ports`, no como una integracion de Diffusers ni de la Inference API alojada.

La pieza central es un DiT (Diffusion Transformer) de 0.6B parametros cuyas capas lineales de bloque transformer se cuantizan a 4 bits (afina, group size 64), mientras que el resto de tensores del DiT y el decodificador DC-AE permanecen en FP16. El codificador de texto Gemma es un componente adicional, con matrices lineales y de embedding cuantizadas a 8 bits (afina, group size 64) y el resto en BF16. El repositorio ocupa unos 3.5 GB y conserva el vocabulario completo de 256000 tokens.

Su relevancia actual esta en que demuestra que un modelo de difusion SANA-Sprint puede ejecutarse en Apple Silicon con latencias de ~1.55 s por imagen a 1024x1024 con solo 2 pasos de inferencia, y que la cuantizacion 4bit/8bit puede aplicarse sin perdida apreciable de fidelidad de condicionamiento (coseno 0.9998). Es, sin embargo, un artefacto experimental orientado a integracion local y validacion tecnica, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de SANA-Sprint con codificador de texto Gemma y decodificador DC-AE |
| Parametros totales | 0.6B (solo el DiT); Gemma es un componente adicional de tamano no especificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion, no LLM) |
| Tipos de cuantizacion | 4bit afina (DiT, group size 64) y 8bit afina (Gemma, group size 64); FP16 y BF16 en tensores no cuantizados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-gemma (otra) |
| Formato de pesos | safetensors (MLX), runtime `mlx_ports` |
| Tamano del repo | 3.5 GB (unos 3.456 GB en ficheros de pesos) |
| Libreria | mlx |
| Pipeline | text-to-image |
| Modelo base | Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers (revision aa76e7f4f4928f378716b6716a2130fba3caf5b1) |

## Arquitectura y entrenamiento
El modelo es una difusion latente basada en DiT (Diffusion Transformer) con inferencia en pocos pasos: los ejemplos oficiales generan imagen a 1024x1024 con solo 2 pasos y guidance 4.5. El codificador de texto es Gemma con un vocabulario de 256000 tokens (se conserva el vocabulario y tokenizer completos, sin poda especifica de Floyd ni capa de producto). La decodificacion latente corre a cargo de un autoencoder DC-AE, del que solo se incluye el decodificador (no hay codificador imagen-a-imagen).

La conversion se realizo localmente sin PyTorch: los pesos se transforman y la cuantizacion afina se ejecuta en CPU. Se identifica el snapshot de pesos verificado `0d3262554a055081b0ff288bc2a387642a8028b1` y el runtime origen `fcbdac12c24394608b80402180cd83ce78ce1612`. El autor no documenta el de training ascendente (datos de entrenamiento, numero de tokens, uso de RLHF/DPO), por lo que no hay datos verificables sobre el entrenamiento del modelo base mas alla de lo indicado en la model card origen.

## Capacidades
- Generacion de imagenes de texto a imagen a 1024x1024 px.
- Inferencia en muy pocos pasos (2 pasos, guidance 4.5) típica de SANA-Sprint.
- Escala de precision mixta: DiT cuantizado a 4 bits y Gemma a 8 bits con salida visualmente fiel (PSNR medio 29.43 dB respecto a DiT q4 + Gemma BF16).
- Ejecucion local en Apple Silicon con Metal, sin dependencia de PyTorch en runtime.
- Carga de pesos con verificacion de checksums y fijacion de revision del Hub.
- Soporte de ejecucion offline mediante `local_files_only=True` y directorio local de release.
- Decodificacion con decodificador DC-AE (solo decodificador; sin codificador de imagen).
- No es un modelo de chat: Gemma actua unicamente como encoder.

## Casos de uso
- **Generacion de visuales para musica o VJ en tiempo real:** en Floyd (visualizador musical de macOS) se puede generar una imagen tematica a 1024x1024 en ~1.55 s con 2 pasos, suficientemente rapido para reaccionar a cambios de seccion o estado del tema.
- **Prototipado de conceptos artisticos en local:** creadores en Apple Silicon pueden iterar prompts con seed fija y latencias bajas sin enviar datos a servicios cloud, usando el runtime `mlx_ports` y la verificacion de checksums.
- **Generacion de ilustraciones para documentacion o mockups:** prompts cortos como escenas, objetos o entornos para acompañar blogs, presentaciones o fichas tecnicas, con resolucion 1024x1024 suficiente para web.
- **Asets de bajo coste en pipelines creativos:** integrar la generacion en un flujo de trabajo que combine FFmpeg y procesado posterior, explotando la semilla determinista y el bajo numero de pasos para reproducibilidad.
- **Investigacion en cuantizacion de modelos de difusion:** el repo proporciona datos de divergencia de cuantizacion (PSNR y coseno de condicionamiento) que permiten estudiar el impacto de 4bit/8bit en DiT y encoders de texto.
- **Aplicaciones de borde en macOS con requisitos de privacidad:** entornos donde no se permite recurso externo ni tokens de autenticacion, usando `HF_HUB_OFFLINE=1` y `TRANSFORMERS_OFFLINE=1` tras la descarga inicial.
- **Referencia de integracion MLX para desarrolladores apleados:** el bundle demuestra como encapsular converter y loader en un paquete instalable con `uv sync --locked`, reutilizable en otras conversiones de modelos de imagen a MLX.

## Benchmarks y rendimiento
Datos medidos en un Apple M4 Pro con 48 GiB de memoria unificada, MLX 0.32.5, Python 3.12.11 y Transformers 5.24.1, a 1024x1024, 2 pasos, guidance 4.5, con dos calentamientos y diez ejecuciones medidas sobre el primer prompt fijo:

| Metrica | Valor |
|---|---|
| Mediana de latencia prompt-a-imagen (en caliente) | 1.553 s |
| Percentil 95 de latencia prompt-a-imagen | 1.602 s |
| Pico de memoria del allocator MLX (en caliente) | 6.102 GiB |
| Mediana de latencia del pipeline Diffusers BF16 MPS original (en caliente) | 2.411 s |
| PSNR frente a referencia CPU (validacion FP32) | 85.23 dB, diferencia maxima de pixel 1 |
| PSNR medio de DiT q4 + Gemma q8/e8 frente a DiT q4 + Gemma BF16 | 29.43 dB (minimo 18.61 dB) |
| Coseno de condicionamiento (medio / minimo) | 0.999817 / 0.999796 |

Notas: las comparaciones de cuantizacion se realizaron con diez prompts fijos y dos secuencias de ruido compartidas (inicial y por paso). El PSNR de 29.43 dB mide divergencia respecto a la precision mayor, no adherencia perceptiva ni al prompt. El benchmark de latencia compara pipelines reales (Diffusers BF16 MPS original con VAE completo frente al pipeline MLX), no kernels idénticos.

## Requisitos de hardware
- **VRAM/memoria unificada:** pico medido de 6.102 GiB en el allocator MLX a 1024x1024, 2 pasos, en un M4 Pro de 48 GiB. Es pico del allocator, no RSS ni memoria total del sistema.
- **GPU recomendadas:** Apple Silicon con Metal (M1/M2/M3/M4); la medicion publicada corresponde a M4 Pro.
- **Consumo en disco:** descarga de ~3.50 GB mas espacio de copia temporal y cache.
- **Entorno:** Python 3.12 o superior, Apple Silicon y Metal obligatorios; PyTorch no es dependencia de runtime.
- **Opciones de despliegue:** runtime propio `mlx_ports` (clonado de `https://github.com/nick-onedrop/mlx-ports`, instalacion con `uv sync --locked`); no se ofrece integracion con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia observada:** mediana 1.553 s y p95 1.602 s por imagen a 1024x1024 con 2 pasos.
- **Modo offline:** soportado con `local_files_only=True` y variables `HF_HUB_OFFLINE=1` y `TRANSFORMERS_OFFLINE=1`; el proceso offline verificado no realizo conexiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sana-Sprint 0.6B MLX (este) | 0.6B (DiT) + Gemma | no aplica; 2 pasos a 1024x1024 | DiT 4bit, Gemma 8bit en MLX | apache-2.0-and-gemma | Hugging Face, ~3.5 GB, runtime `mlx_ports` |
| Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers | 0.6B (DiT) + Gemma | mismo esquema; 2 pasos, VAE completo | BF16 original | no disponible en la informacion | Hugging Face, formato Diffusers |
| Otros modelos de difusion ligeros para Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks publicados para comparar directamente contra modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Es un bundle de runtime personalizado (`mlx_ports`), no una integracion estandar de Diffusers ni de la Inference API de Hugging Face.
- Solo se incluye el decodificador DC-AE; no hay soporte de imagen a imagen ni de edicion.
- Gemma actua como encoder de texto y no como modelo de chat independiente.
- El vocabulario de 256000 tokens y el tokenizer se conservan completos, por lo que el modelo existe en ingles fundamentalmente; los idiomas no estan documentados.
- La cuantizacion 4bit/8bit introduce divergencia frente a BF16 (PSNR medio 29.43 dB, minimo 18.61 dB), que no equivale a una medida de calidad perceptiva ni de adherencia al prompt.
- La licencia es compuesta (`apache-2.0-and-gemma`): el uso comercial de la componente Gemma queda sujeto a sus propios terminos, que deben revisarse antes de desplegar en produccion.
- El historial Git de la conversion original es privado y no se distribuye; solo se aportan hashes de ficheros y snapshots del runtime.
- El modelo base se orientaba a investigacion; no hay garantias de robustez sobre prompts abiertos.
- La medicion de rendimiento es un unico entorno (M4 Pro, 48 GiB, MLX 0.32.5); los resultados en otras maquinas con menos memoria unificada pueden variar.
- Existen modos de ejecucion episodicos (fallos de descarga por Xet) con workaround documentado (`HF_HUB_DISABLE_XET=1`), lo que afecta a la fiabilidad de instalacion automatizada.
- Los ejemplos mostrados son un smoke test de instalacion/loader: tres salidas en linea y tres offline coincidieron pixel a pixel, pero las metricas de rendimiento y cuantizacion no se repitieron.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Nick-OneDrop/Sana-Sprint-0.6B-MLX-DiT4bit-Gemma8bit
- Repositorio del runtime `mlx_ports`: https://github.com/nick-onedrop/mlx-ports
- Modelo base (Diffusers): https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers
- Model card del modelo base fijado: https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers/blob/aa76e7f4f4928f378716b6716a2130fba3caf5b1/README.md
- Variables de entorno de HF Hub (HF_HUB_DISABLE_XET): https://huggingface.co/docs/huggingface_hub/package_reference/environment_variables#hfhubdisablexet
- Licencia del bundle: archivo LICENSE del repositorio en Hugging Face
- Ejemplos de salida: carpeta `examples/` del repositorio (incluye `seaside.png`, `fox.png`, `library.png` y `settings.json`)
