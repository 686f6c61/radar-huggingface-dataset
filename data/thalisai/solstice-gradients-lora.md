# ThalisAI/solstice-gradients-lora

## Resumen

Solstice Gradients LoRA es un adaptador de bajo rango (LoRA) para el modelo de generación de imágenes Solstice 80M, desarrollado por ThalisAI (thalismind). Su propósito es específico: enseñar al modelo base a dibujar degradados de pixel art con bandas planas, paletas limitadas y tramado (dithering) ordenado o de tablero de ajedrez, imitando la técnica real de los artistas de pixel art sobre una rejilla de 32×32 píxeles. No es un modelo generalista, sino una especialización sobre un modelo base ya de por sí muy pequeño.

El adaptador se publica como versión experimental (v1, 2026-12-11) y el propio autor reconoce que las espirales, los centros descentrados y los degradados en forma de rombo todavía son débiles. Se distribuye como un único fichero `gradients.safetensors` de rango 16 con 2,4 millones de parámetros en fp32, con la misma estructura que los LoRA propios del modelo base.

Es relevante por su enfoque de nicho: demuestra cómo un modelo de tan solo 80 millones de parámetros puede especializarse mediante un LoRA pequeño para una tarea gráfica concreta, con un coste de entrenamiento y despliegue muy bajo. El modelo base es de tipo text-to-image y el adaptador se integra mediante el nodo LoRA de Pixel Art Nodes en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión/base text-to-image Solstice 80M |
| Parametros totales | 2,4 millones (solo el adaptador); el modelo base tiene 80 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (el fichero se distribuye en fp32); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles (los prompts de la model card están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre Solstice 80M, un modelo text-to-image de 80 millones de parámetros en su versión l62-1204 (modelo "Regular"). El LoRA se distribuye en fp32 y emplea el mismo formato que los LoRA propios de la release del modelo base, lo que permite cargarlo directamente con `generate.py` o con el nodo LoRA de Pixel Art Nodes en ComfyUI. El codificador de texto por defecto está restringido (gated), tal y como explica el quickstart de la release.

El entrenamiento se realizó sobre 7.998 sprites de 32×32 generados de forma procedural, unos 730 por cada uno de 11 tipos de degradado, en 11 formas distintas, con 3 a 8 colores cada uno extraídos de paletas de 5 o 6 bits. Los datos incluyen rampas de un solo tono, rampas de dos tonos, barridos de arcoíris y temáticas (atardecer, océano, fuego, tóxico, pastel, neón, tierra, gris, cálido-a-frío y otras). Las bandas, el tramado, los contornos, las direcciones y los puntos centrales varían; no hay antialiasing ni transparencia parcial. Las leyendas (captions) se escribieron a partir de los parámetros de dibujo de cada sprite y de las bandas visibles, de modo que colores, número de bandas, dirección y centro siempre coinciden; las 7.998 leyendas son distintas. Se eliminaron los casi duplicados (sprites con menos de 24 píxeles de diferencia).

## Capacidades

- Generación de degradados de pixel art con bandas planas sobre rejilla de 32×32, con paletas limitadas.
- Tipos de degradado: lineal, radial, cónico, diamante, cuadrado, estrella (de cuatro a ocho puntas), starburst (con 8-12 rayos), espiral, lineal espejado, atardecer y de dos colores con tramado.
- Formas: baldosa, orbe, cuadrado redondeado, estrella, corazón, diamante, hexágono, insignia de escudo, gota, medialuna (abriéndose a izquierda o derecha) y anillo; admite el modificador "small" para una forma más pequeña.
- Control de colores en orden, dirección, centro, número de bandas (de tres a ocho, o bandas que se estrechan hacia el borde) y contorno (negro, morado oscuro o sin contorno).
- Tramado ordenado fino o suave, o tramado de tablero de ajedrez entre bandas.
- Aplicación de degradados con bandas sobre sujetos ordinarios: hojas de espada con degradado rojo-amarillo, pociones morado-rosa, etc.
- Activación mediante el disparador textual "banded gradient" al inicio del prompt.
- Fuerza de LoRA recomendada entre 0.6 y 1.0: 1.0 da las bandas más limpias en prompts de degradado; 0.6 conserva más el dibujo propio del modelo base en sujetos ordinarios.

## Casos de uso

- Generación de assets para videojuegos retro: el modelo produce sprites de 32×32 con degradados bandeados listos para usar como orbes, pociones, insignias o baldosas en un juego de pixel art, con control explícito del número de bandas y la paleta.
- Creación de iconos y elementos de interfaz: un degradado radial o lineal en forma de baldosa o cuadrado redondeado sirve como fondo de botón, icono de recurso o marcador de mapa en una interfaz de estética retro.
- Prototipado rápido de paletas: al especificar los colores en orden y el tipo de degradado, el artista puede explorar combinaciones cromáticas antes de dibujar a mano, reduciendo el tiempo de iteración.
- Ilustración de objetos con bandas: aplicar el disparador a un sujeto ordinario (una espada, una poción, un escudo) permite obtener variantes con degradado integrado sin salir del flujo de pixel art.
- Generación de fondos y cielos estilizados: los degradados de atardecer con horizonte y bandas de cielo permiten crear escenas de fondo simples para prototipos o maquetas.
- Docencia y demostración de técnicas de pixel art: el modelo ilustra de forma controlada conceptos como el bandeado, el tramado ordenado y el tramado de tablero de ajedrez, útil en materiales didácticos.
- Pruebas de integración en pipelines de ComfyUI: al cargarse con el nodo LoRA de Pixel Art Nodes, sirve para validar flujos de trabajo de generación por lotes con semillas y prompts fijos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, precisión de bandas, etc.) ni comparaciones numéricas con otros adaptadores. Solo se documenta cualitativamente qué tipos de degradado funcionan bien (radial, lineal, atardecer, starburst, cónico, tramados de dos colores, bandeado sobre objetos) y cuáles son débiles (espirales, centros descentrados, diamante).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa muy poco (2,4 millones de parámetros en fp32, del orden de decenas de MB), por lo que el grueso del consumo lo determina el modelo base de 80 millones de parámetros; no se documenta una cifra concreta de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base, es probable que quepa en GPU de consumo, pero no se confirma.
- ¿Cabe en GPU de consumo? No se especifica en la documentación; el tamaño reducido del modelo base sugiere que sí, pero no hay dato oficial.
- Opciones de despliegue: `generate.py` del repositorio del modelo base y el nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros adaptadores LoRA de degradados de pixel art ni modelos comparables de la misma categoría con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Versión experimental: el propio autor advierte que las espirales suelen salir como bandas concéntricas siguiendo la forma, que los centros descentrados se siguen solo de forma aproximada y que el degradado en diamante a menudo se dibuja como bandas diagonales.
- El disparador "banded gradient" añade bandas a todo aquello con lo que se use: por ejemplo, "banded gradient, red apple" produce una manzana a rayas, lo que puede no ser deseado.
- El modelo base y el adaptador están orientados a una rejilla de 32×32 píxeles; no se documenta soporte para otras resoluciones.
- El codificador de texto por defecto del modelo base está restringido (gated), lo que añade un paso de solicitud de acceso antes de poder ejecutar el quickstart.
- No hay información sobre sesgos, riesgo de alucinación en el sentido textual ni comportamiento multilingüe; los prompts documentados están en inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del codificador de texto restringido antes de desplegar en producción.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo aparece como 0.0 GB, lo que puede indicar que los pesos no están efectivamente alojados o que la métrica no está actualizada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-gradients-lora
- Modelo base Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m-pixel-art
- Repositorio del autor: https://github.com/thalismind
- Nodo LoRA para ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-gradients-lora/blob/main/LICENSE
