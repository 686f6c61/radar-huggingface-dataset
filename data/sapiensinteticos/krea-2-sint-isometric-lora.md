# Sapiensinteticos/Krea-2-Sint-Isometric-LoRA

## Resumen

Krea 2 Sint Isometric es un LoRA (adaptador de bajo rango) para el modelo de difusion texto-a-imagen Krea 2 Turbo, publicado por Sapiensinteticos bajo la licencia sint-fyi-model-license. Su proposito concreto es convertir Krea 2 en un generador de assets de videojuego en vista isometrica 2:1 (la proyeccion habitual en juegos por turnos y de estrategia), con un unico objeto por imagen sobre fondo gris plano, listo para recortar e integrar en un mapa.

El adaptador ocupa 218 MB en un unico archivo safetensors y se aplica como capa adicional sobre el modelo base `krea/Krea-2-Turbo`, no como un modelo independiente. Ademas de imponer la vista isometrica y el estilo toon con contorno oscuro, incorpora control direccional explicito mediante frases como `facing bottom-right` o `facing top-left`, una capacidad que, segun el autor, el modelo base suele ignorar.

Su relevancia es practica: ofrece una via reproducible (prompt, semilla y pesos documentados) para producir sprites y props coherentes entre si en pipelines de gamedev, sea en ComfyUI, via API de pago por imagen o en el navegador sobre infrastructura del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; el modelo base es Krea 2 Turbo |
| Parametros totales | No disponible (adaptador de 218 MB; no se declara el numero de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen, no LLM) |
| Tipos de cuantizacion | No disponible; se distribuye un unico safetensors de 218 MB pensado para cargarse sobre el modelo base |
| Idiomas soportados | No disponible (los prompts documentados estan en ingles) |
| Licencia | `sint-fyi-model-license` (etiqueta `license: other`), en `LICENSE.md` del repositorio |
| Formato de pesos | safetensors (`krea-2-sint-isometric_krea-1-0.safetensors`, 218 MB) |

Otros datos de la ficha: libreria `diffusers`, pipeline `text-to-image`, tamano del repo de 0,2 GB, 788 descargas y 4 likes en el momento de la consulta. Palabra de activacion (trigger): `sintiso`.

## Arquitectura y entrenamiento

El artefacto entregado es un LoRA que se superpone al modelo base `krea/Krea-2-Turbo` (relacion `adapter` declarada en la model card). No se publican datos sobre la arquitectura interna de Krea 2 Turbo, el tamano del dataset de entrenamiento, el numero de pasos, el metodo de ajuste (por ejemplo, DreamBooth, LoRA clasico o variantes de bajo rango) ni si hubo procesos de alineacion como RLHF o preferencia humana. Tampoco se indica la composicion del dataset ni si se generaron imagenes sinteticas para construir el conjunto.

La unica innovacion tecnica documentada es funcional y de condicionamiento: el adaptador enseña al modelo base a respetar la proyeccion isometrica 2:1 y a orientar el asset hacia una de las cuatro direcciones cardinales mediante texto plano en el prompt (`facing bottom-right`, `facing bottom-left`, `facing top-right`, `facing top-left`). La configuracion de referencia indicada por el autor es Krea 2 Turbo con 10 pasos, sampler `euler`, CFG 1 y resolucion 1024x1024, con una fuerza de LoRA recomendada de 0,75 (hasta 1,0 para el angulo mas estricto, a costa de colores mas apagados).

## Capacidades

- Generacion de imagen texto-a-imagen en proyeccion isometrica 2:1, con un unico asset por imagen y fondo gris plano listo para recorte.
- Control de orientacion del sujeto: hacia abajo-derecha, abajo-izquierda, arriba-derecha y arriba-izquierda.
- Estilo visual toon shading con contorno oscuro, aplicado de forma consistente entre generaciones.
- Cobertura de categorias de asset documentadas en la model card y en las recetas: edificios y torres, props (pozo, puesto de mercado), vehiculos (camion de bomberos, lanzadera), personajes (caballero) y criaturas.
- Consistencia reproducible: las recetas publican prompt, semilla y pesos (por ejemplo, semilla 202 y semilla 101) para regenerar el mismo asset y cambiar solo el sujeto.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente propias; es un modelo de difusion de una sola pasada.
- No se documentan capacidades multilingues; los prompts de referencia estan en ingles.

## Casos de uso

