# zuraxe/drasna-renderoverse-illustrious-lora

## Resumen

Drasna - Pokemon es un adaptador LoRA de personaje para modelos de difusion de imagenes basados en SDXL, concretamente para la familia Illustrious XL. Lo desarrolla NSFWstudio y se distribuye a traves de la plataforma Renderoverse; el repositorio de Hugging Face es un espejo que preserva los pesos originales de la version 1.0.0 sin modificarlos. El modelo resuelve un problema acotado: reproducir de forma consistente el personaje Drasna (Pokemon) y su vestuario en generaciones texto-a-imagen, algo que un checkpoint generico no garantiza.

Tecnicamente no es un modelo autonomo, sino un adaptador de bajo rango que se carga sobre un checkpoint SDXL compatible. El archivo safetensors ocupa 185.719.296 bytes (unos 177 MB) y sus metadatos identifican como base AnyIllustrious XL v011 / SDXL. No se publican parametros, contexto ni idiomas porque no aplican a este tipo de artefacto.

Su relevancia es practica para quien trabaja con pipelines de generacion de imagenes y necesita un personaje concreto con una etiqueta de activacion estable. Conviene tener presente que el repositorio esta marcado como no apto para todas las audiencias y que la licencia MIT del adaptador no concede derechos sobre el personaje ni sobre las marcas de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / Illustrious XL; no es un checkpoint autonomo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors (fp16 habitual en LoRA SDXL, no confirmado) |
| Idiomas soportados | no disponible (los prompts dependen del codificador de texto del checkpoint base) |
| Licencia | MIT |
| Formato de pesos | safetensors (185.719.296 bytes; SHA-256 `73145f310d4f98203e878f9b1bc1354e750d72fa77738dfb489dcefbdac37cf9`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de personaje para SDXL, pensado para cargarse sobre un checkpoint de la familia Illustrious XL (la model card cita AnyIllustrious XL v011). Los metadatos embebidos en el archivo identifican esa base, y el autor indica que el adaptador incluye dos activadores: `drasna_renderoverse` para el personaje y `Drasnaoutfit` para el vestuario. El tamano del archivo es coherente con un adaptador de rango bajo sobre el UNet de SDXL.

No se detalla el numero de imagenes de entrenamiento, la composicion del dataset, el rango del LoRA ni si hubo tecnicas de regularizacion o captions automaticos. La model card senala que el conjunto de entrenamiento incluye imagenes con y sin ropa, motivo por el que el repositorio se marca como no apto para todas las audiencias. Tampoco se documenta ninguna innovacion tecnica adicional: es un adaptador convencional, sin decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Generacion de imagenes de un personaje concreto (Drasna, Pokemon) mediante la etiqueta de activacion `drasna_renderoverse`.
- Control del vestuario del personaje mediante la etiqueta `Drasnaoutfit`.
- Integracion en flujos texto-a-imagen basados en SDXL e Illustrious XL.
- Compatibilidad con ComfyUI mediante el nodo Load LoRA, ajustando la fuerza del adaptador segun checkpoint y prompt.
- Composicion con otros LoRA y con el prompt del checkpoint base, al ser un adaptador y no un modelo cerrado.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o video.

## Casos de uso

- Ilustracion de fan art: cargar el LoRA en ComfyUI junto a un checkpoint Illustrious XL y usar `drasna_renderoverse` en el prompt para obtener variaciones consistentes del personaje en distintas poses y escenas.
- Creacion de fichas de personaje: generar un conjunto de imagenes con el mismo personaje y vestuario (`Drasnaoutfit`) para documentacion, wikis o material de referencia interno.
- Prototipado de narrativa visual: producir ilustraciones de escenas para comics o storyboards donde el personaje debe mantenerse reconocible entre viñetas.
- Pruebas de pipelines de difusion: usar el adaptador como caso de prueba reproducible para validar la carga de LoRA, la fuerza del adaptador y la resolucion de conflictos entre etiquetas en un entorno SDXL.
- Personalizacion de contenido para comunidades: generar material grafico tematico para foros o redes centradas en Pokemon, respetando la licencia MIT del adaptador y los derechos de terceros sobre el personaje.
- Comparacion de checkpoints base: evaluar como se comporta el mismo LoRA sobre distintas variantes de Illustrious XL para decidir que checkpoint usar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluye ninguna evaluacion de calidad de imagen con este espejo.

## Requisitos de hardware

- El adaptador pesa unos 177 MB, por lo que el requisito real lo marca el checkpoint SDXL base, no el LoRA.
- VRAM estimada para inferencia con SDXL en fp16: en torno a 8-12 GB, segun resolucion, batch y optimizaciones del sampler.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para mayor throughput; tarjetas de 8 GB pueden funcionar con offloading o cuantizacion del checkpoint base.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM, siempre que el checkpoint base se gestione con las optimizaciones adecuadas.
- Opciones de despliegue: ComfyUI (ruta `ComfyUI/models/loras`), Automatic1111/Forge y otros frontends compatibles con LoRA SDXL; el autor documenta explicitamente ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drasna - Pokemon (este) | LoRA de personaje | SDXL / Illustrious XL | 185,7 MB | MIT | Hugging Face (espejo) y Renderoverse |
| LoRA de personaje SDXL genericos | LoRA de personaje | SDXL | variable | variable | Civitai y otros repositorios |
| Checkpoint Illustrious XL | Checkpoint completo | SDXL | varios GB | variable | Hugging Face |
| Checkpoint SDXL base | Checkpoint completo | SDXL | varios GB | CreativeML Open RAIL++-M | Hugging Face |

No se dispone de datos de rendimiento comparativo entre este adaptador y otras alternativas de personaje, por lo que la comparacion se limita a tipo de artefacto, base, tamano y licencia.

## Limitaciones y advertencias

- Es un adaptador, no un checkpoint: sin un modelo base SDXL/Illustrious XL compatible no genera nada por si solo.
- La calidad y el parecido del personaje dependen del checkpoint base, del prompt, de la fuerza del LoRA y de los ajustes del sampler; no hay evaluacion publicada.
- El repositorio esta marcado como no apto para todas las audiencias por incluir imagenes de entrenamiento sin ropa; conviene filtrar su uso en entornos profesionales o públicos.
- La licencia MIT cubre el adaptador, pero no concede derechos sobre el personaje Drasna, Pokemon ni las marcas asociadas; no es un lanzamiento oficial de los titulares de derechos.
- Riesgo de alucinacion visual y de deriva del personaje fuera de la distribucion de entrenamiento, especialmente con prompts muy alejados del estilo del dataset.
- No hay informacion sobre sesgos del dataset ni sobre el numero y diversidad de las imagenes de entrenamiento.
- El autor original es NSFWstudio; al redistribuir hay que conservar el credito y los avisos de licencia.
- Fecha de creacion del repositorio registrada como 2026-11-16, dato que conviene verificar antes de citarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zuraxe/drasna-renderoverse-illustrious-lora
- Listado original en Renderoverse: https://renderoverse.com/model/drasna-pokemon
- Plataforma Renderoverse: https://renderoverse.com/
