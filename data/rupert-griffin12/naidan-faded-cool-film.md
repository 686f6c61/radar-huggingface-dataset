# Rupert-Griffin12/Naidan-Faded-Cool-Film

## Resumen
Naidan-Faded-Cool-Film (褪色冷调) es un LoRA de estilo fotografico para modelos de difusion de texto a imagen, publicado por Rupert-Griffin12 dentro de su serie de estilos "Naidan". No es un modelo base, sino un adaptador de bajo rango que se carga sobre checkpoints compatibles para reproducir el aspecto de un escaneo de negativo en color desvaido: dominante cian y verde-cian, colores apagados, luz plana de dia nublado o fluorescente y grano fino.

El repositorio distribuye dos versiones del LoRA en formato safetensors de un solo archivo: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). Ambas se activan con la palabra clave `fadedcoolfilm` y estan pensadas para cargarse en ComfyUI o en cualquier runtime que admita LoRA sobre el checkpoint base correspondiente.

Su relevancia es acotada pero util: ofrece un acabado estetico coherente y reproducible para escenas cotidianas frias (calles, estaciones, tiendas de conveniencia, pasillos de apartamento) sin necesidad de reentrenar el modelo base. El proyecto tiene adoptacion muy baja (18 descargas y 1 like en el momento de la consulta) y esta distribuido bajo una licencia propia denominada mitnc-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; no es un modelo base |
| Parametros totales | no disponible (pesos del adaptador: 234,7 MB en la version Krea 2; 148,7 MB en la version MOSS Image) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | mitnc-1.0 (campo `license: other` con nombre `mitnc-1.0`) |
| Formato de pesos | safetensors de archivo unico (`diffusion-single-file`) |
| Checkpoints base compatibles | Krea 2 (probado con `darkbeast5C_K2T_bf16`) y MOSS Image (probado con `pornmasterMoss_mix_v2_bf16`) |
| Tamano del repositorio | 0,4 GB |
| Palabra clave de activacion | `fadedcoolfilm` |

## Arquitectura y entrenamiento
El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion del modelo de difusion base. No se publica informacion sobre el rango, las capas adaptadas, el numero de pasos de entrenamiento, el dataset utilizado ni el metodo de captura del estilo (por ejemplo, si deriva de pares imagen-texto o de un dataset propio).

Las unicas referencias tecnicas de la model card son las configuraciones de inferencia con las que se generaron las imagenes de muestra: para Krea 2, 8 pasos, CFG 1, sampler Euler con schedule simple y peso de LoRA 1,0; para MOSS Image, 35 pasos, CFG 3, sampler er_sde con schedule simple y peso de LoRA 1,0. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades
- Generacion de imagenes fotorrealistas con un acabado de negativo en color desvaido: tinte cian y verde-cian, saturacion baja y sombras lavadas.
- Control de grano fino y de iluminacion atmosferica (dia nublado plano, luz neblinosa, tubos fluorescentes).
- Composicion de escenas con varias personas mediante prompts estructurados: numero de personas, descripcion individual (etnia, edad exacta entre 21 y 24 anos, pelo, ropa, calzado), accion, escenario y cierre con una frase de color y grano.
- Soporte de prompts en chino e ingles.
- Compatible con ComfyUI y con el formato de archivo unico safetensors.
- Integracion con otros LoRA del mismo autor o de terceros: la model card indica que algunas imagenes de muestra se generaron con LoRA adicionales cargados.
- no disponible: no hay indicios de soporte de control de imagen (ControlNet, img2img), inpainting, tool calling ni capacidades de agente.

## Casos de uso
- Ambientacion de escenas urbanas cotidianas: generar imagenes de calles, estaciones o tiendas de conveniencia con una estetica coherente de fotografia analogica fria, usando la receta de prompt recomendada (palabra clave, sujetos, accion, escenario y frase de color y grano).
- Creacion de storyboards y referencias de direccion de fotografia: producir conjuntos de imagenes con una paleta consistente para previsualizar el look de un proyecto audiovisual antes del rodaje.
- Ilustracion editorial y de prensa: obtener imagenes con una textura documental y apagada adecuada para articulos sobre vida cotidiana urbana, transporte o comercios de barrio.
- Prototipado de identidad visual para marcas: explorar variantes de color y grano fijas aplicables a campanas con estetica analogica, manteniendo la misma receta de prompt entre generaciones.
- Generacion de material para redes sociales y portafolios artisticos: series tematicas con un estilo reconocible sin reentrenar el modelo base.
- Investigacion en estilizacion con LoRA: usar el adaptador como caso de estudio de transferencia de estilo sobre checkpoints distintos (Krea 2 y MOSS Image) con configuraciones de muestreo muy diferentes (8 pasos frente a 35 pasos).
- Composicion con otros LoRA: la model card documenta ejemplos generados con adaptadores adicionales, por lo que puede combinarse con otros LoRA de personaje o de iluminacion controlando el peso de cada uno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta los parametros de muestreo usados en las imagenes de muestra (pasos, CFG, sampler y schedule) para cada version, sin metricas objetivas como FID, CLIP score o evaluaciones humanas.

