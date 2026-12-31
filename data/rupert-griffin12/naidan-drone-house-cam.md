# Rupert-Griffin12/Naidan-Drone-House-Cam

## Resumen

Naidan-Drone-House-Cam es un LoRA de imagen (text-to-image) publicado por Rupert-Griffin12 que encapsula un estilo de cámara concreto: una vista elevada de dron sobre una vivienda, con mirada descendente y, opcionalmente, un HUD de vuelo con altitud, batería y cronómetro de grabación. Se distribuye en dos variantes de pesos compatibles con checkpoints distintos, Krea 2 y MOSS Image, con ficheros de 234,7 MB y 148,7 MB respectivamente, en formato safetensors de un solo fichero para su uso directo en ComfyUI.

El LoRA resuelve un problema específico de dirección de fotografía generada: conseguir un encuadre de dron consistente (ángulo picado, distancia focal, relación entre ventanas, patio o piscina y primer plano de marcos o muros de ladrillo) sin tener que reconstruir la geometría en cada prompt. La receta documentada recomienda iniciar el prompt con la palabra clave `dronehousecam`, describir primero la cámara, después el lugar, las personas y la acción, y cerrar con HUD o sin superposición.

Es relevante ahora por su enfoque de catálogo: el autor publica versiones por checkpoint base con parámetros de ejemplo registrados (pasos, CFG, sampler y schedule), enlaces a las imágenes originales y sumas SHA-256, lo que permite reproducir resultados. El repositorio es pequeño (0,4 GB), tiene 23 descargas y 1 like, y el modelo se distribuye bajo una licencia propia denominada mitnc-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion (adaptador de bajo rango) sobre checkpoint base; libreria diffusion-single-file |
| Parametros totales | No disponible (adaptador; pesos de 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible; se publican pesos safetensors sin cuantizar y sugiere intensidad LoRA de 0,8 a 1,0 |
| Idiomas soportados | Chino (zh) e ingles (en) en las indicaciones de texto |
| Licencia | mitnc-1.0 (etiqueta `other`), fichero LICENSE en el repositorio |
| Formato de pesos | Safetensors (un solo fichero, `dronehousecam_krea2--v3486687.safetensors` y `dronehousecam_moss--v3510291.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: se carga sobre una familia de modelos de difusion de texto a imagen. Existen dos versiones entrenadas o adaptadas para checkpoints concretos: Krea 2 (identificador de version 3486687) y MOSS Image (identificador de version 3510291). No se documentan en la model card el rango del LoRA, el numero de pasos de entrenamiento, el conjunto de imagenes de entrenamiento, ni si hubo tecnicas como regularizacion, captions por tipo o entrenamiento por etapas.

La innovacion practica no esta en la arquitectura, sino en el diseno del prompt y en la encapsulacion de un lenguaje de camara. La receta indicada es: comenzar con `dronehousecam`, especificar la camara (`elevated drone view hovering several meters away and above, looking down at a steep angle` para planos lejanos o `close elevated view` para primeros planos), describir lugar, personas y accion, y terminar con `drone HUD and recording timer` o `no overlay`. Los parametros de los ejemplos publicados son: Dark Beast 5C K2T, 8 pasos, CFG 1, euler/simple, 1152x1536, LoRA a 1,0 mas Lenovo UltraReal Krea2 a 0,3 para Krea 2; y MOSS MIX_V2, 35 pasos, CFG 3, er_sde/simple, 896x1152, LoRA a 1,0 mas Lenovo a 0,35–0,6 para MOSS Image.

## Capacidades

- Generacion de imagenes de viviendas desde un punto de vista de dron en picado, con control de la distancia mediante indicaciones de camara.
- Composicion de escenas domésticas: ventanas abiertas de dormitorio, piscinas, patios, tendederos, barbacoas y labores de jardineria.
- Superposicion opcional de HUD de dron con altitud, bateria y cronometro de grabacion, o desactivacion explicita con `no overlay`.
- Personajes dentro de la escena con comportamientos indicados (no notan el dron, algunos miran hacia arriba).
- Primeros planos elevados con marcos de ventana y muros de ladrillo en el plano frontal.
- Compatible con animaciones y modelos de tipo checkpoint del ecosistema ComfyUI, con combinacion de otros LoRA (por ejemplo Lenovo UltraReal Krea2 o Lenovo).
- Indicaciones en ingles y chino, segun la model card.
- No se documentan capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso, por tratarse de un modelo de generacion de imagen.

## Casos de uso

- Ilustracion de articulos sobre vivienda y arquitectura: generar vistas aereas de casas con piscina o patio para cabeceras de reportaje, indicando primero la altura y el angulo para mantener coherencia entre piezas de una misma serie.
- Prototipado visual para inmobiliarias y promotoras: crear imagenes conceptuales de una parcela con vivienda y exteriores antes de disponer de renders 3D, ajustando la distancia de camara segun el plano que se necesite.
- Diseno de escenarios para narrativa audiovisual o videojuegos: fabricar planos de vigilancia o de intrusion con HUD de vuelo incorporado, usando `drone HUD and recording timer` para ambientar la ficcion.
- Generacion de variantes sobre una misma escena: ayudar en tareas de storyboard con baneadas de prompts que comparten angulo y encuadre y cambian solo la accion (tender ropa, regar, cocinar a la parrilla).
- Control de calidad de prompts y reproduccion de estilos: los parametros documentados (pasos, CFG, sampler y schedule) y las sumas SHA-256 permiten validar que un cambio de pipeline no altera el resultado esperado.
- Combinacion en flujos ComfyUI con otros LoRA de realismo: como indica la propia model card, funciona junto a Lenovo UltraReal Krea2 a 0,3 o Lenovo a 0,35–0,6, util para pipelines que ya usan esos estilos.
- Proyectos de investigacion sobre estilos de camara en modelos de difusion: al estar aislado en un LoRA de pocos cientos de MB, sirve como objeto de estudio controlado de como se codifica un encuadre en el espacio de adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del checkpoint base (Krea 2 o MOSS Image) y de la resolucion. Los ejemplos documentados son 1152x1536 y 896x1152.
- GPU recomendadas: no disponible. El uso practico de un LoRA de difusion de este tamano suele requerir la VRAM del checkpoint base, que la model card no especifica.
- Cabe en GPU de consumo: no disponible; no se acompana ninguna tabla comparativa de VRAM. El punto de partida es que el modelo base de difusion debe caber por si solo y, por los ficheros de ejemplo, hay usuarios ejecutandolo en ComfyUI con checkpoints tipo Dark Beast 5C K2T y MOSS MIX_V2.
- Opciones de despliegue: ComfyUI (etiquetado explicitamente), con libreria diffusion-single-file; no se enumeran vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput estimados: no disponible; solo se documentan pasos de muestreo (8 con Krea 2 y 35 con MOSS Image) y los valores de CFG y sampler.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / foco | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Drone-House-Cam | LoRA para Krea 2 y MOSS Image | Encuadre de dron sobre vivienda con HUD opcional | Sin benchmarks publicados | mitnc-1.0 | Hugging Face y Civitai (version 3063061) |
| Naidan-Telephoto-Candid | LoRA del mismo autor | Estilo de fotografia candid con teleobjetivo | Sin benchmarks publicados | No disponible | Hugging Face |
| Naidan-Cinema-Wide-Lens | LoRA del mismo autor | Encuadre de lente anamorfica de cine | Sin benchmarks publicados | No disponible | Hugging Face |
| Naidan-Bodycam | LoRA del mismo autor | Camara corporal deportiva | Sin benchmarks publicados | No disponible | Hugging Face |

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados, por lo que no es posible comparar objetivamente la calidad frente a otros LoRA.
- La model card describe usos de vigilancia con personas que no advierten la presencia del dron, y una de las versiones de ejemplo se apoya en un checkpoint de tematica para adultos; conviene revisar la idoneidad del contenido antes de produccion.
- La licencia mitnc-1.0 es propia y no estandar; no se detallan en la ficha disponible las condiciones de uso comercial, atribucion o redistribucion, que deben comprobarse en el fichero LICENSE.
- El resultado depende fuertemente del checkpoint base y de otros LoRA cargados: la propia ficha distingue parametros para Krea 2 y para MOSS Image y advierte de la combinacion con Lenovo UltraReal. Un cambio de checkpoint puede degradar el efecto sin aviso.
- Los registros de parametros no estan completos: hay valores en blanco o ambiguos y marcas de combinacion con otros LoRA, lo que limita la reproducibilidad exacta.
- El modelo esta anotado solo para chino e ingles; el comportamiento con indicaciones en castellano no esta documentado.
- El repositorio es muy nuevo (creado y actualizado en diciembre de 2026) y con poca traccion (23 descargas, 1 like), por lo que no hay comunidad ni evolucion demostrada.
- Riesgo de alucinacion estructural en imagenes: la geometria de la vivienda, los reflejos en ventanas o la coherencia del HUD pueden fallar en resoluciones altas o con muchas indicaciones simultaneas, algo no evaluado en la ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Drone-House-Cam
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Drone-House-Cam/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Drone-House-Cam/blob/main/SHA256SUMS.txt
- Pesos Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Drone-House-Cam/resolve/main/dronehousecam_krea2--v3486687.safetensors?download=true
- Pesos MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Drone-House-Cam/resolve/main/dronehousecam_moss--v3510291.safetensors?download=true
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063061
- Serie de camara: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Punto de vista y distancia focal: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-distance
- Version Krea 2 en el catalogo del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486687
- Version MOSS Image en el catalogo del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510291
- Modelo en Civitai (version 3486687): https://civitai.com/models/3063061?modelVersionId=3486687
- Modelo en Civitai (version 3510291): https://civitai.com/models/3063061?modelVersionId=3510291
- Imagenes originales en Civitai: https://civitai.com/images/150035398 , https://civitai.com/images/150035388 , https://civitai.com/images/151708815 , https://civitai.com/images/151708970 , https://civitai.com/images/151709209
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Telephoto-Candid , https://huggingface.co/Rupert-Griffin12/Naidan-Cinema-Wide-Lens
