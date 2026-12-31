# Rupert-Griffin12/Naidan-Soviet-1930-Art

## Resumen
Naidan-Soviet-1930-Art es un LoRA de estilo artistico para generacion de imagenes por texto (text-to-image), desarrollado por el usuario Rupert-Griffin12 dentro de su coleccion "Naidan's Art Portfolio". El adaptador reproduce la estetica de la pintura figurativa sovietica de los anos 30: pinceladas suaves y visibles, paleta apagada y temas cotidianos como huertos, abedules, pueblos riberenos, herreros, panaderias y estudios de pintores.

Tecnicamente no es un modelo autonomo, sino un archivo unico en formato safetensors de 148,7 MB (0,1 GB de repositorio) que se aplica sobre checkpoints base compatibles con la libreria `diffusion-single-file`; la model card documenta su uso con el checkpoint de terceros `pornmasterMoss_mix_v2` (MOSS Image) a peso 1.0. Se distribuye como LoRA para ComfyUI con la etiqueta generica de entrenamiento `soviet1930art` y una frase de estilo fija al final del prompt.

Su relevancia es acotada pero clara: es un ejemplo reciente (publicado el 29 de diciembre de 2026) de adaptador de bajo rango para control estilistico fino, con licencia MITNC-1.0 que excluye explicitamente a Anthropic y partes relacionadas, y con documentacion bilingue (chino e ingles) de parametros de muestreo verificados en las imagenes de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (archivo safetensors de 148,7 MB; numero de parametros no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible (se distribuye un unico archivo safetensors de precision no declarada) |
| Idiomas soportados | chino (`zh`) e ingles (`en`) en los prompts |
| Licencia | MITNC-1.0 (identificador `other` en Hugging Face; la seccion 2 excluye a Anthropic y a las partes relacionadas que define) |
| Formato de pesos | safetensors, archivo unico (`soviet1930art_moss--v3485284.safetensors`) |

## Arquitectura y entrenamiento
El artefacto es un LoRA que se inyecta en las capas del modelo base de difusion. La model card no documenta la arquitectura del checkpoint subyacente, ni el rango del adaptador, ni el numero de pasos de entrenamiento, ni la composicion del dataset. La unica referencia al base es el uso de `pornmasterMoss_mix_v2` (MOSS Image) en las imagenes de ejemplo, con 35 pasos, CFG 3, muestreador `er_sde` con planificador `simple` y resoluciones de 896x1152 o 1152x896.

El entrenamiento se infiere orientado a capturar estilo pictorico y tematica de la epoca: la card describe "pinceladas suaves y visibles, colores apagados" y enumera como sujetos de entrenamiento huertos y abedules, pueblos riberenos y embarcaderos, pozos de aldea, fraguas, talleres de tejido, panaderias, estudios de pintores, playas y picnic. Tambien se indica que las escenas NSFW conservan la textura de oleo. No se reportan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades
- Generacion de imagenes por texto con estetica de pintura figurativa sovietica de los anos 30 (oleo, pincelada visible, paleta apagada).
- Cobertura de generos: retrato y figuras humanas, paisaje, bodegon e interiores.
- Control de estilo mediante prompt: palabra disparadora `soviet1930art` al inicio y la frase de cola "A representational painting with softly visible brushwork, muted colors." al final.
- Composicion de escenas en una sola frase descriptiva completa.
- Compatibilidad con ComfyUI y con flujos `diffusion-single-file`.
- Capacidad NSFW preservando el acabado pictorico.
- Prompts en chino e ingles.
- Encadenamiento con otros LoRA y con el checkpoint base elegido (la card advierte de no apilar LoRA fotorrealistas como "Lenovo", que arrastran el resultado hacia la fotografia).
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso, vision de entrada ni audio: es exclusivamente un adaptador generativo de imagen.

## Casos de uso
- Ilustracion editorial de epoca: generar cabeceras y aperturas de articulos sobre historia sovietica o Europa de entreguerras con una estetica documentada y coherente entre piezas, fijando la palabra disparadora y la frase de cola.
- Diseno de escenarios para videojuegos o novelas graficas ambientados en los anos 30: producir fondos de pueblos riberenos, fraguas y embarcaderos a 896x1152 para su posterior retoque o integracion como texturas.
- Creacion de series tematicas de laminas: paisajes de abedules, pozos de aldea, panaderias y talleres de tejido generados en lote con los mismos parametros (35 pasos, CFG 3, `er_sde`/`simple`) para mantener uniformidad visual.
- Prototipado de arte conceptual: explorar rapidamente variantes de una escena (bodegon, interior de estudio de pintor) antes de encargar una ilustracion final a mano.
- Instalacion artistica o murales: previsualizar composiciones pictoricas de gran formato y decidir encuadres antes de la impresion.
- Proyectos de humanidades digitales: documentar visualmente objetos y oficios de la epoca (ferreteria, telares, hornos) para acompanar catalogos academicos.
- Contenido NSFW con acabado de oleo: la propia model card indica que las escenas adultas mantienen la estetica pictorica, lo que permite un uso restringido a plataformas de contenido para adultos.
- Integracion en pipelines de ComfyUI como nodo parte de un grafo mayor, componiendo el LoRA con el checkpoint base y enlazando la salida a nodos de escalado o postprocesado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta parametros de muestreo de ejemplo (checkpoint `pornmasterMoss_mix_v2`, LoRA 1.0, 35 pasos, CFG 3, `er_sde`/`simple`, 896x1152 y 1152x896) y enlaces a imagenes de muestra; no hay FID, CLIP score ni comparativas cuantitativas.

## Requisitos de hardware
- VRAM estimada: no disponible para el LoRA por separado; el consumo real depende casi por completo del checkpoint base de difusion sobre el que se cargue, dato no documentado.
- Peso en disco del adaptador: 148,7 MB, trivial frente al checkpoint base.
- GPU recomendadas: no disponibles; el rendimiento estara determinado por el modelo base y la resolucion (896x1152 o 1152x896).
- Cabe en GPU de consumo: el adaptador por si mismo si; el limite lo fija el checkpoint base, no documentado en esta ficha.
- Opciones de despliegue: ComfyUI y cualquier entorno que soporte `diffusion-single-file` y LoRA en safetensors.
- Latencia y throughput: no disponibles. Como referencia de configuracion, la card cita 35 pasos con CFG 3, pero sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de archivo | Idiomas | Licencia | Estado y descargas |
|---|---|---|---|---|---|
| Naidan-Soviet-1930-Art | LoRA sobre modelo de difusion (estilo pintura sovietica 1930) | 148,7 MB | zh, en | MITNC-1.0 | Publicado 2026-12-29; 14 descargas, 1 like |
| Rupert-Griffin12/Naidan-Sketch-Line | LoRA de estilo (linea de boceto) | no disponible | no disponible | no disponible | Listado como obra relacionada |
| Rupert-Griffin12/Naidan-Naturalist-Study | LoRA de estilo (ilustracion naturalista) | no disponible | no disponible | no disponible | Listado como obra relacionada |
| Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables | LoRA de estilo (manuscrito iluminado) | no disponible | no disponible | no disponible | Listado como obra relacionada |

No hay comparativas de rendimiento ni de parametros frente a otros LoRA de estilo porque la informacion disponible no incluye esos datos. Los tres modelos relacionados son del mismo autor y siguen la misma plantilla de distribucion (safetensors unico, uso en ComfyUI).

## Limitaciones y advertencias
- Riesgo de arrastre hacia el fotorrealismo si se apilan LoRA fotorrealistas: la propia card advierte explicitamente de no combinarlo con LoRA tipo "Lenovo".
- La calidad final depende del checkpoint base; el uso documentado con `pornmasterMoss_mix_v2` es un entorno concreto y no garantiza el mismo aspecto en otros modelos de difusion.
- Incompatibilidad probable con bases que no compartan el espacio latente del checkpoint de entrenamiento; no hay lista de bases compatibles publicada.
- Licencia MITNC-1.0: la seccion 2 excluye a Anthropic y a las partes relacionadas que define. Es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Derechos de terceros: la card indica que las condiciones de los componentes ascendentes y los derechos de terceros permanecen vigentes, sin detallar el linaje del dataset de entrenamiento.
- Sesgo tematico: el adaptador esta entrenado para una estetica y una iconografia muy concretas (pintura figurativa sovietica de los anos 30); fuera de ese dominio puede degradar la composicion o forzar la paleta apagada.
- Idiomas: los prompts solo estan documentados en chino e ingles; no hay evidencia de funcionamiento equivalente en castellano.
- Advertencias de contenido: las imagenes de ejemplo enlazadas en Civitai y el uso documentado con un checkpoint etiquetado como NSFW requieren verificacion de las politicas de la plataforma de destino.
- Sin benchmarks ni evaluaciones de sesgo publicadas; no debe asumirse un comportamiento deseado en entornos de produccion sin pruebas propias.
- Repositorio muy reciente y con adopcion minima (14 descargas), por lo que la documentacion puede cambiar sin aviso.

## Enlaces
- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Soviet-1930-Art
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Soviet-1930-Art/blob/main/LICENSE
- Fichero de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Soviet-1930-Art/resolve/main/soviet1930art_moss--v3485284.safetensors?download=true
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Soviet-1930-Art/blob/main/SHA256SUMS.txt
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de arte y miniaturas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art
- Serie de pintura, linea y estudios: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art/art-fineart
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3062125
- Pagina de la version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3485284
- Listado original en Civitai: https://civitai.com/models/3062125
- Version en Civitai: https://civitai.com/models/3062125?modelVersionId=3485284
- Imagenes de ejemplo: https://civitai.com/images/149933290, https://civitai.com/images/149933288, https://civitai.com/images/149933287, https://civitai.com/images/149933292
- Coleccion en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-09-art-and-miniatures-6b339d8a2d45f98187feffea
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Sketch-Line, https://huggingface.co/Rupert-Griffin12/Naidan-Naturalist-Study, https://huggingface.co/Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables
