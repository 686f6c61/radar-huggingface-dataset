# ThalisAI/solstice-woodblock-print-lora

## Resumen

Solstice Woodblock Print LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI para el modelo de generacion de imagenes Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en pixel art de 32x32. El adaptador transforma cualquier caption en una escena completa de grabado japones (ukiyo-e) con olas espumosas, montanas nevadas, ramas de cerezo o puentes rojos en una paleta plana de indigo, bermellon y crema, manteniendo el sujeto centrado con su forma y colores originales.

El LoRA se activa anteponiendo el token `woodblock print` al caption y funciona a partir de una fuerza de 0.5, con efecto completo entre 0.75 y 1.0. Es relevante porque demuestra una tecnica de destilacion de estilo sobre un modelo de difusion muy pequeno (62M), entrenado con sprites sinteticos redibujados por un modelo de imagen mayor (Krea 2) y sin necesidad de datasets fotograficos etiquetados manualmente.

El adaptador ocupa 2.5 millones de parametros en fp32 (con version bf16 a la mitad de tamano) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | 2.5M (adaptador); modelo base: 62M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`woodblock-print.safetensors`, `woodblock-print.bf16.safetensors`) |

Especificaciones adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA | 16 |
| Capas adaptadas | todas las lineales de atencion y MLP, mas las capas de pixel |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211) |
| Version | d62-1211 (2026-12-17) |
| Resolucion de salida | 32x32 pixeles |
| Trigger token | `woodblock print` |
| Fuerza recomendada | 0.75 a 1.0 (efecto completo); 0.5 efecto parcial |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base Solstice 62M, ademas de las capas de pixel que generan la imagen. El modelo base es un modelo de difusion de 62 millones de parametros para pixel art de 32x32. El LoRA se entrena con AdamW a tasa de aprendizaje 2e-4, batch de 16, 1,500 pasos y mirroring activado. La mitad de cada batch corresponde al conjunto prior: los sprites planos del modelo base sin el trigger, lo que ancla el adaptador para que los prompts sin trigger no se desvien del comportamiento original.

Los datos de entrenamiento se generaron de forma sintetica: los sprites del propio modelo base se ampliaron y redibujaron con Krea 2 y el LoRA de pixel art de ThalisAI (image-to-image a fuerza 0.9), con prompts que describian un paisaje de grabado japones (ola con espuma, montana nevada, ramas de cerezo, puente rojo entre pinos) en indigo, bermellon y crema con contornos oscuros y sin texto. Cada sprite redibujado se volvio a leer como 32x32. El LoRA se entreno sobre el sprite redibujado bajo el caption plano (incluyendo palabras de color) con el trigger antepuesto; los sprites planos bajo los mismos captions sin trigger forman el conjunto prior. Un 10% de los pares se reservo para validacion y ningun sujeto de las imagenes de muestra aparece en el conjunto de entrenamiento. Los redibujados se verificaron para evitar pintura fuera de la rejilla de pixeles.

## Capacidades

- Generacion text-to-image de pixel art a 32x32 con estilo de grabado japones (ukiyo-e).
- Aplicacion de estilo mediante trigger token `woodblock print` antepuesto al caption.
- Control de intensidad del estilo mediante `--lora-strength` (0.5 a 1.0).
- Generacion de escenas completas que llenan el tile (fondo opaco, sin transparencia a fuerza 0.75 o superior).
- Fondos variables segun el sujeto: olas, montanas nevadas, cerezos, pinos y puentes rojos.
- Conservacion del sujeto centrado con su forma y colores originales del modelo base.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y requiere bajar la fuerza).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Soporte de prompts con descripcion de color, vista y orientacion del sujeto.

## Casos de uso

