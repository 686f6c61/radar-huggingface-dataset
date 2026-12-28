# ThalisAI/solstice-cloud-lora

## Resumen
Solstice Cloud Strife LoRA es un adaptador LoRA de bajo rango (rank 6) entrenado sobre el modelo base Solstice 62M, un modelo de difusion de pixel art de 62 millones de parametros desarrollado por ThalisAI. El adaptador introduce un concepto concreto de personaje, Cloud Strife de Final Fantasy VII, en la generacion text-to-image del modelo base, permitiendo solicitar al personaje en distintas poses, proporciones y ropa: uniforme signature, chandal (casual) o atuendo black zip-up, ademas de combinaciones nuevas.

El adaptador se distribuye en safetensors y funciona con las variantes Regular (normal) y Turbo del modelo base release d62-1224. Su relevancia es importante para el ecosistema open source: muestra que un modelo generativo de pixel art ultracompacto (62M parametros, 0.0 GB en el repo, ~1 a 1.4 GB de VRAM con el text encoder Prism 60M) puede adaptarse a conceptos de personaje con un LoRA de pocos cientos de parametros efectivos, manteniendose en una licencia Apache 2.0 y siendo ejecutable en hardware de consumo.

La version actual es la d62-1224 (2026-12-27), compatible con d62-1224 (1.0), mientras que la version beta d62-1211 se mantiene en la carpeta `d62-1211/`. Nota: existen referencias externas en la model card a URLs con el identificador `solstice-cloud-strife-lora`, pero la ficha registrada es `solstice-cloud-lora`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base Solstice 62M (difusion text-to-image de pixel art); rango 6 |
| Parametros totales | No disponibles de forma desagregada; modelo base de 62M; LoRA rank 6 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; no hay ventana de contexto textual) |
| Tipos de cuantizacion | fp32 (cloud.safetensors) y bf16 (cloud.bf16.safetensors); el modelo base usa teacher.safetensors en pytorch/d62-1224 |
| Idiomas soportados | No disponibles (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos); el personaje Cloud Strife tiene consideraciones propias (ver Sources and rights) |
| Formato de pesos | safetensors (fp32 y bf16) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1224) |
| Pipeline | text-to-image |
| Compatibilidad | Regular (normal) y Turbo del base Solstice 62M 1.0 |
| Fuerza recomendada | 1.0 (bajar si Turbo exagera el efecto) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 6 entrenado sobre el modelo base Solstice 62M, un modelo de difusion de pixel art con 62 millones de parametros que trabaja a resolucion 32px (la model card indica que `generate.py` antepone automaticamente el prefijo `pixel art, 32px, `). El LoRA se suministra en dos formatos: fp32 (`cloud.safetensors`) y bf16 (`cloud.bf16.safetensors`), con la misma estructura de la release oficial de LoRAs del autor. El entrenamiento se realizo sobre captions estructuradas por tipo de plano y proporciones: cuerpo completo con `game proportions` (cabeza grande y cuerpo corto) o `film proportions` (figura esbelta con cabeza pequena), retratos de cabeza y hombros sin keyword de proporciones, y vistas frontales, tres cuartos, laterales y traseras.

Los datos de entrenamiento corresponden a captions con vocabulario especifico de atuendos (uniforme signature con cuello alto sin mangas azul oscuro, hombrera metalica, cinturon marron, pantalon bombacho y botas marrones; chandal gris con sudadera, vaqueros y zapatillas blancas; atuendo black zip-up con top sin mangas y falda-delantal negra). La model card no detalla el numero de imagenes de entrenamiento ni el proceso de optimizacion, y no se reportan tecnicas como RLHF/DPO (no aplicables a un difusion text-to-image). La innovacion practica reside en la extrema compacidad: el LoRA completo con el base puede ejecutarse en 1.0 a 1.4 GB de VRAM usando el text encoder abierto Prism 60M (T5Gemma2B/60M), evitando el encoder gated por defecto.

## Capacidades
- Generacion text-to-image de sprites pixel art de 32px con el personaje Cloud Strife mediante el prefijo `Cloud Strife` en el prompt.
- Control de proporciones de cuerpo completo: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta, cabeza pequena).
- Soporte de retratos de cabeza y hombros (sin keyword de proporciones, ya que se entrenaron sin ella).
- Generacion de vistas frontales, tres cuartos, laterales y traseras, con variacion de direccion y pose segun la semilla.
- Soporte de atuendos entrenados: uniforme signature, chandal gris casual y atuendo black zip-up, con vocabulario de captions especifico.
- Generalizacion a atuendos no vistos en entrenamiento (la model card cita una chaqueta de chef blanca y pantalon negro como ejemplo).
- Funcionamiento en pipeline de difusion compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con el modo Regular y Turbo del modelo base; no aplica tool calling, function calling, agentes ni capacidades multilingues documentadas.

