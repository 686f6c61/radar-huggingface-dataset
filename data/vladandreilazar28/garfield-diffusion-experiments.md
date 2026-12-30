# VladAndreiLazar28/garfield-diffusion-experiments

## Resumen

Repositorio de experimentos del trabajo de fin de grado de Vlad Andrei Lazar sobre generacion de tiras de comic de Garfield mediante modelos de difusion. Reune los artefactos intermedios de una linea de trabajo completa: modelos DDPM entrenados desde cero sobre pixeles (MNIST a 28x28, Garfield a 64x64 y 128x128), un VQ-VAE junto a una U-Net de difusion latente a 256x256, y varios checkpoints de LoRA sobre Stable Diffusion XL.

El objetivo era construir un generador de tiras de Garfield con personajes consistentes y expresiones faciales controlables. La ruta final fue un LoRA de SDXL entrenado con expresiones en texto libre, publicado aparte como `garfield-sdxl-lora`; este repositorio documenta tanto lo que funciono como lo que no, incluyendo dos experimentos fallidos (tiras completas generadas de una vez con SD 1.5 y mecanismo de Bounded Attention).

Es relevante como material de referencia metodologico para quien entrene LoRA de personajes o aborde consistencia entre paneles: contiene pesos, muestras comparativas y el razonamiento de cada decision. No es un modelo de lenguaje, sino un conjunto de pesos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion: DDPM convolucional sobre pixeles, VQ-VAE + U-Net latente, y LoRA sobre Stable Diffusion XL (U-Net transformer) |
| Parametros totales | No disponible (el repo ocupa 2,4 GB; el LoRA sobre SDXL es un adaptador de bajo rango sobre la base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion; sin entrada de texto en las variantes from-scratch; SDXL LoRA condicionado por prompt) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en metadatos; los prompts del LoRA en SDXL) |
| Licencia | Modelos escritos desde cero: MIT. LoRA de SDXL: CreativeML Open RAIL++-M. Etiquetada como `other` / `see-readme` en el repo |
| Formato de pesos | `.pth` (PyTorch state_dict) para los modelos desde cero; archivos de LoRA de SDXL (formato de la libreria de difusion, no especificado en la model card) |

## Arquitectura y entrenamiento

Las tres carpetas del repositorio corresponden a tres arquitecturas distintas. `ddpm/` contiene implementaciones de DDPM escritas desde cero que operan sobre pixeles: MNIST a 28x28, Garfield a 64x64 y a 128x128. `ldm/` contiene un VQ-VAE y una U-Net de difusion latente, tambien escritas desde cero, a 256x256; segun la model card aprende el estilo pero carece de condicionamiento por texto. `sdxl_lora/` contiene adaptadores LoRA sobre `stabilityai/stable-diffusion-xl-base-1.0`: `v2_epoch_4` se entreno con expresiones en texto libre (produce personajes correctos pero ignora la expresion solicitada) y `v3_epoch_0` a `v3_epoch_4` son epocas previas del LoRA final, cuya epoca 5 se publico en un repositorio separado.

No se detallan en la informacion disponible el numero de imagenes de entrenamiento, el numero de pasos de difusion, la composicion del dataset ni el regimen de hiperparametros. Si consta que los pesos del LoRA sobre Stable Diffusion 1.5 y del primer LoRA de SDXL no se conservaron: solo quedan sus resultados. Entre los experimentos negativos documentados, SD 1.5 generando tiras completas como una sola imagen de 1088x320 produce detalle borroso, sustitucion de personajes solicitados por otros mas frecuentes en el entrenamiento y texto ilegible; Bounded Attention, que asigna una caja a cada personaje para evitar mezcla, empeoro los paneles con el LoRA de Garfield (Jon aparece duplicado en el ejemplo publicado).

## Capacidades

- Generacion de imagenes de tiras comicas de estilo Garfield en formato de paneles, sobre SDXL con el LoRA entrenado.
- Control de personajes y expresiones mediante prompts de texto libre (aunque la variante `v2_epoch_4` no respeta las expresiones solicitadas).
- Generacion consistente entre paneles mediante Consistent Self-Attention sobre SDXL (hay muestras comparativas frente a generacion panel a panel).
- Modelos ddpm/ y ldm/ de investigacion para reproducir el entrenamiento desde ruido a imagen sobre MNIST y Garfield.
- No dispone de tool calling, modo de razonamiento, capacidades de agente, vision por entrada ni audio: es un modelo de difusion de imagenes.

## Casos de uso

