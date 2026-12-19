# Xsfrsg/Transfont

## Resumen

TransFont es un conjunto de 14 adaptadores LoRA para el modelo de difusion FLUX.2 Klein Base 4B, desarrollado por Wuyang Luo, Yiwei Qu y Su Yang y aceptado en AAAI 2027. Su proposito es convertir una mascara de glifo (una letra o simbolo en blanco sobre fondo negro) y una imagen de referencia de material en un PNG transparente con tipografia estilizada, por ejemplo una letra con textura de llama, agua, hielo o vidrio.

El problema que resuelve es la generacion de tipografia transparente de alta calidad a partir de un unico ejemplo de referencia, algo que los modelos de difusion convencionales no cubren bien porque generan imagenes opacas RGB. TransFont aborda esto con dos familias de adaptadores: los LoRA RGBA, que generan color y opacidad en dos paneles que luego se combinan en un PNG con canal alfa, y los LoRA BSG (Boundary Stylization Guidance), que editan opcionalmente la mascara de entrada para que los bordes del glifo se extiendan o deformen segun el material.

Es relevante porque demuestra que un adaptador ligero (unos 38,5 MB por LoRA) sobre un modelo base de 4B parametros puede resolver una tarea de diseno grafico muy especifica con muy pocos pasos de inferencia (8 por etapa) y sin reentrenar el modelo base. La licencia Apache 2.0 y la disponibilidad del codigo en GitHub facilitan su adopcion en flujos de produccion de diseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelo de difusion FLUX.2 Klein Base 4B |
| Parametros totales | Modelo base: 4B (aproximado, segun nombre del modelo); cada LoRA: ~38,5 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors) |

## Arquitectura y entrenamiento

TransFont no es un modelo independiente sino un conjunto de adaptadores LoRA (Low-Rank Adaptation) que se aplican sobre FLUX.2 Klein Base 4B, un modelo de difusion de la familia FLUX.2 de Black Forest Labs. El pipeline es de image-to-image: recibe una mascara de glifo y una imagen de referencia de material, y genera una imagen con el glifo estilizado.

La innovacion tecnica principal es la descomposicion en dos etapas. La etapa RGBA genera dos paneles (color y opacidad) que el script de inferencia combina en un PNG transparente. La etapa BSG (Boundary Stylization Guidance) es opcional y edita la mascara de entrada antes de la generacion RGBA, permitiendo controlar cuanto se extienden los bordes del glifo (por ejemplo, las puntas de una llama) mediante el parametro `--bsg-strength`. El entrenamiento se realiza a partir de un unico ejemplo de referencia por material, segun indica el titulo del trabajo. No se dispone de datos sobre el numero de tokens, composicion del dataset ni si se uso RLHF o DPO, ya que es un modelo de difusion y no de lenguaje.

## Capacidades

- Generacion de tipografia transparente (RGBA) a partir de una mascara de glifo y una referencia de material.
- Estilizacion de bordes controlable mediante el adaptador BSG y el parametro `--bsg-strength`.
- 14 adaptadores LoRA para distintos materiales: acid glass, bubble (dos variantes), flame, glass, ice, plastic, ribbon (dos variantes), smoke, tape y water.
- Procesamiento por lotes de carpetas de glifos mediante `--mask-dir`.
- Inferencia rapida: 8 pasos por etapa en los ejemplos.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues, al ser un modelo de imagen.

## Casos de uso

- Diseno de logotipos y letras corporeas: el modelo permite generar variantes de una letra con textura de llama, agua o vidrio a partir de una sola referencia, acelerando la exploracion creativa en estudios de diseno.
- Creacion de assets para videojuegos: se pueden generar iconos y titulos transparentes con efectos de material (hielo, plastico, cinta) listos para superponer en escenas, gracias a la salida RGBA directa.
- Produccion de carteleria y merchandising: a partir de una mascara de texto y una foto de referencia de material, se obtienen PNG transparentes con acabados realistas para camisetas, pegatinas o vinilos.
- Automatizacion de branding en redes sociales: el pipeline por lotes (`--mask-dir`) permite procesar alfabetos completos con un estilo coherente, util para generar kits de tipografia estilizada.
- Prototipado de efectos de titulos para cine y motion graphics: la etapa BSG permite controlar la extension de los bordes (por ejemplo, puntas de llama) para integrar el texto en composiciones sin trabajo manual de mascaras.
- Generacion de tipografia accesible para interfaces: al producir PNG transparentes con canal alfa, los glifos se pueden superponer sobre fondos dinamicos en aplicaciones y webs sin recortes manuales.
- Investigacion en generacion de tipografia: el modelo sirve como base para experimentar con estilizacion de bordes y aprendizaje a partir de un unico ejemplo, con codigo y referencias de material publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros, por lo que se estima un consumo moderado, pero no hay cifras confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible. El codigo requiere PyTorch y TorchVision con CUDA, pero no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no disponible; no se confirma si cabe en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: el flujo oficial usa el script `transfont.infer` del repositorio de GitHub con la libreria diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponible; los ejemplos usan 8 pasos por etapa, lo que sugiere inferencia rapida, pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TransFont (LoRA sobre FLUX.2 Klein Base 4B) | Base 4B + LoRA ~38,5 MB | No aplica (imagen) | Sin benchmarks publicados | Apache 2.0 | Hugging Face y GitHub |
| FLUX.2 Klein Base 4B | 4B | No aplica (imagen) | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de tipografia generativa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de generacion de tipografia transparente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al ser un modelo de difusion, puede generar texturas o bordes no fieles a la referencia; los cambios de borde del BSG son no lineales y valores altos de `--bsg-strength` pueden cerrar huecos entre trazos.
- Limitaciones de contexto o idioma: no aplica contexto de texto; los idiomas no estan disponibles. La entrada debe ser una mascara de glifo en blanco sobre fondo negro.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base FLUX.2 Klein Base 4B tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: es necesario descargar el modelo base por separado; se recomienda usar un directorio de salida nuevo en cada ejecucion; el efecto de `--bsg-strength` varia segun material y glifo; no hay benchmarks publicados que respalden calidad objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/Xsfrsg/Transfont
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Pagina del proyecto: https://transfont.github.io/
- Codigo fuente: https://github.com/xsfrsg/Transfont
- Referencias de material: https://github.com/xsfrsg/Transfont/tree/main/style
- Imagen teaser: https://raw.githubusercontent.com/xsfrsg/Transfont/6655c8550f5fa0b22c04db2df73df33d65863515/assets/teaser.jpg
