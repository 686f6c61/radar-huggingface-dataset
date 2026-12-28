# Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA

## Resumen
Krea 2 Tinta Bestiary LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes texto-a-imagen, desarrollado por Sapiensinteticos. Dibuja criaturas que son objetos animados ("bestiario de objetos que caminan"): una farola con patas de garza, una maquina de escribir que repta sobre patas de laton, una tetera sobre zancos de ciguena, con un estilo consistente de linea fina de tinta, aguada hueso y crema, detalles de laton y oxido y fondo verde salvia plano.

El adaptador se ha entrenado sobre la base Krea 2 Turbo (variante de Krea 1.0) y tambien se distribuye en una version para MOSS Image 1.0. No es un modelo independiente: se aplica encima del modelo base mediante la libreria diffusers o en ComfyUI, y se activa con la palabra de disparo `tintasint` al inicio del prompt. Su relevancia actual es practica: permite mantener un estilo de ilustracion muy definido, tipo libro de bestiario o cuento oscuro, sin prompts de estilo largos, con dos ficheros de pesos de 138 MB y 218 MB respectivamente.

El repositorio suma 917 descargas y 1 like, con 0,4 GB de tamano total y actualizacion el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen |
| Parametros totales | No disponible (el adaptador pesa 138 MB en version MOSS y 218 MB en version Krea) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagenes; longitud de prompt no documentada) |
| Tipos de cuantizacion | No disponible; se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | otra: sint-fyi-model-license (enlace a LICENSE.md en el repositorio) |
| Formato de pesos | safetensors (dos variantes: `krea-2-tinta-bestiary_moss-1-0.safetensors` y `krea-2-tinta-bestiary_krea-1-0.safetensors`) |

## Arquitectura y entrenamiento
Se trata de un LoRA, es decir, un conjunto de pesos de bajo rango que se inyecta sobre el modelo base Krea 2 Turbo (relacion `adapter` respecto a `krea/Krea-2-Turbo`). El pipeline declarado es `text-to-image` y la libreria es `diffusers`. La model card no detalla el numero de imagenes de entrenamiento, la composicion del dataset, el rango del LoRA, la tasa de aprendizaje ni si hubo tecnicas como ajuste de texto inverso o regularizacion con imagenes del modelo base; todos esos datos son no disponibles.

La model card si documenta la identidad estetica que el adaptador impone: linea de tinta fina, lavado hueso y crema, acentos de laton y oxido y fondo verde salvia plano. La receta recomendada varia segun el modelo base: sobre Krea 1.0 (Krea 2 Turbo), 10 pasos, CFG 1, muestreador euler con planificador simple y resolucion 1248 x 832; sobre MOSS Image (SFT), 30 pasos, CFG 3, euler / simple y 1216 x 832. La fuerza recomendada del LoRA es 1.0.

## Capacidades
- Generacion de imagenes texto-a-imagen de criaturas-objeto ("objetos que crecieron un cuerpo") en estilo de ilustracion de libro de bestiario.
- Palabra de disparo `tintasint`, que debe colocarse como primera palabra del prompt.
- Estructura de prompt recomendada: disparador, nombre de la criatura, materiales de construccion y accion que realiza; la descripcion material es lo que realmente guia la generacion.
- Consistencia estetica automatica: linea de tinta, paleta hueso/crema, laton oxidado y fondo verde salvia sin necesidad de palabras de estilo.
- Extension fuera del bestiario: la model card indica que el estilo se mantiene en otros sujetos como faros, barcos de pesca o un hombre remendando una red; sobre MOSS la escena completa (mar y cielo) se pinta alrededor del sujeto.
- No soporta tool calling, razonamiento multi-paso ni modos de pensamiento: es un adaptador exclusivamente de imagen.
- Capacidades multilingues: no documentadas; los ejemplos de la model card estan en ingles.
- Ejecucion en navegador sin GPU mediante AItag Connect (0,05 USD por imagen) y sin instalacion en Civitai.

