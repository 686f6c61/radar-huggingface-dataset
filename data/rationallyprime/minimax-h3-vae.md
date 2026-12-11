# RationallyPrime/MiniMax-H3-VAE

## Resumen

MiniMax-H3-VAE es un repositorio que contiene exclusivamente los autocodificadores variacionales (VAE) de vídeo y audio del modelo generativo multimodal MiniMax H3, desarrollado por MiniMax. No se trata de un modelo de lenguaje ni de un generador completo, sino de los componentes de compresión latente que acompañan al modelo principal: un VAE de vídeo en precisión fp16 (5,2 GB) y un VAE de audio en fp32 (0,6 GB). El repositorio lo publica el usuario RationallyPrime como extracción aislada de los pesos originales.

La relevancia de esta ficha es acotada: el repositorio existe para que un endpoint serverless de Runpod pueda cachear únicamente los VAE (5,8 GB) en lugar del repositorio completo de MiniMax H3 (535 GB), y para que Concept Studio los utilice al codificar referencias RefPack. Los ficheros son byte a byte idénticos a los de Comfy-Org/MiniMax-H3 en el commit `e5eb578a89295337b8ff433a035929ce0279e0b6`, que a su vez es el reempaquetado de Comfy-Org sobre la publicación oficial de MiniMax.

Por tanto, no hay arquitectura de transformer, parámetros de lenguaje, ventana de contexto ni datos de entrenamiento que reportar aquí: es un artefacto de pesos auxiliar bajo la licencia comunitaria de MiniMax H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autocodificador variacional) de vídeo y audio, componente del modelo MiniMax H3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | pesos distribuidos en fp16 (vídeo) y fp32 (audio); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (MiniMax H3 Community License Agreement, Copyright © 2026 MiniMax) |
| Formato de pesos | safetensors |
| Tamano del repo | 5,8 GB |
| Ficheros | `vae/minimax_h3_video_vae_fp16.safetensors` (5.207.808.496 bytes), `vae/minimax_h3_audio_vae_fp32.safetensors` (605.254.808 bytes) |
| Libreria | minimax-h3 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de los VAE más allá de su función: son los codificadores/decodificadores latentes de vídeo y audio de MiniMax H3, publicados sin modificaciones ("unchanged, and nothing else"). El VAE de vídeo se distribuye en fp16 y el de audio en fp32, lo que sugiere que el componente de audio prioriza fidelidad numérica en la reconstrucción de la señal.

No se proporcionan datos sobre el conjunto de entrenamiento, el número de tokens o muestras, ni sobre técnicas de alineación (RLHF/DPO), ya que no aplican a un VAE en el sentido habitual. La única información verificable es la integridad de los pesos: el autor incluye los hashes SHA-256 de ambos ficheros (`7c1f1314...` para vídeo y `8e505d95...` para audio) y afirma que coinciden byte a byte con el reempaquetado de Comfy-Org.

## Capacidades

- Codificación y decodificación latente de vídeo, mediante el VAE fp16 de 5,2 GB.
- Codificación y decodificación latente de audio, mediante el VAE fp32 de 0,6 GB.
- Codificación de referencias RefPack, según el uso declarado por el autor (Concept Studio).
- No incluye generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.

## Casos de uso

- Despliegue serverless con caché reducida: al aislar los VAE en un repositorio de 5,8 GB, un endpoint de Runpod puede precargarlos sin descargar el repositorio completo de 535 GB, reduciendo el tiempo de arranque en frío y el coste de almacenamiento.
- Codificación de referencias RefPack en Concept Studio: el autor declara que este es el uso previsto de los pesos, empleándolos para transformar referencias visuales o sonoras al espacio latente del modelo.
- Integración en pipelines de ComfyUI: al ser idénticos al reempaquetado de Comfy-Org, los ficheros pueden sustituir a los originales en flujos que ya esperen esas rutas y hashes.
- Verificación de integridad de pesos: los SHA-256 publicados permiten auditar que una copia local coincide con la publicación oficial antes de usarla en producción.
- Reentrenamiento o ajuste de decodificadores: al disponer de los VAE aislados, un equipo puede experimentar con el decodificador sin arrastrar el resto del modelo de 535 GB.
- Distribución en entornos con ancho de banda limitado: mover 5,8 GB frente a 535 GB facilita replicar el componente en clústeres o nodos periféricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 5,8 GB para los dos ficheros safetensors.
- VRAM estimada para inferencia: no disponible; depende del tamaño de las secuencias de vídeo y audio que se codifiquen, dato no documentado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el VAE de vídeo en fp16 de 5,2 GB requiere al menos esa cantidad de memoria solo para los pesos.
- Opciones de despliegue: la librería declarada es `minimax-h3`; también es compatible con flujos de ComfyUI al proceder del reempaquetado de Comfy-Org. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RationallyPrime/MiniMax-H3-VAE | VAE de vídeo y audio | 5,8 GB | safetensors | minimax-h3-community-license | Hugging Face |
| Comfy-Org/MiniMax-H3 | Repositorio completo de MiniMax H3 reempaquetado | 535 GB | safetensors | minimax-h3-community-license | Hugging Face |
| Publicación oficial de MiniMax H3 | Modelo completo | no disponible | no disponible | minimax-h3-community-license | no disponible |

No se dispone de datos de rendimiento para comparar con VAE de otros modelos generativos de vídeo o audio.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el resto de MiniMax H3 no genera vídeo ni audio por sí mismo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del uso declarado.
- La licencia minimax-h3-community-license es de tipo "other"; es imprescindible revisar el texto completo en LICENSE y NOTICE antes de cualquier uso comercial.
- El autor no detalla sesgos, tasas de alucinación ni limitaciones de contexto o idioma, ya que no aplican a un VAE.
- Los pesos dependen de la librería `minimax-h3`, sin pipeline documentado; la integración puede requerir código adicional no incluido en el repositorio.
- La fecha de creación del repositorio (2026-12-11) y su origen como extracción de terceros aconsejan verificar los hashes SHA-256 frente a la fuente oficial antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RationallyPrime/MiniMax-H3-VAE
- Repositorio de referencia de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Commit de referencia: `e5eb578a89295337b8ff433a035929ce0279e0b6`
- Licencia: fichero LICENSE del repositorio
- Aviso legal: fichero NOTICE del repositorio
