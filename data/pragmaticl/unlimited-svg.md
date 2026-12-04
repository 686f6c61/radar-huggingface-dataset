# Pragmaticl/Unlimited-SVG

## Resumen

Unlimited SVG Works (publicado en Hugging Face como `Pragmaticl/Unlimited-SVG`) es un modelo multimodal vision-lenguaje desarrollado por Baidu que convierte imagenes en graficos vectoriales SVG estructurados y editables. El modelo aborda un cuello de botella concreto: generar el SVG completo de una imagen compleja suele superar los 10.000 tokens, un regimen de contexto largo donde los modelos grandes se vuelven lentos y caros. Unlimited SVG ataca el problema por ambos extremos: comprime la entrada y reduce el coste por token generado.

En la entrada, el codificador de vision (DeepEncoder) comprime una imagen completa de 2048 x 2048 en solo 1024 tokens visuales, preservando texto pequeno, trazos finos y coordenadas espaciales exactas. En la decodificacion, emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parametros por token, lo que permite mantener generacion en tiempo real mas alla de los 10.000 tokens.

El modelo esta construido sobre DeepSeek-OCR y se distribuye con licencia MIT, con un total de 3.336 millones de parametros almacenados. Su relevancia actual radica en que hace practica la vectorizacion de imagenes complejas en hardware local moderado, sin depender de APIs frontier.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en DeepSeek-OCR (deepseek_vl_v2) con mezcla de expertos (MoE) |
| Parametros totales | 3.336.106.240 (~3,34B) |
| Parametros activos | ~0,5B por token |
| Longitud de contexto | No disponible de forma explicita; soporta generaciones de mas de 10.000 tokens |
| Tipos de cuantizacion | No disponible (pesos en BF16; compatible con safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 6,7 GB) |

## Arquitectura y entrenamiento

Unlimited SVG se construye sobre DeepSeek-OCR y combina un codificador visual (DeepEncoder) con un decodificador de lenguaje de tipo mezcla de expertos. El codificador comprime una imagen de 2048 x 2048 en 1024 tokens visuales, reduciendo drasticamente el prefijo visual antes de que empiece la decodificacion. El decodificador MoE activa aproximadamente 0,5B parametros por token, lo que mantiene un coste computacional bajo incluso en generaciones muy largas.

La innovacion principal es la combinacion de un prefijo visual minimo con un computo activo disperso, lo que permite sostener generacion en tiempo real mas alla de los 10.000 tokens. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se ejecuta con `attn_implementation="eager"` en la referencia de inferencia con Transformers.

## Capacidades

- Conversion de imagen a SVG: redibuja imagenes como graficos vectoriales estructurados y editables.
- Comprension de vision de alta resolucion: procesa imagenes de hasta 2048 x 2048 en una sola pasada global, sin tiling.
- Preservacion de detalles finos: texto pequeno, trazos finos y coordenadas espaciales exactas.
- Generacion de secuencias largas: mantiene coherencia mas alla de los 10.000 tokens de salida.
- Manejo de transparencias: compone pixeles alfa sobre blanco para evitar artefactos negros.
- Control de muestreo por tipo de imagen: temperatura baja (0-0,3) para CAD, diagramas y graficos; temperatura mas alta (0,5-0,8) para escenas naturales y fotos.
- Generacion determinista: modo greedy por defecto (`do_sample=False`, `temperature=0`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Vectorizacion de planos y diagramas CAD: el modelo mantiene geometria y texto exactos con temperatura baja, lo que lo hace adecuado para convertir esquemas tecnicos en SVG editables.
- Digitalizacion de graficos y charts: permite extraer graficos de informes como SVG editable para su reutilizacion en publicaciones o dashboards.
- Conversion de logotipos e iconos a vector: util para equipos de diseno que necesitan pasar activos raster a SVG manteniendo trazos y formas.
- Recreacion de ilustraciones y escenas naturales: con temperatura de 0,5-0,8 evita bucles repetitivos y genera trazos variados para imagenes fotograficas.
- Automatizacion de pipelines de diseno: integrable en flujos que reciben imagenes y devuelven SVG listos para edicion, gracias a la licencia MIT y al despliegue local.
- Procesamiento de documentos con graficos embebidos: al comprimir imagenes de 2048 x 2048 en 1024 tokens visuales, permite procesar paginas completas con graficos y texto sin explotar el contexto.
- Despliegue en hardware local: con ~0,5B parametros activos, es viable ejecutarlo en GPUs de gama media para tareas de vectorizacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos suman ~3,34B parametros en BF16 (repo de 6,7 GB), por lo que se requiere una GPU con capacidad BF16 y memoria suficiente para cargar el modelo completo.
- GPU recomendadas: GPU NVIDIA compatible con BF16; la model card exige "a free BF16-capable GPU" sin especificar modelos concretos.
- Cabe en consumer GPU: no confirmado en la informacion disponible; el requisito es una GPU con soporte BF16 y memoria libre suficiente.
- Opciones de despliegue: Transformers (referencia oficial con `trust_remote_code=True`, `attn_implementation="eager"`) y vLLM (soporta `temperature` en la peticion).
- Entorno de referencia: x86-64 Linux con `uv`, driver NVIDIA compatible, Python 3.12, torch 2.6.0, transformers 4.46.3.
- Latencia y throughput estimados: no se proporcionan numeros; la model card afirma generacion en tiempo real mas alla de 10.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG | ~3,34B totales, ~0,5B activos | No disponible (soporta >10.000 tokens de salida) | Imagen a SVG | MIT | Hugging Face, ModelScope, demo en Spaces |
| DeepSeek-OCR | No disponible | No disponible | OCR / comprension visual | No disponible | Hugging Face |
| GPT-6.2 Astra | No disponible | No disponible | Multimodal general | Propietaria | API |
| Claude Fable 5.2 | No disponible | No disponible | Multimodal general | Propietaria | API |

La model card cita GPT-6.2 Astra y Claude Fable 5.2 como alternativas frontier a las que Unlimited SVG pretende sustituir en conversion de imagenes a SVG. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no documentado en la informacion disponible; en tareas de vectorizacion puede generar geometria o texto inexactos.
- En imagenes naturales y fotos, con temperatura baja puede caer en bucles repetitivos; la model card recomienda subir la temperatura a 0,5-0,8.
- En CAD, diagramas y charts, temperaturas altas degradan la consistencia geometrica y del texto; se recomienda 0-0,3.
- Las imagenes con canal alfa deben componerse sobre blanco antes de la inferencia para evitar que los pixeles transparentes se vuelvan negros.
- La resolucion de entrada esta limitada a 2048 x 2048 en inferencia global; no se documenta soporte de tiling.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero se debe verificar el cumplimiento de las dependencias y del modelo base DeepSeek-OCR.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- El modelo se publico el 2026-12-01 y cuenta con 27 descargas y 0 likes, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pragmaticl/Unlimited-SVG
- Modelo original en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
