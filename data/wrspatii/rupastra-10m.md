# wrspatii/rupastra-10M

## Resumen

RUPASTRA Text-to-Image 10M es un modelo de generacion texto-a-imagen de tipo autorregresivo y arquitectura propia, desarrollado por wrspatii (WRSPATI). Con 10.234.624 parametros (unos 10,23 millones), genera imagenes RGB de 128×128 pixeles con estetica de pixel-art de personajes inspirados en Nouns, a partir de descripciones textuales en ingles.

El modelo se entrena desde cero sobre el dataset `m1guelpf/nouns` y combina Grouped Query Dual-Attention (GQDA), embeddings posicionales rotatorios 2D (RoPE-2D), decodificacion espacial de patches 2×2 y un decodificador VQ-VAE externo (`CompVis/ldm-super-resolution-4x-openimages`). Su interes reside en explorar generacion autorregresiva de imagenes con un presupuesto de parametros muy reducido (aproximadamente 40 MB de pesos) y en documentar los componentes de una arquitectura personalizada no estandar.

Es un modelo experimental orientado a investigacion, no a produccion, con licencia Apache 2.0, soporte unicamente de ingles y un contexto de texto maximo de 64 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador GQDA personalizado (Grouped Query Dual-Attention), autorregresivo, con RoPE-2D, decodificacion espacial 2×2 y decodificador VQ-VAE |
| Parametros totales | 10.234.624 (~10,23 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; secuencia de imagen expandida de 1.024 tokens (32×32) |
| Tipos de cuantizacion | No disponible (solo pesos `safetensors` en precision original reportada; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (~40 MB) |

Detalles adicionales de configuracion reportados por el autor:

| Componente | Valor |
|---|---|
| Clase de modelo | `GQDATextToImageForConditionalGeneration` |
| Capas del transformador | 8 |
| Dimension oculta (`d_model`) | 288 |
| Cabezas de atencion (query) | 8 |
| Cabezas key-value | 2 |
| Dimension de feed-forward | 768 |
| Activacion feed-forward | SwiGLU |
| Pasos de generacion autorregresiva | 256 (rejilla latente 16×16) |
| Decodificador de imagen | VQ-VAE (`CompVis/ldm-super-resolution-4x-openimages`, subcarpeta `vqvae`) |
| Tamano de codebook VQ-VAE | 8.192 |
| Tokenizador de texto | BPE personalizado, vocabulario de 828 |
| Datos de pesos completos (metadatos Hub) | 10.234.624 |
| Tamano del repositorio en el Hub | Reportado como 0.0 GB |
| Fecha de creacion / actualizacion | 2026-11-22 / 2026-12-24 |
| Descargas / likes | 79 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal autorregresivo de 8 capas con `d_model = 288`, 8 cabezas de query y 2 cabezas key-value en su mecanismo GQDA (una variante de grouped-query attention con doble atencion), y feed-forward de 768 con activacion SwiGLU. La condicion de texto se inyecta mediante un tokenizador BPE propio de solo 828 entradas y una longitud maxima de 64 tokens. La informacion posicional se modela con RoPE-2D, que aporta posiciones espaciales y multimodales tanto a la secuencia de texto como a la de tokens de imagen.

La generacion de imagen se realiza en dos niveles: el modelo emite 256 pasos autorregresivos sobre una rejilla latente de 16×16 mediante decodificacion de patches espaciales 2×2, lo que produce una secuencia expandida de 1.024 tokens (32×32); posteriormente, un decodificador VQ-VAE externo con codebook de 8.192 entradas reconstruye la imagen RGB de 128×128. El modelo emplea weight tying en los embeddings para reducir el numero de parametros.

El entrenamiento se hizo desde cero sobre `m1guelpf/nouns`: 12 epocas, 9.348 pasos totales y dropout de classifier-free guidance de 0,1. La perdida final de entrenamiento fue 1,1018 y la de evaluacion 0,9337. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplico RLHF, DPO u otra fase de alineacion; el autor advierte ademas que las perdidas reportadas no miden directamente calidad de imagen, alineacion con el prompt ni diversidad de generacion.

## Capacidades

- Generacion texto-a-imagen condicionada por prompts en ingles, limitada a 128×128 RGB.
- Generacion de pixel-art de personajes con estetica Nouns: combinaciones de forma de cabeza, color de cuerpo y tipo de fondo (por ejemplo, "cat-shaped head, red-colored body, warm background").
- Generacion de imagen autorregresiva en 256 pasos sobre rejilla latente 16×16 con patches 2×2 y reconstruccion VQ-VAE.
- Condicionamiento de texto con tokenizador BPE propio (vocabulario 828, maximo 64 tokens).
- Soporte de classifier-free guidance durante el muestreo, dado el dropout de CFG de 0,1 usado en entrenamiento.
- Capacidades de feature-extraction, segun la etiqueta del pipeline del Hub.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling, function calling, agentes, vision de entrada, audio ni modo de pensamiento. No hay indicacion de que existan etiquetas think.

## Casos de uso

- Generacion de avatares pixel-art para comunidades y productos web3: dados los ejemplos de prompts del propio autor (cabeza de gato, robot, corona, pizza), el modelo puede producir avatares de 128×128 de forma instantanea en CPU o GPU de gama baja, util para identidades visuales derivadas de la estetica Nouns.
- Prototipado rapido de sprites en desarrollo de videojuegos independientes: la resolucion 128×128 y los 256 pasos autorregresivos permiten iterar sobre variantes de un personaje con prompts cortos en lugar de editar manualmente cada sprite.
- Investigacion sobre modelos generativos compactos: el modelo sirve como referencia reproducible de ~10 M de parametros y ~40 MB de pesos para estudiar atribucion de capacidad, costes de tokenizacion o estabilidad de la decodificacion espacial 2×2.
- Experimentacion con arquitecturas de atencion GQDA y RoPE-2D: adecuado para ablaciones academicas sobre el numero de cabezas KV, la estrategia de posiciones 2D o el weight tying, con coste computacional de entrenamiento similar al de un modelo de juguete.
- Datos sinteticos de pixel-art para aumento de datasets: puede generar conjuntos de imagenes etiquetadas por prompt para tareas de clasificacion o recuperacion de imagenes pequenas, siempre con auditoria de calidad previa.
- Pruebas de integracion de decodificadores VQ-VAE y pipelines autorregresivos: permite evaluar la interoperabilidad entre un transformer de tokens de imagen y un decodificador externo como el VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages`.
- Docencia en cursos de aprendizaje automatico: la poca escala (8 capas, `d_model` 288, 828 tokens de vocabulario) permite ejecutar el ciclo completo de inferencia y analisis de tokens en un portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta perdidas de entrenamiento y evaluacion (1,1018 y 0,9337 respectivamente), y advierte explicitamente de que estos valores no deben interpretarse como medidas directas de calidad de imagen, de alineacion con el prompt ni de diversidad. No hay resultados de FID, CLIP score, MMLU, HumanEval, GSM8K ni de ningun otro benchmark estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 10,23 M de parametros (~40 MB en `safetensors` a 32 bits), los pesos caben con holgura en cualquier GPU consumer, y el peso del decodificador VQ-VAE externo (`CompVis/ldm-super-resolution-4x-openimages`) anade algunas decenas de MB que no se detallan en la model card.
- GPU recomendadas: cualquier GPU con soporte PyTorch/transformers; el modelo no requiere A100 ni H100. Una RTX 4090 o similar esta sobrada; incluso una iGPU con 4 GB de memoria compartida deberia poder ejecutarlo si se respeta el formato de libreria.
- Cabe en GPU consumer: si, practicamente en todas las GPU consumer actuales, y probablemente tambien en CPU (no se publican tiempos medidos).
- Opciones de despliegue: `transformers` con `trust_remote_code` (arquitectura personalizada, requisito `custom_code`). No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura GQDA personalizada con decodificador VQ-VAE bloque a bloque es poco probable que funcione sin adaptacion.
- Latencia y throughput estimados: no disponibles. La model card no publica tiempos de generacion para los 256 pasos autorregresivos.

## Comparativa con modelos similares

Comparativa orientativa con otros modelos de texto-a-imagen de pequeno tamano o pixel-art; los datos de los alternativos proceden de conocimiento general del sector y no de la informacion proporcionada, por lo que se indican como referencia no verificada en esta ficha.

| Modelo | Parametros | Contexto / resolucion | Licencia | Notas |
|---|---|---|---|---|
| RUPASTRA Text-to-Image 10M (este modelo) | 10,23 M | 64 tokens de texto; 128×128 RGB | Apache 2.0 | Arquitectura GQDA personalizada, autorregresivo con VQ-VAE, solo ingles |
| DALL-E mini / Craiyon (referencia) | cientos de millones | 256×256 | Licencia del proyecto | Texto-a-imagen de pequeno tamano, salida mas pequena |
| Stable Diffusion 1.5 (referencia) | ~860 M en UNet | 512×512 | CreativeML OpenRAIL-M | Difusion latente, mucho mayor coste y calidad superior |
| Modelos VQGAN+CLIP (referencia) | decenas de millones en VQGAN + CLIP | 256×256 | Segun componentes | Enfoque no condicional-por-texto nativo, requiere optimizacion por prompt |
| Micro modelos autorregresivos de imagenes (referencia) | <100 M | resoluciones muy bajas | Variables | No hay un comparador directo publicado con la misma configuracion GQDA |

No hay resultados de benchmarks comparativos disponibles en la informacion proporcionada para contrastar el rendimiento real de RUPASTRA frente a estas alternativas.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe explicitamente como orientado a investigacion y no como sistema listo para produccion.
- Especializacion de dominio: entrenado solo sobre `m1guelpf/nouns`, por lo que las salidas quedan restringidas al estilo y a la distribucion de ese dataset y no generalizan a otras categorias visuales.
- Prompt en ingles unicamente: el tokenizador BPE propio tiene un vocabulario de apenas 828 tokens y una longitud maxima de 64 tokens; prompts largos o en otros idiomas produciran salidas degradadas o truncadas.
- Resolucion baja: 128×128 RGB; cualquier ampliacion posterior supondria reescalado o un modelo aparte.
- Coherencia de texto e imagen limitada: al emitir los tokens de imagen en 256 pasos autorregresivos sin benchmarks publicados, no hay evidencia de alineacion prompt-imagen; las perdidas reportadas (1,1018 y 0,9337) no sustituyen a metricas de calidad.
- Riesgo de alucinacion y de derivas estilisticas: en modelos generativos pequenos sin fase de alineacion documentada, los ficheros de la model card y los tags no mencionan ningun proceso de RLHF, DPO ni filtrado de seguridad.
- Sesgos: el dataset de origen (Nouns) codifica una estetica y un reparto visual muy concretos; no hay documentacion de analisis de sesgos ni de diversidad en los ejemplos publicados.
- Ejemplos no representativos: el propio autor indica que las cuatro muestras de la model card son ejemplos y no una evaluacion exhaustiva.
- Licencia: Apache 2.0 permite uso comercial con atribucion, pero el decodificador VQ-VAE externo (`CompVis/ldm-super-resolution-4x-openimages`) tiene su propia licencia que conviene revisar antes de distribuir productos derivados; no se documenta en la model card la licencia completa de ese checkpoint.
- Requiere `trust_remote_code`: la arquitectura personalizada obliga a ejecutar codigo del repositorio en el entorno de inferencia, con el riesgo de seguridad asociado.
- Desacople de ecosistema: no hay confirmacion de conversion a GGUF ni de soporte en runtimes de inferencia ampliamente usados, lo que complica el despliegue fuera de `transformers`.
- Metadatos del Hub inconsistentes: el tamano del repositorio figura como 0.0 GB pese a un `model.safetensors` descrito como de unos 40 MB, lo que puede indicar un artefacto o una referencia LFS no resuelta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/rupastra-10M
- Organizacion en Hugging Face: https://hf.co/wrspatii
- Sitio web del autor: https://wrspati.ai.id
- Dataset de entrenamiento: https://huggingface.co/datasets/m1guelpf/nouns
- Decodificador VQ-VAE: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
- Logo del proyecto: https://raw.githubusercontent.com/wrspatii/wrspatii/refs/heads/main/wrspati.svg
