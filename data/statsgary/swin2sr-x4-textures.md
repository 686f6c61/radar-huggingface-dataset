# StatsGary/swin2sr-x4-textures

## Resumen

swin2sr-x4-textures es un modelo de superresolucion de imagenes con factor x4 especializado en texturas de materiales, desarrollado por StatsGary como pieza tutorial de la serie hug-and-tune (cuaderno 26). Se obtiene mediante ajuste fino del modelo Swin2SR classico x4 (entrenado sobre fotografias DIV2K) utilizando texturas CC0 del repositorio ambientCG. El objetivo es mejorar la reconstruccion de texturas PBR que se usan en motores 3D, videojuegos y pipelines de renderizado, donde los modelos genericos de superresolucion tienden a suavizar o falsear patrones repetitivos.

Arquitectura Swin2SR (Swin Transformer v2 para restauracion de imagenes) con 12.239.283 parametros de pesos completos segun los metadatos del Hub. El modelo escala la entrada x4 en ambos ejes (una textura de 256 px produce 1024 px). Es relevante ahora porque demuestra, con evaluacion estadisticamente rigurosa sobre 290 texturas de test de 18 familias de materiales nunca vistas en entrenamiento, que el ajuste fino especifico por dominio mejora ligeramente al modelo base (PSNR 33,14 dB frente a 32,97 dB), aunque el margen es pequeno y supera claramente a bicubico y Lanczos.

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado mas como referencia reproducible de metodologia que como solucion de produccion masiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin2SR (Swin Transformer v2 para imagen-a-imagen) |
| Parametros totales | 12.239.283 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de parches 48 x 48 durante entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library: transformers) |

## Arquitectura y entrenamiento

Swin2SR es un transformer jerarquico basado en ventanas desplazadas (Swin Transformer v2) adaptado a tareas de restauracion de imagen. En esta variante concreta se parte del checkpoint caidas/swin2SR-classical-sr-x4-64 y se aplica ajuste fino supervisado con perdida L1 sobre parches de 192 x 192, donde la entrada son recortes de 48 x 48 obtenidos mediante downscaling bicubico x4. Se aplican aumentos de datos con volteos aleatorios y rotaciones de 90 grados. Optimizador Adam, learning rate 2e-05, planificador coseno, precision bf16, batch de 16 y 4000 pasos. El checkpoint seleccionado fue el paso 1000, escogido por PSNR sobre 99 texturas de validacion de familias separadas. El entrenamiento duro 54 minutos en una NVIDIA L4.

Datos: 2.790 texturas de entrenamiento (16.740 recortes guardados de 256 pixeles) procedentes de ambientCG bajo licencia CC0, accedidas via nyuuzyou/ambientcg. No se reporta RLHF, DPO ni tecnicas de alineacion, ya que es un modelo de regresion de imagen. El modelo base, Swin2SR (Conde et al., 2022), tiene licencia Apache 2.0.

## Capacidades

- Superresolucion x4 de imagenes de texturas de materiales (albedo, rugosidad, normales y similares de ambientCG).
- Restauracion de patrones repetitivos y estructuras propias de texturas PBR mejor que modelos genericos en el dominio evaluado.
- Funciona como pipeline image-to-image de transformers: acepta imagen PIL y devuelve una imagen PIL 4x mayor en ancho y alto.
- No es un modelo de texto: no tiene generacion de lenguaje, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de vision semantica, audio, thinking mode ni modo de razonamiento.
- Soporte de integracion con endpoints compatibles segun los metadatos del Hub (tag endpoints_compatible).

## Casos de uso

- Pipeline de materiales para motores 3D: partiendo de mapas PBR de baja resolucion (256 px), generar versiones 1024 px listas para escenas de videojuegos o renderizado offline, aprovechando el ajuste fino sobre texturas CC0 de ambientCG.
- Reconstruccion de texturas de catalogo de assets: al autor de un pack de materiales le permite reescalar texturas de baja resolucion antes de empaquetarlas, con una mejora medible frente a bicubico (PSNR 33,14 vs 31,50 dB en el test).
- Mejora de albedos en pipelines de escaneo fotogrametrico: cuando los mapas de albedo proceden de capturas con resolucion limitada, el modelo aporta un paso de refinamiento coherente con el dominio de texturas.
- Tutorial de fine-tuning reproducible: sirve como referencia didactica del cuaderno 26 de hug-and-tune para mostrar como adaptar un modelo de restauracion a un dominio concreto y evaluar con bootstrap.
- Comparativa de pipelines de superresolucion: util para autores que quieren replicar el benchmark (290 texturas, 18 familias) y comparar modelos como EDSR, DRLN o HAN en el mismo domino.
- Prototipado de mapas de rugosidad y detalle en un motor: para previsualizar texturas ampliadas antes de decidir si merece la pena un escaneo a mayor resolucion (con la advertencia de que el detalle es plausible, no real).

## Benchmarks y rendimiento

Evaluacion sobre 290 texturas de test de 18 familias de materiales nunca vistas en entrenamiento. Entrada: recorte central de 384 x 384 reducido x4 con muestreo bicubico. PSNR y SSIM sobre canal Y con borde de 4 pixeles eliminado; LPIPS (AlexNet) sobre RGB. Intervalos de confianza del 95% por bootstrap sobre texturas.