- Produccion de tiles y props para juegos isometricos: generar cada asset directamente en vista 2:1 y sobre fondo plano para recortarlo y colocarlo en la rejilla del mapa sin retoques de perspectiva.
- Generacion de variantes direccionales para animacion o cambio de orientacion: usar las cuatro frases `facing ...` para producir el mismo objeto mirado desde angulos distintos y montar sprites de personajes o vehiculos con orientacion.
- Prototipado rapido de juegos de estrategia o tower defense en fase de preproduccion: obtener edificios, torres y obstaculos coherentes en estilo toon con pocos pasos de inferencia (10 pasos, CFG 1), lo que abarata iterar sobre el arte.
- Kitbash de escenarios y decorados: generar props aislados (pozos, puestos, cajas) con el mismo estilo y fondo gris para componer escenas completas en un motor 2D o en un editor de tiles.
- Generacion de assets para juegos educativos, de tablero digitales o simuladores ligeros, donde el estilo toon con contorno oscuro mantiene legibilidad a tamano reducido.
- Integracion en pipelines de contenido bajo demanda: consumir el modelo como API de pago por imagen (0,05 USD por imagen segun la documentacion del autor) o via x402 con pago en USDC, para generar assets on-the-fly desde una herramienta de autor.
- Iteracion con artistas tecnicos: partir de las recetas publicadas (prompt, semilla y pesos) como plantilla y sustituir solo el sujeto, manteniendo la coherencia estilistica del set.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, CLIP-I, evaluacion humana) ni comparaciones numericas con otros LoRA o modelos.

## Requisitos de hardware

- El LoRA pesa 218 MB, pero la VRAM necesaria viene determinada por Krea 2 Turbo, cuyo tamano de parametros no se detalla en la informacion disponible; no es posible dar una cifra fiable de VRAM.
- Configuracion de referencia declarada: 1024x1024, 10 pasos, sampler `euler`, CFG 1, que es un regimen de pocos pasos y bajo coste de inferencia.
- GPU recomendadas: no disponible (no se especifica hardware objetivo).
- Despliegue local: ComfyUI, colocando el archivo en `models/loras` y cargandolo sobre Krea 2; tambien es compatible con el ecosistema `diffusers` al declararse `library_name: diffusers`.
- Despliegue sin GPU: disponible via AItag Connect en el navegador y mediante la API de Sapiens Sinteticos (0,05 USD por imagen, con la palabra de activacion aplicada automaticamente) y pago por llamada en USDC sobre Base mediante x402.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Sint Isometric | LoRA de estilo y vista | krea/Krea-2-Turbo | No aplica / 1024x1024 en la config probada | sint-fyi-model-license | Hugging Face, ComfyUI, API y navegador |
| Krea 2 Turbo (base) | Modelo de difusion texto-a-imagen | No aplica | No disponible | No disponible en la informacion | Referenciado como base del adaptador |
| Otros LoRA isometricos para difusion | LoRA | Distintos modelos base | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a tipo de artefacto, modelo base y via de acceso.

## Limitaciones y advertencias

- La palabra de activacion `sintiso` aislada no transmite el estilo: segun el autor, un prompt como `sintiso, a cozy bakery` produce un escaparate normal e incluso escribe "sintiso" en el cartel. Es obligatorio usar la frase completa con `isometric 2:1 game asset of ...`, la direccion `facing ...`, el estilo toon y el fondo gris.
- A fuerza de LoRA 1,0 el angulo es mas estricto pero los colores se vuelven mas apagados; el propio autor recomienda 0,75 como compromiso.
- El adaptador depende de Krea 2 Turbo; no funciona como modelo autonomo y hereda las limitaciones del base, que no se documentan en la ficha.
- No se documentan sesgos conocidos, comportamiento multilingue ni tasas de alucinacion visual (artefactos, objetos deformados o texto espurio). Al tratarse de un modelo generativo, el riesgo de artefactos y de texto ilegible en las imagenes existe y conviene revisar cada asset antes de integrarlo.
- La licencia es `sint-fyi-model-license` con etiqueta `license: other`: hay que leer `LICENSE.md` antes de usar los assets en produccion comercial, ya que no se especifican en la informacion disponible los terminos exactos de atribucion, redistribution o uso comercial.
- Existe un coste de pago por uso en las vias gestionadas: 0,05 USD por imagen tanto en AItag Connect como en la API de Sapiens Sinteticos.
- El repositorio indica la version "Krea 1.0" en el nombre del archivo de pesos, lo que puede generar confusion al seleccionar la version del adaptador.
- Solo hay datos de adopcion modestos en el momento de la consulta (788 descargas, 4 likes) y un unico archivo de pesos publicado, sin variantes cuantizadas ni versiones para otros modelos base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Isometric-LoRA
- Prueba en navegador (AItag Connect): https://www.aitag.app/connect/krea-2-sint-isometric
- Pagina en Civitai: https://civitai.com/models/3054567
- API y precios de Sapiens Sinteticos: https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-isometric
