# OrakulStorm/Master-Weights-Experimental-SencneS

## Resumen
Master-Weights-Experimental-SencneS es una coleccion de adaptadores LoRA de rango extremadamente alto (entre r1280 y r2048) entrenados sobre el modelo de difusion FLUX.2-dev de Black Forest Labs, que segun la model card cuenta con 32.000 millones de parametros. La desarrolla Orakul Studio, un estudio con sede en Chernihiv (Ucrania), y su objetivo no es aprender estilos genericos sino reproducir la textura fisica de la pintura al oleo: impasto grueso, direccion de las pinceladas, brillo de la pintura seca y la trama del lienzo. El repositorio incluye variantes especializadas en Ivan Aivazovsky (dinamica de tormentas y refraccion de la luz en el agua) y Vincent van Gogh (relieve escultorico de la pintura y color vibrante).

La propuesta tecnica es inusual: frente a los LoRA convencionales de rango 32-128, estos adaptadores llegan a r2048 con hasta 12.480 millones de parametros entrenables, lo que segun el autor cubre cerca del 50 % de la capacidad del modelo base. El repositorio pesa 319,9 GB e incorpora ademas una version destilada de rango 128 mediante descomposicion SVD, pensada para conservar los matices artisticos con un coste de inferencia mucho menor.

Es relevante ahora porque explora los limites practicos del ajuste fino de difusion a gran escala sobre hardware de consumo (una unica RTX 4090 de 24 GB con 128 GB de RAM DDR5) y porque publica el estado completo de entrenamiento (pesos, estado del optimizador y configuracion) para reanudar el entrenamiento desde el paso 2000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre FLUX.2-dev (modelo de difusion transformer, FLUX.2D) |
| Parametros totales | 32.000 millones (modelo base, segun la model card) |
| Parametros activos | No aplica (no es MoE); adaptadores de 7.800 a 12.480 millones de parametros entrenables segun rango |
| Longitud de contexto | No disponible (modelo text-to-image) |
| Tipos de cuantizacion | No se entrena con cuantizacion (bf16 forzado); la model card no documenta variantes cuantizadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria diffusers) |
| Rangos disponibles | r128 (destilado), r1280, r1536, r1792, r2048 |
| Tamano del repositorio | 319,9 GB |
| Resolucion de generacion | 1024 x 1024 |
| Pasos recomendados | 20 (hasta 40 en ComfyUI/Forge) |
| CFG recomendado | 3,5 |
| Peso LoRA recomendado | 0,01 (equilibrio) a 1,0 (impasto maximo) |

## Arquitectura y entrenamiento
Los adaptadores se aplican sobre FLUX.2-dev, un modelo de difusion de tipo transformer con 32.000 millones de parametros segun la documentacion del autor. Cada LoRA se entrena a un rango muy superior al habitual: r1280 equivale a unos 7.800 millones de parametros, r1536 a 9.300 millones, r1792 a 10.920 millones y r2048 a 12.480 millones (fichero de aproximadamente 24 GB). La tesis del autor es que el rango bajo captura paletas y estilo superficial, el rango 512 captura la mecanica del pincel y solo a partir de r1280 se aprende la "presion y el gesto 3D" del pintor.

El entrenamiento se realizo en una unica GPU de consumo (RTX 4090, 24 GB de VRAM) con 128 GB de DDR5, mediante un pipeline propio que combina un gestor asincrono de memoria CUDA, optimizador AdamW de 8 bits y offloading de doble buffer con ratio 0,91, todo en bf16 sin cuantizacion. El repositorio incluye un paquete de entrenamiento reanudable con pesos, estado del optimizador y ficheros YAML, ademas de una variante destilada a rango 128 obtenida por descomposicion de matrices de bajo rango (SVD) que busca preservar los matices sin el coste de los adaptadores completos. No se documentan el numero de imagenes de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO, algo que no aplica a un modelo de difusion.

## Capacidades
- Generacion de imagenes text-to-image a 1024 x 1024 sobre FLUX.2-dev.
- Reproduccion de textura fisica de pintura: impasto, direccion de espátula, brillo de oleo y trama de lienzo.
- Estilo Aivazovsky: dinamica de tormentas, refraccion de la luz en el agua, translucidez de las olas y atmosfera marina.
- Estilo Van Gogh: relieve escultorico de la pintura, capas de color vibrante y pinceladas expresivas.
- Control fino del efecto mediante el peso del LoRA (de 0,01 a 1,0) y el rango elegido.
- Compatibilidad con ComfyUI y Forge mediante la libreria diffusers.
- Reanudacion y extension del entrenamiento con el paquete completo de pesos, optimizador y configuracion.
- No dispone de tool calling, capacidades de agente, vision de entrada ni modo de razonamiento: es exclusivamente generacion de imagenes.

