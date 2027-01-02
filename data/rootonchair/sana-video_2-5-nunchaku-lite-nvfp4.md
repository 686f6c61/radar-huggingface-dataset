# rootonchair/SANA-Video_2.5-nunchaku-lite-nvfp4

## Resumen

SANA-Video 2.5 es un modelo de generación de vídeo con audio sincronizado desarrollado por Efficient-Large-Model (NVIDIA), con 16,9 mil millones de parámetros y capacidad para generar clips de 1344×768 con sonido estéreo sincronizado a partir de prompts de texto. Esta ficha cubre la versión cuantizada en NVFP4 publicada por el usuario rootonchair mediante la herramienta nunchaku-lite, que aplica SVDQuant para reducir el transformer de 33,9 GB a 10,5 GB sin datos de calibración.

La cuantización emplea suavizado de rango de pesos (weight-span smoothing), una rama de bajo rango de rango 32 y grupos NVFP4 de 16 elementos. El repositorio incluye tanto el modelo base (30 pasos con CFG) como una variante few-step (8 o 4 pasos sin CFG) en subcarpetas. Solo se cuantiza el transformer; el codificador de texto y los dos VAE se descargan de sus repositorios originales.

Es relevante porque permite ejecutar un modelo de vídeo-audio de gran tamaño en GPUs de consumo de la serie RTX 50, algo inviable con los pesos en bfloat16. La licencia Apache 2.0 facilita su uso comercial, aunque la dependencia de nunchaku-lite (no compatible con Diffusers) y la exigencia de hardware NVFP4 limitan su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (SANA-Video 2.5), cuantizado con SVDQuant NVFP4 |
| Parametros totales | 16,9 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (grupos de 16), rama de bajo rango de rango 32, suavizado de rango de pesos |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nunchaku-lite; no carga en Diffusers) |

## Arquitectura y entrenamiento

El modelo subyacente SANA-Video 2.5 es un transformer de difusión de 16,9 mil millones de parámetros que genera vídeo de 1344×768 con audio estéreo sincronizado. Esta versión aplica SVDQuant mediante nunchaku-lite: cuantización NVFP4 con grupos de 16, una rama de bajo rango de rango 32 para absorber los valores atípicos y suavizado del rango de pesos, todo ello sin datos de calibración. El resultado reduce el transformer de 33,9 GB a 10,5 GB.

El repositorio contiene dos variantes: el modelo base (30 pasos con CFG) en la raíz y una variante few-step (8 o 4 pasos sin CFG) en la subcarpeta `fewstep/`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 1344×768.
- Generación de audio estéreo sincronizado con el vídeo (text-to-audio-video).
- Soporte de prompts estructurados con descripción multimodal integrada, paisaje sonoro general y música no diegética.
- Modo few-step para generación rápida en 8 o 4 pasos sin CFG.
- Soporte multilingüe de prompts en inglés y chino.
- Control de duración, resolución y semilla mediante parámetros de generación.
- No se dispone de información sobre tool calling, agentes, visión o razonamiento en la información proporcionada.

## Casos de uso

- Generación de clips publicitarios con audio sincronizado: el modelo produce vídeo y sonido estéreo coordinados a 1344×768, adecuado para prototipos de anuncios donde la sincronía labial importa.
- Creación de contenido para redes sociales: la variante few-step (8 pasos) reduce el coste de cómputo y permite iterar rápido sobre prompts estructurados.
- Doblaje y locución sintética: el formato de prompt con etiquetas de diálogo por idioma permite generar escenas con personajes hablando en inglés o chino.
- Prototipado de escenas cinematográficas: el modelo base a 30 pasos con CFG ofrece mayor calidad para previsualizaciones de guion con paisaje sonoro definido.
- Investigación en cuantización de modelos de difusión: la versión NVFP4 permite estudiar el impacto de SVDQuant sin calibración comparando clips bf16 y NVFP4 con la misma semilla.
- Generación de vídeo-audio en estaciones de trabajo con RTX 50: al reducir el transformer a 10,5 GB, se puede desplegar en GPUs de consumo de la serie RTX 50 con soporte NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere GPU NVIDIA RTX 50 o superior por el soporte de NVFP4. Para otras GPUs, el autor recomienda la versión int4 (`rootonchair/SANA-Video_2.5-nunchaku-lite-int4`).
- Transformer cuantizado: 10,5 GB (frente a 33,9 GB en bf16). El tamaño total del repo es de 21,1 GB.
- No se especifica la VRAM total necesaria para la inferencia completa (transformer, codificador de texto y dos VAE).
- Ejecución bajo `torch.autocast("cuda", dtype=torch.bfloat16)`.
- Opciones de despliegue: nunchaku-lite (instalado desde GitHub, la versión 0.6.1 de PyPI no es compatible) junto con el repositorio SANA. No es compatible con Diffusers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de rendimiento ni de modelos comparables en la información disponible. La única alternativa documentada es la versión int4 del mismo modelo (`rootonchair/SANA-Video_2.5-nunchaku-lite-int4`), destinada a GPUs que no soportan NVFP4.

## Limitaciones y advertencias

- Los checkpoints solo cargan con nunchaku-lite, no con Diffusers (Diffusers no tiene clase para SANA-Video 2.5).
- Requiere GPU RTX 50 o superior para NVFP4.
- La versión 0.6.1 de nunchaku-lite en PyPI no ejecuta este modelo; hay que instalar desde GitHub.
- Solo se cuantiza el transformer; el codificador de texto y los dos VAE se descargan de sus repositorios originales.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible.
- Idiomas: solo inglés y chino.
- No se han publicado resultados de benchmarks que permitan evaluar la pérdida de calidad frente al modelo en bf16, más allá de los vídeos de ejemplo comparativos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los componentes descargados por separado (codificador de texto y VAE).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rootonchair/SANA-Video_2.5-nunchaku-lite-nvfp4
- Modelo base: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Versión int4 alternativa: https://huggingface.co/rootonchair/SANA-Video_2.5-nunchaku-lite-int4
- Repositorio SANA (NVlabs): https://github.com/NVlabs/Sana
- Repositorio nunchaku-lite: https://github.com/rootonchair/nunchaku-lite