- Generacion de sprites de escena para videojuegos 2D: el modelo produce tiles de 32x32 completamente opacos con fondos de grabado japones, utiles como scene cards o iconos con fondo en lugar de sprites recortados, listos para integrarse en un atlas de texturas.
- Creacion de fondos decorativos para interfaces retro: a fuerza 1.0 cada tile se llena con una escena de olas, montanas o cerezos en paleta indigo/bermellon/crema, adecuada para pantallas de titulo o paneles de menu en juegos pixel art.
- Prototipado rapido de assets con tematica japonesa: anteponiendo `woodblock print` a un caption existente se obtiene una variante estilizada sin reentrenar, lo que permite explorar direcciones artisticas en minutos con un modelo de 62M que cabe en GPU de consumo.
- Generacion por lotes en pipelines de CI/CD de contenido: el adaptador pesa 2.5M parametros y el modelo base 62M, por lo que se puede ejecutar en 1.0 a 1.4 GB de VRAM con el text encoder Prism 60M, facilitando la generacion automatizada de variantes de estilo en servidores modestos.
- Ilustracion de escenas para fichas o cartas de juego: el sujeto se mantiene centrado y con sus colores mientras el fondo aporta el motivo de grabado, lo que encaja con el formato de scene card descrito en la model card.
- Experimentacion en investigacion sobre destilacion de estilo: el LoRA sirve como caso de estudio reproducible de entrenamiento de estilo sintetico (redibujado con Krea 2, conjunto prior del 50%, validacion del 10%) sobre un modelo de difusion pequeno.
- Personalizacion de sprites existentes en ComfyUI: cargando el LoRA con el nodo de Pixel Art Nodes se puede aplicar el estilo a captions ya definidos dentro de un flujo de trabajo visual sin escribir codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye observaciones cualitativas sobre seeds 42 y 43: a fuerza 0.75 aproximadamente un tercio de los tiles se llena por completo, mientras que a 1.0 la escena completa aparece en todos los sujetos; los prompts sin trigger se mantienen cercanos al modelo base y los sprites conservan la transparencia.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.0 a 1.4 GB de GPU con el text encoder Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto esta restringido (gated) y no se detalla su requisito de memoria.
- GPU recomendadas: cualquier GPU con al menos 1.5 GB de VRAM; el modelo base de 62M y el adaptador de 2.5M son lo suficientemente pequenos para GPUs de consumo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) gracias al bajo consumo de memoria.
- Opciones de despliegue: script `generate.py` del repositorio base con flags `--lora` y `--lora-strength`; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Woodblock Print LoRA | 2.5M (adaptador) + 62M base | LoRA de estilo sobre difusion | 32x32 | Apache 2.0 | Hugging Face |
| Solstice 62M Pixel Art (base) | 62M | Difusion text-to-image | 32x32 | Apache 2.0 | Hugging Face |
| Krea 2 Pixel Art LoRAs | no disponible | LoRA de pixel art sobre Krea 2 | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento cuantitativo para comparar con alternativas; la comparativa se limita a parametros, tipo, licencia y disponibilidad. El LoRA de Woodblock Print es un adaptador especifico de estilo que depende del modelo base Solstice 62M, mientras que los LoRA de Krea 2 operan sobre un modelo de imagen mayor y se usaron como herramienta de generacion de datos durante el entrenamiento de este adaptador.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos del release d62-1211 de Solstice 62M; no funciona con otras versiones del modelo base.
- A fuerza 0.75 o superior no hay fondo transparente: el tile es completamente opaco, por lo que no sirve como sprite recortado.
- A fuerza 0.75 aproximadamente un tercio de los tiles no se llenan por completo; se recomienda 1.0 para escena completa en todos los sujetos.
- En los modelos Turbo de Solstice el efecto puede ser mas fuerte de lo esperado y requiere reducir la fuerza del adaptador.
- Los prompts sin el trigger `woodblock print` permanecen cercanos al modelo base; el estilo no se aplica de forma implicita.
- El text encoder por defecto del modelo base esta restringido (gated); para evitar la descarga restringida hay que usar `--text-encoder prism-60m`.
- La resolucion de salida esta fijada en 32x32 pixeles; no se documenta soporte para resoluciones mayores.
- No se han publicado benchmarks cuantitativos ni evaluaciones de sesgo; el modelo se entreno con datos sinteticos generados por Krea 2, lo que puede heredar sesgos del generador de datos.
- Riesgo de alucinacion en el sentido de que el redibujado sintetico puede introducir artefactos o elementos no solicitados en el fondo; la model card indica que los redibujados se verificaron para evitar pintura fuera de la rejilla, pero no se detalla el proceso de control de calidad.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se respeten las condiciones de atribucion de la licencia.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-woodblock-print-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=woodblock-print
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
