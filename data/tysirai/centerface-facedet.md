# tysirai/CenterFace-FaceDet

## Resumen

CenterFace-FaceDet es un modelo de deteccion y alineacion facial publicado por el usuario tysirai en Hugging Face bajo el identificador `tysirai/CenterFace-FaceDet`. No se trata de un modelo de lenguaje, sino de un detector de caras que devuelve simultaneamente cajas delimitadoras, cinco puntos faciales (landmarks) y puntuaciones de confianza para cada rostro detectado en una imagen. La ficha envuelve el modelo CenterFace original descrito en el paper arXiv:1911.03599 (Xu, Yan, Sun, Yang y Luo, 2019), cuyo codigo y pesos estan disponibles en el repositorio Star-Clouds/CenterFace.

El modelo se distribuye como un nodo "hosted" de la libreria `tysirai`, que carga los pesos ONNX originales desde el repositorio Star-Clouds/CenterFace en el commit `b82ec0c4`, verificandolos mediante SHA-256 sin copiarlos. La tarea declarada es `face/detection` dentro de la categoria `object-detection`, y se entreno sobre la particion train de WIDER FACE (CUHK-CSE/wider_face).

Su relevancia practica radica en que ofrece una interfaz unificada de deteccion y alineacion en una sola pasada, con salidas tensoriales bien definidas (cajas, landmarks, scores y mascara de validez) y con umbrales de fidelidad documentados frente a la implementacion de referencia. Es util como componente de preprocesado en pipelines de reconocimiento facial, analitica de video o moderacion de contenido, aunque sus pesos y datos de entrenamiento imponen restricciones de licencia que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterFace (deteccion y alineacion facial basada en "face as point"); backbone y detalles no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | pesos originales en ONNX; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | pesos MIT; codigo Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0 |
| Formato de pesos | ONNX (cargado desde Star-Clouds/CenterFace); el repo usa safetensors como tag de plataforma |
| Entrada | `images` (tipo image) |
| Salidas | `boxes` Tensor(B, N, 4), `landmarks` Tensor(B, N, 5, 2), `scores` Tensor(B, N), `valid` Tensor(B, N) bool |
| Preprocesado | imagen redimensionada al siguiente multiplo de 32 de su propio tamano |
| Umbral de score | 0.05 |
| Umbral NMS | 0.3 |
| Formato de cajas | x, y, w, h en pixeles de la imagen de entrada |

## Arquitectura y entrenamiento

CenterFace es un detector facial de una sola etapa que formula la deteccion como un problema de puntos: en lugar de predecir solo cajas, el modelo localiza el centro del rostro y deriva de ahi la caja y los cinco landmarks faciales (ojos, nariz y comisuras de la boca). Esta formulacion conjunta de deteccion y alineacion en una unica pasada es la innovacion principal descrita en el paper arXiv:1911.03599. La implementacion distribuida aqui carga el grafo ONNX original de Star-Clouds/CenterFace en el commit `b82ec0c4`, verificado por SHA-256.

El entrenamiento se realizo sobre la particion train del dataset WIDER FACE (CUHK-CSE/wider_face), un benchmark estandar de deteccion facial con anotaciones de cajas y distintos niveles de dificultad (easy, medium, hard). No se dispone en la informacion proporcionada de detalles sobre el numero de imagenes, la composicion exacta del dataset, el backbone concreto ni si se aplicaron tecnicas de aumento de datos o destilacion. Tampoco se documentan fases de RLHF/DPO, logicas en un modelo de vision de este tipo.

El nodo aplica un preprocesado determinista: redimensiona la imagen al siguiente multiplo de 32 de su propio tamano, aplica un umbral de score de 0.05 y un NMS de 0.3. Las salidas se rellenan (padding) hasta el mayor numero de caras del lote, se ordenan por score y se acompanan de una mascara `valid` que indica que entradas son reales. Las cajas se expresan como x, y, w, h en pixeles de la imagen de entrada.

## Capacidades

- Deteccion de rostros en imagenes, devolviendo cajas delimitadoras con coordenadas en pixeles.
- Alineacion facial: prediccion de cinco landmarks por rostro (Tensor(B, N, 5, 2)).
- Puntuacion de confianza por deteccion (`scores`) para filtrar resultados.
- Mascara de validez (`valid`) para gestionar lotes con distinto numero de caras.
- Procesamiento por lotes (dimension B en todas las salidas).
- Deteccion en escenas con distintos niveles de dificultad, segun los resultados reportados en WIDER FACE (easy, medium, hard).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo "thinking", vision generativa, audio ni generacion de texto.

## Casos de uso

