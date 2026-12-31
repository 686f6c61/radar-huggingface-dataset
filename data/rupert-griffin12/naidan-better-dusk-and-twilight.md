# Rupert-Griffin12/Naidan-Better-Dusk-and-Twilight

## Resumen

Naidan-Better-Dusk-and-Twilight (黄昏暮色) es un LoRA de imagen para modelos de difusion de texto a imagen, publicado por el usuario Rupert-Griffin12 dentro de su coleccion personal Naidan. Su funcion concreta es controlar la iluminacion de exteriores en la franja del crepusculo: separar la luz calida residual del horizonte, el azul profundo del cielo y las primeras luces artificiales encendidas, tanto en hora dorada (sol bajo) como en hora azul.

Se distribuye como fichero unico de difusion (formato safetensors) con dos variantes entrenadas sobre el mismo dataset pero para checkpoints distintos: Krea 2 (234,7 MB) y MOSS Image (148,7 MB). Ambas se activan con la palabra clave `betterduskhour` y estan pensadas para cargarse en ComfyUI u otros frontends compatibles con LoRA.

Su relevancia es acotada pero util: es un ejemplo de LoRA hiperespecializado en un fenomeno fisico concreto (transicion de luz al atardecer) que separa dos casos que los modelos base suelen confundir, la luz dorada y la hora azul, y lo hace con un dataset y una frase de efecto documentados en la propia ficha del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion text-to-image (no es un modelo base; no se detalla si el backbone es U-Net o transformer de difusion) |
| Parametros totales | no disponible (pesos en safetensors de 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; los ejemplos usan checkpoints en bf16) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (variante de licencia MIT; la seccion 2 excluye a Anthropic y a las partes que esa clausula define) |
| Formato de pesos | safetensors (single-file, libreria `diffusion-single-file`) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA, no un modelo completo. La ficha indica que la variante MOSS Image se entreno sobre el mismo dataset que la variante Krea 2, pero no publica el numero de pasos, el rango del LoRA, la tasa de aprendizaje ni el tamano del conjunto de imagenes. Se trata, por tanto, de un adaptador de bajo rango destinado a inyectarse en checkpoints concretos (los ejemplos citados usan `darkbeast5C_K2T_bf16` para Krea 2 y `pornmasterMoss_mix_v2_bf16` para MOSS Image).

La innovacion es de enfoque, no de arquitectura: el entrenamiento se centra en un fenomeno de iluminacion delimitado (crepusculo) y la ficha documenta una frase de efecto concreta que se uso durante el entrenamiento (`Golden hour backlight catches the hair and edges, the low sun sits just above the horizon, amber and peach clouds and long shadows show the last minutes before sunset`), lo que indica condicionamiento textual con prompts descriptivos largos y bien estructurados. La descripcion menciona dos registros diferenciados: hora dorada con contraluz en pelo y contornos, nubes ambar y melocoton y sombras largas, y hora azul con cielo azul profundo, banda rosa en el horizonte y farolas calidas.

## Capacidades

- Generacion de imagenes de exteriores con iluminacion de crepusculo (playas, campos de trigo, azoteas, balcones y muelles segun la ficha).
- Diferenciacion explicita entre luz calida residual en el horizonte, azul del cielo y primeras luces artificiales encendidas.
- Control de la hora dorada: contraluz de sol bajo, rim-lighting en pelo y bordes, nubes ambar y melocoton, sombras largas.
- Control de la hora azul: cielo azul profundo, banda rosa en el horizonte, farolas ya encendidas.
- Compatible con ComfyUI y con el ecosistema de ficheros unicos de difusion.
- Activacion mediante palabra clave `betterduskhour`.
- Soporte de prompt en chino e ingles.
- No es un modelo de lenguaje: no ofrece tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido textual.

## Casos de uso

- Ilustracion de escenarios al atardecer en pipelines de generacion en ComfyUI: se inserta el LoRA con fuerza 1.0 y se antepone `betterduskhour,` para conseguir coherencia de luz entre una serie de imagenes de un mismo proyecto editorial, evitando que cada imagen caiga en una hora del dia distinta.
- Fondos para videojuegos o animacion con hora dorada: la frase de efecto documentada permite fijar contraluz y sombras largas de forma repetible, lo que reduce la variabilidad entre tomas de un mismo entorno (por ejemplo, un campo de trigo o un muelle).
- Creacion de escenas urbanas de hora azul: el LoRA distingue el cielo azul profundo y la banda rosa del horizonte de las farolas ya encendidas, algo util para ilustrar ciudades al anochecer sin que la luz artificial domine la escena.
- Retrato en exterior con contraluz: la ficha describe el rim-lighting en pelo y contornos, aplicable a sesiones de personajes con sol bajo detras del sujeto.
- Produccion de bancos de imagenes para diseno grafico (portadas, posters, ilustraciones de articulos) donde se necesita una paleta ambar y melocoton consistente sin reentrenar el modelo base.
- Experimentacion con checkpoints especificos: al existir una variante para Krea 2 y otra para MOSS Image, el LoRA sirve para comparar el comportamiento del mismo fenomeno de luz en dos bases distintas y decidir cual se integra en un flujo de trabajo concreto.
- Uso en modelos mixtos con otros LoRA: la ficha advierte de que algunos ejemplos publicados llevan otros LoRA cargados ademas de este, por lo que sirve como pieza dentro de cadenas de adaptadores que combinan luz, estilo y personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del repositorio no incluye metricas cuantitativas (FID, CLIP score, preferencia humana ni comparativas numericas).