## Requisitos de hardware
- VRAM estimada: no disponible de forma especifica para el LoRA; el consumo lo determina el checkpoint base sobre el que se carga, no el adaptador. Como referencia de peso de disco, el adaptador ocupa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image).
- GPU recomendadas: no disponible en la informacion proporcionada. Al tratarse de un LoRA de difusion de texto a imagen, requerira una GPU con VRAM suficiente para el modelo base; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; depende del checkpoint base elegido.
- Opciones de despliegue: ComfyUI (la model card incluye la etiqueta `comfyui` y archivos safetensors de archivo unico compatibles con flujos de trabajo de ComfyUI). Otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a modelos de difusion de imagen.
- Latencia y throughput estimados: no disponibles; dependen del checkpoint base y de la configuracion de muestreo. Los ejemplos documentados usan entre 8 pasos (Krea 2, CFG 1) y 35 pasos (MOSS Image, CFG 3).

## Comparativa con modelos similares

| Modelo | Tipo | Checkpoint base | Contexto / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Faded-Cool-Film | LoRA de estilo fotografico | Krea 2 y MOSS Image | Adaptador de 148,7-234,7 MB | mitnc-1.0 | Hugging Face y Civitai |
| Naidan-Golden-Fujifilm | LoRA de estilo fotografico | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Cross-Process-Film | LoRA de estilo fotografico | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Pink-Infrared-Film | LoRA de estilo fotografico | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Boomtown-Film-Late-80s-Color-Negative | LoRA de estilo fotografico | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Direct-Flash-Film | LoRA de estilo fotografico | no disponible | no disponible | no disponible | Hugging Face |

Los unicos comparables identificados son los cinco LoRA de la misma serie enlazados en la model card; todos comparten enfoque (estilo fotografico analogico) pero no se dispone de parametros, licencia ni datos de rendimiento de ellos en la informacion proporcionada.

## Limitaciones y advertencias
- Adopcion muy baja: 18 descargas y 1 like en el momento de la consulta, sin evaluaciones externas ni verificacion independiente de calidad o consistencia del estilo.
- Sesgo de dominios recomendados: la propia model card indica que el estilo funciona mejor en escenarios cotidianos frios (calles, estaciones, tiendas de conveniencia, pasillos de apartamento); en otros dominios (retrato de estudio, paisaje, producto) el resultado no esta documentado.
- Dependencia del checkpoint base: las pruebas se realizaron sobre dos checkpoints concretos (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`), uno de ellos con nomenclatura y tematica para adultos; el comportamiento sobre otros modelos base de la familia no esta verificado.
- Receta de prompt muy prescriptiva: la model card exige un orden concreto (palabra clave, numero de personas, datos fisicos individuales, accion, escenario y frase de color y grano); fuera de esa estructura, el resultado puede degradarse.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede producir anatomias, textos en imagen y objetos incoherentes; no se documentan mecanismos de mitigacion.
- Idiomas: solo se documentan prompts en chino e ingles; no hay evidencia de soporte para otros idiomas, incluido el castellano.
- Licencia: la licencia `mitnc-1.0` es un texto propio con `license: other`, y no se han encontrado en la informacion disponible los terminos completos sobre uso comercial, redistribucion o atribucion; debe revisarse el archivo LICENSE antes de usarlo en produccion.
- Contenido sensible: algunos checkpoints de prueba y ejemplos enlazados a Civitai pertenecen a contextos de contenido para adultos; conviene verificar la idoneidad del flujo de trabajo antes de desplegarlo.
- No hay garantia de soporte ni mantenimiento: el repositorio se creo el 2026-12-29 y se actualizo el 2026-12-31, sin historial de mantenimiento publicado.

## Enlaces
- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Faded-Cool-Film
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Faded-Cool-Film/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Faded-Cool-Film/blob/main/SHA256SUMS.txt
- Portafolio de estilos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3071272
- Version Krea 2 en Civitai: https://civitai.com/models/3071272?modelVersionId=3498430
- Version MOSS Image en Civitai: https://civitai.com/models/3071272?modelVersionId=3498443
- Modelo relacionado (Golden Fujifilm): https://huggingface.co/Rupert-Griffin12/Naidan-Golden-Fujifilm
- Modelo relacionado (Cross Process Film): https://huggingface.co/Rupert-Griffin12/Naidan-Cross-Process-Film
- Modelo relacionado (Pink Infrared Film): https://huggingface.co/Rupert-Griffin12/Naidan-Pink-Infrared-Film
- Modelo relacionado (Boomtown Film - Late 80s Color Negative): https://huggingface.co/Rupert-Griffin12/Naidan-Boomtown-Film-Late-80s-Color-Negative
- Modelo relacionado (Direct Flash Film): https://huggingface.co/Rupert-Griffin12/Naidan-Direct-Flash-Film
