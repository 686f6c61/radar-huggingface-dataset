# ThalisAI/solstice-alien-vines-lora

## Resumen

Solstice Alien Vines LoRA es un adaptador de estilo (LoRA) de rango 4 para el modelo generador de imágenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). El adaptador no es un modelo independiente: se carga sobre los pesos de Solstice 62M 1.0 (release d62-1224) y modifica la generación para añadir un motivo concreto de "enredaderas alienígenas y perlas brillantes" alrededor del sujeto representado, con musgo verde azulado en la base, enredaderas violeta oscuro y racimos de perlas pálido azul-blanco.

El activador es la frase `alien vines and glowing pearls` colocada al principio de cualquier caption; sin ella, el resultado se mantiene muy cercano al modelo base. El adaptador pesa 0,63 millones de parámetros en fp32 (0,63M), una fracción mínima de los 62M del modelo base, lo que lo hace trivial de distribuir y de combinar con otras LoRAs del mismo ecosistema.

Es relevante porque muestra un flujo de trabajo de destilación y aumento de datos poco habitual: la LoRA se entrena sobre sprites del propio modelo base redibujados mediante un modelo de imagen externo (Krea 2 con una LoRA de pixel art propia) a partir de un pipeline image-to-image, y se devuelve a resolución nativa de 32×32 píxeles. Todo el material se publica bajo licencia Apache 2.0 y la inferencia puede ejecutarse en 1,0–1,4 GB de VRAM empleando el codificador de texto opcional Solstice Prism 60M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de adaptación de bajo rango (rank 4) sobre el transformador text-to-image Solstice 62M |
| Parámetros totales | 0,63M parámetros (LoRA); el modelo base tiene 62M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`alien-vines.safetensors` en fp32, `alien-vines.bf16.safetensors` en bf16) |
| Pipeline | text-to-image |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1224, versión 1.0) |
| Resolución nativa | 32×32 píxeles |
| Versión | d62-1224 (2026-12-29); existe carpeta `d62-1211/` para la beta |
| Fortalezas recomendadas | 0,5, 0,75 y 1,0 |

## Arquitectura y entrenamiento

El adaptador es una LoRA estándar de rango 4 acoplada sobre Solstice 62M, un modelo de texto a imagen de 62M parámetros especializado en pixel art a 32×32 píxeles, con un codificador de texto por defecto gated y la alternativa opcional Solstice Prism 60M. La LoRA se ha entrenado sobre la release d62-1224 (1.0) en el modelo base Regular (no Turbo), y los archivos no son compatibles con otras versiones de pesos; la variante beta para d62-1211 reside en la subcarpeta `d62-1211/`.

Los datos de entrenamiento del adaptador son sprites generados por el propio Solstice 62M a partir de captions planos; cada sprite se amplía, se redibuja mediante Krea 2 con una LoRA de pixel art propia de ThalisAI (image-to-image con fuerza 0,75) bajo un prompt que combina el caption original y una descripción del motivo vegetal, y se vuelve a leer a 32×32. El par (sprite redibujado, caption plano) se usa para entrenar la LoRA con el activador `alien vines and glowing pearls` antepuesto. El conjunto previo de validación son los sprites planos de la release 1.0 bajo los mismos captions sin activador. Se reservó un conjunto de pares para validación y los 16 sujetos de las imágenes de muestra no pertenecen al conjunto de entrenamiento. La receta completa de entrenamiento aparece truncada en la model card disponible; el detalle de hiperparámetros, número total de pasos y composición exacta del dataset no está disponible.

## Capacidades

- Generación de pixel art a 32×32 píxeles condicionada por texto mediante el modelo base Solstice 62M con la LoRA cargada.
- Aplicación de un motivo de estilo concreto al anteponer `alien vines and glowing pearls` al caption: musgo verde azulado en la base, enredaderas violeta oscuro y racimos de perlas pálido azul-blanco.
- Preservación de la forma y los colores del sujeto descrito (una manzana sigue siendo roja, un pato sigue siendo amarillo) mientras el motivo se añade alrededor y por encima.
- Control de intensidad del efecto mediante la fuerza de la LoRA (0,5 a 1,0).
- Funcionamiento sin activador: los captions sin la frase generan resultados muy próximos al modelo base.
- Capacidad multilingüe: no disponible.
- Tool calling, agentes, visión u otras capacidades de razonamiento: no disponibles; es un adaptador puramente generativo de imagen.

## Casos de uso

