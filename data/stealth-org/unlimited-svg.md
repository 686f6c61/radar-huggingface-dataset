# Stealth-org/Unlimited-SVG

## Resumen

Unlimited SVG es un modelo multimodal desarrollado por Baidu que convierte imagenes en graficos vectoriales escalables (SVG) estructurados y editables. Se construye sobre DeepSeek-OCR y utiliza una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parametros por token, lo que le permite mantener generacion en tiempo real incluso cuando la salida supera los 10.000 tokens, un regimen habitual al vectorizar imagenes complejas.

El modelo aborda un cuello de botella doble: por el lado de la entrada, su codificador visual (DeepEncoder) comprime una imagen de 2048 x 2048 en solo 1024 tokens de vision preservando texto pequeno, trazos finos y coordenadas espaciales exactas; por el lado de la salida, la activacion dispersa del MoE reduce el coste computacional de decodificaciones largas. El resultado es un modelo compacto y desplegable localmente que aspira a sustituir APIs de frontera en tareas de vectorizacion.

Con 3.336.106.240 parametros totales y un tamano de repositorio de 6,7 GB, se distribuye bajo licencia MIT y se integra en el ecosistema Transformers mediante codigo personalizado (`trust_remote_code`). Su publicacion es reciente y la informacion publica disponible es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), basada en DeepSeek-OCR (deepseek_vl_v2) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | Aproximadamente 0,5B por token |
| Longitud de contexto | No disponible (el modelo genera salidas de mas de 10.000 tokens de forma sostenida) |
| Tipos de cuantizacion | No disponible (la model card solo documenta inferencia en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Unlimited SVG parte de DeepSeek-OCR y combina un codificador visual (DeepEncoder) con un decodificador de lenguaje de tipo MoE. El codificador comprime imagenes de hasta 2048 x 2048 en 1024 tokens visuales, manteniendo detalles de alta frecuencia como texto pequeno, trazos finos y coordenadas espaciales precisas. El decodificador activa solo unos 0,5B parametros por token, lo que reduce el coste por paso de decodificacion y permite sostener secuencias de salida muy largas (mas de 10.000 tokens) sin degradacion severa del throughput.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La inferencia recomendada usa atencion eager (`attn_implementation="eager"`) y precision BF16.

## Capacidades

- Conversion de imagenes a SVG: genera graficos vectoriales estructurados y editables a partir de imagenes de entrada, incluyendo diagramas, graficos CAD, charts y fotografias.
- Vision de alta resolucion: procesa imagenes de hasta 2048 x 2048 en una sola pasada global, sin tiling.
- Preservacion de detalle fino: mantiene texto pequeno, trazos finos y coordenadas espaciales exactas en la salida vectorial.
- Generacion de secuencias largas: sostiene salidas de mas de 10.000 tokens en tiempo real gracias a la activacion dispersa del MoE.
- Control de muestreo por tipo de imagen: temperatura baja (0-0,3) para geometria y texto exactos; temperatura mas alta (0,5-0,8) para escenas naturales y fotos, evitando bucles repetitivos.
- Composicion con canal alfa: el pipeline de inferencia documentado compone pixeles transparentes sobre blanco antes del procesamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Vectorizacion de logotipos y marcas: el modelo convierte un logotipo rasterizado en un SVG editable con curvas y colores separados, adecuado para equipos de diseno que necesitan reescalar sin perdida de calidad.
- Digitalizacion de diagramas tecnicos y planos CAD: con temperatura baja (0-0,3) preserva geometria y texto exactos, lo que permite reconstruir esquemas electricos o planos en formato vectorial editable.
- Conversion de graficos y charts de informes: transforma capturas de graficos estadisticos en SVG con ejes, etiquetas y series reconstruidos, facilitando su reutilizacion en publicaciones y presentaciones.
- Vectorizacion de ilustraciones y arte lineal: con temperatura mas alta (0,5-0,8) genera trazos variados y evita bucles, util para convertir bocetos o ilustraciones en arte vectorial.
- Automatizacion de pipelines de diseno: al ser un modelo compacto desplegable localmente, puede integrarse en flujos por lotes que procesan catalogos de imagenes y producen SVG sin depender de APIs externas.
- Procesamiento de documentos escaneados con diagramas: la compresion de imagen completa a 1024 tokens permite manejar paginas densas en una sola pasada, extrayendo figuras y esquemas como vectores.
- Prototipado en entornos con recursos limitados: con aproximadamente 0,5B parametros activos y pesos de 6,7 GB, puede ejecutarse en una GPU unica con BF16, lo que facilita pruebas locales y desarrollo offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,34B parametros totales en BF16 los pesos ocupan aproximadamente 6,7 GB, por lo que se necesita margen adicional para activaciones y cache.
- GPU recomendadas: se requiere una GPU compatible con BF16; la model card no especifica modelos concretos.
- Cabe en GPU de consumo: probable en GPUs con suficiente VRAM para BF16 (los pesos solos rondan 6,7 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`) y vLLM (la model card menciona `temperature=0` en peticiones vLLM).
- Entorno de referencia: x86-64 Linux con `uv`, driver NVIDIA compatible y `torch==2.6.0`, `transformers==4.46.3`, `tokenizers==0.20.3`, `safetensors==0.8.0`.
- Latencia y throughput: no se publican cifras concretas; la model card afirma generacion en tiempo real mas alla de 10.000 tokens.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de vectorizacion de imagenes a SVG.

## Limitaciones y advertencias

- Informacion publica escasa: la model card no documenta datos de entrenamiento, benchmarks, idiomas ni sesgos conocidos.
- Riesgo de alucinacion: no evaluado; en tareas de vectorizacion puede introducir elementos inexistentes o distorsionar geometria, especialmente con temperatura alta.
- Bucles repetitivos: la propia model card advierte de este riesgo en escenas naturales si no se eleva la temperatura.
- Sensibilidad a la temperatura: el ajuste incorrecto degrada la fidelidad geometrica (temperaturas altas en CAD o charts) o la variedad de trazos (temperaturas bajas en fotos).
- Requiere codigo personalizado: el uso con Transformers exige `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo.
- Idiomas: no disponible; no se puede confirmar soporte multilingue en la salida.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las licencias de los componentes base (DeepSeek-OCR) y de los datos de entrenamiento, no detalladas.
- Madurez: modelo reciente con cero descargas y cero likes en el momento de la consulta; sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Stealth-org/Unlimited-SVG
- Hugging Face (Baidu): https://huggingface.co/baidu/Unlimited-SVG
- GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