- Preprocesado para reconocimiento facial: el modelo entrega cajas y landmarks en una sola pasada, lo que permite recortar y alinear cada rostro antes de pasarlo a un modelo de embeddings faciales, reduciendo el numero de etapas del pipeline.
- Analitica de video y conteo de personas: al procesar fotogramas por lotes y devolver scores y mascara `valid`, se puede filtrar detecciones de baja confianza y contar rostros de forma robusta en escenas con varias caras.
- Moderacion de contenido: la deteccion de rostros con umbral de score configurable (0.05 por defecto) permite localizar caras para aplicar desenfoque o anonimizacion automatica en imagenes subidas por usuarios.
- Etiquetado y curacion de datasets: las cajas y landmarks generados pueden usarse como preanotaciones para acelerar el etiquetado manual de imagenes en proyectos de vision, revisando despues los resultados con la mascara `valid`.
- Sistemas de control de acceso o presencia: integrado en un pipeline de camara, el detector localiza rostros y sus puntos clave para alimentar un modulo de verificacion posterior, con la ventaja de una unica salida tensorial estandarizada.
- Investigacion en deteccion facial: al reproducir el modelo CenterFace con pesos verificados por SHA-256 y umbrales documentados, sirve como linea base reproducible para comparar con detectores mas recientes sobre WIDER FACE.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`) sobre WIDER FACE, split val:

| Metrica | Valor |
|---|---|
| ap@easy | 92.26 |
| ap@medium | 91.05 |
| ap@hard | 79.05 |

Estos valores se reportan tanto para el dataset `tysirai/WIDER-FACE-Detection` (revision v1) como para la media agregada del leaderboard `tysirai/Face-Detection-Leaderboard-results` (revision 2026.1, run `d00036f14b8c1c42`). No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un detector facial de una sola etapa y pesos ONNX, la huella es tipicamente reducida, pero no se confirma un valor concreto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la model card indica que las salidas de fidelidad se generaron en CPU, por lo que la inferencia en CPU es viable.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/CenterFace-FaceDet@v1")`); al ser un grafo ONNX, tambien puede ejecutarse con runtimes ONNX estandar, aunque esto no se documenta explicitamente en la ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Preprocesado obligatorio: redimensionado al siguiente multiplo de 32, umbral de score 0.05 y NMS 0.3 para reproducir el comportamiento documentado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos (por ejemplo, RetinaFace, MTCNN o SCRFD) que permitan una comparacion rigurosa de parametros, contexto, rendimiento, licencia y disponibilidad. Los unicos resultados numericos disponibles son los del propio CenterFace-FaceDet sobre WIDER FACE. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); conviene tratarlos con cautela.
- Los datos de entrenamiento (WIDER FACE) estan bajo licencia CC-BY-NC-ND-4.0, lo que puede restringir el uso comercial del modelo derivado segun la interpretacion legal aplicable, aunque los pesos se declaren MIT.
- La licencia de los pesos es MIT y la del codigo Apache-2.0; es necesario respetar ambas y la del dataset de entrenamiento.
- Riesgo de sesgo: el dataset WIDER FACE no garantiza representacion equilibrada por edad, etnia, genero, iluminacion u oclusion; el detector puede rendir peor en rostros subrepresentados o en condiciones adversas (angulos extremos, baja resolucion, oclusiones), como refleja la caida de ap@hard (79.05) frente a ap@easy (92.26).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- El preprocesado (multiplo de 32, umbral 0.05, NMS 0.3) esta fijado en el nodo; cambiarlo puede alterar los resultados respecto a los valores de fidelidad documentados.
- Las salidas se rellenan hasta el mayor numero de caras del lote; es imprescindible usar la mascara `valid` para no interpretar entradas de relleno como detecciones.
- Los pesos se cargan desde un repositorio externo (Star-Clouds/CenterFace) en un commit concreto; si ese repositorio cambia o desaparece, la carga puede fallar.
- No se documentan limitaciones especificas de resolucion de entrada ni de numero maximo de caras por imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CenterFace-FaceDet
- Paper CenterFace (arXiv:1911.03599): https://arxiv.org/abs/1911.03599
- Codigo original: https://github.com/Star-Clouds/CenterFace
- Pesos originales ONNX: https://github.com/Star-Clouds/CenterFace/tree/b82ec0c4844e89fd5a0305986aed9bdf33c72585/models/onnx
- Repositorio de pesos en Hugging Face: https://huggingface.co/Star-Clouds/CenterFace
- Dataset WIDER FACE: https://huggingface.co/datasets/CUHK-CSE/wider_face
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/Face-Detection-Leaderboard-results/tree/2026.1
