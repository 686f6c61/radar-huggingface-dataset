# ThalisAI/solstice-spectral-lora

## Resumen

Solstice Spectral LoRA es un adaptador de estilo (LoRA, Low-Rank Adaptation) para el modelo de generación de imágenes Solstice 62M, orientado a pixel art. Lo desarrolla ThalisAI (thalismind) y su función es transformar cualquier sprite generado en una forma espectral: lavanda pálido, translúcida, con brillo suave y jirones que se desprenden del contorno. Se activa anteponiendo la etiqueta `spectral style` al texto descriptivo (caption).

Técnicamente es un LoRA de rango 16 con 2,5 millones de parámetros en fp32, distribuidos sobre todas las capas lineales de atención y MLP del modelo base, además de las capas de píxel. Sustituye al anterior Ghost LoRA que se distribuía dentro del repositorio del modelo base y corrige una de sus limitaciones: ahora el disparador de estilo sobrescribe los colores del caption, por lo que no es necesario eliminar las palabras de color del prompt.

Es relevante porque demuestra un flujo de entrenamiento sintético completo y reproducible para adaptadores de estilo en modelos de difusión pequeños (62M de parámetros), con un modelo base que puede ejecutarse en 1,0-1,4 GB de VRAM usando el codificador de texto alternativo Solstice Prism 60M. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (adaptador); modelo base: 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelo de difusion) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en fp32 |
| Idiomas soportados | no disponible (prompts en ingles segun ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`spectral.safetensors`, rango 16, fp32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Solstice 62M (release d62-1211, variante Regular; tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene bajar la fuerza). El LoRA tiene rango 16 en todas las capas lineales de atencion y MLP, ademas de las capas de pixel. Se entreno con AdamW a 2e-4, batch 16, 1.500 pasos y espejado (mirroring) activado. La mitad de cada batch corresponde al conjunto previo (prior set): los 239 sprites planos sin el disparador, para preservar el comportamiento del modelo base cuando no se usa la etiqueta.

Los datos de entrenamiento son sinteticos: 239 sprites generados por el propio modelo base a partir de captions planos, ampliados y redibujados por Krea 2 con el LoRA de pixel art de ThalisAI (image-to-image a fuerza 0,9), con el prompt reformulado como version fantasmal del caption original y sin palabras de color. Despues se reescalaron a 32x32. El LoRA se entreno sobre el sprite redibujado usando el caption plano (con colores incluidos) y el disparador delante, de modo que el disparador aprende a sobrescribir los colores del caption. Se reservaron 24 pares para validacion. La perdida de validacion bajo de 0,2195 (modelo base) a 0,1678 a los 250 pasos y se mantuvo entre 0,164 y 0,166 de 500 a 1.500 pasos; se publico el checkpoint de 1.500 pasos elegido por inspeccion visual. El muestreo de las imagenes de ejemplo uso 30 pasos Heun, guidance 4,0 y semillas 42 y 43.

## Capacidades

- Generacion de pixel art con estilo espectral: formas lavanda palido, translucidas, con brillo suave y jirones alrededor del contorno.
- Control de intensidad del efecto mediante la fuerza del LoRA (1,0 es el efecto completo; 0,25-0,5 para un desvanecimiento parcial).
- Sobrescritura de colores del caption: el disparador `spectral style` fuerza la paleta lavanda aunque el prompt mencione colores (por ejemplo, "round red apple" sale lavanda).
- Preservacion de forma y pose del sujeto original; el contorno oscuro se sustituye por bordes en violeta mas profundo.
- Compatibilidad con las variantes Regular y Turbo del modelo base.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un adaptador de estilo para generacion de imagen).

## Casos de uso

- Generacion de sprites para videojuegos con tematica sobrenatural: anteponiendo `spectral style` a cualquier caption de personaje u objeto se obtienen sprites de fantasma listos para un juego de rol o aventura, manteniendo la pose y la silueta del diseno original.
- Creacion de assets para juegos de terror o fantasia oscura: el efecto de jirones y transparencia produce enemigos espectrales coherentes entre si sin necesidad de disenar cada variante a mano.
- Prototipado rapido de variantes de estilo: con fuerza 0,25-0,5 se obtienen sujetos parcialmente desvanecidos, util para explorar transiciones o estados de dano en animaciones de sprites.
- Produccion de iconografia y decoracion para interfaces retro: los sprites de 32x32 con paleta lavanda funcionan como iconos o elementos decorativos en juegos indie y demos.
- Flujos de trabajo en ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros LoRA del mismo modelo base (por ejemplo, el conjunto de estilos de ThalisAI) en pipelines de generacion por lotes.
- Generacion de conjuntos de datos sinteticos: al ser un LoRA pequeno y reproducible, sirve como referencia para entrenar adaptadores de estilo propios sobre Solstice 62M con el mismo recetario (rank 16, 1.500 pasos, prior set al 50 %).
- Demostraciones y pruebas en hardware modesto: con el codificador de texto Prism 60M el conjunto completo cabe en 1,0-1,4 GB de VRAM, lo que permite generar sprites en portatiles o GPUs de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion sobre 24 pares reservados: 0,2195 para el modelo base, 0,1678 a los 250 pasos y entre 0,164 y 0,166 de 500 a 1.500 pasos.

## Requisitos de hardware

- VRAM estimada: 1,0-1,4 GB de GPU con el codificador de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`); el codificador por defecto esta restringido (gated) y su requisito de memoria no se detalla.
- GPU recomendadas: no disponible; por el consumo de memoria, cabe en GPUs de consumo general (cualquier GPU con al menos 2 GB de VRAM).
- Cabe en consumer GPU: si, con el codificador Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput estimados: no disponible. El muestreo de referencia usa 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Spectral LoRA | LoRA de estilo sobre Solstice 62M | 2,5 M (adaptador) / 62 M (base) | no aplica | Apache 2.0 | Hugging Face |
| Ghost LoRA (incluido en Solstice 62M) | LoRA de estilo predecesor | no disponible | no aplica | Apache 2.0 (hereda del base) | Dentro del repo de Solstice 62M |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento cualitativo entre estas alternativas. La diferencia documentada frente al Ghost LoRA es que Spectral no requiere eliminar las palabras de color del prompt.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos de la release d62-1211 de Solstice 62M; no es compatible con otras versiones.
- En las variantes Turbo el efecto puede ser mas fuerte de lo esperado y conviene reducir la fuerza del adaptador.
- Los prompts sin el disparador `spectral style` se mantienen cerca del modelo base, pero pueden sufrir pequenos cambios en el dibujo en algunos casos.
- A fuerza 1,0 algunos accesorios pequenos pueden conservar trazos de color (por ejemplo, el pico naranja de un pato o la madera marron de un arco).
- El conjunto de entrenamiento es sintetico (239 pares) y generado por un modelo de imagen externo (Krea 2); puede heredar sesgos o artefactos de ese generador.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni cobertura multilingue de prompts.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto por defecto tienen condiciones propias (el codificador por defecto es gated) que deben revisarse por separado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-spectral-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Configuracion de entrenamiento: `train-config.json` (en el repositorio del LoRA)
- Licencia: `LICENSE` (en el repositorio del LoRA)