## Casos de uso
- Generacion de sprites para videojuegos indie: usar el modelo con `Cloud Strife` y `game proportions` para producir hojas de sprites 32px de cuerpo completo en vista frontal y trasera, listas para integrar en motores 2D con consistency de direccion por semilla.
- Creacion de retratos de personaje para dialogos y pantallas de menu: prompts de head-and-shoulders con `film proportions` implicita (sin keyword) y vistas tres cuartos para generar retratos coherentes con el rostro e indumentaria caracteristica.
- Prototipado rapido de concept art pixelado: barajar seeds fijas con `Cloud Strife` y descripciones de atuendos nuevos (chef jacket, uniformes alternativos) para validar variaciones de diseno antes de encargar arte final.
- Demos interactivas en ComfyUI: cargar `cloud.safetensors` en el nodo LoRA de Pixel Art Nodes y construir grafos de difusion con muestreo Regular a fuerza 1.0 para experimentar con poses y direcciones en sesiones de diseno exploratorio.
- Estudios de adaptacion de conceptos en modelos pequenos: reproducir el entrenamiento de LoRA rank 6 sobre un difusion de 62M ejecutable en 1-1.4 GB de VRAM para investigar eficiencia de adaptacion y generalizacion de personajes a atuendos no vistos.
- Generacion de assets para fan art y prototipado de merchandising: producir ilustraciones 32px de cuerpo completo con vistas controladas, utiles como base para stickers, iconos o validacion de concepto con comunidades.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. La model card muestra imagenes cualitativas (showcase de nueve prompts con seeds 0 y 1, fuerza 1.0) pero no valores numericos de FID, CLIP score u otras metricas.

## Requisitos de hardware
- VRAM estimada para inferencia: 1.0 a 1.4 GB con el text encoder abierto Prism 60M (`--text-encoder prism-60m`); mayor si se usa el encoder gated por defecto del release.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; por la baja huella tambien es viable en RTX 3060, RTX 4060 y superiores; el modelo base corre en GPU de gama baja e incluso CPU (no confirmado numéricamente).
- Cabe en GPU consumer: si, con 4 GB o mas de forma holgada; con Prism 60M el margen es amplio.
- Opciones de despliegue: `generate.py` del repo base Solstice 62M; ComfyUI con Pixel Art Nodes; integracion via safetensors en difusion basada en PyTorch. No se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a un difusion de 62M orientado a image generation).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Cloud Strife LoRA (este) | LoRA rank 6 sobre base 62M | no aplica | no disponibles | Apache 2.0 (pesos) | Hugging Face, repo 0.0 GB |
| Solstice 62M (base) | 62M | no aplica | no disponibles | Apache 2.0 (release) | Hugging Face |
| Otros LoRAs Solstice 62M | rank 6 sobre base 62M | no aplica | no disponibles | Apache 2.0 | Hugging Face (listado `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) |
| Modelos SD/SDXL-LoRA comparables | 860M-6.6B (base) | no aplica | ampliamente documentados, no citados aqui | segun base | Hugging Face |

Comparativa limitada a alternativas de la misma familia; no se han proporcionado datos de modelos de pixel art de terceros para contrastar parametros y rendimiento.

## Limitaciones y advertencias
- Alucinacion y variabilidad: las direccion y pose varian por semilla; la model card recomienda fijar la seed y comparar para entender la consistencia, pero no garantiza resultados deterministas.
- Sesgos: no disponibles en la informacion proporcionada; al ser un LoRA de un personaje concreto, las salidas estaran sesgadas hacia los atuendos y planos de entrenamiento.
- Limitaciones de idioma: los prompts y vocabulario de captions estan en ingles; no hay documentacion sobre otros idiomas.
- Restricciones de licencia: los pesos son Apache 2.0, pero el personaje Cloud Strife pertenece a Square Enix y su uso comercial puede estar sujeto a derechos de propiedad intelectual; la model card remite a "Sources and rights" para el personaje.
- Caveats de produccion: el LoRA depende del release concreto del base (d62-1224; los archivos de `d62-1211/` solo funcionan con la beta). En Turbo puede amplificar el efecto y hay que bajar la fuerza por debajo de 1.0. El encoder por defecto es gated; usar Prism 60M para saltarlo.
- Repositorio vacio en descargas y likes (0 en ambos), por lo que no hay senales de adopcion ni validacion comunitaria; el tamano reportado de 0.0 GB sugiere que los ficheros pueden no estar subidos al momento de la consulta.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-cloud-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas (demo): https://thalismind.github.io/solstice-lora-atlas/#lora=cloud
- Embedding Atlas (demo): https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Text encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Pesos LoRA (fp32): https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.safetensors (referencia de la model card)
- Pesos LoRA (bf16): https://huggingface.co/ThalisAI/solstice-cloud-strife-lora/resolve/main/cloud.bf16.safetensors (referencia de la model card)
