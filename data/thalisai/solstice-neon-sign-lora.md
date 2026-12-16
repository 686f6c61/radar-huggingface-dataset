# ThalisAI/solstice-neon-sign-lora

## Resumen

Solstice Neon Sign LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI (autor individual: thalismind) para el modelo de generacion de imagenes Solstice 62M, un modelo text-to-image de 62 millones de parametros especializado en pixel art de 32 px. El adaptador anade un estilo visual concreto: al anteponer la etiqueta `neon sign` a cualquier caption, el sujeto se dibuja como un letrero de neon, con contornos de tubo luminoso de 1-2 px en los colores propios del sujeto, un halo suave de 1 px y un relleno oscuro, manteniendo el fondo transparente.

El LoRA se publica en formato safetensors con 2,5 millones de parametros (rank 16) y licencia Apache 2.0. Su relevancia es acotada pero clara: demuestra un flujo de trabajo de destilacion de estilo sintetico sobre un modelo pequeno, donde el dataset de entrenamiento se genera automaticamente a partir de los propios sprites del modelo base mediante un script de post-procesado, sin necesidad de datos externos ni anotaciones humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M (text-to-image, pixel art 32 px) |
| Parametros totales | 2,5 M (adaptador); el modelo base tiene 62 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en fp32 y bf16 |
| Idiomas soportados | No disponibles; las etiquetas de prompt estan en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`neon-sign.safetensors` en fp32 y `neon-sign.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixeles. El entrenamiento uso AdamW con tasa de aprendizaje 2e-4, batch de 16, 1.500 pasos y mirroring activado. La mitad de cada batch corresponde al conjunto prior: los 238 sprites planos del modelo base bajo los mismos captions sin la etiqueta activadora, para evitar que el adaptador degrade el comportamiento base cuando no se invoca el estilo.

El dataset se construyo de forma sintetica: se generaron 253 sujetos a partir de captions simples con el modelo base y un script transformo cada sprite al estilo neon (fusion de sombreado en regiones planas, conversion del contorno exterior y de los bordes entre regiones en tubos de color saturado, halo de 1 px, relleno oscuro y fondo transparente). Se conservaron 238 pares, de los cuales 24 se reservaron para validacion. La perdida de validacion en los pares retenidos bajo de 0,2243 (modelo base) a 0,1535 en el paso 750. El adaptador solo es compatible con los pesos d62-1211 del modelo base.

## Capacidades

- Generacion de imagenes text-to-image en estilo pixel art de 32 px, heredada del modelo base Solstice 62M.
- Aplicacion de un estilo neon condicionado por la etiqueta `neon sign` antepuesta al caption; la intensidad del efecto se controla con el parametro de fuerza del LoRA (0,5 efecto parcial, 1,0 efecto completo).
- Coloracion de los tubos a partir del caption: los colores descritos en el texto (por ejemplo, rana verde, pez azul con cola amarilla) determinan el color de los tubos luminosos.
- Fondo transparente: solo se dibujan el sujeto, su halo y su relleno oscuro, sin panel de fondo, lo que permite componer el resultado sobre cualquier fondo.
- Sin la etiqueta activadora, el modelo se mantiene cercano al comportamiento del modelo base.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de sprites de neon para videojuegos: el LoRA produce iconos de 32 px con contorno luminoso y fondo transparente, listos para integrarse como assets en escenas nocturnas o cyberpunk sin retoque manual.
- Composicion de letreros decorativos en interfaces: al mantener el fondo transparente, los sprites generados pueden superponerse sobre paneles, mapas o fondos arbitrarios en una UI.
- Prototipado rapido de assets para juegos indie: con 62 M de parametros y ejecucion en 1,0-1,4 GB de VRAM usando el text encoder Prism 60M, el flujo completo cabe en una GPU de consumo y permite iterar sobre decenas de captions en minutos.
- Generacion por lotes de variantes de un mismo sujeto: fijando la semilla y variando el caption se obtienen familias coherentes de sprites con el mismo estilo neon, utiles para sets de enemigos, objetos o iconos.
- Integracion en pipelines de ComfyUI: el LoRA se carga con el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros nodos de post-procesado o composicion dentro de un grafo de generacion.
- Educacion y experimentacion con LoRA: el repositorio incluye `train-config.json` y documenta el proceso completo de generacion sintetica del dataset, lo que lo convierte en un ejemplo reproducible para estudiar adaptadores de estilo de bajo rango.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida de validacion sobre 24 pares retenidos: 0,2243 para el modelo base frente a 0,1535 en el paso 750 del entrenamiento.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU para el flujo completo usando el text encoder Prism 60M en lugar del encoder por defecto (que esta restringido y requiere descarga con autorizacion).
- GPU recomendadas: cualquier GPU de consumo con al menos 2 GB de VRAM es suficiente dado el tamano del modelo base (62 M); no se dispone de datos especificos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, con margen amplio.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, nodo LoRA de Pixel Art Nodes en ComfyUI. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Solstice Neon Sign LoRA (este) | LoRA de estilo sobre Solstice 62M | 2,5 M (adaptador) | No disponible | Apache 2.0 | Estilo neon con tubos luminosos y fondo transparente |
| Solstice Rarity LoRA | LoRA de estilo sobre Solstice 62M | No disponible | No disponible | No disponible | Mantiene el sujeto coloreado y sombreado y anade un anillo de brillo; efecto distinto al de Neon Sign |
| Solstice 62M (modelo base) | Text-to-image pixel art | 62 M | No disponible | No disponible | Sin la etiqueta `neon sign` solo anade pequenos acentos neon en algunos sujetos |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Los sujetos grises y blancos (caballero, silla, calavera) quedan con rellenos gris palido y tubos blancos en lugar de relleno oscuro; el caballero resulta dificil de leer.
- Los sujetos marrones (bota, silla) producen tubos blanco calido o naranja, lo que puede alejarse del efecto neon esperado.
- Las figuras humanas o humanoides (arquero, mago) pierden los rostros y quedan como siluetas de contorno.
- El adaptador solo es compatible con los pesos d62-1211 del modelo base; no funciona con otras versiones.
- En los modelos Turbo del modelo base el efecto puede ser mas fuerte de lo esperado y requiere reducir la fuerza del LoRA.
- El text encoder por defecto esta restringido; para evitar la descarga con autorizacion hay que usar el encoder alternativo Prism 60M.
- Los prompts estan en ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos del modelo base ni del adaptador en la documentacion disponible.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base y del text encoder asociados.

## Enlaces

- Repositorio del LoRA en Hugging Face: https://huggingface.co/ThalisAI/solstice-neon-sign-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Rarity (estilo relacionado): https://huggingface.co/ThalisAI/solstice-rarity-lora
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
