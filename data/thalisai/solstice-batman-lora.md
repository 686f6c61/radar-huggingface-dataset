# ThalisAI/solstice-batman-lora

## Resumen
Solstice Batman LoRA es un adaptador de bajo rango (LoRA) de rango 16, en fp32 y bf16 (safetensors), entrenado sobre el modelo de difusión texto-a-imagen Solstice 62M para generar sprites pixel art de 32×32 de Batman. Lo desarrolla ThalisAI (thalismind) y permite obtener al personaje de DC Comics con capucha y capa, o como Bruce Wayne sin traje, controlando el atuendo, la pose y la vista mediante prompts estructurados.

Dos palabras clave modifican la constitución del sprite: `game proportions` (cabeza grande y cuerpo corto, como en sprites clásicos de videojuego) y `film proportions` (figura esbelta y cabeza pequeña). El adaptador funciona con los tres codificadores de texto soportados por la familia Solstice (Prism 60M, Prism 140M y T5Gemma 2B), lo que facilita integrarlo en flujos de generación de arte pixel art de baja resolución para prototipado de videojuegos.

Es relevante porque demuestra un enfoque de personalización ligera (LoRA de ~tamaño reducido) sobre un difusor pequeño (62M de parámetros base) orientado a sprites 32×32, un nicho poco cubierto por los grandes modelos texto-a-imagen, y con licencia Apache 2.0 para los pesos (aunque con reservas sobre los derechos del personaje).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre modelo de difusión texto-a-imagen Solstice 62M |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos; con reservas sobre derechos del personaje) |
| Formato de pesos | safetensors (`batman.safetensors` fp32, `batman.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA (rango 16, fp32, mismo formato que los LoRA propios de la release) acoplado al modelo de difusión texto-a-imagen Solstice 62M (release d62-1224, modelo Regular 1.0). No se trata de un transformer autorregresivo con contexto textual, sino de un modelo de generación de imágenes guiado por prompts. El adaptador es compatible con los modelos Turbo de Solstice, donde el efecto puede ser más intenso (y conviene reducir la fuerza si se sobreimpone), y con los tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B (entrenado sobre los tres).

El entrenamiento se realizó sobre sprites sintéticos. Los captions del entrenamiento definen los descriptores de atuendo, pose y encuadre que el modelo reconoce, además de los dos keywords de proporción (`game proportions` y `film proportions`). Los retratos de cabeza y hombros se entrenaron sin keyword de proporción. No se han publicado detalles sobre número de pasos, dataset de imágenes, composición del dataset ni técnicas de regularización o RL (no disponible).

## Capacidades
- Generación texto-a-imagen de sprites pixel art de 32×32 de Batman con y sin capucha/capa.
- Generación de variantes de Bruce Wayne (sin traje) mediante prompts de atuendo (traje de negocios, camisa blanca a medio botonar, etc.).
- Control de proporciones mediante keywords (`game proportions` / `film proportions`) para cuerpo completo.
- Generación de vistas controladas: full body (front, rear, side), retrato de cabeza y hombros y vista de tres cuartos.
- Compatibilidad con los modelos Turbo 20-step y Regular, y con los codificadores Prism 60M, Prism 140M y T5Gemma 2B.
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Multilingüe: no disponible.

## Casos de uso
- Prototipado de sprites para videojuegos: generar hojas de personaje en cinco vistas (game front, game rear, film front, film rear y retrato) en seed consistente para iterar rápido sobre conceptos de personaje.
- Generación de fan art pixel art: crear al personaje de DC Comics en atuendos concretos (traje gris con capucha azul, traje negro blindado) con prompts descriptivos, útil para comunidades y portfolios.
- Creación de assets para juegos de estilo retro: usar `game proportions` para obtener sprites de cabeza grande y cuerpo corto coherentes con el estilo de videojuegos clásicos.
- Ilustración para merchandising y stickers de baja resolución: producir retratos de 32×32 reutilizables en avatares, iconos y pegatinas.
- Integración en pipelines de ComfyUI: encadenar el nodo LoRA de Pixel Art Nodes con el modelo base Solstice 62M para automatizar lotes de sprites con seeds y prompts fijos.
- Generación de datasets sintéticos de personajes pixel art: por su entrenamiento sobre sprites sintéticos, puede usarse para generar variantes controladas que alimenten otros modelos o validaciones de estilo.
- Iteración creativa de vestuario: describir combinaciones de ropa (corbata, botas, capa) y ver resultados rápidos con modelos Turbo de 20 pasos, adecuado para exploración de conceptos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia: el modelo base Solstice 62M es muy pequeño; el LoRA es de rango 16 y ocupa muy poco (repo de 0.0 GB según Hugging Face; el bf16 reduce el tamaño a la mitad).
- VRAM estimada: no disponible de forma explícita; por el tamaño del modelo base (62M) y los codificadores de texto (Prism 60M/140M, T5Gemma 2B), cabe previsiblemente en GPUs consumer de gama media y en CPU, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponible. Compatible con cualquier GPU que ejecute PyTorch; T5Gemma 2B requiere mayor memoria y es una descarga con acceso restringido (gated).
- Despliegue: script `generate.py` de Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible; se menciona Turbo 20-step para generación más rápida que el modo Regular.

## Comparativa con modelos similares
| Modelo | Tipo | Parámetros base | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Batman LoRA | LoRA sobre difusión texto-a-imagen | 62M (base Solstice 62M) | 32×32 | Apache 2.0 (pesos) | Hugging Face |
| Solstice 62M pixel art (base) | Difusión texto-a-imagen | 62M | 32×32 | no disponible | Hugging Face |
| Otros LoRA de Solstice 62M | LoRA sobre difusión | 62M | 32×32 | no disponible | Hugging Face (colección) |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos equivalentes en la categoría de sprites pixel art 32×32 en la información proporcionada.

## Limitaciones y advertencias
- Derechos del personaje: la licencia Apache 2.0 cubre los pesos, pero el personaje Batman es propiedad de DC Comics; la model card remite a la sección "Sources and rights" para advertencias sobre uso comercial del personaje.
- El adaptador solo es compatible con los pesos d62-1224 (1.0) de Solstice 62M; los archivos de `d62-1211/` corresponden a la versión beta y no son intercambiables.
- En modelos Turbo el efecto puede ser más fuerte y sobrepasar el estilo; hay que reducir la fuerza del LoRA.
- Los retratos de cabeza y hombros se entrenaron sin keyword de proporción; incluir `game proportions` o `film proportions` en un retrato puede degradar el resultado.
- El modelo solo reconoce los descriptores de atuendo usados en los captions de entrenamiento; otros atuendos pueden no funcionar correctamente.
- Riesgo de alucinación y artefactos propia de modelos de difusión pequeños de 62M a resolución 32×32; la coherencia entre vistas puede variar.
- No se documentan sesgos ni comportamiento multilingüe.
- El codificador T5Gemma 2B es una descarga con acceso restringido (gated) y más lento que Prism 60M.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-batman-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=batman
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio GitHub de Thalismind: https://github.com/thalismind
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Prompts de referencia: https://huggingface.co/ThalisAI/solstice-batman-lora/blob/main/prompts.txt
- Licencia: https://huggingface.co/ThalisAI/solstice-batman-lora/blob/main/LICENSE
