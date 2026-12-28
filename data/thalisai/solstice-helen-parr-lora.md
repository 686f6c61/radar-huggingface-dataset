# ThalisAI/solstice-helen-parr-lora

## Resumen

Solstice Helen Parr LoRA es un adaptador de tipo LoRA (Low-Rank Adaptation) para generación de imágenes de texto a imagen, desarrollado por ThalisAI y diseñado específicamente para producir sprites y retratos en pixel art de 32×32 píxeles del personaje Helen Parr (Elastigirl, de la franquicia de Disney y Pixar *Los Increíbles*). El adaptador se monta sobre el modelo base Solstice 62M, un modelo de difusión de 62 millones de parámetros orientado a pixel art, y se distribuye como pesos safetensors en precisión fp32 y bf16.

El modelo resuelve un problema muy concreto: la generación consistente y controlable de un personaje licenciado con múltiples atuendos, vistas y poses a resolución de sprite. Permite controlar proporciones (game o film), orientación, atuendo (seis combinaciones predefinidas) y encuadre mediante prompts en lenguaje natural, manteniendo coherencia entre semillas. Es relevante ahora porque demuestra que un adaptador de rango bajo entrenado con datos sintéticos puede especializar un modelo pequeño de difusión en un personaje concreto, con un coste computacional muy bajo y una deriva mínima sobre prompts no relacionados (0,4 % de incremento de loss en validación).

