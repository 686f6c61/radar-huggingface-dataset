# voyager-so/TRELLIS.2-Turbo

## Resumen

TRELLIS.2 Turbo es una variante destilada de Microsoft TRELLIS.2-4B publicada por voyager-so, orientada a generación imagen-a-3D con texturas (pipeline `image-to-3d`) en ComfyUI y en la librería `trellis2`. Mantiene la arquitectura, los VAE y el codificador de imagen del modelo original, pero sustituye los módulos de forma a 512 y 1024 píxeles por versiones destiladas a 4 pasos sin CFG, lo que reduce el número de llamadas de muestreo en los flujos de mayor coste.

El repo pesa 31,8 GB e incluye dos safetensors en formato single-file para ComfyUI (`bf16` de 10,3 GB e `int8_convrot` de 5,3 GB), además de la disposición original de TRELLIS.2 (`pipeline.json` + `ckpts/`, 16,2 GB) y flujos de trabajo JSON. El resultado se exporta como GLB con malla y texturas (hasta 2048² en las pruebas del autor).

Su relevancia está en el coste de inferencia: el autor reporta aceleraciones de 3,10× a 4,55× frente a TRELLIS.2 original en ComfyUI con el nodo de exportación rápido, midiéndose 7,95 s en H100 a 512 y 10,37 s a 1024, con una malla objetivo de ~700.000 triángulos. La licencia es MIT, lo que facilita uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flujos de difusión de TRELLIS.2 (flujo de estructura dispersa, flujo de forma 512/1024 y flujos de textura 512/1024) con VAE y codificador de imagen; no disponible el detalle interno completo |
| Parámetros totales | No disponible de forma explícita; el modelo base es microsoft/TRELLIS.2-4B (4B nominales) |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No aplica / no disponible (modelo de imagen a 3D, no de texto) |
| Tipos de cuantización | bf16 e int8 (esquema `convrot`) |
| Idiomas soportados | en (etiqueta de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (single-file para ComfyUI), más `ckpts/` en layout original de TRELLIS.2 |

## Arquitectura y entrenamiento

El modelo parte de microsoft/TRELLIS.2-4B y conserva sin cambios el flujo de estructura dispersa (12 pasos, CFG 7.5), los flujos de textura 512 y 1024 (12 pasos, CFG 1), los VAE, los decodificadores y el codificador de imagen. Los cambios se concentran en la generación de forma: el flujo de forma 512 se destila a 4 pasos sin CFG y el flujo de forma 1024 incorpora el LoRA de 4 pasos SMD-TRELLIS.2 de Zhang et al., fusionado en los pesos. El resultado es un reemplazo directo de pesos (mismo conjunto de claves, formas y dtypes que los ficheros de Comfy-Org), según el `rc2_build_check.json` incluido.

No se indica en la información disponible el volumen de tokens, la composición del dataset ni si hubo RLHF o DPO, dado que el entrenamiento es de destilación sobre el modelo base. El autor declara que las métricas de forma en cinco evaluaciones GSO y un arnés de 60 ítems quedan dentro del intervalo de confianza del 95 % del original, con variedad de semillas dentro del 1 % y 0 de 1.244 muestras vacías. Para ComfyUI, los VAE y el codificador de imagen se toman de Comfy-Org/TRELLIS.2 (`trellis_2_shape_vae_bf16`, `trellis_2_texture_vae_bf16`, `dino_v3_vit_l`).

## Capacidades

- Generación de malla 3D texturizada (GLB) a partir de una única imagen.
- Escalado de forma en dos etapas (512 y 1024) con 4 pasos por etapa y CFG 1,0.
- Generación por lotes de variaciones: el nodo de variaciones produce N previsualizaciones sin textura a 512 en un solo batch (el autor cita 10 variaciones de una misma imagen).
- Exportación rápida a GLB mediante `VoyagerFastExport` del paquete de nodos de Voyager.
- Funcionamiento con nodos nativos de TRELLIS.2 en ComfyUI 0.45.5 o superior, sin nodos personalizados.
- Carga con `from_pretrained` en la librería `trellis2` usando la disposición original del modelo.
- Acceso gestionado vía web, MCP (`trellis-turbo`) y API HTTP de Voyager.
- No soporta tool calling, agentes ni razonamiento multi-paso textual; no es un modelo de lenguaje.

## Casos de uso

- Prototipado rápido de assets 3D para videojuegos: una imagen de concepto se convierte en GLB texturizado en segundos, lo que permite iterar variantes de silueta y detalle antes de retopologías manuales.
- Catálogos de comercio electrónico en 3D: generar modelos giratorios de productos a partir de fotos, usando la ventana reducida de pasos para servir varias peticiones por GPU en picos de tráfico.
- Escenas de AR y visión por ordenador sintética: crear objetos texturizados con mallas de ~700.000 triángulos controladas para pipelines de render o aumentación de datos.
- Flujos de trabajo en ComfyUI para artistas técnicos: integración con nodos nativos y con el paquete de Voyager para lotes de variaciones (10 a 512 sin textura) y selección posterior.
- Integración en asistentes mediante Voyager MCP: desde Claude o Cursor se puede solicitar un modelo 3D y recibir el GLB en la conversación, útil para diseño asistido en herramientas de desarrollo.
- Servicio de API bajo demanda: la ruta HTTP `model: "trellis-turbo"` devuelve GLB de aproximadamente 10.000 triángulos con texturas 2048² en un tiempo mediano de 7,2 s (rango 4,3–16,8 s en H100 caliente) según las pruebas del autor.
- Refinado de mallas a partir de una imagen y ajuste fino posterior en Blender: la exportación GLB de 10k triángulos sirve de base rápida para decimación y corrección de texturas en Cycles.

## Benchmarks y rendimiento

El autor publica comparativas de tiempo en ComfyUI (mediana de nueve ejecuciones en caliente por flujo, malla objetivo de 700.000 triángulos y texturas 2048²):

| GPU | Resolución | Original (s) | Turbo (s) | Aceleración | Triángulos original | Triángulos Turbo |
|---|---:|---:|---:|---:|---:|---:|
| H100 | 512 | 34,09 | 7,95 | 4,29× | 699.476 | 700.000 |
| H100 | 1024 | 47,20 | 10,37 | 4,55× | 699.418 | 699.998 |
| L40S | 512 | 33,03 | 8,93 | 3,70× | 699.286 | 700.000 |
| L40S | 1024 | 48,02 | 15,46 | 3,10× | 699.172 | 699.998 |

Rendimiento de la ruta hospedada de Voyager (cascada 512, GLB de ~10k triángulos, texturas 2048², H100 caliente): 4,3–16,8 s, mediana 7,2 s. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible, por no tratarse de un modelo de lenguaje. El autor indica además que las métricas GSO y su arnés de 60 ítems quedan dentro del intervalo de confianza del 95 % del original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero bf16 single-file ocupa 10,3 GB y el int8 5,3 GB, a lo que hay que sumar los VAE y el codificador de imagen (`dino_v3_vit_l`) y las activaciones durante el muestreo.
- GPU usadas en las pruebas del autor: H100 y L40S, con tiempos de 7,95–15,46 s por GLB a 512/1024 según el caso.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el autor advierte de la necesidad de extensiones CUDA y ofrece una ruta gestionada para evitar la instalación.
- Opciones de despliegue: ComfyUI 0.45.5 o superior (nodos nativos TRELLIS.2), paquete `comfyui-voyager-trellis` para variaciones, refinado y exportación rápida, y la librería `trellis2` con `pipeline.json` + `ckpts/`. vLLM, llama.cpp y Ollama no aplican.
- Latencia y throughput: ruta hospedada con mediana de 7,2 s y rango 4,3–16,8 s (H100 caliente); la primera petición tras un periodo de inactividad puede tardar varios minutos mientras arranca la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voyager-so/TRELLIS.2-Turbo | Base 4B (detalle no disponible) | No aplica | 4 pasos en forma 512/1024; 4,29×–4,55× en H100 y 3,10×–3,70× en L40S | MIT | Hugging Face, ComfyUI, Voyager web/MCP/API |
| microsoft/TRELLIS.2-4B | 4B nominales | No aplica | Referencia; 12 pasos en los flujos de forma | MIT | Hugging Face |
| zjwfufu/SMD-TRELLIS.2 | LoRA de 4 pasos sobre TRELLIS.2 | No aplica | Destila solo el flujo de forma 1024 | No disponible | Hugging Face |
| Comfy-Org/TRELLIS.2 | Pesos en formato ComfyUI | No aplica | Conversión de referencia para ComfyUI | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo específico de imagen a 3D: no genera texto ni razonamiento y su etiqueta de idioma es únicamente `en`.
- La ganancia de velocidad depende del flujo de trabajo: los ajustes de muestreo viven en el workflow y no en los pesos; usar los pesos con la plantilla original mantiene los recuentos de pasos originales.
- En ComfyUI, la exportación GLB nativa domina el tiempo total: cambiar solo los pesos no aporta aceleración por activo sin el nodo `VoyagerFastExport`.
- Calidad evaluada únicamente por el autor mediante métricas GSO y un arnés propio de 60 ítems; no hay evaluación independiente en la información disponible.
- Requiere extensiones CUDA para la ejecución local; la ruta hospedada añade dependencia de un servicio de terceros y créditos por borrador.
- El primer uso tras inactividad en la ruta hospedada puede tardar minutos en arrancar GPU.
- Los flujos de estructura dispersa y de textura no se destilaron, por lo que siguen costando 12 pasos cada uno.
- Partes de los datos de benchmark son medianas de nueve ejecuciones del autor con configuraciones concretas (resolución, malla objetivo, texturas) y no son extrapolables a otros ajustes.
- Licencia MIT para los pesos; los VAE y el codificador de imagen provienen de Comfy-Org/TRELLIS.2 y su licencia debe verificarse por separado. No hay afiliación ni respaldo de Microsoft.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voyager-so/TRELLIS.2-Turbo
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- LoRA de forma 1024: https://huggingface.co/zjwfufu/SMD-TRELLIS.2
- VAE y codificador de imagen: https://huggingface.co/Comfy-Org/TRELLIS.2
- Paquete de nodos para ComfyUI: https://github.com/voyager-so/comfyui-voyager-trellis
- Servicio hospedado: https://voyager.so
- Artículo referenciado: arXiv:2610.18472
