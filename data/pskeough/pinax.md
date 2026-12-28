# pskeough/Pinax

## Resumen

Pinax es un paquete de archivos reducido y cuantizado derivado de FLUX.2 [klein] 4B de Black Forest Labs, publicado por el usuario pskeough como release independiente y sin respaldo del autor original. Su propósito es facilitar la generación y el repintado de imágenes en ComfyUI con un consumo de disco y memoria notablemente inferior al modelo base: el modelo de imagen pasa de 7,75 GB en bf16 a unos 2,46 GB mediante cuantización int4 en 80 capas, el codificador de texto se sustituye por Qwen3-0.6B más un traductor entrenado específicamente y el decodificador se reemplaza por TAEF2.

El modelo ofrece dos flujos principales: *paint-over* (recibe una imagen y una frase y repinta la imagen) y *prompt-only* (genera una imagen a partir de solo una frase). Además, incluye una página local, `pinax.html`, servida por ComfyUI, con pestañas para dibujar, editar y renderizar vistas de archivos 3D (GLB, glTF, OBJ, FBX, STL, PLY) como fotografía o pintura.

Es relevante ahora por su enfoque pragmático: permite ejecutar edición y generación de imágenes con un modelo de la familia FLUX.2 en hardware más modesto y con un flujo de instalación guiado, a costa de renunciar al codificador de texto original y a parte de la calidad del modelo completo. El repositorio ocupa 3,2 GB y acumula 57 descargas y 0 me gusta en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de imágenes derivado de FLUX.2 [klein] 4B; 80 capas cuantizadas en 4 bits y el resto en bf16; codificador de texto Qwen3-0.6B con traductor adicional; decodificador TAEF2 |
| Parámetros totales | No disponible de forma explícita; el modelo base es FLUX.2 [klein] 4B y el codificador de texto es Qwen3-0.6B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen) |
| Tipos de cuantización | int4 (w4a8) en 80 capas del modelo de imagen; bf16 en el resto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`pinax_painter_w4a8.safetensors`, `pinax_translator.safetensors`, `taef2_decoder.safetensors`, `taef2_encoder.safetensors`, entre otros) |

## Arquitectura y entrenamiento

Pinax no es un modelo entrenado desde cero, sino una reempaquetadura cuantizada de FLUX.2 [klein] 4B. El modelo de imagen original, de 7.751.109.744 bytes en bf16, se ha almacenado en 2.464.249.672 bytes: 80 capas pasan a 4 bits (formato w4a8) y el resto permanece en bf16. Según la model card, el modelo de imagen no se ha entrenado más, solo se ha almacenado con menos bits. El codificador de texto original, Qwen3-4B (8.044.981.992 bytes), se sustituye por Qwen3-0.6B (1.503.300.328 bytes, sin cambios) más un traductor de 748.999.664 bytes que sí se ha entrenado adicionalmente para mapear las representaciones del codificador pequeño al espacio del original.

El decodificador completo (VAE) se reemplaza por TAEF2 (5.360.500 bytes), un decodificador pequeño; el VAE completo de FLUX.2-klein-4B solo se usa para leer la imagen de entrada en el modo *paint-over*. El proceso de generación se divide en dos fases: primero se dibuja a media resolución y después se aplica un escalado 2x en el espacio latente con `flow_upscaler.safetensors` y un paso final a resolución completa. El repositorio indica que los archivos se han preparado y usado con ComfyUI 0.37.0, comfy-kitchen 0.2.35 y PyTorch 2.14.0 (CUDA 13.0); las versiones anteriores de ComfyUI pueden no leer el formato de 4 bits.

## Capacidades

- Generación de imagen a partir de texto (*prompt-only*).
- Edición y repintado de imagen a partir de una imagen y una frase (*paint-over*), con estilo configurable (por ejemplo, fotografía u óleo).
- Renderizado de vistas 3D: lee GLB, glTF, OBJ, FBX, STL y PLY, permite rotar la escena y ajustar la luz, y renderiza sobre esa vista como fotografía o pintura.
- Flujo de dos rutas: normal (3 pasos a media resolución y 1 paso a resolución completa) y rápida (2 pasos a media resolución y 1 paso final), con reducción adicional de la imagen de entrada en *paint-over*.
- Página local integrada en ComfyUI (`/pinax`) con tres pestañas: Draw, Edit y 3D to picture.
- Compatibilidad con otros modelos de imagen: la página permite añadir un flujo propio de ComfyUI y detectar prompt, imagen, tamaño y semilla.
- Flujos de trabajo listos para usar (`pinax_paint_over.json`, `pinax_prompt_only.json`) y versiones de API para scripts (`normal_*_api.json`, `fast_*_api.json`).
- Instalación guiada con descarga automática de los 5,1 GB de archivos y verificación de integridad (sha256 en `FILES.md`).

## Casos de uso

