# ThalisAI/solstice-scary-slider

## Resumen

Solstice Scary Slider es un adaptador LoRA de doble direccion para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion concreta es actuar como un control deslizante de estetica: con fuerzas negativas convierte un sprite en una version mas adorable (colores mas suaves, ojos grandes, sonrisa) y con fuerzas positivas lo transforma en una version mas siniestra (colores oscuros, ojos rojos brillantes, colmillos, contornos mas ásperos), manteniendo el sujeto, la pose y el contorno del sprite original.

El adaptador tiene rango 16 y 2,5 millones de parametros en fp32, y se distribuye en safetensors compatible con el formato de los LoRA propios de Solstice 62M 1.0 (release d62-1224). El rango de fuerza recomendado va de -1,5 a +1,5, con 0 equivalente bit a bit al modelo base. No requiere palabra de activacion: la fuerza del adaptador es el unico control.

Es relevante para desarrolladores de videojuegos y pipelines de generacion de sprites que necesiten variantes coherentes de un mismo asset sin reentrenar el modelo base, ya que permite derivar versiones "cute" y "terrorificas" del mismo sprite con la misma semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre modelo de difusion text-to-image para pixel art |
| Parametros totales | 2,5 M (adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible (interfaz de prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`scary-slider.safetensors` en fp32, `scary-slider.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 con 2,5 M de parametros sobre el modelo base Solstice 62M (release d62-1224, modelo Regular o "teacher"). El adaptador se aplica en inferencia con una fuerza escalar firmada: 0 reproduce el modelo base pixel a pixel, -1 produce el extremo "cute" y +1 el extremo "scary". El codigo de inferencia proviene del repositorio base (`generate.py`, `model.py`, `config.json`), con opcion de usar Solstice Prism 60M como encoder de texto en lugar del encoder gated por defecto.

Los datos de entrenamiento estan publicados en el dataset `ThalisAI/solstice-scary-slider-dataset`, con 215 sujetos, mayoritariamente animales y monstruos y algunos objetos, dibujados por el modelo base. La version d62-1224 (27-12-2026) corresponde a Solstice 62M 1.0; existe una version beta separada en `d62-1211/` para la release d62-1211. No se han especificado en la informacion disponible detalles sobre numero de tokens, receta de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de sprites pixel art a 32 px a partir de prompts en ingles, con prefijo automatico `pixel art, 32px, ` gestionado por `generate.py`.
- Control continuo de estetica mediante fuerza escalar del LoRA entre -1,5 y +1,5 (y hasta -8 a 8 en el nodo de ComfyUI).
- Preservacion del sujeto, la pose y el contorno del sprite a fuerzas de ±0,5 y ±1; a ±1,5 se redibuja mas el sprite.
- Efectos del extremo "cute": ojos grandes, sonrisas, colores pastel y, en objetos, aparicion de caras (manzanas, teteras, arboles).
- Efectos del extremo "scary": ojos rojos brillantes, colmillos, bocas abiertas, espinas y motas rojas en objetos.
- Sin palabra de activacion: cualquier fuerza distinta de cero afecta a todos los prompts, por lo que el adaptador debe cargarse solo cuando se desea aplicar el efecto.
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes, situado entre el model loader y el sampler.
- Trabaja con semillas fijas para comparar la misma generacion a lo largo del rango de fuerzas.
- No se ha documentado soporte de tool calling, agentes, vision, audio ni thinking mode (no aplica a un modelo de difusion LoRA).

## Casos de uso

- Generacion de variantes de sprites para videojuegos: a partir de un asset base y una semilla fija, producir dos versiones (aliada y enemiga, o mascota y monstruo) con la misma pose y contorno para mantener la coherencia visual dentro de un mismo nivel.
- Prototipado rapido de personajes para juegos indie: el equipo explora la estetica del proyecto moviendo el rango de fuerza entre -1,5 y +1,5 en una hoja de contactos generada con `generate.py`, sin reentrenar el modelo base.
- Produccion de assets tematicos de Halloween o terror: usar +1 o +1,5 sobre un catalogo de criaturas y objetos ya existentes para obtener variantes siniestras (ojos rojos, colmillos, espinas) sin cambiar el sujeto.
- Linea de merchandising "kawaii": generar versiones cute (fuerza -0,5 a -1,5) de criaturas y objetos para pegatinas, camisetas o iconos de interfaz donde se busca un tono amable.
- Integracion en un flujo de trabajo ComfyUI: insertar el nodo LoRA de Pixel Art Nodes entre el loader y el sampler para exponer el deslizador como parametro a artistas no tecnicos, con rango ampliado de -8 a 8.
- Automatizacion de campañas de contenido UGC: un backend que recibe el prompt y el nivel de "susto" y llama a `generate.py` con la fuerza correspondiente, manteniendo la semilla para generar pares antes/despues en una misma publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe evaluaciones cualitativas con hojas de 16 captions en dos semillas (42 y 43) y el rango completo de fuerzas, con observaciones sobre la estabilidad del sujeto en cada tramo.

## Requisitos de hardware

- Adaptador LoRA: 2,5 M de parametros en fp32 (o aproximadamente la mitad en bf16), por lo que el adaptador en si ocupa pocos MB.
- El requisito dominante es el modelo base Solstice 62M (62 M de parametros) y su encoder de texto (encoder gated por defecto o Solstice Prism 60M como alternativa).
- GPU recomendadas: no disponible en la informacion proporcionada; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible como dato explicito, aunque el tamano del modelo base (62 M) sugiere viabilidad en GPUs consumer, extremo no confirmado en la documentacion.
- Opciones de despliegue: script de inferencia propio (`generate.py` con `--lora` y `--lora-strength`), ComfyUI con Pixel Art Nodes, y carga directa de safetensors en frameworks compatibles.
- Latencia y throughput: no disponibles. No se ha verificado compatibilidad con modelos "Turbo", segun la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Scary Slider (este) | 2,5 M (LoRA rango 16) sobre 62 M | No aplica | Evaluacion cualitativa, sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Solstice Light Slider | LoRA sobre Solstice 62M | No aplica | No disponible | No disponible en la informacion | Hugging Face (ThalisAI) |
| Solstice 62M (base) | 62 M | No aplica | No disponible | No disponible en la informacion | Hugging Face (ThalisAI) |
| Otros LoRA para Solstice 62M | LoRA sobre 62 M | No aplica | No disponible | No disponible en la informacion | Listado publico de adaptadores del modelo base |

## Limitaciones y advertencias

- A fuerzas de ±1,5 se redibuja sustancialmente el sprite: el sujeto y la pose pueden cambiar (por ejemplo, un caballero se convierte en uno mas regordete con un acompaneante rosa). Para ediciones fieles al sprite base, limitar a ±1 o menos.
- No hay palabra de activacion: cualquier fuerza distinta de cero modifica todos los prompts, de modo que el adaptador debe cargarse solo cuando se quiere el efecto.
- El extremo "cute" añade caras a objetos inanimados (manzanas, setas, teteras, arboles); si se busca solo suavizar el objeto sin rostro, usar -0,5.
- El extremo "scary" tiende a anadir rojo: ojos rojos en animales y personas, motas rojas en manzanas y botas, fruta roja en arboles a +1,5. Una tetera blanca adquiere un patron azul en el lado scary desde +0,5.
- El brillo forma parte del efecto: el lado scary oscurece y el lado cute aclara y anade tono rosado; para controlar la luminosidad por separado, combinar con el Light Slider.
- Los archivos solo son compatibles con los pesos d62-1224 (1.0); la carpeta `d62-1211/` contiene la version beta para la release anterior.
- Los modelos Turbo no han sido comprobados con la version 1.0.
- Sesgos conocidos, riesgo de alucinacion y cobertura de idiomas no documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, se recomienda verificar los terminos del modelo base y del encoder de texto gated para uso comercial en produccion.
- El repositorio tiene un tamano declarado de 0,0 GB y ninguna descarga registrada en el momento de la consulta, por lo que conviene validar la integridad de los archivos antes de integrarlo en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-scary-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset de entrenamiento: https://huggingface.co/datasets/ThalisAI/solstice-scary-slider-dataset
- Solstice Prism 60M (encoder de texto alternativo): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice Light Slider: https://huggingface.co/ThalisAI/solstice-light-slider
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=scary
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
