# quantum-suite/ACE-Step-1.5-XL-SFT-Quantum-MLX

## Resumen

ACE-Step 1.5 XL SFT Quantum MLX es una conversión cuantizada del modelo de generación de música texto-a-audio ACE-Step 1.5 XL SFT, publicada por quantum-suite para su uso en Apple Silicon mediante el framework MLX. No se trata de una versión oficial de ACE-Step: los pesos originales provienen de ACE-Music (ACE Studio y StepFun) y han sido convertidos y cuantizados en tres precisiones (8, 6 y 4 bits) para integrarse en la aplicación Quantum Music Composer del ecosistema Quantum Suite.

El modelo combina varios componentes: un DiT (Diffusion Transformer) en su variante XL con ajuste fino supervisado (SFT), un planificador basado en un modelo de lenguaje de 4B parámetros que opera a 5 Hz, un codificador de condiciones, un codificador de texto Qwen3-Embedding-0.6B, un VAE y un latente de silencio. La inferencia se realiza con classifier-free guidance y 50 pasos por defecto.

Su relevancia radica en que permite ejecutar generación musical de alta calidad en Macs con memoria unificada de 16 GB, un escenario históricamente limitado por el tamaño de los modelos de difusión de audio. El repositorio completo ocupa 26,52 GB, pero cada variante descarga entre 7,65 GB (q4) y 11,86 GB (q8) incluyendo las partes compartidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con planificador LM de 4B y codificador de condiciones; VAE y codificador de texto Qwen3-Embedding-0.6B |
| Parametros totales | no disponible (desglose por componente: DiT XL 4,71 GB en q8; planificador 4B; codificador de texto 0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (q8), 6 bits (q6), 4 bits (q4); text encoder, VAE y silence latent en bf16/fp32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (con componentes Apache-2.0, ver NOTICE) |
| Formato de pesos | MLX cuantizado (manifest `quantum-model.json` con SHA-256); no compatible con safetensors/PyTorch directo |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de difusión para audio musical. El componente principal es un DiT XL en variante SFT (supervised fine-tuned), que genera el audio latente mediante difusión con classifier-free guidance a 50 pasos. Un planificador basado en un modelo de lenguaje de 4B parámetros (denominado 5Hz LM) se encarga de la planificación musical a una tasa de 5 Hz, y un codificador de condiciones procesa las instrucciones. La entrada de texto se codifica con Qwen3-Embedding-0.6B (Apache-2.0), y un VAE decodifica el latente en audio. El modelo incluye además un latente de silencio para inicialización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La variante SFT sugiere ajuste fino supervisado sobre el modelo base ACE-Step 1.5. La conversión a MLX y la cuantización las realiza el conversor Quantum-Music-Composer (commit `84df5c3a`), con verificación de integridad mediante SHA-256 de cada archivo de origen.

## Capacidades

- Generación de música a partir de descripciones textuales (text-to-music) mediante difusión con classifier-free guidance.
- Planificación musical estructurada a través del planificador LM de 4B parámetros que opera a 5 Hz.
- Codificación de instrucciones de texto mediante Qwen3-Embedding-0.6B.
- Generación de audio latente decodificado por VAE.
- Ejecución en Apple Silicon mediante MLX con cuantización de 8, 6 o 4 bits.
- Integración con la aplicación Quantum Music Composer a través de su almacén de modelos compartido.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües explícitas.

## Casos de uso

- Producción musical asistida en Mac: un compositor puede generar borradores musicales completos a partir de descripciones textuales en un Mac con 16 GB de memoria unificada, usando la variante q4 (7,65 GB de descarga) para minimizar el uso de memoria.
- Prototipado rápido de bandas sonoras: el planificador LM de 4B y el DiT XL permiten iterar sobre estructuras musicales (secciones, dinámicas) sin salir del entorno local, útil para diseñadores de sonido que necesitan variaciones rápidas.
- Generación de música de fondo para vídeo y podcasts: la variante q8 (11,86 GB) ofrece la máxima fidelidad dentro del repositorio y puede generar pistas completas con 50 pasos de difusión para contenido de producción.
- Investigación en generación musical: al ser una conversión MLX de un modelo abierto con licencia MIT, sirve para experimentar con cuantización y eficiencia en hardware Apple sin depender de GPUs NVIDIA.
- Educación y demostraciones: la instalación mediante Quantum Music Composer facilita mostrar pipelines de difusión de audio en talleres y cursos sobre Macs estándar.
- Desarrollo de aplicaciones de audio en el ecosistema Apple: integración del modelo en apps macOS/iOS a través del almacén compartido de Quantum Suite, con selección de precisión según los requisitos de latencia y memoria.
- Evaluación comparativa de cuantización: las tres variantes (q8, q6, q4) permiten medir el impacto de la precisión en la calidad musical generada sobre el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB para las tres variantes (q8, q6, q4) según el autor.
- Descarga total por variante (incluyendo partes compartidas): q8 11,86 GB; q6 9,76 GB; q4 7,65 GB. El repositorio completo ocupa 26,52 GB.
- Tamaño del DiT por variante: q8 4,71 GB; q6 3,69 GB; q4 2,67 GB.
- Planificador + codificador de condiciones: q8 5,78 GB; q6 4,69 GB; q4 3,61 GB.
- Partes compartidas (descarga única): text encoder 1,21 GB, VAE 0,17 GB, silence latent 3,8 MB.
- GPU: diseñado específicamente para Apple Silicon (MLX); no se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en Macs consumer con 16 GB de memoria unificada (por ejemplo, MacBook Air/Pro con chip M-series).
- Opciones de despliegue: exclusivamente Quantum Music Composer (Quantum Suite); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con el código PyTorch de ACE-Step.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL SFT Quantum MLX (este) | DiT XL + LM 4B + text encoder 0,6B | no disponible | MIT | Apple Silicon (MLX), 16 GB | Hugging Face (quantum-suite) |
| ACE-Music/acestep-v15-xl-sft (original) | DiT XL + componentes | no disponible | MIT | PyTorch, GPU NVIDIA/AMD | Hugging Face (ACE-Music) |
| ACE-Music/acestep-5Hz-lm-4B | 4B (planificador) | no disponible | no disponible | PyTorch | Hugging Face (ACE-Music) |

No se dispone de información sobre otros modelos de generación musical comparables (por ejemplo, MusicGen, Stable Audio) en la información proporcionada, por lo que no se incluyen datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es una versión oficial de ACE-Step: los pesos son una conversión no oficial realizada por quantum-suite; los autores originales no la respaldan.
- No es compatible con PyTorch ni con el código de ACE-Step; solo funciona a través de Quantum Music Composer.
- La cuantización a 4 y 6 bits puede degradar la calidad musical respecto a la variante de 8 bits o al modelo original en bf16.
- Requiere hardware Apple Silicon; no se puede ejecutar en GPUs NVIDIA, AMD ni en CPU convencional mediante este repositorio.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de idioma ni evaluación de calidad subjetiva del audio generado.
- La licencia MIT del repositorio debe convivir con la licencia Apache-2.0 del codificador de texto Qwen3-Embedding-0.6B; revisar el archivo NOTICE para obligaciones de atribución.
- El uso comercial está permitido por la licencia MIT, pero debe verificarse la cadena de licencias de todos los componentes upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la conversión.
- No se especifican requisitos de latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/ACE-Step-1.5-XL-SFT-Quantum-MLX
- Modelo base DiT: https://huggingface.co/ACE-Music/acestep-v15-xl-sft
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Music/Ace-Step1.5
- Planificador 5Hz LM 4B: https://huggingface.co/ACE-Music/acestep-5Hz-lm-4B
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- Conversor Quantum Music Composer: https://github.com/exalandru/Quantum-Music-Composer
