# ThalisAI/solstice-nami-lora

## Resumen

Solstice Nami LoRA es un adaptador LoRA de bajo rango para generación de sprites pixel art de 32×32 píxeles, entrenado por ThalisAI sobre el modelo base Solstice 62M Pixel Art. Su propósito concreto es fijar la identidad de un único personaje (Nami, con seis conjuntos de ropa distintos) en vistas de juego frontales y traseras, vistas cinematográficas y retratos, sin degradar el comportamiento del modelo base en prompts ajenos al personaje.

El adaptador se publica en fp32 y bf16 y funciona tanto con la variante Regular como con la Turbo del modelo base, además de ser compatible con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B). Todo el entrenamiento se hizo con datos sintéticos generados por Krea 2, con un 50 % de preservación previa para limitar el drift sobre el modelo base: la pérdida en sprites ordinarios no relacionados solo cambió un +1,2 % frente al base.

Es relevante ahora porque muestra un flujo completo de especialización de personaje sobre un modelo de difusión de tan solo 62 millones de parámetros, con métricas de entrenamiento publicadas y repeticiones de contexto fáciles de reproducir. La licencia Apache 2.0 y el tamaño del repositorio (0,1 GB) lo hacen directamente desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image Solstice 62M Pixel Art; rank 16, alpha 16 en capas de atención y MLP |
| Parametros totales | No disponible (adaptador; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de difusión) |
| Tipos de cuantizacion | Pesos publicados en fp32 y bf16; no se documentan cuantizaciones adicionales |
| Idiomas soportados | No disponibles (los prompts de ejemplo están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`nami.safetensors` en fp32 y `nami.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 y alpha 16 aplicado sobre las capas de atención y MLP del modelo de difusión Solstice 62M Pixel Art (versión 1.0, checkpoint `d62-1224`). El adaptador se publica con el rango completo entrenado (sin fusionar ni truncar). Funciona con las variantes Regular y Turbo del base y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.

El entrenamiento se realizó sobre sprites sintéticos generados con Krea 2, reservando aproximadamente un octavo del conjunto para validación. Se usó AdamW con tasa 2e-4 (100 pasos de warmup y después constante), batch 16, espejado (mirroring) activado y un 50 % de preservación previa: cada batch mezcla sprites ordinarios del propio modelo base 1.0 sin el nombre del personaje, para reducir el olvido catastrófico. Cada caption de entrenamiento se codificó con uno de tres codificadores elegidos al azar: T5Gemma 2B en la mitad de las filas, Prism 60M en una cuarta parte y Prism 140M en la otra cuarta parte.

Se publica el paso 5.000 de 5.000 (validación con pérdida 0,1400 → 0,0839, mínimo 0,0827 en el paso 4.750). Sobre sprites ordinarios no relacionados generados por el base, la pérdida cambió un +1,2 % respecto al base (criterio declarado: por debajo del 3 %). También existe una versión beta (`d62-1211/`) en el paso 1.000 de 2.000.

## Capacidades

- Generación de sprites pixel art de 32×32 píxeles del personaje Nami en seis conjuntos de ropa definidos textualmente.
- Cinco vistas por conjunto: juego frontal, juego trasero, cinematográfica frontal, cinematográfica trasera y retrato de cabeza y hombros.
- Control de proporciones mediante etiquetas de prompt: `game proportions` (cabeza grande y cuerpo corto), `film proportions` (figura más alta) y ausencia de ambas para retratos.
- Disparo por nombre: el personaje se activa poniendo `Nami` al inicio del prompt; fuerza recomendada 1.0.
- Compatibilidad con modo Regular (más lento, mayor calidad) y Turbo 20 pasos.
- Compatibilidad con varios codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B).
- Orientación de vista controlable de forma textual (`front view`, `three-quarter view facing left`, etc.).
- Reproducibilidad mediante semillas (los ejemplos usan seed 0 para filas frontales y seed 1 para traseras y retratos).

## Casos de uso

- Prototipado de sprites de personaje para un videojuego 2D: usar el LoRA para generar las cinco vistas de un mismo conjunto de ropa con consistencia de identidad entre fotogramas, y retocar luego en un editor de píxeles solo los detalles finales.
- Generación de hojas de personaje para documentación o wikis: producir la matriz 6×5 (seis conjuntos × cinco vistas) directamente desde prompts, manteniendo la coherencia visual entre filas y columnas.
- Previsualización rápida de atuendos antes de producir arte definitivo: cambiar la descripción de ropa en el prompt y obtener en segundos una aproximación 32×32 para validar color y silueta.
- Integración en un pipeline automatizado de assets con ComfyUI: usar el nodo de LoRA de Pixel Art Nodes para encadenar generación, selección por semilla y exportación al atlas del motor.
- Demostración educativa de entrenamiento de LoRA sobre un modelo de difusión pequeño (62M): el repositorio publica la configuración (`train-config.json`) y las métricas, lo que permite reproducir el proceso y comparar variantes de codificador de texto.
- Aplicaciones de bajo coste en hardware modesto: al ser un adaptador de 0,1 GB sobre un modelo de 62M con opción Turbo, es viable generar variantes en una GPU de consumo o incluso en entornos con VRAM limitada.
- Generación de retratos coherentes a 32×32 para avatares o iconos de perfil: la vista de retrato admite `three-quarter view` y se mantiene coherente con el conjunto de ropa indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad visual ni métricas FID/CLIP en la información disponible. Los únicos datos cuantitativos publicados son de entrenamiento:

| Metrica | Valor |
|---|---|
| Pasos publicados | 5.000 de 5.000 |
| LoRA rank / alpha | 16 / 16 |
| Codificadores de texto en entrenamiento | T5Gemma 2B (50 % de filas), Prism 60M (25 %), Prism 140M (25 %) |
| Tasa de aprendizaje / batch | 2e-4 / 16 |
| Preservación previa | 0,5 de cada batch (sprites ordinarios del mismo base) |
| Pérdida de validación | 0,1400 → 0,0839 (mínimo 0,0827 en el paso 4.750) |
| Drift sobre sprites no relacionados | +1,2 % respecto al base |

## Requisitos de hardware

- Modelo base de 62M parámetros más adaptador de 0,1 GB: la inferencia es viable en GPUs de consumo; se ha publicado una configuración Turbo de 20 pasos pensada para agilizar encuadres de generación.
- El codificador de texto T5Gemma 2B (descarga con control de acceso) es la pieza más pesada del setup Regular; Prism 60M y Prism 140M reducen esa carga.
- No se proporcionan cifras específicas de VRAM, latencia ni throughput en la información disponible.
- Opciones de despliegue: `generate.py` del repositorio del modelo base (backends PyTorch) y el nodo de LoRA de `thalismind/comfyui-pixel-art-nodes` para ComfyUI. No se documentan vLLM, llama.cpp ni Ollama (no aplican a un modelo de difusión).
- Los pesos se ofrecen en fp32 y bf16 para ajustar el uso de memoria.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (LoRA de personaje para difusión pixel art de 32×32 con base de ~60M). Las referencias más cercanas son las variantes del propio ecosistema Solstice, resumidas a continuación:

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Nami LoRA (este) | LoRA sobre Solstice 62M | adaptador de 0,1 GB; base 62M | no aplica | Sin benchmarks publicados; drift +1,2 % | Apache 2.0 | Hugging Face (repo 0,1 GB) |
| Solstice 62M Pixel Art | modelo de difusión base | 62M | no aplica | No disponible | No disponible | Hugging Face, referencia del LoRA |
| Solstice Prism 60M | codificador de texto | 60M (no disponible con detalle) | no disponible | No disponible | No disponible | Hugging Face |
| Solstice Prism 140M | codificador de texto | 140M (no disponible con detalle) | no disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un LoRA de personaje, no un modelo autónomo: requiere el modelo base Solstice 62M y un codificador de texto para funcionar.
- El personaje se activa solo si `Nami` aparece al principio del prompt; sin la palabra clave no se garantiza la identidad.
- Los ropajes no son completamente independientes del color del pelo: el top rojo halter puede volver rojo el pelo naranja en sprites de cuerpo entero (en el retrato sigue naranja) y el abrigo azul marino de capitán puede aclararlo hacia rubio. Sin el nombre, la camiseta a rayas y los vaqueros pueden rescatar el pelo naranja.
- El drift +1,2 % sobre sprites no relacionados indica que el ajuste está acotado, pero se midió drift, no fidelidad de semejanza; no hay métricas objetivas de parecido facial o de personaje.
- La calidad es limitada por la resolución nativa de 32×32: no es apta para arte de mayor resolución sin postprocesado o ampliación.
- La licencia Apache 2.0 cubre el adaptador; las condiciones del modelo base y del codificador T5Gemma 2B (descarga con control de acceso) deben comprobarse por separado antes de uso comercial.
- El copyright del personaje Nami (One Piece) y de los diseños de ropa asociados corresponde a sus titulares: el uso comercial de sprites derivados puede requerir autorización, con independencia de la licencia del adaptador.
- No constan idiomas soportados ni pruebas con prompts en castellano; los ejemplos usan prompts en inglés.

## Enlaces

- Repositorio del LoRA: https://huggingface.co/ThalisAI/solstice-nami-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodo de LoRA en ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Prompts de ejemplo: `prompts.txt` (dentro del repositorio del LoRA)
- Configuración de entrenamiento: `train-config.json` (dentro del repositorio del LoRA)
- Versión beta: carpeta `d62-1211/` del repositorio del LoRA, con `d62-1211/train-config.json`
- Fichas del adaptador (fp32): `nami.safetensors` y `nami.bf16.safetensors` en el repositorio del LoRA
