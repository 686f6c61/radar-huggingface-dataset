# roman220220/Ornith-1.5-35B-A3B-DFlash2-mlx

## Resumen

Ornith-1.5-35B-A3B-DFlash2-mlx es una conversion al formato MLX de un modelo borrador (draft model) para decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario roman220220 a partir de los pesos originales de jzinno/Ornith-1.5-35B-A3B-DFlash2, y esta pensado para acelerar la inferencia local del modelo principal Ornith 1.5 35B-A3B en Apple Silicon mediante la aplicacion LLMTray de IPSupport.

Tecnicamente es un drafter DFlash 2 (z-lab, arXiv 2602.06036) que lee los estados ocultos del modelo principal en 8 de sus capas y propone hasta 15 tokens en una sola pasada; el modelo principal verifica esas propuestas en un unico forward y conserva solo las que coinciden con sus propias predicciones. Como cada token emitido es del modelo principal, la calidad de salida no cambia y la decodificacion se acelera. El repositorio ocupa 1,1 GB y los metadatos del Hub declaran 526.251.520 parametros de pesos completos.

Su relevancia es practica: permite mejorar el throughput de un modelo MoE de 35B en un MacBook Air M5 de 24 GB (de 7,1-7,7 tok/s en modo plano a 10,4-12,4 tok/s con el drafter), un escenario donde el cuello de botella es la memoria y el ancho de banda, no la potencia de calculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer como draft model de decodificacion especulativa (DFlash 2); 6 capas de borrador, bloque de 16 tokens, ventana de 4096 tokens |
| Parametros totales | 526.251.520 (metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE propio; el MoE es el modelo principal) |
| Longitud de contexto | 4096 tokens (ventana del drafter) |
| Tipos de cuantizacion | bf16 (los pesos se mantienen en bf16; el autor indica que versiones de 8 o 4 bits apenas mejoraban la velocidad y aceptaban menos borradores) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash 2 que se acopla al modelo principal ornith-ai/Ornith-1.5-35B-A3B. Consta de seis capas de borrador que consumen los estados ocultos del modelo principal en 8 de sus capas y generan propuestas de hasta 15 tokens en un solo paso; el modelo principal verifica el bloque completo en un forward y acepta unicamente los tokens que coinciden con su propia distribucion. La ventana de trabajo es de 4096 tokens y el bloque de borrador es de 16 tokens. El embedding y la cabeza de salida son los del modelo principal, no propios del drafter.

El repositorio es una conversion a MLX de los pesos originales: segun la model card, los archivos model.safetensors y config.json son los originales sin cambios. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo tecnicas de alineacion como RLHF o DPO. La innovacion destacable es el propio esquema de decodificacion especulativa con seleccion de longitud de bloque por paso segun la velocidad medida, que funciona con cualquier build MLX de Ornith 1.5 35B-A3B.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa del modelo principal Ornith 1.5 35B-A3B.
- Aceleracion de inferencia local en Apple Silicon: el autor reporta 10,4-12,4 tok/s frente a 7,1-7,7 tok/s en modo plano y 10,0-11,1 tok/s con la cabeza MTP nativa de Ornith.
- Aceptacion de entre 2,7 y 3,1 borradores por forward con bloque fijo de 15 tokens.
- Compatibilidad con cualquier build MLX del modelo principal.
- No es un modelo autonomo: no genera texto por si solo, no soporta tool calling, agentes, vision ni capacidades multilingues propias.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Aceleracion de chat local en macOS: servir Ornith 1.5 35B-A3B con mlx_lm.server pasando este repositorio como --draft-model, de modo que la generacion de respuestas en LLMTray o en una API compatible con OpenAI gane entre un 35 % y un 60 % de throughput en equipos con memoria limitada.
- Despliegue en portatiles Apple Silicon con 24 GB: el par principal mas drafter permite ejecutar un MoE de 35B con expertos en disco (--experts-on-disk auto) manteniendo velocidades usables de 10-12 tok/s.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio sirve para medir la tasa de aceptacion de DFlash 2 frente a la cabeza MTP nativa del modelo principal en un mismo hardware.
- Integracion en pipelines de generacion por lotes sensibles a latencia: al no alterar la distribucion de salida del modelo principal, puede usarse en tareas de resumen o extraccion donde se exige fidelidad al modelo base y solo se busca reducir el tiempo por token.
- Prototipado de aplicaciones de agentes locales: el drafter acelera las fases de generacion de texto del bucle del agente sin cambiar el comportamiento del modelo principal que decide las llamadas a herramientas.
- Investigacion sobre drafters de bloque: permite reproducir los experimentos del paper arXiv 2602.06036 en MLX y comparar configuraciones de bloque (4, 8 y 15 tokens) y precision (bf16 frente a 8 y 4 bits).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye mediciones de velocidad en un MacBook Air M5 con 24 GB, expertos en SSD, decodificacion greedy y 200 tokens:

| Configuracion | Ronda 1 | Ronda 2 |
|---|---|---|
| Modo plano | 7,1 tok/s | 7,7 tok/s |
| Cabeza MTP de Ornith | 10,0 tok/s | 11,1 tok/s |
| Este drafter | 10,4 tok/s | 12,4 tok/s |

## Requisitos de hardware

- VRAM/unificada estimada: 1,05 GB en bf16 para el drafter, segun la model card; el modelo principal Ornith 1.5 35B-A3B se ejecuta aparte y domina el consumo de memoria.
- GPU recomendadas: Apple Silicon con MLX (probado en MacBook Air M5 con 24 GB). No hay datos para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; el conjunto principal mas drafter se probo en 24 GB de memoria unificada con expertos en disco.
- Opciones de despliegue: mlx_lm.server con la bifurcacion ipsupport-llc/mlx-lm, que anade soporte DFlash (mlx-lm estandar no lo incluye); LLMTray para macOS.
- Latencia y throughput: 10,4-12,4 tok/s con el par completo en el hardware citado; 2,7-3,1 borradores aceptados por forward con bloque fijo de 15 tokens.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-DFlash2-mlx (este) | Draft model DFlash 2 en MLX | 526 M | 4096 | Apache 2.0 | Hugging Face, requiere mlx-lm con DFlash |
| jzinno/Ornith-1.5-35B-A3B-DFlash2 | Draft model DFlash 2 original | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Cabeza MTP nativa de Ornith 1.5 35B-A3B | Decodificacion especulativa integrada | no disponible | no disponible | no disponible | Incluida en el modelo principal |
| ornith-ai/Ornith-1.5-35B-A3B | Modelo principal MoE | 35B totales, A3B activos (segun nombre) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo principal Ornith 1.5 35B-A3B y una version de mlx-lm con soporte DFlash; con mlx-lm estandar no funciona.
- Solo MLX y Apple Silicon: no hay conversion a GGUF, vLLM ni TGI en la informacion disponible.
- Ventana limitada a 4096 tokens en el drafter, muy inferior a la del modelo principal.
- El autor indica que cuantizar el drafter a 8 o 4 bits apenas mejora la velocidad y reduce la tasa de aceptacion, por lo que no hay margen practico de ahorro de memoria.
- Repositorio de terceros con 0 descargas y 0 likes: no hay validacion de la comunidad ni mantenimiento garantizado.
- La model card incluye un descargo de responsabilidad de IPSupport LLC: el modelo se ofrece tal cual, sin garantia, y el usuario debe evaluar su comportamiento y cumplir la licencia original.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas; al heredar la salida del modelo principal, esos riesgos dependen de este.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo principal y de los pesos originales antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Ornith-1.5-35B-A3B-DFlash2-mlx
- Modelo base (pesos originales): https://huggingface.co/jzinno/Ornith-1.5-35B-A3B-DFlash2
- Modelo principal: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Paper DFlash 2: https://arxiv.org/abs/2602.06036
- Bifurcacion de mlx-lm con soporte DFlash: https://github.com/ipsupport-llc/mlx-lm
- LLMTray: https://www.ipsupport.us/llmtray/
- Descarga de LLMTray: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Modelo principal en MLX usado en las mediciones: https://huggingface.co/roman220220/Ornith-1.5-35B-A3B-gptq-mlx-jang-small
