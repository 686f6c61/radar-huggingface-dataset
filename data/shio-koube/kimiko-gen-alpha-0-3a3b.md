# Shio-Koube/Kimiko-gen-alpha-0.3A3B

## Resumen

Kimiko-gen-alpha-0.3A3B es un checkpoint alfa temprano de un modelo de generacion de imagenes texto-a-imagen (text-to-image) desarrollado por Shio-Koube. Se trata de un modelo de difusion con flow matching y arquitectura LatentMoE-HDM (Mixture of Experts aplicado sobre un backbone DiT), con 2,90 mil millones de parametros totales y 348,8 millones de parametros activos por token, lo que reduce de forma notable el coste computacional por paso de inferencia.

El modelo esta especializado en ilustracion de estilo anime y se distribuye en resolucion 512x512. Ha sido preentrenado durante 188.570 pasos (aproximadamente 281 millones de imagenes) a 256 px sobre Danbooru2026 y ajustado posteriormente durante 970 pasos a 512 px sobre el dataset Shio-Koube/Anima-gen. Es relevante ahora porque combina una arquitectura MoE dispersa con un VAE congelado de FLUX.2-dev y un codificador de texto congelado Qwen3-0.6B, lo que permite un modelo de ~2,9B con solo ~349M de parametros activos y licencia Apache 2.0.

Al tratarse de un checkpoint alfa con 0 descargas y 0 likes en el momento de la consulta, debe considerarse experimental y no apto para produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE-HDM (24 bloques LatentMoE DiT, `d=1024`, dim de experto latente `l=512`, 128 expertos enrutados con `top_k=8` + 1 experto compartido de ancho completo, AdaLN-Single, 2D Axial RoPE, QK-RMSNorm aprendible) |
| Parametros totales | 2.896.870.528 (~2,90B) |
| Parametros activos | 348,8M |
| Longitud de contexto | No aplica (modelo de difusion texto-a-imagen); no disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/FP8/INT8) |
| Idiomas soportados | No disponible (prompts en ingles, etiquetas tipo Danbooru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 5,9 GB) |

## Arquitectura y entrenamiento

El backbone consta de 24 bloques LatentMoE DiT con dimension de modelo `d=1024` y dimension de experto latente `l=512`. Cada bloque enruta entre 128 expertos con `top_k=8` mas un experto compartido de ancho completo, usando AdaLN-Single para el condicionamiento, 2D Axial RoPE para la codificacion posicional y QK-RMSNorm aprendible. El VAE es el de `black-forest-labs/FLUX.2-dev`, congelado, con 32 canales que se patchifican de 2x2 a 128 canales y se normalizan con BatchNorm. El codificador de texto es `Qwen/Qwen3-0.6B`, tambien congelado, y se concatenan las capas ocultas 10, 19 y 28 hasta obtener una representacion de 3072 dimensiones.

El entrenamiento usa prediccion `v` con flow matching. Se aplica TREAD con `rate=0.5` en los bloques 2 a 22, Logit-Space Quantile Balancing para el enrutamiento de expertos y optimizacion con ZeRO-1 apilado combinando NorMuon y AdamW. El preentrenamiento se realizo durante 188.570 pasos (~281M imagenes) a 256 px sobre Danbooru2026, y el ajuste fino a 512 px se hizo durante 970 pasos con `loss=0.4629` sobre Shio-Koube/Anima-gen.

## Capacidades

- Generacion de imagenes texto-a-imagen en resolucion 512x512 con estilo anime.
- Condicionamiento por prompt textual en ingles con etiquetas estilo Danbooru (por ejemplo, `masterpiece`, `best quality`, `1girl`, `solo`, nombres de personajes y series).
- Parametros de muestreo configurables: numero de pasos (ejemplo documentado con 28 pasos Euler), `cfg` (ejemplo 4.0) y `shift` (ejemplo 3.0).
- Arquitectura MoE dispersa que activa solo ~349M de parametros por paso, reduciendo el coste de inferencia frente a un modelo denso de 2,9B.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio; es un modelo puramente generativo de imagenes.
- No se documenta soporte multilingue explicito; los ejemplos de prompt estan en ingles.