- Generacion de paneles de comic con personaje fijo: usar el LoRA de SDXL junto a Consistent Self-Attention para producir paneles de Garfield con personajes estables entre viñetas, evitando la deriva de identidad que aparece al generar cada panel por separado.
- Control de expresiones en personajes: con el LoRA `v3_epoch_5` (repositorio separado) se pueden pedir expresiones concretas por prompt para escenas comicas; util en prototipos de narrativa visual.
- Reproduccion academica de entrenamiento de difusion: los pesos `ddpm/garfield_128.pth` y los YAML de configuracion permiten cargar la U-Net con el codigo del repositorio de GitHub y repetir el entrenamiento a 128x128 sobre un dataset propio pequeno.
- Estudio de difusion latente desde cero: `ldm/` sirve como base para comparar difusion en pixeles frente a VQ-VAE + U-Net latente a 256x256 en un contexto docente o de tesis.
- Evaluacion de tecnicas de consistencia: las carpetas `samples/bounded_attention/` y `samples/consistent_self_attention/` permiten comparar cualitativamente dos enfoques de control espacial y de atencion compartida antes de adoptar uno en produccion.
- Referencia de buenas practicas negativas: el apartado de experimentos fallidos documenta que la generacion de tiras completas con SD 1.5 a 1088x320 no es viable para texto legible, informacion util para descartar ese diseno antes de invertir en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, el repositorio ocupa 2,4 GB de pesos en total, pero no se detalla el reparto por checkpoint ni el pico de memoria de inferencia.
- GPU recomendadas: no disponible. La inferencia con SDXL base + LoRA requiere cargar el modelo base completo, pero no hay datos de latencia o throughput publicados.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: los modelos escritos desde cero se cargan en Python con PyTorch y `huggingface_hub` siguiendo el codigo del repositorio de GitHub (`garfield_diffusion.models.unet.UNet`). Los LoRA de SDXL siguen el flujo habitual de la libreria de difusion de Hugging Face; no se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion de imagenes).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garfield-diffusion-experiments (este repo) | DDPM, LDM y LoRA SDXL | no disponible | prompt de texto solo en la rama SDXL | MIT (from-scratch) y CreativeML Open RAIL++-M (LoRA SDXL) | Hugging Face, 0 descargas |
| garfield-sdxl-lora (mismo autor) | LoRA sobre SDXL | adaptador de bajo rango | prompt de texto | CreativeML Open RAIL++-M | Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 | Difusion latente (U-Net transformer) | no disponible | prompt de texto | CreativeML Open RAIL++-M | Hugging Face |
| Modelos de comic/style LoRA similares en la plataforma | LoRA sobre SDXL | adaptador de bajo rango | prompt de texto | variable | no disponible |

No se dispone de comparativa cuantitativa con alternativas de la misma categoria: la informacion aportada no incluye metricas.

## Limitaciones y advertencias

- Riesgo de alucinacion y de deriva semantica: en generacion de tiras, los personajes solicitados pueden ser sustituidos por otros mas frecuentes en el entrenamiento y el texto dentro de las viñetas resulta ilegible (observado en el experimento con SD 1.5 a 1088x320).
- El LoRA `v2_epoch_4` no respeta las expresiones faciales pedidas en el prompt, pese a producir personajes correctos.
- Bounded Attention empeoro los resultados con el LoRA de Garfield, incluyendo duplicacion de personajes (Jon aparece dos veces).
- Los modelos ddpm/ y ldm/ no tienen entrada de texto y las ddpm resultan demasiado lentas para imagenes grandes, segun la propia model card.
- No se conservaron los pesos del LoRA sobre SD 1.5 ni del primer LoRA de SDXL: esos resultados no son reproducibles.
- Restricciones de licencia: el LoRA de SDXL hereda CreativeML Open RAIL++-M, con clausulas de uso; los modelos escritos desde cero son MIT.
- Advertencia legal y de uso: Garfield y personajes relacionados pertenecen a sus titulares; es investigacion academica, no afiliada y no destinada a uso comercial.
- El repositorio tiene 0 descargas y 0 likes y no declara pipeline: es material de tesis, no un modelo listo para produccion.
- Soporte multilingue no disponible: los metadatos solo declaran ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VladAndreiLazar28/garfield-diffusion-experiments
- LoRA final de Garfield sobre SDXL: https://huggingface.co/VladAndreiLazar28/garfield-sdxl-lora
- Codigo en GitHub: https://github.com/VladLazarVVVLLL50/garfield-comic-generator
- Pagina de experimentos: https://github.com/VladLazarVVVLLL50/garfield-comic-generator/blob/main/docs/experiments.md
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
