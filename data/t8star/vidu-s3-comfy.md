# t8star/Vidu-S3-Comfy

## Resumen

Vidu-S3-Comfy es un paquete de pesos cuantizados del modelo generativo de vídeo Vidu S3, publicado por el usuario t8star para su uso con los nodos nativos de ComfyUI desarrollados por T8mars. No es un modelo nuevo: se trata de una redistribución empaquetada de los checkpoints cuantizados del modelo upstream GensPI/Vidu-S3, orientada a flujos de generación y edición de vídeo, incluyendo edición de vídeo y generación de talking-head (avatares parlantes) a partir de imagen y audio.

El repositorio incluye cuatro variantes cuantizadas (Editing Mini, Avatar Mini, Editing Pro y Avatar Pro), junto con los codificadores y decodificadores necesarios para ejecutar los pipelines, además de un modelo de refinamiento. La versión v0.3.1 mantiene los pesos de v0.3.0 y añade selección de operadores de atención en tiempo de inferencia (cudnn, sage_triton) para acelerar la generación. El tamaño del repositorio es de 284,9 GB y el conjunto deduplicado de los cuatro modelos ocupa aproximadamente 244,64 GiB.

El modelo base Vidu S3 está orientado a tareas de imagen-a-vídeo y edición de vídeo, con soporte de idiomas chino e inglés en las entradas textuales. Su relevancia actual radica en que permite ejecutar generación de vídeo de alta calidad en hardware de consumo mediante cuantización W8A8 y W4A8, aunque con requisitos de almacenamiento y VRAM muy elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para vídeo, según el pipeline image-to-video; no se detalla en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 (Mini) y W4A8 (Pro) en los checkpoints empaquetados |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | vidu-s3-community (con condiciones vinculantes adicionales; ver limitaciones) |
| Formato de pesos | safetensors (repo con ficheros SHA256SUMS y manifiestos por variante) |

Variantes incluidas en el repositorio:

| Variante | Uso | Precisión del tronco | Tamaño de instalación mínima |
|---|---|---|---|
| Editing Mini | Edición de vídeo | W8A8 | 44,81 GiB |
| Avatar Mini | Avatar y conducción por voz | W8A8 | 61,06 GiB |
| Editing Pro | Edición de vídeo | W4A8 | 104,13 GiB |
| Avatar Pro | Avatar y conducción por voz | W4A8 | 119,37 GiB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Vidu S3 (tipo de backbone, número de parámetros, datos de entrenamiento, tokens vistos ni si hubo ajuste por RLHF/DPO). Lo que sí se documenta es la composición del paquete de inferencia: el pipeline utiliza un codificador de texto T5Gemma (modelo google/t5gemma-9b-9b-prefixlm-it), un VAE de Wan (Wan-AI/Wan2.2-TI2V-5B) y un codificador de audio wav2vec2 (facebook/wav2vec2-base-960h) para las variantes de avatar. El tronco BF16 completo no se incluye en este repositorio y debe obtenerse del modelo upstream GensPI/Vidu-S3.

La innovación destacable de esta redistribución es la cuantización del tronco a W8A8 y W4A8 para reducir el espacio en disco y la VRAM necesaria, junto con la posibilidad de seleccionar operadores de atención (cudnn o sage_triton) en tiempo de inferencia. Según las mediciones del autor en una RTX 5090 Laptop de 24 GB con Avatar Mini a resolución 512 y una entrada de 4,5 segundos, Sage Triton reduce el tiempo de la primera generación de 154,87 s a 103,76 s, y con el mismo material y semilla en el mismo proceso de 118,01 s a 55,71 s. El modo por defecto reproduce el hash del MP4 original en dos semillas, mientras que los modos acelerados pueden alterar detalles de la imagen.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) mediante el pipeline declarado.
- Edición de vídeo (variantes Editing Mini y Editing Pro).
- Generación de talking-head o avatar conducido por voz (variantes Avatar Mini y Avatar Pro).
- Conducción de avatar mediante audio, usando wav2vec2 como codificador de audio.
- Modelo de refinamiento incluido en el paquete para mejorar el resultado.
- Integración nativa con ComfyUI mediante nodos personalizados (Comfyui-Vidu-S3-T8).
- Soporte de entrada textual en chino e inglés.
- Selección de backend de atención (cudnn, sage_triton) para aceleración en inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Edición de vídeo en producción creativa: usar las variantes Editing para modificar clips existentes (cambios de estilo, retoques de escena) dentro de un flujo de ComfyUI, aprovechando la cuantización W8A8/W4A8 para reducir el consumo de VRAM frente al tronco BF16.
- Generación de avatares parlantes para marketing y formación: las variantes Avatar permiten animar un retrato con una pista de audio (voz en off, locución) para producir vídeos de presentación o material e-learning sin grabar a una persona.
- Prototipado rápido de vídeo generativo en estudio: con Editing Mini (44,81 GiB en disco) se puede montar un entorno de pruebas en una estación con GPU de 24 GB o superior y validar ideas antes de pasar a las variantes Pro.
- Integración en pipelines de ComfyUI para artistas técnicos: los nodos nativos permiten encadenar generación, refinamiento y postprocesado dentro de un grafo reproducible, con verificación de integridad mediante SHA256SUMS y manifiestos por versión.
- Creación de contenido localizado en chino e inglés: el soporte de ambos idiomas en las entradas textuales permite generar variantes de un mismo vídeo para mercados chino y anglófono.
- Investigación en generación de vídeo condicionada por audio: el pipeline de avatar con wav2vec2 sirve como base para experimentos de sincronización labial y animación facial en entornos académicos.
- Despliegue en estaciones de trabajo con almacenamiento masivo: el paquete permite instalar solo la variante necesaria mediante los manifiestos (descarga selectiva de ficheros), útil en equipos con espacio limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las mediciones de tiempo de inferencia del autor en una RTX 5090 Laptop de 24 GB con Avatar Mini, resolución 512 y 4,5 segundos de entrada:

