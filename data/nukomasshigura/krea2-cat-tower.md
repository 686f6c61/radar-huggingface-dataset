# nukomasshigura/Krea2-Cat-Tower

## Resumen

Krea2 Cat Tower es un ajuste fino (fine-tune) del modelo de generación de imágenes Krea 2 Raw, desarrollado por el usuario nukomasshigura. Su objetivo declarado es reforzar el estilo anime, partiendo de la base Krea-2-Raw de la organización krea. No se trata de un modelo de lenguaje, sino de un modelo de difusión texto-a-imagen, y como tal debe evaluarse: su función es producir ilustraciones a partir de descripciones en lenguaje natural.

El modelo se distribuye como un repositorio de 93,6 GB en Hugging Face y requiere componentes externos para funcionar: un codificador de texto Qwen3-VL de 4B (en bf16 o fp8 escalado), un VAE de Qwen Image y un Turbo LoRA de rango 64. La inferencia debe realizarse en ComfyUI (v0.27.0 o superior, y v0.28.0 o superior para la variante INT4 ConvRot) o en Forge Neo 2.27 o superior, ya que se necesita soporte para Krea 2 e INT8 ConvRot.

La relevancia de esta ficha es doble: por un lado, documenta un fine-tune comunitario de nicho con pocas descargas (0 en el momento de la consulta) y 7 likes; por otro, sirve para entender el ecosistema técnico de Krea 2, un modelo de imagen que combina un codificador de texto basado en un modelo de lenguaje multimodal (Qwen3-VL 4B) con un VAE de la familia Qwen Image. La licencia es la Krea 2 Community License, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (fine-tune de Krea-2-Raw); detalles internos de la arquitectura no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; el codificador de texto Qwen3-VL 4B tiene su propia ventana, no especificada en la informacion) |
| Tipos de cuantizacion | Pesos en bf16; variante INT8 ConvRot e INT4 ConvRot mencionadas para ComfyUI; codificador de texto en bf16 o fp8 escalado |
| Idiomas soportados | No disponible (prompts en lenguaje natural; la model card esta en ingles) |
| Licencia | Krea 2 Community License (license_name: krea-2-community-license) |
| Formato de pesos | safetensors (repositorio de 93,6 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Krea-2-Raw orientado a estilizar la salida hacia anime. La model card no describe la arquitectura interna del difusor (número de parámetros, tipo de backbone, mecanismo de atención), por lo que esos datos deben considerarse no disponibles. Sí se detalla el pipeline de inferencia: codificador de texto Qwen3-VL 4B, VAE de Qwen Image y un Turbo LoRA de rango 64, lo que indica que Krea 2 usa un text encoder basado en un modelo de lenguaje multimodal de 4B y un VAE heredado de la familia Qwen Image.

En cuanto al entrenamiento, el autor indica que utilizó un dataset de imágenes generadas con el checkpoint CatTower (un modelo NoobAI-XL alojado en Civitai) junto con un dataset de imágenes no generadas por IA. Los prompts de entrenamiento son 100% lenguaje natural, sin etiquetas estilo booru, lo que explica que el modelo responda mejor a descripciones narrativas que a listas de tags. No se especifican el número de pasos, el tamaño del dataset, ni si hubo etapas de RLHF/DPO (poco habituales en difusión); esos datos son no disponibles.

## Capacidades

- Generación de imágenes texto-a-imagen con estilo anime por defecto, salvo que el prompt especifique otro estilo.
- Interpretación de prompts largos y descriptivos en lenguaje natural, sin necesidad de tags tipo booru.
- Composición de escenas complejas: la model card muestra ejemplos con personajes, vestuario detallado, props, iluminación volumétrica y fondos arquitectónicos.
- Control de resolución entre 1024 y 2048 px.
- Inferencia rápida con Turbo LoRA: 8 pasos, CFG 1, samplers euler o er_sde, schedulers simple o normal.
- Soporte de cuantización INT8 ConvRot e INT4 ConvRot en ComfyUI para reducir requisitos de memoria.
- No se documentan capacidades de edición de imagen, inpainting, control por pose o referencia visual; no disponibles.

## Casos de uso

- Ilustración de personajes para proyectos de anime o manga: el modelo está entrenado específicamente para estilizar salida anime, por lo que sirve para generar key visuals y hojas de personaje con descripciones narrativas detalladas.
- Creación de arte conceptual para videojuegos con estética japonesa: la ventana de resolución de 1024-2048 px permite generar assets de fondo y escenarios con iluminación cinematográfica.
- Prototipado rápido de escenas narrativas: con 8 pasos y CFG 1 gracias al Turbo LoRA, se pueden iterar decenas de variaciones en poco tiempo para explorar composiciones antes de encargar arte final.
- Generación de ilustraciones para publicaciones y merchandising: la capacidad de describir vestuario, props y paletas concretas facilita producir imágenes coherentes con una guía de estilo.
- Uso educativo y de investigación sobre fine-tuning de difusores: el modelo documenta su dataset (imágenes de CatTower más imágenes reales) y su enfoque de prompts en lenguaje natural, lo que lo convierte en un caso de estudio reproducible.
- Integración en flujos ComfyUI para pipelines de contenido: al requerir ComfyUI 0.27.0+ o Forge Neo 2.27+, encaja en automatizaciones por nodos para generar lotes de imágenes a partir de plantillas de prompt.
- Exploración de estilos alternativos: aunque el estilo por defecto es anime, el prompt puede forzar otros medios (pintura, cel-shading, etc.), útil para pruebas de dirección artística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 93,6 GB, pero eso incluye los pesos completos; en la práctica, la VRAM necesaria depende de la cuantización elegida (INT8 o INT4 ConvRot) y del codificador de texto (bf16 o fp8 escalado).
- El codificador de texto Qwen3-VL 4B en bf16 requiere varios GB adicionales; la variante fp8 escalado reduce ese consumo.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del pipeline (difusor más text encoder de 4B más VAE), se recomienda hardware de gama alta; no hay confirmación oficial de que quepa en GPU de consumo.
- Opciones de despliegue: ComfyUI v0.27.0 o superior (v0.28.0 o superior para INT4 ConvRot) y Forge Neo 2.27 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La configuración de 8 pasos con CFG 1 sugiere una inferencia relativamente rápida en hardware adecuado, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Base | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krea2 Cat Tower | Krea-2-Raw | Fine-tune anime con prompts en lenguaje natural | Krea 2 Community License | Hugging Face y Civitai |
| Krea-2-Raw | Original de krea | Modelo base texto-a-imagen | Krea 2 Community License | Hugging Face (Comfy-Org/Krea-2) |
| CatTower (NoobAI-XL) | NoobAI-XL | Checkpoint anime usado como fuente del dataset | No disponible en la informacion | Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparación se limita a base, enfoque y licencia.

## Limitaciones y advertencias

- El autor advierte de un artefacto: pueden aparecer gotas de sudor en la cara del personaje aunque no se pidan en el prompt.
- El estilo por defecto es anime; para otros estilos hay que especificarlo explícitamente en el prompt.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir anatomía incorrecta, texto ilegible o detalles incoherentes, especialmente en escenas complejas.
- Sesgos: no documentados, pero al entrenarse con imágenes de CatTower y datos no generados por IA, puede heredar sesgos estéticos y de representación de esas fuentes.
- Licencia Krea 2 Community License: es una licencia "other" con términos propios; es imprescindible revisar el enlace oficial antes de uso comercial.
- Dependencia de componentes externos (text encoder, VAE, Turbo LoRA) y de versiones concretas de ComfyUI o Forge Neo; versiones anteriores no funcionarán.
- Sin datos de benchmarks ni de rendimiento, no es posible garantizar calidad frente a alternativas en producción.
- El repositorio es grande (93,6 GB), lo que complica el almacenamiento y la descarga.
- No hay información sobre idiomas soportados en los prompts ni sobre límites de longitud del texto de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nukomasshigura/Krea2-Cat-Tower
- Página en Civitai: https://civitai.red/models/2805913/krea2-cat-tower
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Repositorio de componentes Comfy-Org/Krea-2: https://huggingface.co/Comfy-Org/Krea-2
- Guía de prompting de Krea 2: https://github.com/krea-ai/krea-2/blob/main/docs/prompting.md
- Licencia Krea 2: https://www.krea.ai/krea-2-licensing
- Checkpoint CatTower en Civitai: https://civitai.red/models/920709/cat-tower-noobai-xl-checkpoint
