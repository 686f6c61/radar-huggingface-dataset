# Rupert-Griffin12/Naidan-AsianAthMan

## Resumen

Naidan-AsianAthMan es un LoRA de generación de imagen texto-a-imagen orientado a la representación de hombres jóvenes de Asia Oriental (18–25 años) con estética natural y contextos deportivos y ocupacionales. Lo publica el usuario Rupert-Griffin12 dentro de su serie "Naidan" de adaptadores de personajes y vestuario, y se distribuye como archivos de pesos únicos (diffusion-single-file) compatibles con ComfyUI y con dos checkpoints base distintos: Krea 2 y MOSS Image.

El modelo resuelve un problema concreto de los pipelines de difusión: la deriva hacia rostros "de influencer" excesivamente pulidos y homogéneos cuando se generan retratos asiáticos. El autor indica que el conjunto de entrenamiento prioriza apariencias deportivas, universitarias y profesionales (bomberos, policías, repartidores), e incluye tanto primeros planos como cuerpos completos.

Es relevante ahora por su formato de despliegue ligero (228,6 MB y 148,7 MB según la versión), su integración directa en ComfyUI y una licencia personalizada MITNC-1.0 que conviene revisar antes de uso comercial. No es un modelo de lenguaje ni un transformer de texto: es un adaptador LoRA para modelos de difusión, por lo que las métricas habituales de LLM no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion texto-a-imagen (checkpoints base Krea 2 y MOSS Image) |
| Parametros totales | no disponible (el autor solo publica el tamano de los ficheros de pesos: 228,6 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; el checkpoint base de Krea 2 usado en los ejemplos es `darkbeast3_krea2_fp8`) |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | MITNC-1.0 (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | safetensors (diffusion-single-file) |
| Trigger word | `AsianAthMan` (Krea 2) / `asianathman` (MOSS Image) |
| Tamano del repositorio | 0,4 GB |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos del entrenamiento (número de tokens, composición del dataset, resolución de entrenamiento, uso de regularización o de RLHF/DPO) en la información proporcionada. Lo que sí consta es que se trata de un LoRA, es decir, un adaptador de bajo rango que se aplica sobre un checkpoint de difusión preentrenado sin modificar sus pesos completos. El nombre de fichero de la versión de Krea 2 (`AsianAthMan_-_Natural_Athletic_East_Asian_Men_epoch_10_1--v3205617.safetensors`) sugiere un entrenamiento de 10 épocas.

El autor documenta dos versiones alojadas en el mismo repositorio, cada una pensada para un checkpoint base distinto: Krea 2 (trigger `AsianAthMan`) y MOSS Image (trigger `asianathman`). El conjunto de entrenamiento se describe cualitativamente como centrado en personajes atléticos de 18–25 años de Asia Oriental, con figuras de estudiantes universitarios, bomberos, policías y repartidores, y con cobertura tanto de retratos en primer plano como de cuerpo entero. El objetivo declarado es evitar el rostro "de influencer" hiperprocesado y producir una apariencia limpia y natural.

Un detalle relevante para la reproducibilidad: las notas de la versión de Krea 2 remiten a una versión posterior alojada en otra entrada de Civitai (modelVersionId 3408191) que, según el autor, es mejor pero no se publica aquí porque no se entrenó con el mismo dataset.

## Capacidades

- Generación de imágenes texto-a-imagen de hombres jóvenes de Asia Oriental de 18–25 años, con rasgos faciales diferenciados.
- Retratos en primer plano y planos de cuerpo entero, según se documenta en el conjunto de entrenamiento.
- Representación de contextos deportivos y ocupacionales: atletismo, campus universitario, bomberos, policía, reparto.
- Variación de peinados y rasgos faciales mediante instrucciones explícitas en el prompt.
- Condicionamiento por trigger word: `AsianAthMan` en Krea 2 y `asianathman` en MOSS Image.
- Compatible con ComfyUI y con el formato diffusion-single-file.
- Prompts en chino e inglés (idiomas declarados: zh, en).
- Control de intensidad del adaptador mediante el peso de LoRA (los ejemplos registrados usan 0,8 y 0,6).
- No soporta tool calling, razonamiento multi-paso ni capacidades de agente: no es un modelo de lenguaje.

## Casos de uso

- Ilustración editorial y de prensa: generar retratos de deportistas o estudiantes universitarios asiáticos con apariencia creíble para acompañar artículos, gracias al sesgo del entrenamiento hacia figuras atléticas y de campus.
- Creación de personajes consistentes para cómic o novela gráfica: el trigger word permite invocar un estilo de personaje reproducible entre viñetas, alternando primeros planos y cuerpo entero.
- Prototipado de vestuario deportivo: generar figuras con ropa de entrenamiento en contextos de gimnasio o pista para validar conceptos de diseño antes de producir muestras físicas.
- Storyboards y previsualización audiovisual: obtener planos de referencia de personajes con ocupaciones concretas (bombero, repartidor, policía) para equipos de dirección de arte.
- Composición de escenas con múltiples personajes diferenciados: el autor recomienda especificar a cada adulto su deporte, ubicación, peinado y rasgos faciales, lo que encaja con la generación de plantillas de casting o fichas de personaje.
- Integración en pipelines de ComfyUI: el formato diffusion-single-file y los ficheros de 148–229 MB permiten cargarlo como nodo LoRA en flujos de generación por lotes sin añadir un checkpoint completo.
- Ajuste fino de modelo base: como adaptador LoRA sobre Krea 2 o MOSS Image, sirve de punto de partida para derivar variantes con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta parámetros de inferencia de las imágenes de muestra, no métricas cuantitativas de calidad (FID, CLIP score, evaluaciones humanas, etc.).

Parámetros de muestra registrados por el autor:

| Version | Checkpoint base | Peso LoRA | Steps | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast3_krea2_fp8` | 0,8 | 22 | 1,5 | Euler · simple |
| MOSS Image | `pornmasterMoss_v1` | 0,6 | 30 | 3 | Euler · simple |

En ambos casos las muestras cargan además otros LoRA junto al adaptador principal (marcados con "＋" en la model card).

## Requisitos de hardware

- VRAM para el adaptador: los pesos pesan 228,6 MB (Krea 2) y 148,7 MB (MOSS Image), por lo que el LoRA en sí cabe en cualquier GPU; el requisito dominante es el del checkpoint base de difusión que se cargue.
- No hay cifras de VRAM del checkpoint base ni de resolución máxima de generación en la información proporcionada.
- GPU recomendadas: no disponible en la documentación del modelo. La carga del adaptador no exige GPU de datacenter; el límite práctico lo marca el modelo base elegido.
- Cabe en GPU de consumo en tanto en cuanto lo haga el checkpoint base: el LoRA añade menos de un cuarto de gigabyte a los pesos.
- Opciones de despliegue: ComfyUI es el entorno previsto (etiqueta `comfyui`), con soporte de ficheros `diffusion-single-file`. El autor referencia una guía de uso y los ficheros de verificación SHA-256.
- Latencia y throughput: no disponible. Los únicos datos de cómputo publicados son los pasos y el CFG de las muestras (22 pasos con CFG 1,5 en Krea 2; 30 pasos con CFG 3 en MOSS Image).

## Comparativa con modelos similares

| Modelo | Categoria | Base | Tamano del adaptador | Trigger word | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-AsianAthMan | LoRA de personaje (Krea 2 / MOSS Image) | Krea 2 y MOSS Image | 228,6 MB y 148,7 MB | `AsianAthMan` / `asianathman` | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-RealSportsMale | LoRA de personaje | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Naidan-US-Campus-sportmale | LoRA de personaje | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Naidan-CollegeMale-Multifunction | LoRA de personaje | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Naidan-HotNerd-CollegeEngineeringmale | LoRA de personaje | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Naidan-Tracksuit | LoRA de vestuario | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

Los cinco modelos de la tabla pertenecen a la misma serie del mismo autor y se listan como "obras relacionadas" en la model card; sus datos técnicos no están incluidos en la información disponible. No se dispone de comparación cuantitativa de rendimiento frente a terceros.

## Limitaciones y advertencias

- Licencia MITNC-1.0 (etiquetada como `license: other` en Hugging Face): no se documenta el texto de la licencia en la información disponible; hay que leerla antes de cualquier uso comercial.
- Las notas de la versión de Krea 2 recomiendan explícitamente usar otra entrada más reciente (civitai.com/models/3004112?modelVersionId=3408191) por ser mejor, aunque el autor no la publica como versión de esta ficha por haber cambiado el dataset de entrenamiento.
- Sesgos conocidos: el dataset se centra en un rango de edad (18–25) y un conjunto acotado de ocupaciones (atletas, universitarios, bomberos, policías, repartidores), lo que restringe la variedad de contextos y tipos corporales reproducibles.
- La model card enfatiza que todos los sujetos son adultos claramente identificados; conviene no relajar esa condición en los prompts.
- Riesgo de alucinación visual y de deriva estilística: los ejemplos registrados combinan otros LoRA, por lo que parte del resultado de las muestras no es atribuible solo a este adaptador.
- Reposo de temperatura de calidad: no se han publicado métricas objetivas ni eval uaciones humanas, de modo que la calidad relativa frente a otros LoRA de personaje no está documentada.
- El adaptador está acoplado a checkpoints concretos (Krea 2 y MOSS Image); usarlo sobre otras bases no está soportado por el autor.
- La model card menciona en los parámetros de ejemplo un checkpoint base con nombre explícito de contenido para adultos; el uso debe evaluarse en consecuencia.
- Uso en producción: sin garantías de consistencia de identidad entre generaciones ni de cumplimiento normativo en jurisdicciones concretas.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-AsianAthMan
- Licencia (MITNC-1.0): https://huggingface.co/Rupert-Griffin12/Naidan-AsianAthMan/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-AsianAthMan/blob/main/SHA256SUMS.txt
- Peso Krea 2 (228,6 MB): https://huggingface.co/Rupert-Griffin12/Naidan-AsianAthMan/resolve/main/AsianAthMan_-_Natural_Athletic_East_Asian_Men_epoch_10_1--v3205617.safetensors
- Peso MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-AsianAthMan/resolve/main/asianathman--v3417167.safetensors
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2839911
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie "People & Wardrobe": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/people
- Serie "Campus & sport": https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/people/people-sport
- Collección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-07-people-and-wardrobe-6b339d4abcea3e87479c06fe
- Ficha original en Civitai: https://civitai.com/models/2839911
- Versión Krea 2 en Civitai: https://civitai.com/models/2839911?modelVersionId=3205617
- Versión MOSS Image en Civitai: https://civitai.com/models/2839911?modelVersionId=3417167
- Versión posterior recomendada por el autor: https://civitai.com/models/3004112?modelVersionId=3408191
- Muestras en Civitai: https://civitai.com/images/146219997 · https://civitai.com/images/146219999 · https://civitai.com/images/146219977 · https://civitai.com/images/139759006 · https://civitai.com/images/138995609
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-RealSportsMale · https://huggingface.co/Rupert-Griffin12/Naidan-US-Campus-sportmale · https://huggingface.co/Rupert-Griffin12/Naidan-CollegeMale-Multifunction · https://huggingface.co/Rupert-Griffin12/Naidan-HotNerd-CollegeEngineeringmale · https://huggingface.co/Rupert-Griffin12/Naidan-Tracksuit