Los unicos datos operativos publicados son los ajustes de las imagenes de ejemplo:

| Version | Checkpoint de prueba | Fuerza LoRA | Steps | CFG | Sampler y schedule |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1 | 8 | 1 | Euler · simple |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | 1 | 35 | 3 | er_sde · simple |

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el LoRA. El consumo lo determina el checkpoint base, no el adaptador; los ficheros pesan 234,7 MB (Krea 2) y 148,7 MB (MOSS Image) y se suman en memoria al modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada. Dependen del checkpoint base sobre el que se aplique el LoRA.
- Cabe en GPU de consumo: no se puede confirmar sin conocer el checkpoint base; el adaptador en si ocupa menos de 0,25 GB.
- Opciones de despliegue: ComfyUI (carga de LoRA sobre el checkpoint), y cualquier frontend que admita LoRA en safetensors con la arquitectura del modelo base correspondiente. No se documentan opciones de servidor (vLLM, TGI, llama.cpp) porque no aplica a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles. Los datos de generacion publicados se limitan a 8 pasos con CFG 1 en Krea 2 y 35 pasos con CFG 3 en MOSS Image para las imagenes de ejemplo.

## Comparativa con modelos similares

El autor publica otros LoRA de la misma serie de luz y clima, lo que permite una comparativa dentro del propio ecosistema:

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Better-Dusk-and-Twilight | LoRA (Krea 2 y MOSS Image) | Crepusculo: hora dorada y hora azul | mitnc-1.0 | Hugging Face y Civitai |
| Naidan-Real-Dawn-Light-Cold-Blue-Sunrise | LoRA de la misma serie | Amanecer con luz azul fria | no disponible en la informacion | Hugging Face |
| Naidan-Cyber-Night | LoRA de la misma serie | Escena nocturna con neon | no disponible en la informacion | Hugging Face |

No se dispone de comparativas con LoRA de terceros centrados en iluminacion de atardecer, ni de datos de rendimiento que permitan contrastar calidad objetivamente.

## Limitaciones y advertencias

- Es un LoRA, no un modelo autonomo: no funciona sin un checkpoint base compatible, y las dos variantes estan entrenadas para bases distintas (Krea 2 y MOSS Image), por lo que no son intercambiables sin perdida de calidad.
- La licencia mitnc-1.0 excluye explicitamente a Anthropic y a las partes definidas en su seccion 2; el uso comercial debe revisarse contra ese texto antes de integrarlo en produccion. Los derechos de terceros y las licencias upstream del checkpoint base siguen aplicando.
- Algunos ejemplos publicados combinan este LoRA con otros adaptadores, de modo que la fuerza 1.0 documentada corresponde a esas cadenas y no necesariamente a un uso aislado.
- La ficha esta redactada en chino e ingles; no hay documentacion en castellano ni guia de parametros fuera de los ajustes de ejemplo.
- No se publican datos de entrenamiento (pasos, rango, dataset), lo que dificulta evaluar sesgos o generalizacion fuera de los escenarios descritos (playas, campos de trigo, azoteas, balcones y muelles).
- El modelo esta orientado a un fenomeno de luz muy concreto; usarlo fuera del crepusculo puede alterar la iluminacion de la escena de forma no deseada.
- El repositorio tiene un volumen muy bajo de uso (19 descargas y 1 me gusta en el momento de la consulta) y no hay historial publico de evaluacion por terceros.
- Los ajustes de ejemplo usan checkpoints con nombres que sugieren contenido para adultos; conviene verificar el contenido y las condiciones de uso de la base antes de desplegarlo en entornos publicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Dusk-and-Twilight
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Dusk-and-Twilight/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Dusk-and-Twilight/blob/main/SHA256SUMS.txt
- Pagina original en Civitai: https://civitai.com/models/3059226
- Version Krea 2 en Civitai: https://civitai.com/models/3059226?modelVersionId=3483982
- Version MOSS Image en Civitai: https://civitai.com/models/3059226?modelVersionId=3481092
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portfolio Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de luz y clima: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light
- Subserie amanecer, crepusculo y neon: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light/light-twilight
- Estadisticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3059226
- Coleccion en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-04-light-and-weather-6b339cd35dfe6706db82e1b1
- Trabajo relacionado (amanecer): https://huggingface.co/Rupert-Griffin12/Naidan-Real-Dawn-Light-Cold-Blue-Sunrise
- Trabajo relacionado (noche cyber): https://huggingface.co/Rupert-Griffin12/Naidan-Cyber-Night