- **Edición de imágenes por lotes en ComfyUI:** aplicar cambios controlados (día a noche, cambios de estilo) sobre un conjunto de imágenes usando el flujo *paint-over* y los archivos `_api.json` lanzados desde un script contra el endpoint `/prompt`.
- **Previsualización de escenas 3D:** importar un modelo GLB u OBJ, orientarlo y ajustar la luz en la pestaña 3D to picture para obtener una imagen fotorrealista o pictórica sin motor de render externo.
- **Prototipado de conceptos visuales:** generar imágenes a partir de descripciones textuales con la ruta rápida (2 pasos a media resolución) para explorar ideas antes de producir con un modelo mayor.
- **Repintado artístico de capturas o renders:** convertir renders planos o capturas de programas 3D en óleos o fotografías, como muestran los ejemplos de la model card con una calle y una carretera desértica.
- **Automatización de pipelines de diseño:** integrar la generación en flujos de CI o scripts de producción de contenido gráfico mediante los cuatro flujos de API, aprovechando el bajo peso del paquete (3,2 GB) frente al modelo original.
- **Demostraciones y entornos con poco almacenamiento:** desplegar un modelo estilo FLUX.2 en equipos con GPU de gama media o con 4 bits compatibles, donde el modelo completo en bf16 (~7,75 GB) no cabría con holgura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo de imagen cuantizado ocupa 2,46 GB en disco (w4a8), más el codificador Qwen3-0.6B (~1,5 GB en bf16), el traductor (~749 MB), TAEF2 (~5,4 MB) y, en *paint-over*, el VAE completo. El total descargado por la página de instalación es de 5,1 GB.
- GPU recomendadas: no disponible. El entorno de referencia es PyTorch 2.14.0 con CUDA 13.0 y ComfyUI 0.37.0.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el diseño cuantizado en 4 bits apunta a reducir requisitos, pero la model card no da cifras de VRAM ni modelos de GPU concretos.
- Opciones de despliegue: ComfyUI (versión de referencia 0.37.0, con comfy-kitchen 0.2.35); los nodos de Pinax no requieren paquetes Python adicionales. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imágenes).
- Latencia y rendimiento: no disponibles. La ruta rápida reduce pasos a 2 a media resolución más 1 a resolución completa, y la ruta normal usa 3 más 1; en *paint-over* la entrada se reduce a 0,25 Mpx (normal) o 0,125 Mpx (rápida).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinax | Base FLUX.2 [klein] 4B cuantizado; codificador Qwen3-0.6B | No aplica (imagen) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 57 descargas |
| FLUX.2 [klein] 4B (base) | 4B (según nombre) | No aplica | Datos no disponibles en esta ficha | No disponible | Black Forest Labs / Hugging Face |
| Qwen3-4B (codificador original) | 4B | No disponible | No disponible | No disponible | Hugging Face |
| TensorForger/FlowUpscaler | No aplica (escalador latente) | No aplica | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar benchmarks ni requisitos de VRAM con alternativas de la misma categoría.

## Limitaciones y advertencias

- Release independiente no afiliada, patrocinada ni respaldada por Black Forest Labs; el nombre FLUX.2 solo se usa como referencia al modelo base.
- El codificador de texto original (Qwen3-4B) se sustituye por Qwen3-0.6B más un traductor entrenado adicional; es previsible una pérdida de fidelidad en prompts complejos, aunque la model card no cuantifica el impacto.
- El decodificador es TAEF2 en lugar del VAE completo, lo que afecta a la calidad de salida.
- La cuantización int4 de 80 capas puede introducir degradación respecto al modelo en bf16; no se publican medidas de calidad.
- Requiere versiones recientes de ComfyUI: puede fallar en versiones anteriores a la 0.37.0 (la versión mínima exacta no se conoce).
- La página de instalación descarga 5,1 GB adicionales desde el repositorio y fuentes externas (Qwen, FlowUpscaler, FLUX.2-klein-4B); hay que verificar los sha256 de `FILES.md`.
- Uso comercial permitido por la licencia Apache 2.0 del repositorio, pero deben revisarse las licencias de los componentes externos descargados (Qwen3-0.6B, FlowUpscaler, FLUX.2-klein-4B) para confirmar compatibilidad.
- No se indican idiomas soportados ni sesgos conocidos; el modelo de imagen depende del prompt, por lo que existe riesgo de alucinación visual en escenas complejas.
- La model card menciona que la instalación puede delegarse a un agente de IA mediante `AGENTS.md`; conviene revisar el contenido antes de ejecutarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pskeough/Pinax
- Vídeo de demostración: https://youtu.be/01JD0IiiLIc
- Descarga de ComfyUI: https://www.comfy.org/download
- Nodos de Pinax: https://huggingface.co/pskeough/Pinax/resolve/main/pinax_nodes.zip?download=true
- Página local: https://huggingface.co/pskeough/Pinax/resolve/main/pinax.html?download=true
- Flujo paint-over: https://huggingface.co/pskeough/Pinax/resolve/main/workflows/pinax_paint_over.json?download=true
- Flujo prompt-only: https://huggingface.co/pskeough/Pinax/resolve/main/workflows/pinax_prompt_only.json?download=true
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- FlowUpscaler: https://huggingface.co/TensorForger/FlowUpscaler
- Modelo base FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
