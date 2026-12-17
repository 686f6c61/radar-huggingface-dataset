# ThalisAI/Krea-2-Pixel-Art-LoRAs

## Resumen

Krea 2 Pixel Art LoRAs es una coleccion de adaptadores LoRA para el modelo de difusion texto-a-imagen Krea 2 (base `krea/Krea-2-Raw`), desarrollada por el autor ThalisAI (thalismind). Su proposito concreto es generar sprites de videojuego en estilo pixel art limpio, con un pixel de sprite por cada bloque de 16x16 pixeles de imagen, sobre un fondo magenta plano que despues se elimina por chroma key.

La version actual (v5) se entrena sobre Krea 2 Turbo y se distribuye en dos variantes: un LoRA completo de 218 MB y una version recortada a rango 4 de 28 MB. El repositorio ocupa 0,3 GB en total. La relevancia de este adaptador es que convierte un modelo generativo generalista en un generador de sprites nativos de 32x32 (a 512 px de resolucion) o 16x16 (a 256 px), con un flujo de post-procesado documentado mediante nodos de ComfyUI para obtener RGBA con transparencia real.

Se trata de un adaptador ligero, no de un modelo autonomo: requiere Krea 2 Turbo como base, el text encoder `qwen3vl_4b_fp8_scaled` y el VAE `qwen_image_vae`. La licencia es la Krea 2 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 Turbo |
| Parametros totales | No disponible (adaptador: 218 MB en v5 completo, 28 MB en v5 rango 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; el prompt de texto lo procesa el text encoder Qwen3-VL 4B) |
| Tipos de cuantizacion | No disponible para el LoRA; la base se usa en fp8 escalado (`krea2_turbo_fp8_scaled`) |
| Idiomas soportados | No disponible (prompts de texto en ingles en los ejemplos) |
| Licencia | Krea 2 Community License (`krea-2-community-license`) |
| Formato de pesos | safetensors (`pixel_krea_v5.safetensors`, `pixel_krea_v5_rank4.safetensors`) |

Parametros de inferencia recomendados por el autor:

| Ajuste | Valor |
|---|---|
| Modelo base | Krea 2 Turbo (`krea2_turbo_fp8_scaled`) |
| Text encoder / VAE | `qwen3vl_4b_fp8_scaled` (tipo `krea2`) / `qwen_image_vae` |
| Plantilla de prompt | `pixel art 32x32 game icon, <subject>, dark outline, plain magenta background` |
| Palabra activadora | Ninguna (la plantilla es lo que se entreno) |
| Fuerza del LoRA | 0,7 (rango usable 0,5-1,0) |
| Resolucion | 512x512 para sprite de 32x32; 256x256 para sprite de 16x16 |
| Pasos / sampler / scheduler | 8 / Euler / simple |
| CFG | 1,0 (condicionamiento negativo a cero) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre Krea 2 Turbo, un modelo de difusion texto-a-imagen. No se dispone de informacion sobre el numero de pasos de entrenamiento, el dataset utilizado ni si hubo tecnicas de ajuste fino adicionales (RLHF, DPO u otras), ya que la model card no los detalla. La innovacion tecnica principal es el diseno del objetivo de generacion: el LoRA aprende a dibujar un pixel de sprite por cada bloque de 16x16 pixeles de la imagen renderizada, de modo que una salida de 512x512 contiene exactamente un sprite de 32x32, y una de 256x256 un sprite de 16x16.

El flujo de trabajo documentado incluye un post-procesado en ComfyUI mediante los nodos Pixel Art Nodes del mismo autor: `Connected Corner Chroma Key` (elimina el magenta conectado al borde y conserva detalles encerrados), `Grid Downsample (NumPy)` (escala 16, con voto de color o centro) y `Sprite Border Repair` (rellena huecos del contorno oscuro y adelgaza pixeles duplicados). El autor indica que el LoRA se uso junto con Solstice 62M, un modelo texto-a-sprite de 32x32 RGBA nativo, para generar nuevos sprites que, tras revision y etiquetado manual, alimentan el entrenamiento de Solstice.

## Capacidades