| Configuración | Primera generación | Mismo proceso, cambio de semilla |
|---|---|---|
| Modo por defecto | 154,87 s | 118,01 s |
| Sage Triton | 103,76 s | 55,71 s |

## Requisitos de hardware

- VRAM estimada: no se proporciona una cifra explícita. El autor ejecuta Avatar Mini en una RTX 5090 Laptop de 24 GB a resolución 512, lo que indica que las variantes Mini son viables en GPUs de 24 GB. Las variantes Pro (104-119 GiB en disco) previsiblemente requieren GPUs de mayor capacidad, pero no se documenta la VRAM exacta.
- GPU recomendadas: no disponible. El único dato empírico es la RTX 5090 Laptop de 24 GB.
- Cabe en GPU de consumo: sí, al menos Avatar Mini en una GPU de 24 GB según la medición del autor.
- Almacenamiento: 44,81 GiB (Editing Mini), 61,06 GiB (Avatar Mini), 104,13 GiB (Editing Pro), 119,37 GiB (Avatar Pro); descarga completa del repositorio ~265,3 GiB.
- Opciones de despliegue: nodos nativos de ComfyUI (Comfyui-Vidu-S3-T8), aplicación de escritorio de T8star y descarga mediante huggingface_hub con manifiestos por variante. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: ver tabla de benchmarks (103,76 s y 55,71 s con Sage Triton en Avatar Mini).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo upstream es GensPI/Vidu-S3 (tronco BF16 completo, no incluido en este repositorio). No se han encontrado en la información disponible cifras de parámetros, contexto ni benchmarks de alternativas de la misma categoría (generación de vídeo image-to-video con avatar) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia restrictiva: vidu-s3-community con condiciones vinculantes (USE_CONDITIONS.md). El uso y la redistribución están sujetos a la licencia, las condiciones de uso, el aviso de copyright y las licencias de terceros.
- Restricción geográfica: la Unión Europea, el Reino Unido, Estados Unidos y Corea del Sur requieren autorización escrita adicional para su uso.
- Obligación de marcado: debe conservarse la identificación de contenido generado por IA.
- Componentes de terceros con licencias propias: T5Gemma está sujeto a los Gemma Terms (incluida la sección 3.2 y la política de usos prohibidos); Wan VAE y wav2vec2 mantienen Apache 2.0.
- Riesgo de alucinación y artefactos: no se documenta evaluación de sesgos ni de fidelidad; los modos de aceleración (sage_triton) pueden alterar detalles de la imagen respecto al modo por defecto.
- Idiomas limitados: solo chino e inglés en las entradas textuales.
- Requisitos de recursos muy altos: incluso la variante más pequeña ocupa 44,81 GiB en disco, y el repositorio completo supera los 265 GiB.
- Repositorio con 0 descargas y creado en diciembre de 2026: ecosistema muy reciente, con poca validación comunitaria más allá de los 21 likes registrados.
- No se documentan límites de longitud de contexto ni de duración de vídeo más allá del ejemplo de 4,5 segundos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/t8star/Vidu-S3-Comfy
- Modelo upstream: https://huggingface.co/GensPI/Vidu-S3
- Nodos de ComfyUI: https://github.com/T8mars/Comfyui-Vidu-S3-T8
- Guía en inglés: https://github.com/T8mars/Comfyui-Vidu-S3-T8/blob/main/README_EN.md
- Benchmarks en inglés: https://github.com/T8mars/Comfyui-Vidu-S3-T8/blob/main/README_EN.md
- Licencia: https://huggingface.co/t8star/Vidu-S3-Comfy/blob/main/LICENSE
- Lección en vídeo (mandarín): https://github.com/T8mars/Comfyui-Vidu-S3-T8/releases/download/v0.3.1/Next-Frame-Class-031.mp4
- Comparativa A/B con la misma semilla: https://github.com/T8mars/Comfyui-Vidu-S3-T8/releases/download/v0.3.1/Same-Seed-AB.mp4
- Materiales y workflows de la clase: https://github.com/T8mars/Comfyui-Vidu-S3-T8/releases/download/v0.3.1/Speed-Class-Materials.zip
- Codificador T5Gemma: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- VAE de Wan: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- wav2vec2: https://huggingface.co/facebook/wav2vec2-base-960h
- Perfil de T8star en Hugging Face: https://huggingface.co/t8star
- Bilibili: https://space.bilibili.com/385085361
- YouTube: https://www.youtube.com/@T8star-Aix/
- Galería gratuita: https://www.openzhenzhen.com
- Aplicaciones online: https://www.runninghub.ai/zh-cn/user-center/1907375370302308353/userPost?inviteCode=rh-v1121
- Paquete integrado de ComfyUI: https://pan.quark.cn/s/264edb7e36bd
- API: https://api.seedance.nz/sign-up?aff=5f4w
