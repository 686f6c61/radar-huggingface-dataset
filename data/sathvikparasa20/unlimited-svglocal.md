# sathvikparasa20/Unlimited-SVGlocal

## Resumen

Unlimited SVG Works es un modelo multimodal de tipo vision-language desarrollado por Baidu (ERNIE Research) que convierte cualquier imagen en un SVG estructurado y editable. Su propuesta diferencial es resolver el cuello de botella del contexto largo: generar un SVG completo para una imagen compleja puede superar los 10.000 tokens, un regimen en el que los modelos grandes se vuelven lentos y caros. Unlimited SVG lo aborda comprimiendo la imagen de entrada y activando solo una fraccion de sus parametros durante la decodificacion.

El modelo se construye sobre DeepSeek-OCR y emplea DeepEncoder para comprimir una imagen de 2048 x 2048 en apenas 1024 tokens de vision, preservando texto pequeno, trazos finos y coordenadas espaciales exactas. En la decodificacion usa una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parametros por token, lo que le permite sostener generacion en tiempo real mas alla de los 10.000 tokens en un modelo compacto y desplegable localmente.

La relevancia actual radica en que ofrece una alternativa local y de pesos abiertos (licencia MIT) a APIs fronterizas para una tarea especializada, con un benchmark propio publicado (Unlimited SVG Bench) y un informe tecnico en arXiv. La ficha corresponde a la copia publicada por el usuario `sathvikparasa20/Unlimited-SVGlocal`, que replica el modelo original de Baidu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en DeepSeek-OCR (DeepEncoder + decoder MoE) |
| Parametros totales | 3.336.106.240 (aproximadamente 3,34B) |
| Parametros activos | Aproximadamente 0,5B por token (MoE) |
| Longitud de contexto | No disponible (el modelo sostiene generaciones de mas de 10.000 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; inferencia en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, codigo personalizado) |

## Arquitectura y entrenamiento

Unlimited SVG se apoya en DeepSeek-OCR como base. En la entrada, DeepEncoder comprime imagenes de hasta 2048 x 2048 en 1024 tokens de vision, reduciendo drasticamente el prefijo visual antes de que empiece la decodificacion. En la salida, el decoder es un transformer de mezcla de expertos que activa alrededor de 0,5B parametros por token, de modo que el coste computacional por paso es bajo aunque el modelo completo supere los 3.300 millones de parametros.

La combinacion de prefijo visual minimo y computo activo disperso permite generar secuencias SVG muy largas (mas de 10.000 tokens) de forma practica. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion figura como no disponible. El pipeline declarado en el Hub es `image-text-to-text` y el repositorio incluye codigo personalizado (`custom_code`), por lo que la carga requiere confiar en la implementacion remota del autor.

## Capacidades

- Conversion de imagen a SVG: redibuja una imagen de entrada como SVG estructurado y editable.
- Generacion en contexto largo: sostiene salidas de mas de 10.000 tokens, necesarias para SVG complejos.
- Comprension visual de detalle fino: texto pequeno, trazos finos y coordenadas espaciales precisas gracias a la compresion de DeepEncoder.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Vision: si, es la modalidad principal (image-text-to-text).
- Audio: no disponible.

## Casos de uso

- Digitalizacion de logotipos e iconos: a partir de una imagen raster de un logotipo, el modelo genera un SVG editable que un disenador puede retocar en Illustrator o Inkscape, evitando el trazado manual.
- Conversion de diagramas tecnicos y esquemas: el modelo preserva texto pequeno y lineas finas, por lo que es adecuado para convertir diagramas de arquitectura, circuitos o planos en SVG vectorial reutilizable.
- Generacion de activos para web en pipelines automatizados: integrado en un flujo que recibe imagenes y devuelve SVG, permite servir graficos vectoriales ligeros y escalables en lugar de imagenes raster.
- Vectorizacion de ilustraciones para impresion: la salida SVG escalable resulta util para material que debe imprimirse a gran tamano sin perdida de calidad.
- Reconstruccion de graficos y charts: el modelo puede redibujar graficos de barras o lineas como SVG editable, facilitando su reutilizacion en informes y presentaciones.
- Prototipado de interfaces: convertir bocetos o capturas en SVG editable acelera la creacion de mockups y componentes de interfaz.
- Despliegue local con requisitos de privacidad: al ser un modelo compacto y de pesos abiertos, puede ejecutarse en infraestructura propia sin enviar imagenes a APIs externas.

## Benchmarks y rendimiento

Resultados publicados en Unlimited SVG Bench (500 imagenes, 15 categorias, 22.796 comprobaciones visuales). Puntuacion global = 0,50 x Visual P + LPIPS + PSNR (LPIPS y PSNR valen hasta 25 puntos cada uno). R indica miembro del roundtable; E, baseline externo.

