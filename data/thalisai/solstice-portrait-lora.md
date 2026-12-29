# ThalisAI/solstice-portrait-lora

## Resumen

Solstice Portrait LoRA es un adaptador LoRA de bajo rango desarrollado por ThalisAI (thalismind) para su modelo base de generación de imagen Solstice 62M, especializado exclusivamente en retratos de busto en pixel art a 32×32 píxeles. Resuelve un problema muy concreto del pipeline de videojuegos: generar retratos de personajes coherentes entre sí para cajas de diálogo, de modo que el mismo personaje mantenga su diseño al cambiar solo la expresión facial o la dirección de la mirada.

El adaptador tiene un rango 4 y apenas 0,6 millones de parámetros activos, con versión de publicación d62-1224 (27 de diciembre de 2026) y una versión beta para los pesos d62-1211. Se distribuye en safetensors fp32 y bf16, con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB. Su relevancia actual radica en que demuestra cómo un adaptador extremadamente pequeño puede condicionar un modelo de 62 millones de parámetros para una tarea artística muy específica, con la ventaja añadida de que los prompts sin la palabra `portrait` quedan prácticamente sin modificar, por lo que puede mantenerse cargado mientras se generan otros sprites.

El modelo base está entrenado con un pipeline text-to-image propio (no es un modelo de difusión convencional según la documentación disponible) y el LoRA se induce a través de captions estructurados con un orden fijo de campos: quién es el personaje, tono de piel, pelo y rostro, ropa, expresión, vista y orientación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 4) sobre Solstice 62M, modelo text-to-image |
| Parametros totales | 0,6M en el adaptador; 62M en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, sin contexto de texto propio) |
| Tipos de cuantizacion | fp32 y bf16 (solo los pesos del adaptador) |
| Idiomas soportados | No disponibles (prompts en inglés según los captions de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`portrait.safetensors` fp32 y `portrait.bf16.safetensors`) |

## Arquitectura y entrenamiento

El LoRA actúa sobre Solstice 62M, un modelo text-to-image de 62 millones de parámetros del que la información disponible no detalla la arquitectura interna (no se especifica si emplea difusión, transformer autoregresivo sobre tokens visuales u otro esquema). El adaptador tiene rango 4, formato de pesos safetensors y 0,6 millones de parámetros. El repositorio incluye además una versión beta en el subdirectorio `d62-1211/` y un piloto previo en `l62-1204/`, cada uno compatible únicamente con la release correspondiente del modelo base (d62-1211, d62-1204 y d62-1224).

El entrenamiento se hizo con captions siguiendo un orden rígido: `portrait, <quién>, <piel, pelo, cara>, <ropa>, <expresión>, <vista>, <orientación>`. Las expresiones aprendidas incluyen neutral, smiling, laughing, angry, surprised, scared, sad, crying y smirking, además de open mouth, bared teeth, stern y worried. Las direcciones son front view facing the viewer, three-quarter view facing left/right, side view facing left/right y back view. El conjunto de entrenamiento incluyó cuatro personajes retenidos (held out) para evaluar generalización. También incluye desnudez de adultos en los datos, lo que permite al LoRA generarla; todas las figuras del dataset son adultos. No se informa del número de imágenes, tokens ni de si hubo etapas de optimización adicionales, y no hay etiquetas tipo think implicadas.

## Capacidades

- Generación de retratos de busto en pixel art a 32×32 píxeles, encuadrados hasta los hombros.
- Control de expresión facial: neutral, smiling, laughing, angry, surprised, scared, sad, crying, smirking, además de open mouth, bared teeth, stern y worried.
- Control de orientación: front view facing the viewer, three-quarter view (izquierda/derecha), side view (izquierda/derecha) y back view.
- Consistencia de personaje al mantener la descripción de diseño y cambiar solo expresión o dirección, útil para generar sets completos de retratos.
- Uso de prompts estructurados en inglés con orden fijo de campos; la primera palabra define la cara del personaje.
- Compatibilidad con el nodo LoRA de Pixel Art Nodes para ComfyUI.
- Compatible con el codificador de texto gated por defecto y con la alternativa Solstice Prism 60M (prism-60m), con la que se ejecuta en 1,0–1,4 GB de GPU.
- No se reportan capacidades de tool calling, código, matemáticas, agentes ni visión.

## Casos de uso

