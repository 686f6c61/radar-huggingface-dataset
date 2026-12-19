# ryangdev/kenbunshoku-onepiece

## Resumen

Kenbunshoku One Piece (release B2.6) es un sistema de vision por computador compuesto por dos modelos ONNX pequenos orientados al reconocimiento de cartas del juego de cartas coleccionables One Piece Card Game en fotogramas de video de gameplay. Lo desarrolla ryangdev como parte del proyecto Kenbunshoku, una extension de Chrome con licencia Apache-2.0 que muestra el arte oficial de una carta cuando el usuario pasa el puntero sobre ella en videos de YouTube o Twitch.

El sistema combina un detector YOLOX-Nano (3,7 MB, fp32) que localiza cartas en el fotograma y clasifica si muestran la cara o el dorso, y un reconocedor basado en caracteristicas de MobileNetV3-Small con proyeccion (4,0 MB, fp32) que convierte un recorte de la cara de la carta en un vector de 128 valores. La identificacion final se realiza por recuperacion de imagenes contra un banco de 5.781 vectores que cubren 5.794 entradas de catalogo agrupadas en 2.998 identidades.

Es relevante porque demuestra un pipeline de reconocimiento de cartas completamente local y ligero (menos de 8 MB de pesos en total) entrenado con el toolkit open source cardvision, con reglas de aceptacion publicadas y verificables (tau 0.62, delta 0.05, reintento de rotacion activado). No es un modelo de lenguaje ni genera imagenes: solo lee cartas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLOX-Nano (2 clases: cara y dorso) + reconocedor MobileNetV3-Small con proyeccion a vector de 128 dimensiones |
| Parametros totales | No disponible (pesos: detector 3,7 MB fp32; reconocedor 4,0 MB fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible (el catalogo incluye algunos printings solo en japones, sin que ello implique soporte de cartas japonesas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (detector.onnx, recognizer.onnx) + JSON (bank.json, catalog.json, accept.json, release.json) |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero, `detector.onnx` (YOLOX-Nano, dos clases, fp32) localiza las cartas en el fotograma y devuelve caja, puntuacion y clase (cara o dorso). Segundo, `recognizer.onnx` toma el recorte de la cara y extrae un vector de 128 valores mediante caracteristicas de MobileNetV3-Small seguidas de una proyeccion. La identificacion se resuelve por recuperacion de imagenes: se compara el vector contra `bank.json` (5.781 vectores, uno por carta, calculados a partir de imagenes de cartas que no se distribuyen) y se aplica la regla de aceptacion de `accept.json` (tau 0.62, delta 0.05, reintento de rotacion activado). `bank.identity-groups.json` define que entradas de catalogo cuentan como una misma identidad (una carta y sus otras impresiones), con 2.998 identidades en total.

Los modelos se entrenaron con el toolkit open source cardvision (paquete Python `cardvision` en PyPI y runtime TypeScript `cardvision-browser`), y las etiquetas estan en el dataset companero `kenbunshoku-onepiece-labels`. Las comprobaciones de las releases B2.2 a B2.6 se hicieron sobre 23 fotogramas etiquetados de entrenamiento y 400 escenas generadas, comparando los nuevos printings con una referencia de 200 printings no vistos por el reconocedor en escenas generadas similares; son controles de desarrollo, no un test held-out. La release B2.6 anade 12 printings de promocion (7 con sufijo `_en1` para cartas que solo tenian imagen japonesa y 5 paralelas de promocion) y se revalido contra B2.5 con 0 cambios en 408 eventos de hover sobre fotogramas etiquetados y 4.064 eventos sobre escenas generadas.

## Capacidades

- Deteccion de cartas en fotogramas de video de gameplay con caja delimitadora, puntuacion y clase (cara o dorso).
- Identificacion de la carta mediante recuperacion de imagenes contra un banco de 5.781 vectores.
- Agrupacion por identidad: una carta y sus otras impresiones se resuelven como una sola identidad (2.998 identidades); las cartas que solo comparten nombre se tratan como cartas distintas; todas las variantes de carta DON!! son una identidad.
- Reintento de rotacion en la regla de aceptacion para cartas giradas.
- Catalogo de 5.794 cartas con ids, nombres, tipos y facetas (13 sin arte y por tanto ausentes del banco).
- Integracion en navegador mediante el runtime TypeScript `cardvision-browser` y en la extension de Chrome Kenbunshoku.
- No genera imagenes ni texto; no incluye arte de cartas.

## Casos de uso

- Extension de navegador para visualizacion de cartas: al pasar el puntero sobre una carta en un video de YouTube o Twitch, el detector localiza la carta, el reconocedor la identifica y la extension muestra el arte oficial; es el caso de uso principal del proyecto y para el que estan calibrados los umbrales.
- Analisis de videos de gameplay: procesar fotogramas de partidas grabadas para extraer la secuencia de cartas jugadas, usando el detector para localizar cartas y el banco de vectores para nombrarlas.
- Indexacion y busqueda de contenido: etiquetar automaticamente videos o clips con las cartas que aparecen, aprovechando que la identificacion devuelve una identidad de catalogo estable entre impresiones.
- Herramientas de coleccionismo: comprobar que carta aparece en una imagen o fotograma comparando el vector extraido contra el banco, con la regla de aceptacion publicada para decidir si hay coincidencia.
- Overlays en directo: integrar el runtime `cardvision-browser` en una pagina web para mostrar informacion de la carta bajo el puntero sin enviar imagenes a un servidor, al ser modelos ONNX de pocos megas.
- Control de calidad de catalogos: detectar entradas duplicadas o mal agrupadas comparando vectores del banco y revisando los grupos de identidad, como se hizo con la correccion de OP09-051_p2 en B2.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta controles de desarrollo de las releases B2.2 a B2.6 (comparaciones sobre 23 fotogramas etiquetados y 400 escenas generadas, con 0 cambios de hover entre B2.5 y B2.6), y advierte de que las cifras medidas en B2 no se volvieron a medir en el conjunto held-out para B2.6.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos suman 7,7 MB en fp32 (3,7 MB el detector y 4,0 MB el reconocedor), mas el banco de 5.781 vectores de 128 valores.
- GPU recomendadas: no disponible; por tamano, el pipeline cabe en cualquier GPU consumer y previsiblemente en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual e incluso en equipos sin GPU dedicada, aunque no hay datos publicados de latencia.
- Opciones de despliegue: runtime ONNX (los pesos son `detector.onnx` y `recognizer.onnx`), runtime TypeScript `cardvision-browser` para paginas web, y el paquete Python `cardvision` del toolkit de entrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de reconocimiento de cartas del One Piece Card Game ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Proyecto no oficial de fans, no afiliado ni respaldado por Bandai ni por ningun editor; los nombres y artes de las cartas pertenecen a sus propietarios.
- Solo lee cartas: no genera imagenes y no incluye arte de cartas en el repositorio.
- Las cifras de rendimiento se midieron en la release B2; B2.6 no se ha vuelto a medir en el conjunto held-out, y los pesos y vectores sin cambios no garantizan salidas identicas tras anadir cartas o corregir grupos de identidad, porque una carta nueva o reagrupada puede convertirse en candidata o segunda opcion para otra.
- Los controles de las releases B2.2 a B2.6 son de desarrollo (23 fotogramas etiquetados y 400 escenas generadas), no un test held-out, y no establecen la precision de la extension en las cartas anadidas.
- El catalogo incluye algunos printings solo en japones, lo que no implica soporte de cartas japonesas.
- 13 entradas del catalogo no tienen arte y estan ausentes del banco; no pueden identificarse.
- Una coincidencia nombra la identidad, no necesariamente la impresion concreta: la imagen que muestre una aplicacion puede ser otra impresion de la misma carta.
- Riesgo de confusion entre cartas con dibujos muy similares: la model card documenta que P-101_p2 solo coincidia con otra impresion en el recuento de keypoints mas bajo del build, y que dos cartas de promocion (P-004 y P-035) conservan imagen japonesa porque la inglesa se rechazo como casi duplicada.
- Licencia Apache-2.0 para los pesos, con la advertencia de que los derechos sobre nombres y artes de cartas son de sus propietarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryangdev/kenbunshoku-onepiece
- Dataset de etiquetas: https://huggingface.co/datasets/ryangdev/kenbunshoku-onepiece-labels
- Proyecto Kenbunshoku (extension de Chrome): https://github.com/ryangswe/kenbunshoku
- Toolkit cardvision: https://github.com/ryangswe/riftsight-vision
