# ThalisAI/solstice-lara-lora

## Resumen

Solstice Lara LoRA v2 es un adaptador LoRA para generación de imágenes text-to-image especializado en sprites y retratos de pixel art de la figura de Lara Croft, construido sobre el modelo base Solstice 62M (ThalisAI/solstice-62m-pixel-art). Lo desarrolla ThalisAI y se publica bajo licencia Apache 2.0 para los pesos del adaptador.

El adaptador permite generar sprites de 32×32 píxeles y retratos del personaje con siete conjuntos de ropa distintos, tanto con proporciones de videojuego como de película, y funciona tanto en modo Regular como Turbo del modelo base. Se trata de un LoRA de rango 16 entrenado sobre 308 sprites sintéticos generados con Krea 2, con un 50 % de preservación de conocimiento previo para limitar el olvido catastrófico del modelo base.

Su relevancia es acotada: es un adaptador de personaje de nicho para un modelo base pequeño (62M de parámetros) dentro del ecosistema Solstice de ThalisAI, útil para pipelines de generación procedural de pixel art, prototipado de videojuegos 2D o experimentación con fine-tuning ligero de modelos de difusión compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusión text-to-image (Solstice 62M) |
| Parametros totales | no disponible (rango LoRA 16, alpha 16, en capas de atención y MLP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (ficheros lara.safetensors y lara.bf16.safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atención y MLP del modelo base Solstice 62M, un modelo text-to-image compacto de 62 millones de parámetros orientado a pixel art. El entrenamiento se realizó sobre 352 sprites sintéticos generados con Krea 2, de los cuales 308 se usaron para entrenamiento (incluyendo 98 retratos) y 44 quedaron como conjunto de validación.

El entrenamiento se detuvo en el paso 1.250 de 2.000 planificados. La pérdida de validación pasó de 0,1237 a 0,0826. Con un 50 % de preservación de conocimiento previo, la pérdida sobre 256 sprites ordinarios (sin el nombre del personaje) cambió un +3,25 % respecto al modelo base; el autor indica explícitamente que esta métrica mide deriva del modelo base, no fidelidad al personaje. El adaptador se activa colocando "Lara Croft" al inicio del prompt y funciona con fuerza 1.0 tanto en modo Regular como Turbo.

## Capacidades

- Generación text-to-image de sprites pixel art de 32×32 píxeles y retratos de personaje.
- Siete conjuntos de ropa predefinidos (tank top teal, cazadora bomber, neopreno, camisa blanca, equipación de escalada con arco, bikini, top deportivo).
- Dos variantes de proporciones: "game proportions" (cabeza más grande, cuerpo más corto) y "film proportions" (figura más alta), además de retratos sin proporciones.
- Vistas controlables por prompt: cuerpo completo de pie, vista frontal, vista trasera, tres cuartos, retrato cabeza y hombros.
- Compatibilidad con modo Regular y Turbo del modelo base Solstice 62M.
- Uso mediante nodo LoRA en Pixel Art Nodes (ComfyUI) o mediante el script generate.py del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni modalidades distintas de imagen.

## Casos de uso

- Prototipado rápido de personajes para videojuegos 2D: generar hojas de sprites de 32×32 con distintas orientaciones y vestuario en segundos, usando el modelo base de 62M de parámetros, que es lo bastante ligero para ejecutarse en hardware modesto.
- Generación de retratos de diálogo: los 98 retratos incluidos en el conjunto de entrenamiento permiten producir retratos cabeza y hombros en vista tres cuartos para ventanas de conversación de juegos pixel art.
- Iteración de vestuario en fases de diseño: la tabla de outfits del adaptador permite comparar siete conjuntos de ropa con prompts estandarizados para evaluar legibilidad de silueta a 32×32 píxeles.
- Automatización de assets en pipelines de CI: al ser un LoRA sobre un modelo de 62M con pesos fp32/bf16 de tamaño reducido, puede integrarse en scripts de generación por lotes con semillas fijas para assets reproducibles.
- Experimentación académica con fine-tuning LoRA: el adaptador sirve como caso de estudio de adaptación de personaje con preservación de conocimiento previo (50 % prior preservation) y medición de deriva sobre prompts no relacionados (+3,25 % de pérdida).
- Exploración en atlas interactivos: los enlaces a Solstice LoRA Atlas y Solstice Embedding Atlas permiten inspeccionar pesos LoRA y embeddings de prompt del adaptador antes de utilizarlo.
- Generación de variantes en modo Turbo: el mismo adaptador funciona en modo Turbo del modelo base, útil cuando se necesita una pasada rápida de previsualización antes de fijar semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de entrenamiento: pérdida de validación de 0,1237 a 0,0826 en el paso 1.250 de 2.000, y un cambio de +3,25 % de pérdida sobre 256 sprites sin el nombre del personaje respecto al modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; al tratarse de un LoRA sobre un modelo de difusión de 62M de parámetros, el requisito dominante es el del modelo base Solstice 62M, no el del adaptador.
- GPU recomendadas: no disponibles.
- Cabida en GPU de consumo: no disponible; el tamaño de 62M de parámetros del modelo base sugiere viabilidad en GPU de consumo, pero no se aportan cifras.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI; script generate.py del repositorio del modelo base con los argumentos --lora, --prompt, --seed y --output.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lara LoRA v2 | LoRA sobre modelo de difusión pixel art | Adaptador rango 16 sobre base de 62M | no disponible | Apache 2.0 (adaptador) | Hugging Face (ThalisAI) |
| Solstice 62M Pixel Art (modelo base) | Modelo text-to-image pixel art | 62M | no disponible | no disponible en la información | Hugging Face (ThalisAI) |
| Krea 2 Pixel Art LoRAs | LoRA sobre Krea 2 | no disponible | no disponible | no disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se han identificado en la información proporcionada otros adaptadores LoRA de personajes pixel art comparables en parámetros o rendimiento.

## Limitaciones y advertencias

- El adaptador está entrenado sobre sprites sintéticos generados con Krea 2, no sobre material original; la fidelidad al personaje puede diferir respecto a representaciones canónicas.
- El autor advierte que la trenza se distingue mejor que la mochila pequeña en vistas traseras, que un abrigo de invierno puede parecer armadura y que algunas vistas frontales se giran ligeramente de lado.
- La métrica de deriva (+3,25 % de pérdida en prompts sin el nombre) mide olvido del modelo base, no calidad de la semejanza del personaje.
- Lara Croft es un personaje de Tomb Raider propiedad de sus titulares; el repositorio no está afiliado ni respaldado por ellos y la licencia Apache 2.0 sobre los pesos no otorga derechos sobre el personaje, nombre o imagen. Es imprescindible revisar las normas aplicables, especialmente para uso comercial.
- Las licencias de Krea 2 y del pixel-art LoRA de Krea 2 aplican por separado a esas herramientas.
- Al ser un LoRA, requiere cargar el modelo base Solstice 62M; no es un modelo autónomo.
- El entrenamiento se detuvo en el paso 1.250 de 2.000 planificados, por lo que el adaptador no está completamente entrenado.
- El repositorio indica un tamaño de 0.0 GB y no constan descargas ni likes en el momento de la consulta.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-lara-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lara
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Pesos fp32: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.safetensors
- Pesos bf16: https://huggingface.co/ThalisAI/solstice-lara-croft-lora/resolve/main/lara.bf16.safetensors
