# voxelshogi/voxelshogi-transformer-s

## Resumen

VoxelShogi Transformer-S es un modelo de aprendizaje supervisado desarrollado por VoxelShogi (autor `ayutaz`) para el juego del shogi en tres dimensiones sobre un tablero de 9×9×9. El modelo recibe una representacion del tablero (729 casillas × 43 caracteristicas) y produce dos salidas: una politica de movimiento (scores sobre un espacio de acciones de longitud fija) y una estimacion de valor de la posicion desde el punto de vista del jugador en turno. No es un modelo de lenguaje: es un modelo de dominio especifico para un juego de tablero.

Arquitectonicamente es un transformer de 6 capas con aproximadamente 5,02 millones de parametros (5.021.064 segun los pesos en safetensors), entrenado mediante imitacion de un motor de busqueda que actua como profesor. Se distribuye en formato ONNX en tres variantes (FP32, FP16 e INT8) para ejecucion en navegador mediante Web Workers, lo que permite jugar contra la IA sin instalacion ni registro. El repositorio ocupa 0,2 GB e incluye tanto pesos safetensors como ONNX.

Su relevancia es acotada pero clara: es un ejemplo reproducible de destilacion de un motor de busqueda en un transformer pequeno desplegable en el cliente, con licencia Apache-2.0 y trazabilidad completa (commit del codigo generador, SHA-256 de cada fichero y condiciones de conversion en `manifest.json`). El autor advierte explicitamente de que la capacidad de imitar al profesor no se traduce en fuerza de juego demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, 6 capas |
| Parametros totales | 5.021.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 729 casillas × 43 caracteristicas; no es contexto textual) |
| Tipos de cuantizacion | FP32, FP16 (pesos), INT8 (pesos); operaciones en FP32 en las tres variantes |
| Idiomas soportados | no disponible (modelo de dominio, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (`fp32.onnx`, `fp16.onnx`, `int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 6 capas y unos 5 millones de parametros que trata la posicion como una rejilla tridimensional de 9×9×9 casillas, cada una descrita por 43 caracteristicas (729 × 43 valores de entrada). La salida es doble: una cabeza de politica que puntua un espacio de acciones de longitud fija y una cabeza de valor que estima la evaluacion de la posicion desde la perspectiva del jugador en turno. La politica requiere aplicar una mascara de movimientos legales generada por un motor de reglas externo antes de seleccionar jugada, tal como se documenta en el `manifest.json` del repositorio.

El entrenamiento es supervisado por imitacion de un profesor de busqueda sobre el dataset VoxelShogi Synthetic v1 (CC-BY-4.0). Se emplearon 29.884 posiciones de entrenamiento, 3.421 de validacion y 3.589 de test, tras eliminar duplicados; el conjunto de test no se uso ni para entrenar ni para seleccionar el modelo. Se optimizo con AdamW durante 3 epocas, eligiendo el checkpoint por perdida de validacion. No se menciona RLHF, DPO ni ninguna fase de ajuste por refuerzo; el propio autor senala que la mejora de fuerza de juego no se ha verificado.

## Capacidades

- Prediccion de politica de movimiento sobre un espacio de acciones fijo para shogi 3D en tablero 9×9×9.
- Estimacion de valor de posicion (evaluacion desde el punto de vista del jugador en turno), como aproximacion del valor del profesor de busqueda.
- Inferencia en navegador mediante ONNX Runtime en Web Worker, sin backend ni instalacion.
- Tres variantes de precision intercambiables con perdida de calidad practicamente nula en la cabeza de politica (ver benchmarks).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento, vision, audio ni generacion de texto.

## Casos de uso

- Juego contra la IA en navegador: la variante INT8 (5,47 MB) permite descargar el modelo y ejecutar la inferencia en el cliente sin servidor, adecuada para una demo web publica sin registro.
- Estudio de destilacion de motores de busqueda: el par profesor de busqueda / alumno transformer de 5 M de parametros sirve para medir cuanto de la politica del profesor se retiene en un modelo pequeno (75,6 % de coincidencia Top-1 en test).
- Comparacion de formatos de despliegue: las tres variantes FP32/FP16/INT8 permiten estudiar el compromiso entre tamano (20,46 / 10,46 / 5,47 MB) y fidelidad de la politica (0,056 puntos de diferencia entre FP32 e INT8).
- Entorno de ensenanza de ajedrez/shogi 3D: el modelo y su motor de reglas asociado pueden integrarse en materiales didacticos o talleres sobre representacion de tableros y mascaras de legalidad.
- Referencia reproducible para investigacion: el `manifest.json` con commits y SHA-256 permite replicar el pipeline de entrenamiento y conversion en trabajos sobre juegos de tablero poco comunes.
- Base para experimentos de autoaprendizaje: al ser un alumno supervisado con evaluacion de valor, puede servir como inicializacion en proyectos que quieran anadir busqueda o refuerzo sobre shogi 3D.

## Benchmarks y rendimiento

Los unicos datos publicados son la coincidencia con el profesor (Top-1) sobre 3.589 posiciones de test. No es una medida de fuerza de juego.

| Variante | Tamano | Coincidencia con el profesor (Top-1) |
|---|---:|---:|
| `fp32.onnx` | 20,46 MB | 75,592 % |
| `fp16.onnx` | 10,46 MB | 75,592 % |
| `int8.onnx` | 5,47 MB | 75,536 % |

En evaluacion de partidas, segun la model card: 40 partidas contra una IA aleatoria se cortaron todas a 256 jugadas y 20 partidas contra el motor de busqueda no produjeron ninguna victoria, en las tres variantes. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks equivalentes, ya que el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes; el modelo FP32 ocupa 20,46 MB de pesos y el INT8 5,47 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; el caso de uso principal es CPU/navegador mediante ONNX Runtime Web. No se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquier modelo (incluidas iGPU), y tambien en CPU y en el navegador.
- Opciones de despliegue: ONNX Runtime (nativo o Web), con Web Worker en el navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El autor advierte de que la reduccion de tamano no garantiza menor latencia, ya que FP16 e INT8 solo comprimen pesos y las operaciones se ejecutan en FP32.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de shogi 3D en la documentacion proporcionada. Como referencia de categoria (transformers pequenos para juegos de tablero), no se han encontrado datos publicados que permitan una comparacion rigurosa de parametros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxelShogi Transformer-S | 5.021.064 | no disponible | Apache-2.0 | Hugging Face + demo web |
| Alternativas de shogi 3D | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Fuerza de juego no demostrada: el autor indica explicitamente que reproducir las jugadas del profesor no equivale a jugar bien, y que no se ha confirmado mejora de nivel.
- Resultados de partidas pobres: cero victorias en 20 partidas contra el motor de busqueda y todas las partidas contra la IA aleatoria cortadas a 256 jugadas.
- La evaluacion de valor es una aproximacion del valor de busqueda y no representa una probabilidad de victoria.
- Requiere un motor de reglas externo que genere la mascara de movimientos legales; sin el, la salida de politica no es utilizable directamente.
- Modelo de dominio cerrado: no procesa lenguaje natural, no tiene capacidades multilingues ni de codigo, y no admite tool calling ni agentes.
- Sin datos publicados sobre sesgos, alucinacion o comportamiento fuera de la distribucion del dataset sintetico.
- Licencia Apache-2.0 permisiva para uso comercial, pero el dataset de entrenamiento es CC-BY-4.0 y exige atribucion a ayutaz / VoxelShogi contributors.
- Ecosistema minimo: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; conviene validar el `manifest.json` antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voxelshogi/voxelshogi-transformer-s
- Especificacion de entrada/salida (`manifest.json`): https://huggingface.co/voxelshogi/voxelshogi-transformer-s/blob/main/manifest.json
- Licencia: https://huggingface.co/voxelshogi/voxelshogi-transformer-s/blob/main/LICENSE
- Dataset VoxelShogi Synthetic v1: https://huggingface.co/datasets/voxelshogi/voxelshogi-synthetic-v1/tree/6e7fb29d2469b56a895042fbb089d86e7b4d074f
- Demo en navegador: https://voxelshogi.yousan-apps.workers.dev
- Codigo fuente: https://github.com/ayutaz/voxelshogi
- Documentacion de evaluacion: https://github.com/ayutaz/voxelshogi/blob/main/docs/M6_PORTABLE.md
