# xingguangcuican6666/MeowNawaNya-v2.1

## Resumen

MeowNawaNya-v2.1 es un paquete de inferencia de texto-a-imagen en formato GGUF, derivado de z_image_turbo (arquitectura Z-Image DiT, Diffusion Transformer) y ajustado para generar ilustraciones de estilo novela ligera japonesa. Lo publica el usuario xingguangcuican6666 en Hugging Face bajo licencia Apache 2.0, con 1081 descargas y unos 10,5 GB de repositorio.

El modelo fusiona de forma "sin pérdida" los pesos de estilo en el modelo base BF16 antes de cuantizar a Q5_0, de modo que no requiere cargar LoRA ni usar palabras de activación en tiempo de inferencia. El paquete incluye el DiT cuantizado (unos 4,23 GiB), un codificador de texto Qwen3-4B-Instruct-2507 en Q4_K_M (unos 2,5 GB), el VAE en safetensors (unos 335 MB) y un script `run.sh` pensado para `stable-diffusion.cpp` (`sd-cli`).

Su relevancia práctica está en que permite ejecutar un pipeline completo de generación de imágenes con estética 2D japonesa en GPUs de 8 GB de VRAM, con soporte de texto en chino e inglés, y con pasos de muestreo reducidos (8 pasos, CFG 1.0, sampler euler).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Z-Image DiT (Diffusion Transformer) derivado de z_image_turbo, con codificador de texto Qwen3-4B-Instruct-2507 y VAE ae.safetensors |
| Parametros totales | 6.154.908.736 (metadatos del Hub, peso completo del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (DiT, ~4,23 GiB) y Q4_K_M (codificador de texto, ~2,5 GB); VAE en safetensors sin cuantizar (~335 MB) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (DiT y text encoder) y safetensors (VAE) |

## Arquitectura y entrenamiento

El modelo se basa en Z-Image DiT, un transformer de difusion para generacion de imagenes, afinado sobre `z_image_turbo` y fusionado con pesos de estilo en BF16 antes de la cuantizacion a Q5_0. El codificador de texto es Qwen3-4B-Instruct-2507 cuantizado en Q4_K_M, lo que habilita prompts en lenguaje natural en chino e ingles y la generacion de texto dentro de la imagen. El VAE se distribuye como `ae.safetensors` sin cuantizar.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO o tecnicas de ajuste por preferencias. La innovacion tecnica declarada es la fusion de estilo en el modelo base para evitar LoRA en tiempo de inferencia y reducir la latencia, junto con un esquema de refinamiento en dos pasadas (8 pasos iniciales con `euler` y CFG 1.0, mas una segunda pasada de 10 pasos con fuerza configurable). El script `run.sh` incorpora `--offload-to-cpu`, `--flash-attn on`, `--vae-tiling` y calculo dinamico del factor de reescalado de la segunda pasada segun la VRAM disponible.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con estetica 2D de novela ligera japonesa: bajo contraste, tonos pastel, sombras aclaradas con niebla azul-gris y linework fino.
- Supresion del aspecto 2.5D/3D del modelo base: reduce reflejos especulares duros y renderizado volumetrico.
- Generacion de texto en la imagen en chino e ingles, apoyada en el codificador Qwen3.
- Escenas sin personajes: evita artefactos de personajes residuales cuando el prompt describe solo paisaje.
- Sin palabras de activacion ni LoRA en tiempo de ejecucion.
- Refinamiento en dos pasadas con fuerza configurable (`-s`), pasos y reescalado ajustables.
- Modo imagen-a-imagen parcial: `--init-img` permite saltar la primera pasada e ir directamente al refinamiento.
- Resoluciones configurables (por defecto 896x1152; ejemplo horizontal 1344x768).
- No dispone de tool calling, capacidades de agente, vision de entrada, audio ni modo de razonamiento textual: es un modelo exclusivamente de difusion de imagenes.

## Casos de uso

- Ilustracion editorial para novelas ligeras y web novels: generacion de portadas e ilustraciones intercaladas con estetica 2D consistente, sin necesidad de gestionar LoRA ni palabras de activacion, lo que simplifica el pipeline editorial.
- Creacion de fondos y escenas sin personajes: prompts de paisaje (por ejemplo, calles de santuario tras la lluvia) que el modelo mantiene libres de artefactos de personajes, utiles para fondos de visual novels o paginas de capitulo.
- Prototipado rapido de conceptos visuales: con 8 pasos y CFG 1.0 la generacion es rapida, adecuada para explorar variaciones de composicion con semillas fijas antes de una pasada de refinamiento.
- Generacion de carteles y banners con texto en chino o ingles: el codificador Qwen3 permite renderizar texto en la imagen, util para bocetos de portadas con titulo.
- Despliegue en estaciones de trabajo modestas: con 8 GB de VRAM y las opciones de offload, tiling de VAE y flash attention, se puede ejecutar localmente en portatiles con GPU (el autor cita una RTX 5060 Laptop de 8 GB) para flujos de trabajo sin conexion.
- Refinamiento de imagenes existentes: el parametro `--init-img` permite usar una imagen base y aplicar solo la segunda pasada con una fuerza controlada, util para reestilizar bocetos propios hacia la estetica del modelo.
- Generacion por lotes en pipelines de contenido: al ser un unico GGUF sin LoRA, se integra de forma sencilla en scripts de `sd-cli` para producir variantes con semillas y resoluciones distintas de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo suma aproximadamente 4,23 GiB (DiT Q5_0) + 2,5 GB (text encoder Q4_K_M) + 335 MB (VAE), es decir, del orden de 7 GB solo en pesos; con activaciones y buffers de inferencia, el autor indica que 8 GB de VRAM son suficientes usando `--offload-to-cpu`, `--flash-attn on` y `--vae-tiling`.
- GPU recomendadas: el autor cita como caso valido una RTX 5060 Laptop de 8 GB; no se han publicado recomendaciones para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o mas con las opciones de offload y tiling activadas.
- Opciones de despliegue: `stable-diffusion.cpp` (`sd-cli`), con el script `run.sh` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion de este tipo).
- Latencia y throughput: no disponibles. El modelo declara 8 pasos en la primera pasada y 10 en la de refinamiento, con CFG 1.0 y sampler `euler`, pero no se publican tiempos medidos.
- El factor de reescalado de la segunda pasada se calcula automaticamente segun la VRAM disponible, con un maximo de 1,25, y se reserva un 7 % de VRAM por defecto.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables (por ejemplo, otros modelos de difusion cuantizados en GGUF para `stable-diffusion.cpp`). La comparativa se limita a los datos estructurales disponibles de este paquete:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeowNawaNya-v2.1 | 6.154.908.736 (peso completo del repo) | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF + safetensors en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos; al estar especializado en ilustracion de estilo novela ligera japonesa, su distribucion de estilos y personajes esta sesgada hacia esa estetica y puede no cubrir otros dominios visuales.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, texto ilegible o artefactos en prompts complejos; el autor recomienda no incluir prompts negativos en el prompt positivo con CFG 1.0, ya que puede introducir conceptos no deseados.
- Limitaciones de idioma: solo se declaran chino e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes derivados (z_image_turbo, Qwen3-4B-Instruct-2507 y el VAE), cuyas licencias no se detallan en la informacion disponible.
- Caveats para produccion: el modelo depende de una compilacion de `stable-diffusion.cpp` (`sd-cli`) y de un script de shell (`run.sh`); no se publican benchmarks, tiempos de inferencia ni evaluaciones de calidad objetivas. La cuantizacion Q5_0 del DiT y Q4_K_M del codificador de texto implica una perdida de precision frente al modelo base BF16, cuyo impacto en calidad no esta cuantificado.
- El repositorio tiene 0 likes y 1081 descargas, con fechas de creacion y actualizacion en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/xingguangcuican6666/MeowNawaNya-v2.1
- stable-diffusion.cpp (repositorio de `sd-cli`): https://github.com/leejet/stable-diffusion.cpp
- Imagenes de ejemplo en la model card: https://cdn-uploads.huggingface.co/production/uploads/6928670eeafe4661fea1e1b5/VYd1ouMJp1Q05gQ5rPiZt.png , https://cdn-uploads.huggingface.co/production/uploads/6928670eeafe4661fea1e1b5/PvdMDo9SM1-1cI59ZYdsd.png , https://cdn-uploads.huggingface.co/production/uploads/6928670eeafe4661fea1e1b5/U4D9kRqXQBeKLV0dDbFI9.png