El adaptador está entrenado a rango y alpha 16, reducido posteriormente a rango 6, con 5.000 pasos completados y una pérdida de validación final de 0,0683. La licencia de los pesos es Apache 2.0, pero el personaje subyacente pertenece a Disney y Pixar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango bajo) sobre modelo de difusión Solstice 62M para texto a imagen |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos disponibles en fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (`helen-parr.safetensors` en fp32; `helen-parr.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas de atención y MLP del modelo base Solstice 62M, un modelo de difusión texto a imagen especializado en pixel art a resolución 32×32. Se entrenó a rango y alpha 16, con AdamW a tasa de aprendizaje 2e-4 (100 pasos de warmup y después constante), tamaño de batch 16, *mirroring* activado y un 50 % de preservación previa (prior preservation) usando sprites ordinarios generados por el modelo base sin el nombre del personaje. Posteriormente, los pesos se redujeron a rango 6 mediante el comando `reduce` del entrenador de la release; según el autor, las hojas generadas con semilla fija coinciden visualmente con el archivo de rango 16.

El entrenamiento completó 5.000 de 5.000 pasos, con una pérdida de validación que descendió de 0,1265 a 0,0683 (mínimo de 0,0655 en el paso 3.750). Sobre 156 sprites mantenidos fuera del entrenamiento y generados por el modelo base sin el nombre del personaje, la pérdida cambió un +0,4 % respecto al base, lo que el autor presenta como medida de deriva (no de parecido). Los datos de entrenamiento fueron sprites sintéticos renderizados con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores de personajes de la comunidad para Krea 2; no se fusionaron ni incluyeron pesos de esos adaptadores en este LoRA. Existe también una versión beta en `d62-1211/` entrenada hasta el paso 750 de 2.000.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles del personaje Helen Parr en cuerpo completo y en retratos.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza más grande, cuerpo más corto) y `film proportions` (figura más alta); sin ninguna de las dos, se generan retratos.
- Control de atuendos: seis combinaciones predefinidas (traje rojo con máscara, traje blanco, top rojo con pantalón negro, vestido de noche granate, vestido de cóctel escarlata y catsuit negro con cinturón dorado y botas rojas).
- Control de vistas y poses: vista frontal, lateral izquierda o derecha, tres cuartos; cuerpo completo de pie, puñetazos laterales, correr y sentarse (según la model card, las poses de puñetazo, carrera y sentado funcionan en ambas semillas).
- Funcionamiento con el muestreador *Regular (normal)* y con *Turbo*; fuerza de LoRA recomendada de inicio: 1.0.
- Activación mediante el nombre del personaje `Helen Parr` al principio del prompt.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingües documentadas.

## Casos de uso

- Generación de hojas de sprites para un juego 2D: el adaptador produce sprites de 32×32 con vistas y poses controlables, lo que permite poblar un *sprite sheet* coherente sin trabajo manual de pixel art para cada fotograma.
- Creación de retratos de personaje para prototipos de videojuegos: los prompts de tipo `head-and-shoulders portrait` generan retratos de tres cuartos con el atuendo indicado, útiles para diálogos y pantallas de selección.
- Exploración de variantes de vestuario: las seis combinaciones de atuendo permiten iterar rápidamente sobre conceptos estéticos manteniendo la identidad del personaje y la máscara cuando el prompt la menciona.
- Proyectos educativos o de demostración sobre LoRA y difusión: por su tamaño reducido (base de 62M) y su entrenamiento documentado, sirve para ilustrar el impacto de un adaptador en prompts relacionados y no relacionados, con métricas de deriva concretas (+0,4 %).
- Pruebas de integración en ComfyUI: el nodo LoRA de Pixel Art Nodes permite integrar el adaptador en un flujo de trabajo de ComfyUI para generación reproducible con semilla fija.
- Comparación de proporciones estilísticas: alternar `game proportions` y `film proportions` con la misma semilla permite comparar el impacto del estilo de proporciones en el diseño de un personaje para un juego concreto.
- Generación reproducible con semillas fijas: el autor documenta que las semillas 0 y 1 producen resultados consistentes, lo que favorece flujos de trabajo deterministas en producción o evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un adaptador de generación de imágenes y no de un modelo de lenguaje. Las métricas disponibles son de entrenamiento:

| Metrica | Valor |
|---|---|
| Pasos completados | 5.000 de 5.000 |
| Perdida de validacion (inicial → final) | 0,1265 → 0,0683 |
| Perdida de validacion minima | 0,0655 (paso 3.750) |
| Deriva en 156 sprites no vistos sin el nombre | +0,4 % respecto al modelo base |
| Version beta | paso 750 de 2.000 (`d62-1211/`) |

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido y se distribuye en fp32 y bf16; el repositorio ocupa 0,0 GB, por lo que los pesos del adaptador son muy ligeros en memoria.
- El requisito principal lo marca el modelo base Solstice 62M (62 millones de parámetros), no disponible en detalle de VRAM en la información proporcionada.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la documentación disponible.
- No se confirma compatibilidad con GPU de consumo concretas; por el tamaño del modelo base (62M), previsiblemente cabe en GPU de consumo, pero no está documentado.
- Opciones de despliegue documentadas: el nodo LoRA de ComfyUI (Pixel Art Nodes) y el script `generate.py` del repositorio del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Helen Parr LoRA | LoRA sobre difusión 62M | No disponible (adaptador); base 62M | No disponible | Apache 2.0 (pesos) | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M pixel art (modelo base) | Difusión texto a imagen | 62M | No disponible | No disponible | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | No disponible | No disponible | No disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |
| Krea 2 | Modelo de difusión | No disponible | No disponible | No disponible | Herramienta referenciada en la model card |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. El único dato comparativo cuantitativo es la deriva del adaptador sobre el modelo base (+0,4 % de loss en 156 sprites no vistos sin el nombre del personaje).

## Limitaciones y advertencias

- Propiedad intelectual: Helen Parr es un personaje de Disney y Pixar (*Los Increíbles*); el repositorio no está afiliado ni respaldado por Disney ni Pixar, y la licencia Apache 2.0 de los pesos no concede derechos sobre el personaje, el nombre ni la imagen. Es imprescindible revisar las normas aplicables a cada uso, especialmente el comercial.
- Derechos de terceros: los avisos de licencia de Krea 2 y del LoRA de pixel art se aplican por separado a esas herramientas; el entrenamiento se hizo con imágenes sintéticas generadas con esos sistemas y adaptadores de personajes de la comunidad.
- Los sprites的义务 de entrenamiento son sintéticos; no se incluyen fotogramas de juego, imágenes de película ni otras imágenes originales en el repositorio.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de difusión, la fidelidad al personaje depende del prompt y de la semilla.
- Idioma: los ejemplos de la model card están en inglés y no se declaran idiomas soportados; los prompts en otros idiomas no están documentados.
- Resolución fija de 32×32 píxeles: capacidades limitadas a pixel art de baja resolución; no se documenta soporte para otras resoluciones.
- El funcionamiento de las poses, atuendos y la máscara depende de que el prompt mencione explícitamente los elementos (por ejemplo, la máscara aparece cuando el prompt la nombra; el traje blanco sale sin máscara).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- La versión beta (`d62-1211/`) está entrenada solo hasta el paso 750 de 2.000 y debe considerarse menos madura que la versión 1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-helen-parr-lora
- Modelo base Solstice 62M pixel art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=helen-parr
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Licencia del adaptador: https://huggingface.co/ThalisAI/solstice-helen-parr-lora/blob/main/LICENSE