| Modelo | Rol | Overall (IC 95%) | Visual P (/100) | LPIPS (/25) | PSNR (/25) | Attr. | Action | Layout | Scene | Rel. |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT-6.2 Astra | R | 77,7 [76,6; 78,7] | 85,0 | 19,2 | 16,0 | 79,2 | 89,0 | 93,4 | 79,8 | 85,7 |
| Gemini 4 Carbon | R | 76,4 [75,5; 77,3] | 88,0 | 18,2 | 14,2 | 84,4 | 90,1 | 92,8 | 84,2 | 89,7 |
| Unlimited SVG | Ours | 68,6 [67,5; 69,7] | 70,9 | 18,2 | 14,9 | 60,8 | 74,3 | 87,0 | 66,4 | 67,5 |
| Claude Opus 5.5 | R | 46,6 [45,0; 48,2] | 45,0 | 13,2 | 10,9 | 30,8 | 42,4 | 72,7 | 29,5 | 47,6 |
| Qwen4 Max | R | 45,8 [44,2; 47,4] | 44,1 | 13,5 | 10,2 | 32,9 | 42,4 | 72,2 | 26,3 | 43,1 |
| GLM-5.4 | E | 38,9 [37,3; 40,6] | 37,5 | 10,9 | 9,3 | 29,5 | 37,0 | 47,6 | 28,5 | 41,8 |
| Kimi K3.1 Pro | E | 34,5 [33,2; 35,8] | 32,5 | 9,8 | 8,5 | 25,5 | 31,9 | 41,6 | 26,2 | 36,0 |
| DeepSeek V4.1 Flash | R | 26,6 [25,7; 27,6] | 16,9 | 9,6 | 8,6 | 13,2 | 16,4 | 20,3 | 17,2 | 18,9 |

Unlimited SVG obtiene 68,6/100 y queda tercero entre ocho modelos, por detras de GPT-6.2 Astra (77,7) y Gemini 4 Carbon (76,4). Su mejor dimension visual es layout (87,0 %) y la peor, atributos (60,8 %). Los intervalos de confianza al 95 % se calcularon con 5000 remuestreos bootstrap sobre las 500 imagenes de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con aproximadamente 3,34B parametros totales en BF16, el peso ocupa alrededor de 6,7 GB, por lo que se requiere una GPU con capacidad BF16 y al menos esa cifra de memoria mas margen para activaciones y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card indica una GPU compatible con BF16 y driver NVIDIA en x86-64 Linux.
- Cabe en GPU de consumo: probablemente si en tarjetas con 8-12 GB o mas de VRAM en BF16, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: transformers con `uv` en x86-64 Linux; el repositorio usa `custom_code`, por lo que se requiere `trust_remote_code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; la model card afirma generacion en tiempo real mas alla de 10.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall Unlimited SVG Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG | ~3,34B (0,5B activos) | No disponible | 68,6 | MIT | Pesos abiertos (HF, ModelScope) |
| GPT-6.2 Astra | No disponible | No disponible | 77,7 | Propietaria | API |
| Gemini 4 Carbon | No disponible | No disponible | 76,4 | Propietaria | API |
| Claude Opus 5.5 | No disponible | No disponible | 46,6 | Propietaria | API |
| Qwen4 Max | No disponible | No disponible | 45,8 | No disponible | No disponible |

La comparativa se limita al benchmark de la tarea (imagen a SVG); no hay datos publicados de parametros ni contexto de los modelos fronterizos en la informacion disponible. El punto diferencial de Unlimited SVG es ser el unico de la tabla con pesos abiertos y licencia MIT.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir elementos SVG inexistentes en la imagen original; la evaluacion muestra una tasa de acierto de atributos del 60,8 %, la mas baja de sus dimensiones.
- Fidelidad visual limitada en atributos: colores, estilos y propiedades finas son el punto mas debil segun el benchmark.
- Idiomas soportados: no disponibles; no se documenta el comportamiento multilingue.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo declara `custom_code`, lo que implica ejecutar codigo remoto del autor y revisar su procedencia.
- Caveat de produccion: el repositorio corresponde a una copia de terceros (`sathvikparasa20/Unlimited-SVGlocal`) con 0 descargas y 0 likes; para produccion conviene usar el modelo oficial `baidu/Unlimited-SVG`.
- Requisito de plataforma: inferencia documentada solo en x86-64 Linux con GPU NVIDIA compatible con BF16.
- Sin datos de cuantizacion ni de despliegue en motores de inferencia habituales (vLLM, llama.cpp), lo que limita opciones de optimizacion.

## Enlaces

- Repositorio en Hugging Face (copia): https://huggingface.co/sathvikparasa20/Unlimited-SVGlocal
- Modelo oficial en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Codigo en GitHub: https://github.com/baidu/Unlimited-SVG
- Benchmark Unlimited SVG Bench: https://github.com/ernie-research/Unlimited-SVG-Bench
- Informe tecnico en arXiv: https://arxiv.org/abs/2612.24780
- Blog del proyecto: https://Unlimited-SVG.github.io
- Modelo en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
