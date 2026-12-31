# Rupert-Griffin12/Naidan-FlashCup

## Resumen

Naidan-FlashCup es un LoRA de concepto para generacion de imagen texto-a-imagen, publicado por el usuario Rupert-Griffin12 bajo la serie «Naidan». Se trata de un adaptador de bajo rango (234,7 MB en safetensors) entrenado sobre 120 imagenes para representar un objeto concreto —una copa/estimulador masculino portatil de TPE transparente— sobre el modelo base Krea 2. El repositorio esta etiquetado con `diffusion-single-file`, `lora`, `comfyui`, `krea2` y `not-for-all-audiences`, y su pipeline declarado es `text-to-image`.

El modelo resuelve un problema muy acotado: fijar la forma, el material y la iluminacion de un objeto de utileria concreto de forma consistente, evitando derivas morfologicas hacia otros objetos similares (linternas, cilindros rigidos, tubos organicos). No es un modelo de lenguaje ni un modelo fundacional, sino un peso auxiliar que se carga junto al checkpoint base y se activa mediante el token disparador `flashcup` combinado con una etiqueta de variante de cupula (`clear sleeve`, `tenga cup`, `flip stroker`, `egg stroker`, `spinner`, `automatic stroker`).

Su relevancia ahora es limitada pero clara: el repositorio se actualizo el 31 de diciembre de 2026, cuenta con 14 descargas y 1 like, y documenta de forma inusualmente detallada los parametros de muestreo usados en las imagenes de ejemplo (28 pasos, CFG 1,35, sampler Euler con schedule simple, LoRA a 0,8). El contenido es explicitamente para adultos y solo para personajes ficticios mayores de edad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusion, para el modelo base Krea 2 |
| Parametros totales | no disponible (peso en disco: 234,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible; se distribuye como safetensors de precision original |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors (archivo unico, `flashcup--v3285985.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, de matrices de bajo rango insertadas en las capas de atencion del modelo de difusion base Krea 2. No se publica informacion sobre el rango, las capas objetivo, el numero de parametros entrenables ni la configuracion de entrenamiento (learning rate, precision, hardware). El unico dato cuantitativo de entrenamiento es el tamano del conjunto: 120 imagenes.

El entrenamiento es de concepto puro sobre un objeto, con un disparador principal (`flashcup`) y un disparador secundario de variante de forma. La model card incluye instrucciones de inferencia derivadas de la practica: iniciar la fuerza del LoRA en 0,75-0,85, no volcar el TXT de entrenamiento completo en el encoder de texto (CLIP), usar disparadores cortos mas una caption descriptiva completa, y mantener los terminos organicos (`tentacles`, `suckers`, `organic`, `living flesh`, `milking machine`) fuera del prompt positivo y dentro del negativo. Tambien advierte de no apilar el LoRA MaleProductBox como concepto principal y de usar un LoRA de rostro propio para la identidad de la persona.

No se menciona RLHF, DPO ni tecnicas de alineacion, lo cual es coherente con un adaptador de difusion.

## Capacidades

- Generacion de imagen fotografica texto-a-imagen condicionada a un objeto de uso concreto, con variantes morfologicas seleccionables por etiqueta (`clear sleeve`, `tenga cup`, `flip stroker`, `egg stroker`, `spinner`, `automatic stroker`).
- Control de composicion mediante captions descriptivas largas: la model card demuestra prompts que describen por separado sujeto, acabado del producto, iluminacion y fondo.
- Integracion con modelos de concepto complementarios: la documentacion indica compatibilidad con LoRAs de habitat/caja, vitrinas de exhibicion y «Peek».
- Etiquetado de seguridad integrado en el flujo de trabajo: `legal adult`, `1boy` y una lista negativa explicita contra contenido de menores, manos extra, mas de un sujeto, objetos femeninos o marcas de agua.
- Soporte fragmentado de idiomas: la model card esta en chino y en ingles; los prompts de ejemplo se ofrecen en ingles.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio, por ser un adaptador de imagen.

## Casos de uso

- Ilustracion de producto ficticio en un catalogo: el LoRA fija la geometria (cilindro corto, pared gruesa, punta cerrada redondeada, base abierta) y evita que el objeto derive hacia una linterna o un bote rigido, lo que lo hace util para mantener coherencia entre varias imagenes de una misma ficha.
- Produccion de imagenes de vitrina o exposicion: combinado con LoRAs de vitrina y de exhibicion, permite colocar el objeto en un espacio museistico con sujeto, iluminacion de foco y fondo controlados mediante caption.
- Renderizado de conceptos de utileria con variante especificada: cambiando la etiqueta de forma se obtienen seis families distintas (transparente, lata de vacio, concha, huevo, botella fina, anillo con motor) sin reentrenar el adaptador.
- Flujo de trabajo en ComfyUI: el repositorio esta marcado con la etiqueta `comfyui` y el archivo es un safetensors unico, por lo que se carga como nodo LoRA junto al checkpoint `homofidelisKrea2NSFW_v10TURBOINT8Convrot` en una cadena estandar.
- Prototipado rapido de prompts para un concepto concreto: la model card documenta parametros reales (28 pasos, CFG 1,35, Euler simple) que sirven como punto de partida reproducible para nuevas imagenes del mismo objeto.
- Sorporte de documentacion visual para proyectos de ficcion: los usos sugeridos se restringen a personajes adultos ficticios, encajando en flujos de narrativa ilustrada o guiones de ficcion con advertencia 18+.
- Privacidad y uso personal: al ser un LoRA pequeno (234,7 MB) con licencia MITNC-1.0, se puede desplegar en local sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en aislamiento; 234,7 MB en disco indican un LoRA de rango bajo que no anade carga significativa. La VRAM real la determina el checkpoint base Krea 2, para el que la informacion disponible no indica requisitos.
- GPU recomendadas: no disponible. No se especifica hardware de referencia en la model card.
- Encaje en GPU de consumo: no hay datos. El peso del LoRA es pequeno, pero no se documenta el requisito del modelo base.
- Opciones de despliegue: ComfyUI (etiqueta explicita del repositorio), y cualquier runtime que cargue safetensors como LoRA sobre un pipeline de difusion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Los unicos parametros de inferencia documentados son 28 pasos, CFG 1,35 y sampler Euler con schedule simple sobre `homofidelisKrea2NSFW_v10TURBOINT8Convrot` con fuerza 0,8.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Modelo base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-FlashCup | LoRA de concepto | 234,7 MB | Krea 2 | mitnc-1.0 | Hugging Face + Civitai |
| MaleProductBox (serie Naidan) | LoRA de concepto | no disponible | Krea 2 | no disponible | referenciado en la misma model card |
| LoRAs de vitrina y «Peek» (serie Naidan) | LoRA de concepto | no disponible | Krea 2 | no disponible | referenciados como compatibles |
| Alternativas de la misma categoria (obj-eto de utileria) | LoRA de concepto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables, por lo que la comparativa se limita a la relacion de composicion documentada: FlashCup esta pensado para apilarse con otros LoRAs de la misma serie en lugar de competir con ellos.

## Limitaciones y advertencias

- Contenido solo para adultos: el repositorio tiene la etiqueta `not-for-all-audiences` y la model card exige personajes ficticios mayores de edad. No es apto para uso general ni en contextos no moderados.
- Restriccion de licencia: se identifica como `mitnc-1.0` con enlace a un archivo LICENSE propio; no se documenta en la informacion disponible si permite uso comercial.
- Riesgo de deriva morfologica: la propia documentacion advierte de que ciertas variantes (copa de cubierta dura, Flip, cilindros largos) tienden a convertirse en tubos largos; recomienda bajar la fuerza del LoRA y reforzar la descripcion de cilindro corto sin carcasa rigida.
- Dependencia de un modelo base concreto: solo se valida sobre Krea 2 (concretamente el checkpoint `homofidelisKrea2NSFW_v10TURBOINT8Convrot`), y no hay datos de comportamiento sobre otros modelos de difusion.
- Cobertura limitada: 120 imagenes de entrenamiento, una sola version publicada y ninguna metrica objetiva de calidad.
- No gestiona rostros ni envases: la model card indica que no cubre la cara del sujeto ni la caja del producto, por lo que hace falta otro LoRA para la identidad.
- Probabilidad de artefactos anatomicos: los prompts de referencia incluyen negativos especificos (`extra hands`, `doll joints`, `watermark`) que indican problemas conocidos en la generacion.
- Sesgos: no se documentan sesgos demograficos, pero el sesgo de composicion es evidente (un unico sujeto adulto masculino atletico, angulo de camara muy bajo, contexto de vestuario o vitrina).
- Riesgo de alucinacion de marca: la model card pide expresamente no usar empaquetados de marcas reales para simular imagenes oficiales de producto.
- Advertencia de prompt: no se deben introducir terminos organicos en el prompt positivo, lo que puede sorprender a usuarios acostumbrados a prompts de fantasia.
- Idioma: la documentacion del repositorio esta solo en chino e ingles; no hay version en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-FlashCup
- Peso safetensors (v3285985): https://huggingface.co/Rupert-Griffin12/Naidan-FlashCup/resolve/main/flashcup--v3285985.safetensors?download=true
- Hashes SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-FlashCup/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-FlashCup/blob/main/LICENSE
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio de la serie (categoria madura): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Conceptos adultos y dispositivos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-adultconcept
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3285985
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2905644
- Pagina en Civitai: https://civitai.com/models/2905644?modelVersionId=3285985