| Modelo | PSNR (dB) | IC 95% | SSIM | LPIPS (menor es mejor) |
|---|---|---|---|---|
| Swin2SR compressed x4 | 29,08 | 28,542 - 29,636 | 0,642 | 0,581 |
| Swin2SR real-world x4 | 30,50 | 29,808 - 31,185 | 0,682 | 0,505 |
| Bicubico (sin modelo) | 31,50 | 30,822 - 32,195 | 0,700 | 0,481 |
| Lanczos (sin modelo) | 31,68 | 30,985 - 32,369 | 0,706 | 0,487 |
| HAN x4 (super-image) | 31,86 | 31,224 - 32,493 | 0,732 | 0,412 |
| EDSR x4 (super-image) | 32,67 | 31,933 - 33,404 | 0,740 | 0,382 |
| DRLN x4 (super-image) | 32,78 | 32,024 - 33,514 | 0,742 | 0,390 |
| Swin2SR classical x4 (punto de partida) | 32,97 | 32,215 - 33,700 | 0,747 | 0,379 |
| Swin2SR x4 ajustado a texturas (este) | 33,14 | 32,363 - 33,905 | 0,751 | 0,376 |

Resultado reportado por el autor: supera al mejor modelo del Hub evaluado (Swin2SR classical x4) en PSNR con +0,172 dB (IC 95% +0,066 a +0,335) y reduce LPIPS en -0,003 (IC 95% -0,005 a -0,000) frente a su punto de partida.

## Requisitos de hardware

- Con 12,24 millones de parametros, la huella de pesos es muy reducida (decenas de MB en fp16/bf16), pero el coste de inferencia en Swin2SR crece con la resolucion de la imagen de entrada.
- VRAM estimada: no disponible de forma oficial. Dado el tamano del modelo, cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU) para texturas de 256-512 px; para entradas muy grandes conviene trocear en parches.
- GPU recomendadas: el autor entreno en NVIDIA L4; para produccion no requiere acelerador de gama alta. Cualquier RTX recent con al menos 8 GB es suficiente.
- Opciones de despliegue: transformers (pipeline image-to-image), servidor de inferencia compatible con endpoints; no consta soporte publicado para llama.cpp ni Ollama (son para LLM). vLLM y TGI no aplican directamente a este tipo de modelo.
- Latencia y throughput: no disponibles de forma publicada. El entrenamiento completo duro 54 minutos en L4 (4000 pasos), lo que indica un modelo ligero por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Factor | PSNR (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swin2sr-x4-textures (este) | 12,24 M (pesos completos) | x4 | 33,14 | Apache 2.0 | Hugging Face (0 descargas en consulta) |
| caidas/swin2SR-classical-sr-x4-64 | no disponible en la informacion | x4 | 32,97 | Apache 2.0 | Hugging Face (modelo base) |
| EDSR x4 (super-image) | no disponible | x4 | 32,67 | no disponible | libreria super-image |
| DRLN x4 (super-image) | no disponible | x4 | 32,78 | no disponible | libreria super-image |
| HAN x4 (super-image) | no disponible | x4 | 31,86 | no disponible | libreria super-image |

## Limitaciones y advertencias

- La superresolucion inventa detalle plausible. El autor advierte explicitamente de que no debe usarse la salida como evidencia de lo que realmente estaba alli.
- La mejora frente al modelo base es pequena en terminos absolutos (+0,172 dB PSNR) y con IC 95% que en el limite inferior baja a +0,066 dB, por lo que en texturas atipicas la ventaja puede ser practicamente nula.
- Evaluado unicamente sobre texturas de ambientCG (dominio concreto); no hay datos de comportamiento sobre fotografias generales, retratos o escenas naturales.
- Sesgos de dataset: la seleccion de texturas de ambientCG condiciona el estilo y tipos de material aprendidos; otras fuentes con iluminacion o compresion distintas pueden caer por debajo.
- Riesgo de alucinacion visual en patrones repetitivos: puede generar falsos detalles que alteren la fidelidad fisica de un material en render.
- No hay informacion de rendimiento para entradas muy grandes; conviene trocear en parches y validar visualmente cada caso.
- No apto para tareas de clasificacion, segmentacion, deteccion ni descripcion semantica; es exclusivamente un upscaler de imagen a imagen.
- Licencia Apache 2.0 permite uso comercial segun la licencia del modelo base; conviene revisar la atribucion de Swin2SR (Conde et al., 2022) y los terminos de ambientCG (CC0).
- En el momento de la consulta tiene 0 descargas y 0 likes: es un artefacto tutorial sin validacion amplia de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/StatsGary/swin2sr-x4-textures
- Modelo base: https://huggingface.co/caidas/swin2SR-classical-sr-x4-64
- Repo de la serie tutorial: https://github.com/StatsGary/hug-and-tune
- Dataset de texturas: https://huggingface.co/datasets/nyuuzyou/ambientcg
- Fuente original de texturas: https://ambientcg.com
