# ryangdev/tabletopcv-demo-v024

## Resumen

TabletopCV v0.24 es un paquete de pesos ONNX de deteccion y reconocimiento de cartas de juegos de mesa y coleccionables (TCG), publicado por el desarrollador independiente ryangdev bajo licencia Apache-2.0. Incluye un reconocedor basado en DINOv2-S (variante `v4b_soup50`), endurecido frente a reflejos y oclusiones, junto con dos detectores de cuadrilateros de cuatro esquinas basados en YOLOX-S y YOLOX-Nano.

El repositorio no contiene un unico modelo de lenguaje, sino un conjunto de modelos de vision por computador acompanados de bancos de embeddings verificados ("Game Pack v1") para seis juegos: Riftbound, One Piece Card Game, Yu-Gi-Oh!, Disney Lorcana, Pokemon TCG y Magic: The Gathering, con entre 1.534 y 54.091 cartas indexadas por pack.

Es relevante porque resuelve un problema practico de vision: localizar cartas en una superficie de juego con condiciones reales de iluminacion y reconocer su identidad a partir de un indice de embeddings, sin almacenar arte con derechos de autor en el repositorio. El tamano total del repo es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor DINOv2-S (`v4b_soup50`) + detectores YOLOX-S y YOLOX-Nano (cuadrilateros de 4 esquinas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; no procesa texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | no disponible (modelo visual; los nombres de carta de los packs estan en sus idiomas originales) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El pipeline combina deteccion y reconocimiento. La deteccion se realiza con dos variantes de YOLOX (YOLOX-S y YOLOX-Nano) especializadas en localizar cuadrilateros de cuatro esquinas, es decir, la geometria proyectiva de una carta vista en perspectiva sobre una mesa. El reconocimiento de identidad usa un backbone DINOv2-S, cuyo checkpoint se denomina `v4b_soup50` y que, segun la model card, esta endurecido frente a reflejos (glare) y oclusiones.

El reconocimiento se apoya en bancos de embeddings por juego ("Game Pack v1"), con manifiestos JSON (`riftbound-pack.json`, `onepiece-pack.json`, `yugioh-pack.json`, `lorcana-pack.json`, `pokemon-pack.json`, `mtg-pack.json`). Riftbound y One Piece Card Game incluyen ademas indice espacial; el resto son "Bank-only". Los packs con arte atribuido (`art.mode = "template"`) resuelven las imagenes en el cliente del visor desde APIs de terceros o CDN especificos del juego. No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento, ni sobre si se aplicaron tecnicas de ajuste tipo RLHF/DPO (no aplicables en un modelo de vision de este tipo).

## Capacidades

- Deteccion de cartas como cuadrilateros de cuatro esquinas en imagenes de mesa (YOLOX-S para mayor precision, YOLOX-Nano para despliegue ligero).
- Reconocimiento de identidad de carta mediante embeddings DINOv2-S frente a bancos indexados por juego.
- Tolerancia a reflejos y oclusiones parciales gracias al checkpoint `v4b_soup50`.
- Cobertura de seis TCG con packs verificados: Riftbound (1.534 cartas), One Piece Card Game (5.316), Yu-Gi-Oh! (14.639), Disney Lorcana (3.515), Pokemon TCG (19.800) y Magic: The Gathering (54.091).
- Indice espacial disponible en los packs de Riftbound y One Piece Card Game.
- Resolucion de arte de carta en cliente mediante APIs de terceros (Scryfall, TCGdex, Lorcast, RiftSight) sin almacenar arte con derechos de autor.
- No incluye generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes.

## Casos de uso

- Digitalizacion de colecciones: el usuario fotografia una pila o funda de cartas y el detector YOLOX localiza cada carta como cuadrilatero; el reconocedor DINOv2-S asigna la identidad contra el banco del juego (por ejemplo, las 54.091 cartas de MTG), permitiendo inventariar sin introducir codigos manualmente.
- Seguimiento de partidas en directo: con el indice espacial de los packs Riftbound y One Piece, el sistema puede rastrear la posicion de cartas en la mesa entre fotogramas y asociar cada region detectada a una carta concreta.
- Asistentes de juego y overlays: integracion en una aplicacion de camara que muestre informacion de la carta reconocida superponiendo el arte resuelto en cliente desde Scryfall, TCGdex, Lorcast o RiftSight, sin redistribuir imagenes protegidas.
- Verificacion de mazos y listas: comprobar que las cartas fisicas de un mazo coinciden con una lista declarada, usando el banco de embeddings del juego correspondiente para validar cada carta detectada.
- Despliegue en dispositivos de borde: la variante YOLOX-Nano permite ejecutar deteccion en hardware modesto (movil, Raspberry Pi con aceleracion) para previsualizar cartas antes de enviar la imagen a un reconocimiento mas preciso.
- Control de calidad en tiendas o torneos: escanear mesas o lotes de cartas para detectar duplicados, cartas no permitidas en un formato o inventariar stock, aprovechando la tolerancia a reflejos del reconocedor en condiciones de luz reales.
- Investigacion en vision por computador: el paquete sirve como referencia reproducible (pesos ONNX, manifiestos y bancos de embeddings) para experimentar con reconocimiento fine-grained y deteccion de objetos con geometria proyectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo completo ocupa unos 0,1 GB, por lo que los pesos ONNX de DINOv2-S y YOLOX-S/Nano son ligeros y cabe esperar ejecucion en CPU y en GPU de gama baja, aunque no se especifican cifras.
- GPU recomendadas: no disponibles. Por el tamano de los modelos (DINOv2-S y familia YOLOX-S/Nano) son compatibles con GPU de consumo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: previsiblemente si (cualquier GPU con soporte ONNX Runtime), si bien no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: al distribuirse en ONNX, es ejecutable con ONNX Runtime (CPU o GPU) y con runtimes compatibles con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TabletopCV v0.24 (este) | Deteccion YOLOX + reconocimiento DINOv2-S | no disponible | no aplica | sin benchmarks publicados | Apache-2.0 | Hugging Face (repo `ryangdev/tabletopcv-demo-v024`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling; cualquier expectativa de ese tipo es erronea.
- No se publican metricas de precision, recall ni tasas de error por juego; el rendimiento real en condiciones de iluminacion adversas no esta cuantificado.
- Los bancos de embeddings cubren seis TCG concretos; cartas de otros juegos o ediciones no incluidas en los packs no seran reconocidas.
- Los packs "Bank-only" (Yu-Gi-Oh!, Disney Lorcana, Pokemon TCG y Magic: The Gathering) carecen de indice espacial, lo que limita el seguimiento en mesa frente a Riftbound y One Piece.
- El arte de carta no se almacena en el repositorio; la resolucion depende de APIs de terceros (Scryfall, TCGdex, Lorcast, RiftSight) y de su disponibilidad y condiciones de uso.
- La licencia Apache-2.0 cubre los pesos y el codigo del repositorio, pero no exime del cumplimiento de derechos de autor sobre nombres, marcas y arte de las cartas de cada juego.
- El proyecto es un toolkit independiente y no esta afiliado ni respaldado por Wizards of the Coast, The Pokemon Company, Ravensburger, Riot Games, Bandai, Konami ni Bushiroad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni mantenimiento demostrado.
- El numero de version (`v0.24`) y la etiqueta `demo` sugieren un estado experimental; conviene no desplegarlo en produccion critica sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/ryangdev/tabletopcv-demo-v024
- Sitio del proyecto: https://tabletop.cv
- Scryfall (arte e IDs de Magic: The Gathering): https://scryfall.com
- TCGdex (arte e IDs de Pokemon TCG): https://tcgdex.dev
- Lorcast (arte e IDs de Disney Lorcana): https://lorcast.com
- RiftSight (arte de Riftbound): https://riftsight.gg