- Diálogos de personajes en videojuegos: generar sets completos de retratos (8 expresiones × 4 direcciones) del mismo personaje manteniendo seed y descripción base, de modo que las cajas de diálogo muestren expresiones coherentes con el guion.
- Prototipado rápido de elenco: producir portadas y retratos de NPCs en minutos antes de que el equipo de arte entre en producción, usando el LoRA solo con prompts `portrait`.
- Sistema de retrato en tiempo real para visual novels: pregenerar carpetas de retratos por personaje y expresión, y cargarlas por nombre de personaje y expresión desde el motor del juego.
- Generación de assets para tiendas indie: crear avatares de jugadores o de personajes secundarios en un repositorio de GitHub Pages con el LoRA Atlas, manteniendo el tamaño de repositorio en 0,1 GB.
- Comparación de diseños en estudio: mantener una seed y variar solo las palabras de expresión/dirección para evaluar si una silueta funciona antes de escalar el personaje a más resoluciones o escenas.
- Integración en ComfyUI para pipelines de pixel art: combinar el nodo LoRA con nodos de sprite del modelo base, aprovechando que los prompts sin `portrait` apenas se alteran y permiten usar el mismo grafo para escenarios y otros sprites.
- Evaluación de adaptadores pequeños en investigación: estudiar cómo un LoRA de 0,6M y rango 4 reconfigura un modelo de 62M para una tarea artística muy acotada, con pesos fp32 y bf16 disponibles y versiones beta/piloto que permiten comparar releases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentación del LoRA incluye una rejilla cualitativa de ocho personajes × ocho expresiones × cuatro direcciones, enteramente descriptiva y sin métricas numéricas. Tampoco hay datos comparativos oficiales con outros adaptadores o modelos.

## Requisitos de hardware

- VRAM estimada: el LoRA añade 0,6M parámetros (fp32 ~2,4 MB; bf16 ~1,2 MB), por lo que el coste de memoria lo domina el modelo base.
- El README indica que la ejecución completa con el codificador de texto alternativo `prism-60m` funciona en 1,0 a 1,4 GB de VRAM.
- Con el codificador de texto por defecto (gated) no se especifica requisito de VRAM.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) dado el bajo requisito de 1,0–1,4 GB con `prism-60m`.
- Opciones de despliegue: pipeline propio del modelo base (`generate.py`, `model.py`, `config.json`, `configs/`, `pytorch/d62-1224/teacher.safetensors`) y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son para LLM, no aplican a este modelo de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay alternativas publicadas para este caso concreto en la información disponible. El único referente comparable es el propio modelo base Solstice 62M, frente al que el LoRA mejora el encuadre de busto, la legibilidad de las expresiones y la consistencia de las vistas giradas. Existen otros LoRA de la familia Solstice 62M (referenciados en el listado `base_model:adapter:ThalisAI/solstice-62m-pixel-art`), pero no se ofrecen sus métricas ni cartas comparativas.

| Modelo | Base | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Portrait LoRA (d62-1224) | Solstice 62M | LoRA rango 4 | 0,6M adaptador + 62M base | No aplica | Apache 2.0 | HF + ComfyUI |
| Versión beta d62-1211 | Solstice 62M d62-1211 | LoRA rango 4 | 0,6M adaptador | No aplica | Apache 2.0 | Subdirectorio `d62-1211/` |
| Piloto l62-1204 | Solstice 62M l62-1204 | LoRA | No disponible | No aplica | Apache 2.0 | Subdirectorio `l62-1204/` |

## Limitaciones y advertencias

- Solo retratos de busto: no genera cuerpos completos ni escenas (el README corta explícitamente en "doesn't draw f...").
- Consistencia imperfecta entre direcciones: un side view puede cambiar detalles como la longitud del pelo.
- Los side views a veces salen más cerca de un three-quarter de lo pedido.
- Errores concretos documentados: el aro del casco de un astronauta reaparece en algunas expresiones aunque el prompt lo elimine; el verde de una cresta mohawk se puede derramar sobre la mandíbula en vistas giradas.
- Los prompts sin `portrait` quedan casi intactos; si se carga con fuerza 1.0 y no se usa la palabra clave, no se obtiene el efecto deseado.
- El adaptador es incompatible entre releases: usar `portrait.safetensors` con d62-1224, `d62-1211/portrait.safetensors` con d62-1211 y `l62-1204/portrait.safetensors` con l62-1204.
- En los modelos Turbo el efecto puede ser más fuerte y sobrepasarse; hay que reducir la fuerza del LoRA.
- Contenido para adultos: los datos de entrenamiento incluyen desnudez de adultos, por lo que el LoRA puede generarla; la etiqueta `not-for-all-audiences` está presente en los metadatos.
- No apto para teto a gran escala ni para tareas fuera de retratos; el tamaño de 32×32 limita el detalle facial.
- Licencia Apache 2.0 permite uso comercial y redistribución, pero sin garantías y con las obligaciones de atribución y aviso de cambios propias de la licencia.
- El codificador de texto por defecto está restringido (gated) y requiere acceso aprobado; sin él hay que usar `--text-encoder prism-60m`.
- No hay datos de idioma: los captions y palabras clave están en inglés, por lo que prompts en castellano no están cubiertos.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=portrait
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