- Generacion de sprites de videojuego en estilo pixel art a partir de prompts de texto en ingles.
- Control de resolucion de sprite mediante la resolucion de render: 512x512 produce sprites de 32x32 y 256x256 produce sprites de 16x16.
- Contorno oscuro consistente y fondo magenta plano pensado para chroma key.
- Integracion con Krea 2 Turbo: 8 pasos de Euler con CFG 1,0, lo que permite generacion rapida.
- Compatibilidad con los nodos Pixel Art Nodes de ComfyUI para obtener RGBA con transparencia real.
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso ni capacidades de vision o audio.
- Capacidades multilingues no documentadas; los ejemplos de prompt estan en ingles.

## Casos de uso

- Generacion de sprites para prototipado de videojuegos: a 512x512 con fuerza 0,7 y 8 pasos se obtienen sprites de 32x32 listos para chroma key, utiles para rellenar rapidamente un set de personajes o iconos durante la fase de prototipo.
- Creacion de iconos de interfaz retro: la plantilla `pixel art 32x32 game icon, <subject>, dark outline, plain magenta background` produce iconos coherentes de 32x32 con contorno oscuro, adecuados para menus o inventarios.
- Produccion de conjuntos de datos de entrenamiento: el autor usa los renders de Krea 2 con estos LoRAs como fuente de sprites que, tras revision y etiquetado manual, se incorporan al entrenamiento de modelos texto-a-sprite como Solstice 62M.
- Pipeline automatizado en ComfyUI: combinando el LoRA con los nodos `Connected Corner Chroma Key`, `Grid Downsample (NumPy)` y `Sprite Border Repair` se puede convertir un render de 512 px en un sprite RGBA de 32x32 de forma reproducible.
- Generacion de variantes de personajes con consistencia de estilo: la misma plantilla de prompt y semilla permite producir multiples sujetos (mago, caballero, soldado, etc.) con el mismo estilo de contorno y paleta.
- Iteracion rapida en diseno de assets: al usar la variante de rango 4 (28 MB) se reduce la huella del adaptador en memoria, lo que facilita mantener varias versiones cargadas o desplegar en entornos con VRAM limitada.
- Exploracion de sprites a 16x16: renderizando a 256x256 se obtienen sprites de 16x16 para juegos de resolucion muy baja o para vistas de mapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Depende del modelo base Krea 2 Turbo en fp8 escalado, del text encoder Qwen3-VL 4B en fp8 y del VAE `qwen_image_vae`; el LoRA en si anade solo 218 MB (o 28 MB en rango 4).
- GPU recomendadas: no disponibles en la documentacion. Por el uso de fp8 escalado en el modelo base, se requiere hardware con soporte de fp8 para el rendimiento previsto.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: ComfyUI es el entorno documentado, con los nodos Pixel Art Nodes para el post-procesado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles. La configuracion de 8 pasos Euler con CFG 1,0 sugiere una generacion rapida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea 2 Pixel Art LoRAs (v5) | LoRA sobre Krea 2 Turbo | Adaptador de 218 MB (o 28 MB rango 4) | No aplica | Sin benchmarks publicados | Krea 2 Community License | Hugging Face (ThalisAI) |
| Solstice 62M | Modelo texto-a-sprite nativo | 62 M | No aplica | Sin benchmarks publicados en esta ficha | No disponible | Hugging Face (ThalisAI) |
| Krea 2 Raw / Turbo | Modelo base texto-a-imagen | No disponible | No aplica | No disponible | Krea 2 Community License | Hugging Face (krea) |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA no es autonomo: requiere Krea 2 Turbo, el text encoder `qwen3vl_4b_fp8_scaled` y el VAE `qwen_image_vae` para funcionar.
- La licencia es la Krea 2 Community License; las restricciones de uso comercial dependen de ese texto y no se detallan en la informacion disponible.
- El repositorio incluye la etiqueta `not-for-all-audiences`, por lo que puede generar contenido no apto para todas las audiencias.
- Los prompts de ejemplo estan en ingles y no se documenta soporte multilingue.
- La salida no es RGBA de forma nativa: requiere chroma key del fondo magenta y downsample por rejilla para obtener un sprite con transparencia, lo que introduce dependencia de los nodos de ComfyUI o de un post-procesado equivalente.
- La calidad del sprite depende de respetar la plantilla de prompt, la fuerza del LoRA (0,7) y la resolucion de render; desviarse de estos ajustes puede romper la correspondencia de un pixel por bloque de 16x16.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos del adaptador ni sobre la tasa de fallos en la generacion de sprites.
- El modelo base es de tipo difusion, por lo que no ofrece razonamiento, tool calling ni gestion de contexto conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- Solstice 62M (modelo texto-a-sprite del mismo autor): https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