## Casos de uso
- Ilustracion de libros de cuentos y bestiarios: generar una ficha visual por criatura a partir de una descripcion de materiales y accion (por ejemplo, "Lampwick, farola con patas de garza que enciende una vela"), manteniendo el mismo trazo y paleta en toda la serie.
- Prototipado de conceptos para videojuegos de fantasia oscura: crear en pocas pasadas un catalogo de enemigos o PNJ no humanos con un lenguaje visual comun, antes de encargar arte final al equipo humano.
- Material para juegos de rol de mesa: ilustrar manuales de criaturas con prompts de una sola linea y semillas fijas, reutilizando las recetas publicadas en la model card.
- Diseno de productos impresos y merchandising: portadas de cuadernos, tarjetas y posters con criaturas sin rostro humano, donde la ausencia de personas del bestiario evita problemas de diversidad o semblanza.
- Generacion de fondos y elementos narrativos coherentes: la model card confirma que el estilo se traslada a faros, barcos o escenas costeras, util para ambientar un relato con la misma mano grafica.
- Produccion sin infraestructura propia: mediante AItag Connect en navegador o Civitai, un ilustrador sin GPU puede generar a 0,05 USD por imagen y decidir cuales escalar.
- Integracion en ComfyUI: colocar el safetensors en `models/loras` y cargarlo sobre Krea 2 Turbo (10 pasos, CFG 1, 1248x832) o sobre MOSS Image (30 pasos, CFG 3, 1216x832) para lotes automatizados con seeds controladas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Al ser un LoRA estetico, no aplican metricas estandar como MMLU, HumanEval o GSM8K; la model card solo aporta ejemplos visuales con prompts, seeds y parametros de muestreo.

## Requisitos de hardware
- El adaptador en si ocupa 138 MB (MOSS) o 218 MB (Krea), pero la VRAM efectiva depende del modelo base Krea 2 Turbo o MOSS Image, no del LoRA; no se especifican requisitos de VRAM en la informacion disponible.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) para el modelo base; dato no disponible.
- Ejecucion en consumer GPU: no confirmada en la informacion disponible; la model card si ofrece una via alternativa de ejecucion en navegador sin GPU (AItag Connect).
- Despliegue: `diffusers` como libreria declarada; ComfyUI (carpeta `models/loras`) y generacion online en AItag Connect y Civitai.
- Latencia y throughput: no disponibles. Los parametros de muestreo sugeridos son 10 pasos (Krea 1.0) y 30 pasos (MOSS 1.0), ambos con euler / simple.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea 2 Tinta Bestiary LoRA | LoRA sobre Krea 2 Turbo / MOSS Image | Adaptador de 138 MB (MOSS) y 218 MB (Krea); base no especificada | No disponible | Sin benchmarks; ejemplos visuais en la model card | sint-fyi-model-license ("other") | Hugging Face (917 descargas), Civitai, AItag Connect, ComfyUI |
| Krea 2 Turbo (`krea/Krea-2-Turbo`) | Modelo base texto-a-imagen | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo base referenciado; datos no disponibles |
| MOSS Image 1.0 (SFT) | Modelo base texto-a-imagen | No disponible | No disponible | No disponible | No disponible en la informacion | Modelo base compatible referenciado; datos no disponibles |

Otros LoRA de estilos alternativos no estan documentados en la informacion proporcionada, por lo que no se incluyen en la comparativa.

## Limitaciones y advertencias
- El nombre de la criatura por si solo no aporta nada: si solo se escribe un nombre y una accion, el resultado son personas ordinarias dibujadas con el mismo trazo. La descripcion material del objeto es obligatoria.
- Requiere seguir la receta indicada (fuerza 1.0; 10 pasos y CFG 1 sobre Krea 1.0; 30 pasos y CFG 3 sobre MOSS 1.0); desviarse de paso, CFG o resolucion puede degradar el estilo.
- No conviene anadir palabras de estilo ni describir el fondo: el LoRA ya impone linea y verde salvia; sobre MOSS, ademas, pinta la escena completa (mar, cielo) alrededor del sujeto.
- Sesgos conocidos: no documentados. Al no generar figuras humanas por defecto, los riesgos de semblanza del bestiario son menores, pero la model card no aporta analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido de texto; no obstante, la composicion anatomica de criaturas puede fallar y la model card no reporta tasas de exito.
- Idiomas: no disponibles; todos los ejemplos y recetas estan en ingles y no hay evidencia de buen funcionamiento con prompts en castellano.
- Licencia: `sint-fyi-model-license` (categoria "other"); las condiciones de uso comercial, redistribucion y atribucion no estan descritas en la informacion disponible y deben consultarse en `LICENSE.md` antes de utilizarlo en produccion. La licencia del modelo base Krea 2 Turbo tambien puede imponer condiciones adicionales.
- Al ser un adaptador acoplado a dos bases concretas, los ficheros no son intercambiables: el de MOSS solo corre sobre MOSS Image 1.0 y el de Krea solo sobre Krea 1.0.
- Repositorio con muy poca traccion (1 like), por lo que no hay validacion comunitaria ni informes de fallos disponibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Tinta-Bestiary-LoRA
- Pagina en Civitai: https://civitai.com/models/3047205
- Ejecucion en navegador (AItag Connect): https://www.aitag.app/connect/krea-2-tinta?utm_source=huggingface&utm_medium=card&utm_campaign=krea-2-tinta
- Licencia: LICENSE.md en el repositorio de Hugging Face
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
