# Valerois/Refraction-20B-Preview-GGUF

## Resumen

Refraction 20B Preview es un ajuste fino (fine-tune) del modelo open-weight gpt-oss-20b de OpenAI, desarrollado por Valerois. Está orientado a tareas creativas y de agente con herramientas reales: construcción de escenas en Blender, diseño web, scripting de aplicaciones Adobe, edición de vídeo con FFmpeg, animación de vídeo HTML y edición de fotografía. Se distribuye exclusivamente en formato GGUF MXFP4 de 12,1 GB, pensado para ejecutarse en una única GPU de 16 GB con contexto de 64k.

El modelo parte de la arquitectura MoE de gpt-oss-20b (20.914.757.184 parámetros totales) y se entrena mediante QLoRA (rango 16, alpha 32) sobre atención y expertos MoE, con 108,7 millones de tokens y 45.514 ejemplos empaquetados a 32k. Casi la mitad de los tokens (47 %) provienen de autodestilación del modelo base, lo que preserva conocimiento general y razonamiento mientras el resto del mix enseña habilidades nuevas.

Es relevante porque demuestra un patrón de ajuste fino de subconjunto de parámetros sobre un MoE grande con presupuesto de cómputo reducido (4 h 41 min en GPUs L40S), y porque publica resultados honestos de mejora y degradación: gana en tareas creativas y agénticas, pero pierde capacidad en matemáticas de competición. Es una preview, con descargas y likes nulos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64k, configurado en llama.cpp) |
| Tipos de cuantizacion | MXFP4 (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (MXFP4), 12,1 GB |

## Arquitectura y entrenamiento

Refraction hereda la arquitectura del gpt-oss-20b de OpenAI, un transformer con mezcla de expertos (MoE) y plantilla de chat Harmony con ajuste de esfuerzo de razonamiento. El ajuste se realizó con QLoRA de rango 16 y alpha 32, aplicado a las capas de atención y a los expertos MoE, con learning rate 5e-5 durante una época. El entrenamiento consumió 108,7 millones de tokens en 45.514 ejemplos empaquetados a 32k, con 6.157 pasos y una pérdida final de entrenamiento de 0,77, ejecutado en 4 h 41 min sobre GPUs NVIDIA L40S en AWS.

La composición del dataset combina un 47 % de autodestilación (respuestas del modelo base a prompts del pool, conservadas solo si terminan limpiamente), junto con trazas verificadas de agente y código, seguimiento de instrucciones, razonamiento matemático y científico, diseño 3D y de interfaz, y datos propios creativos y de identidad. El resultado se publica como pesos fusionados en un único GGUF MXFP4. No se menciona decodificación especulativa ni atención lineal; la innovación principal es el uso de autodestilación para anclar el conocimiento del base y el entrenamiento selectivo de expertos MoE con QLoRA.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones multi-turno.
- Razonamiento con modo de pensamiento y ajuste de esfuerzo (`reasoning_effort` en niveles medium y high), con presupuesto de tokens de pensamiento (32k observados en las pruebas).
- Generación de código y scripting: scripts para aplicaciones Adobe, HTML, FFmpeg y automatización.
- Diseño web y de interfaz: generación de páginas y componentes.
- Creación 3D: construcción de escenas en Blender mediante herramientas.
- Edición de vídeo con FFmpeg y animación de vídeo HTML.
- Edición de fotografía.
- Uso como agente con herramientas reales (tool calling / function calling) en entorno de sandbox.
- Identidad propia: responde que es Refraction / Valerois y que deriva de gpt-oss-20b (35 de 50 prompts correctos).
- Capacidades multilingües limitadas a inglés y turco.

## Casos de uso

- Automatización de diseño web: el modelo genera HTML y componentes de interfaz a partir de instrucciones, con una puntuación de 75,8 en el dominio de diseño web del Valerois Creative Bench, muy por encima del base (22,5), lo que lo hace adecuado para prototipado rápido de páginas.
- Scripting de aplicaciones Adobe: produce scripts para automatizar flujos en Photoshop, Illustrator u otras apps, con 75,0 en el benchmark frente a 54,2 del base; útil para equipos de diseño que quieren automatizar tareas repetitivas.
- Creación de escenas en Blender: actúa como agente que invoca Blender y deja archivos de escena evaluables; aunque es el dominio más débil (10,9), sigue superando al base (0,0) y sirve para tareas guiadas con supervisión.
- Edición y procesado de vídeo: genera comandos y pipelines de FFmpeg para cortar, convertir y montar vídeo; con 60,0 en el dominio de vídeo, es adecuado para automatizar tareas de postproducción sencillas.
- Animación de vídeo HTML: crea animaciones y vídeo basado en navegador (57,5 en el benchmark), útil para demos y contenido web animado.
- Edición de fotografía asistida: propone y ejecuta flujos de edición de imagen (75,0 en el dominio de foto), integrable en pipelines de procesado por lotes.
- Asistente local de agente en una sola GPU de 16 GB: al caber en GPUs de consumo con 64k de contexto, sirve para entornos de desarrollo locales donde no se quiere depender de la nube.

## Benchmarks y rendimiento

| Benchmark | gpt-oss-20b (base) | Build interno previo | Refraction 20B Preview |
|---|---:|---:|---:|
| Valerois Creative Bench (global, 45 tareas) | 51,2 | 48,1 | 59,0 |
| Identidad: responde Refraction / Valerois (50 prompts) | 0 / 50 | 30 / 50 | 35 / 50 |
| MMLU-Pro (1.334 preguntas) | no disponible | 69,0 % | 69,2 % |
| AIME 2025 (30 problemas × 4 muestras) | 60,8 % | 61,7 % | 50,4 % |

Desglose por dominio del Valerois Creative Bench:

| Dominio | Base | Interno | Preview |
|---|---:|---:|---:|
| Scripting Adobe | 54,2 | 54,2 | 75,0 |
| Diseño web | 22,5 | 30,8 | 75,8 |
| Vídeo HTML | 35,0 | 60,0 | 57,5 |
| Vídeo (FFmpeg) | 100 | 20,0 | 60,0 |
| Edición de foto | 95,8 | 100 | 75,0 |
| Blender | 0,0 | 23,4 | 10,9 |
| Global (media de dominios) | 51,2 | 48,1 | 59,0 |

Todas las ejecuciones usaron el mismo harness, servidor (llama.cpp, GGUF MXFP4), muestreo (temperatura 1,0, top-p 1, top-k 0, `reasoning_effort: high`) y límites de tokens. En identidad, el base afirma ser un modelo de OpenAI en 49 de 50 prompts; el Preview lo hace en 16 de 50.

## Requisitos de hardware

- VRAM estimada: 12,1 GB de pesos MXFP4; una GPU de 16 GB aloja el modelo completo con contexto de 64k.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento), A100, H100 para mayor throughput; RTX 4090 (24 GB) y GPUs de 16 GB para inferencia local.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (por ejemplo, RTX 4080/4090, según el autor).
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio (búsqueda de "Refraction"), Ollama (`ollama run hf.co/Valerois/Refraction-20B-Preview-GGUF`), y endpoints compatibles.
- Comando de referencia en llama.cpp: `llama-server -m refraction-20b-preview-mxfp4.gguf --jinja -c 65536 -ngl 99`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Refraction 20B Preview | 20,9 B (MoE) | 64k | Apache-2.0 | GGUF MXFP4 | Fine-tune creativo/agente; 59,0 en Creative Bench |
| openai/gpt-oss-20b (base) | 20,9 B (MoE) | no disponible | Apache-2.0 | safetensors, GGUF | Mejor en matemáticas de competición (AIME 60,8 %); 51,2 en Creative Bench |
| Build interno previo (Valerois) | 20,9 B (MoE) | no disponible | no disponible | no disponible | 48,1 en Creative Bench; 61,7 % en AIME |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Matemáticas de competición más débiles que el base: en AIME 2025 baja a 50,4 % frente a 60,8 % del base, y agota el presupuesto de pensamiento de 32k con más frecuencia (53 de 120 intentos frente a 46). Para matemáticas duras, usar el base o ampliar el presupuesto de tokens.
- Blender es el dominio creativo más débil (10,9), aunque supera al base (0,0).
- Las preguntas de identidad en turco se responden correctamente con menos frecuencia que en inglés; algunas formulaciones turcas recaen en la respuesta del modelo base.
- Es un modelo de 20B: comete errores y puede responder con confianza algo incorrecto; las acciones de agente deben ejecutarse en un sandbox.
- Idiomas limitados a inglés y turco; no se declaran capacidades en castellano.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo deriva de gpt-oss-20b y conviene revisar las condiciones del base.
- Es una preview con 0 descargas y 0 likes en el momento de la consulta; no hay validación de la comunidad.
- Los resultados de AIME se re-puntuaron con un parser corregido; las cifras oficiales con el parser original fueron inferiores (Preview 46,7 % / 45,0 %).

## Enlaces

- Hugging Face: https://huggingface.co/Valerois/Refraction-20B-Preview-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio del benchmark y organización: https://github.com/ValeroisAI