## Casos de uso
- Reproduccion de obra pictorica con textura fisica: usar el LoRA r2048 de Van Gogh con peso 1,0 para generar imagenes que simulan relieve de oleo y trama de lienzo, utiles en estudios de conservacion o divulgacion artistica.
- Previsualizacion de cuadros marinos: el adaptador de Aivazovsky r1536 permite generar escenas de tormenta con refraccion de luz realista para ilustracion editorial o portadas.
- Diseno de material grafico con estetica de museo: integrar el LoRA en ComfyUI con 20 pasos y CFG 3,5 para producir laminas decorativas de alta resolucion con acabado pictorico.
- Prototipado de estilos en produccion audiovisual: el adaptador destilado r128 ofrece un equilibrio entre fidelidad y coste para iterar rapidamente en storyboards con estetica de oleo.
- Investigacion sobre ajuste fino de difusion: el paquete reanudable (pesos, optimizador y YAML) permite estudiar el efecto del rango en la calidad de textura y extender el entrenamiento desde el paso 2000.
- Formacion y demostraciones tecnicas: el repositorio sirve como caso de estudio de entrenamiento de LoRA de rango extremo en una sola GPU de consumo con offloading y AdamW de 8 bits.
- Generacion de assets para videojuegos o entornos virtuales: texturas de lienzo y pintura con relieve para materiales PBR o fondos de escena.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una galeria de renders a 8K como muestra cualitativa, pero no proporciona metricas como FID, CLIP score ni comparaciones numericas.

## Requisitos de hardware
- VRAM: el modelo base FLUX.2-dev de 32.000 millones de parametros en bf16 requiere del orden de 64 GB solo para los pesos, por lo que no cabe en una GPU de consumo sin offloading o cuantizacion del base.
- Los adaptadores LoRA pesan entre 10 GB y 24 GB (r2048), y deben cargarse en memoria junto al modelo base; la model card recomienda disponer de RAM suficiente para alojar los pesos.
- GPU recomendadas: A100 80 GB o H100 para inferencia comoda del base sin offloading; RTX 4090 24 GB solo con tecnicas de offloading y RAM de sistema abundante (el autor entreno con 128 GB DDR5).
- Cabe en GPU de consumo (RTX 4090, 24 GB) unicamente con offloading y siempre que el base se cargue en bf16 o cuantizado; el adaptador r2048 de 24 GB no cabe por si solo en 24 GB de VRAM.
- Despliegue: diffusers, ComfyUI y Forge; sampler recomendado dpmpp_3m_sde_gpu con scheduler linear_quadratic.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Master-Weights-Experimental-SencneS | 32.000 M (base) + LoRA de 7.800-12.480 M | 1024 x 1024 | LoRA de rango extremo sobre FLUX.2-dev | Apache 2.0 | Hugging Face, 74 descargas |
| FLUX.2-dev (modelo base) | 32.000 M | No disponible | Difusion text-to-image | No disponible en la informacion | Hugging Face |
| LoRA convencionales de estilo (rango 32-128) | Depende del base | Depende del base | Adaptadores de bajo rango | Variable | Ecosistema amplio |
| Variante destilada r128 del mismo repositorio | Reducida respecto a r2048 | 1024 x 1024 | LoRA destilado por SVD | Apache 2.0 | Incluida en el repositorio |

No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias
- El repositorio pesa 319,9 GB y los adaptadores individuales llegan a 24 GB, lo que exige almacenamiento y RAM considerables.
- El entrenamiento se realizo en una sola RTX 4090 con offloading; no hay validacion independiente de la calidad ni de la estabilidad de los adaptadores.
- La model card no documenta el dataset de entrenamiento, el numero de imagenes ni posibles sesgos artisticos o culturales.
- Riesgo de sobreajuste al estilo: con pesos altos (1,0) puede degradar la geometria y la anatomia del modelo base; el autor recomienda 0,01 para equilibrio.
- La ficha del autor esta redactada en ingles con fragmentos en ruso y no detalla limitaciones de idioma ni de prompt.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones de FLUX.2-dev para uso comercial, ya que el adaptador depende del modelo base.
- No hay garantia de soporte a largo plazo ni de mantenimiento del repositorio; el autor lo etiqueta como experimental.
- Las imagenes generadas pueden reproducir el estilo de artistas historicos fallecidos; evaluar implicaciones de derechos de imagen en contextos comerciales.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/OrakulStorm/Master-Weights-Experimental-SencneS
- Carpeta de pesos destilados: https://huggingface.co/OrakulStorm/Master-Weights-Experimental-SencneS/tree/main/Distilled-weights
- Modelo base FLUX.2-dev: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Herramienta de entrenamiento del autor: https://github.com/OrakulStudio/AI-Toolkit-Windows11
- Perfil en Civitai: https://civitai.com/user/ORAKUL_STUDIO