- Generación de sprites decorativos para juegos 2D: el modelo produce a 32×32 un sprite base con el motivo vegetal integrado, listo para usarse como tile o prop en un tileset, manteniendo la silueta reconocible.
- Creación de variantes temáticas de un personaje u objeto: dado un caption existente, se antepone el activador y se cambia únicamente el entorno, lo que permite poblar un mismo juego de sprites con una ambientación alienígena coherente sin describir cada detalle.
- Iteración rápida en prototipado visual: el coste computacional es muy bajo (1–1,4 GB de VRAM con Prism 60M, según la model card), por lo que se pueden generar decenas de semillas y captions en segundos para elegir direcciones de arte.
- Pruebas de concepto de pipelines text-to-image con LoRAs: sirve como ejemplo reproducible de como combinar una LoRA de estilo con un modelo de texto a imagen de 62M y de encadenar un modelo de difusión para crear datos de entrenamiento (redibujado de sprites).
- Efectos ambientales para composición de escenas: las enredaderas y perlas sobresalen de la silueta del sujeto, de modo que se pueden recortar y usar como capa de superposición o foreground en escenas más grandes.
- Investigación sobre aumentación de datos sintéticos: el flujo (sprite base → redibujado con Krea 2 → relectura a 32×32 → entrenamiento LoRA) es un caso documentado de como generar pares imagen-caption controlados para ajustar un adaptador.
- Integración en ComfyUI como nodo de LoRA dentro de un grafo de generación de pixel art, reutilizando la nodoteca Pixel Art Nodes de ThalisAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, precisión de evaluación estética u otros) en la información disponible. La model card describe cualitativamente el comportamiento a distintas fuerzas (0,5, 0,75 y 1,0) sobre 16 captions con semilla 42 y una hoja adicional con semilla 43, pero no aporta métricas numéricas.

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 1,4 GB de GPU según la model card, cuando se usa el codificador de texto Solstice Prism 60M para evitar el descargado gated del codificador por defecto. La cifra exacta para el codificador por defecto no está disponible.
- GPU recomendadas: no hay lista explícita en la documentación; por volumen de memoria (1–1,4 GB) el modelo cabe en cualquier GPU de consumo modernamente, incluidas integradas con suficiente memoria compartida y tarjetas con 4 GB o más.
- GPU de consumo: sí, cabe en modelos como RTX 3060 12 GB, RTX 4060 Ti, RTX 4070/4080/4090 y también en Apple Silicon mediante PyTorch MPS o convertido a otros formatos, aunque no se documenta soporte oficial.
- Despliegue: el flujo oficial es el script `generate.py` del repositorio de Solstice 62M, invocado con `--lora` y `--lora-strength`. Existe soporte para ComfyUI mediante los Pixel Art Nodes de Thalismind. No se indica soporte para vLLM, llama.cpp, Ollama o TGI (no son aplicables a un generador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-alien-vines-lora | LoRA (rank 4) para Solstice 62M | 0,63M (base 62M) | No disponible | No disponible | Apache 2.0 | Hugging Face, repo con safetensors fp32 y bf16 |
| ThalisAI/solstice-62m-pixel-art | Modelo text-to-image base | 62M | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| ThalisAI/Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No hay datos de benchmarks ni de contexto que permitan comparar el rendimiento frente a alternativas. La única comparación posible es estructural: esta LoRA es específica de Solstice 62M y no funciona sin él.

## Limitaciones y advertencias

- Dependencia estricta de versión: los archivos de esta release sólo sirven para los pesos d62-1224 (1.0) de Solstice 62M; para la beta d62-1211 hay que usar la carpeta `d62-1211/`.
- Los sujetos delgados (espada, arquero, mago) muestran una variabilidad notoria entre semillas: en la semilla 42 la espada permanece metálica con pocas perlas; en la 43 la hoja adquiere parches de cristal verde azulado y la capa del arquero se tiñe de verde.
- El efecto agranda la silueta: el musgo y las perlas sobresalen del contorno del sujeto, por lo que al componer sprites hay que dejar margen alrededor.
- En los modelos Turbo el efecto puede ser más intenso, lo que exige reducir la fuerza del adaptador; no se documenta el rango seguro.
- Los captions sin activador no son perfectamente idénticos al modelo base: se observan pequeños cambios en el dibujo en algunos casos.
- Riesgo de alucinación: no aplica en sentido estricto a un modelo de imagen, pero no hay evaluación cuantitativa del grado de fidelidad al caption.
- Sesgos: no disponibles; no se documenta análisis de sesgos del modelo base ni del adaptador.
- Idiomas: no disponible; no se confirma qué idiomas acepta el codificador de texto (el ejemplo de uso es en inglés).
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales (atribución y conservación del aviso de licencia).
- Produce sprites de 32×32 píxeles; no es apto para generación a resoluciones altas sin reescalado posterior.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-alien-vines-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=alien-vines
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