## Casos de uso

- Generacion de ilustraciones de personajes anime: el modelo acepta prompts con etiquetas Danbooru (nombre de personaje, serie, atributos como `silver hair`, `blue eyes`, `white dress`) y produce imagenes 512x512 coherentes con ese vocabulario, lo que lo hace adecuado para prototipado rapido de arte conceptual.
- Creacion de datasets sinteticos de anime: al estar entrenado sobre Danbooru2026 y Anima-gen, puede generar variaciones controladas de personajes y escenas para aumentar datasets de entrenamiento de otros modelos.
- Exploracion de arquitecturas MoE en difusion: su combinacion de LatentMoE, TREAD y Logit-Space Quantile Balancing lo convierte en un caso de estudio practico para investigadores que evaluan enrutamiento disperso en modelos generativos.
- Prototipado de pipelines texto-a-imagen con licencia permisiva: la licencia Apache 2.0 permite integrar el modelo en pruebas internas y productos comerciales sin las restricciones de licencias no comerciales habituales en modelos de anime.
- Generacion de assets para juegos indie o proyectos personales: a 512x512 y con ~349M de parametros activos, el coste de inferencia es bajo para generar bocetos y sprites de referencia.
- Evaluacion comparativa de checkpoints alfa: util para medir la calidad de un checkpoint temprano frente a modelos consolidados antes de decidir si se adopta la familia Kimiko-gen en un flujo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de ajuste fino (`loss=0.4629` tras 970 pasos a 512 px) y muestra 128 generaciones no seleccionadas a partir de prompts de Anima-gen, sin metricas cuantitativas como FID, CLIP score o evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 5,9 GB en safetensors, por lo que en precision nativa (probablemente BF16/FP16 para los 2,9B de parametros) se requiere aproximadamente 6 GB solo para pesos, mas el VAE de FLUX.2-dev, el codificador Qwen3-0.6B y los estados intermedios de difusion; en la practica se espera un rango de 8-12 GB de VRAM en BF16, aunque no esta confirmado por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de consumo de gama alta (RTX 3090/4090 con 24 GB) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: previsiblemente si en GPUs con 12 GB o mas, aunque no hay confirmacion oficial.
- Opciones de despliegue: el autor proporciona un script `infer.py` independiente que descarga `model.safetensors` y los archivos de definicion del modelo desde el Hub, usando `torch`, `diffusers`, `transformers`, `safetensors`, `huggingface_hub` y `pillow`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas oficiales en la informacion proporcionada. Como referencia estructural, el modelo comparte VAE con FLUX.2-dev y codificador de texto con Qwen3-0.6B, pero no se han publicado comparaciones de rendimiento frente a otros modelos texto-a-imagen de estilo anime.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimiko-gen-alpha-0.3A3B | 2,90B totales / 348,8M activos | No aplica | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint alfa experimental: 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni garantia de estabilidad.
- Resolucion limitada a 512x512 en este checkpoint; no se documenta soporte para resoluciones mayores.
- Entrenado sobre Danbooru2026 y Anima-gen, por lo que hereda los sesgos y la distribucion de ese dataset (predominio de estilo anime, posibles sesgos de representacion y contenido sensible).
- Riesgo de alucinacion visual y de artefactos propios de un modelo de difusion con ajuste fino corto (970 pasos a 512 px).
- Prompts documentados en ingles con etiquetas Danbooru; no se documenta soporte multilingue ni calidad garantizada en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el VAE de FLUX.2-dev y el codificador Qwen3-0.6B tienen sus propias licencias que deben revisarse antes de uso comercial.
- No se documentan tipos de cuantizacion ni formatos alternativos a safetensors, lo que limita el despliegue en entornos con poca VRAM.
- No apto para produccion sin evaluacion propia de calidad, seguridad y coste.

## Enlaces

- Hugging Face: https://huggingface.co/Shio-Koube/Kimiko-gen-alpha-0.3A3B
- Dataset de ajuste fino: https://huggingface.co/datasets/Shio-Koube/Anima-gen
- VAE de referencia: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Codificador de texto de referencia: https://huggingface.co/Qwen/Qwen3-0.6B
