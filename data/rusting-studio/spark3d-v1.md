# rusting-studio/Spark3D-v1

## Resumen

Spark3D v1 es un sistema de reconstruccion 3D a partir de una sola imagen que genera una malla texturizada en formato GLB. Lo desarrolla rusting-studio y se distribuye bajo licencia Apache 2.0 en Hugging Face. Su particularidad es que no entrena el generador de forma: reutiliza los pesos congelados de VAST-AI/TripoSG (7,95 GB) y anade una red propia de color de superficie de solo 14.068 parametros (56,9 kB en safetensors), junto con componentes desarrollados en Rust para el ajuste de camara, la decodificacion adaptativa, el emparejamiento por simetria y el horneado de texturas.

El problema que aborda es la completacion de textura en zonas no visibles: si la foto muestra tres ruedas, el modelo debe inferir el color de las otras tres. Sobre 64 escaneos reservados de Google Scanned Objects, la red reduce el error RGB en puntos ocultos un 30,1 % frente a transferir el color visible mas cercano (0,0851 frente a 0,1218 de error absoluto medio), con mejora en 61 objetos y empeoramiento en 3.

Es relevante porque demuestra un enfoque de bajo coste computacional para image-to-3D: en una RTX 3060 de 12 GB reconstruyo un camion de juguete en 31,8 segundos (29,2 s de forma y 2,6 s de textura) con 488.336 triangulos, coordenadas UV y textura base color de 2048 x 2048. El repositorio pesa 0,0 GB porque los pesos de forma se descargan por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de color de superficie de 14.068 parametros sobre generador de forma VAST-AI/TripoSG con pesos congelados; componentes auxiliares en Rust |
| Parametros totales | 14.068 (red de textura); pesos de forma de TripoSG no incluidos en el repo (7,95 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (56,9 kB para la red de textura); salida en GLB |

Metadatos adicionales del Hub: pipeline image-to-3d, tags safetensors, mesh, glb, rust, pytorch, dinov2, google-scanned-objects, base_model VAST-AI/TripoSG, region us. Descargas y likes: 0 en el momento de la consulta. Creado y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

Spark3D separa el pipeline en dos etapas. La primera genera la geometria mediante VAST-AI/TripoSG, cuyos pesos se mantienen congelados. La segunda completa la textura con una red de superficie propia de 14.068 parametros entrenada por RustingStudio. Alrededor de esa red se construyen piezas de ingenieria en Rust: estimacion y ajuste de camara, decodificacion adaptativa de la malla, emparejamiento por simetria (que guia el color de partes ocultas a partir de las visibles) y un horneador de texturas escrito en Rust.

Los datos de entrenamiento y evaluacion proceden de Google Scanned Objects: la evaluacion usa 64 escaneos reservados y una galeria de 16 comparaciones con camara conocida (`--view 0`). El informe separa explicitamente conjunto de entrenamiento, seleccion de checkpoint y evaluacion, y publica la curva de desarrollo en `eval/development.jsonl`, las puntuaciones por objeto en `eval/objects.csv` y el codigo de evaluacion en `tools/shape/check_paint.py`. No se dispone de datos sobre el numero de tokens, composicion del dataset ni uso de RLHF/DPO.

La comparacion cuantitativa disponible aisla la red de textura sobre superficies muestreadas: error absoluto medio de color de 0,0851 para Spark3D frente a 0,1218 del baseline de punto visible mas cercano, es decir, una reduccion del 30,1 %. El propio autor advierte de que este experimento no mide la precision de reconstruccion extremo a extremo sobre fotografias.

## Capacidades

- Reconstruccion 3D image-to-3D: una sola imagen de entrada produce una malla con coordenadas UV y textura base color en un GLB.
- Completacion de textura en zonas ocultas: infiere el color de superficies no visibles combinando simetria y la red de color.
- Resolucion y detalle configurables: `--resolution 128` o `256`, `--steps 15` o `30`, `--faces` para simplificar la malla y `--texture-size` de 1024, 2048 o 4096.
- Estimacion automatica de camara para imagenes propias; modo reproduccion con camara conocida (`--view 0`) para galerias.
- Generacion desacoplada de forma y textura: `--shape-only` produce la malla y `--mesh shape.glb` repinta una malla existente sin ejecutar el modelo de forma.
- Modo de solo pintado (`bash setup.sh --paint-only`) que puede ejecutarse con PyTorch en CPU para repintar mallas ya generadas.
- Ejecucion offline tras el `setup.sh` inicial, con comprobacion de checksums de cada componente descargado.
- No dispone de capacidades de lenguaje, tool calling ni agentes: no es un modelo de texto.

## Casos de uso

- Prototipado rapido en comercio electronico: a partir de la foto de catalogo de un producto (calzado, mochila, juguete), generar un GLB texturizado para visores 3D interactivos. La reconstruccion completa ronda los 31,8 segundos en una RTX 3060, lo que permite procesar catalogos por lotes.
- Reproceso de mallas existentes: con `--mesh shape.glb` y `setup.sh --paint-only` en CPU, un equipo sin GPU puede aplicar textura a mallas Spark3D ya generadas, separando la fase costosa de geometria de la fase de pintado.
- Generacion de activos para juegos o RA: el modo `--resolution 128 --steps 15` produce una vista previa de forma rapida antes de comprometerse con una resolucion de 256 y 30 pasos, util para iterar assets de bajo poligonaje con `--faces 80000`.
- Creacion de modelos 3D para impresion o catalogo digital: la salida GLB con UV y textura de 1024 a 4096 permite reducir el peso de la malla con `--faces` y ajustar la textura segun el detalle que la entrada y la malla soporten.
- Investigacion sobre completacion de textura: el repositorio publica la curva de desarrollo, las puntuaciones por objeto y el codigo de evaluacion, por lo que sirve como punto de partida reproducible para experimentos de inferencia de color en superficies ocultas.
- Demostraciones interactivas y turnarounds: la camara autoestimada y el modo `--view 0` permiten generar vistas giratorias consistentes de un objeto a partir de una sola foto, como el camion de la galeria.
- Integracion en pipelines de autorizacion o revision: la comprobacion `sha256sum -c SHA256SUMS` y la fijacion de archivos fuente de terceros permiten auditar los artefactos descargados en entornos controlados.

## Benchmarks y rendimiento

Solo se publica una evaluacion especifica de la red de textura, no resultados end-to-end sobre fotografias.

| Metrica | Spark3D v1 | Baseline (color visible mas cercano) | Diferencia |
|---|---|---|---|
| Error absoluto medio de color RGB en puntos ocultos (64 escaneos reservados) | 0,0851 | 0,1218 | -30,1 % |
| Objetos en los que mejora | 61 de 64 | - | - |
| Objetos en los que empeora | 3 de 64 | - | - |
| Tiempo total de reconstruccion (RTX 3060, 12 GB) | 31,8 s (29,2 s forma + 2,6 s textura) | - | - |
| Malla de ejemplo (camion) | 488.336 triangulos, UV, textura 2048 x 2048 | - | - |

No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales porque no es un modelo de lenguaje. Tampoco se publica exactitud de reconstruccion extremo a extremo sobre fotografias, y el autor lo senala explicitamente.

## Requisitos de hardware

- VRAM estimada: el entorno probado fue una RTX 3060 de 12 GB. El setup descarga 7,95 GB de pesos de forma de TripoSG, lo que exige al menos esa capacidad en GPU para la fase de forma; no se detalla el perfil de memoria por componente.
- GPU recomendadas: RTX 3060 de 12 GB como referencia probada. No se publican requisitos para A100, H100 u otras tarjetas de datacenter, ni pruebas con GPU de menor VRAM.
- GPU de consumo: si, cabe en una RTX 3060 de 12 GB con el pipeline completo. Para el modo solo textura puede ejecutarse con PyTorch en CPU.
- Software requerido: Linux, PyTorch con CUDA, Python (probado con 3.14 y CUDA PyTorch 2.12.1), Rust 1.88 o superior, Cargo, curl, tar y Hugging Face CLI.
- Opciones de despliegue: ejecucion local mediante `python spark3d.py` con el runner incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, logicamente por no ser un modelo de lenguaje.
- Latencia y throughput: 31,8 segundos para una reconstruccion completa en RTX 3060 tras cargar los modelos. No se publican cifras de throughput por lotes ni de latencia en otras GPU.
- Salida: GLB con centrado, orientacion vertical y un solo objeto; se descartan jerarquias de escena, rigs y materiales existentes.

## Comparativa con modelos similares

| Modelo | Parametros propios | Enfoque | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark3D v1 (rusting-studio) | 14.068 (red de textura) sobre forma TripoSG congelada | Image-to-3D con completacion de textura; pipeline Rust + PyTorch | Una imagen; salida GLB con UV y textura de 1024 a 4096 | Apache 2.0 | Hugging Face, ejecucion local |
| VAST-AI/TripoSG | Modelo de forma de 7,95 GB (pesos referenciados por Spark3D) | Generacion de forma 3D | Una imagen | No disponible en los datos | Hugging Face |
| Otras alternativas image-to-3D | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con el baseline de transferencia de color mas cercano, no con un modelo de la misma categoria. No se dispone de datos suficientes para comparar con otros sistemas image-to-3D.

## Limitaciones y advertencias

- Sesgos y fallos de color: en texturas simetricas o con letras, copiar al lado opuesto puede colocar el rotulo en un sitio incorrecto. En los ejemplos, las rayas del zapato pierden definicion en la cara oculta y la textura de la mochila continua en zonas donde una mochila real tendria correas.
- Evaluacion limitada: los datos de 30,1 % de mejora miden la red de textura sobre superficies muestreadas de escaneos, no la precision de reconstruccion a partir de fotografias reales. No hay benchmarks end-to-end publicados.
- Requisitos de entrada: se necesita un objeto vertical, completo en el encuadre, preferiblemente en vista de tres cuartos sobre fondo blanco o transparente, con margen alrededor de piezas finas (ruedas, correas, asas) y transparencia para objetos blancos.
- Limitaciones del exportador: el lector de malla espera un GLB centrado, vertical y de un solo objeto producido por Spark3D; las jerarquias de escena, rigs y materiales existentes quedan fuera del formato.
- Camara: la estimacion automatica puede cambiar que lado del objeto mira al visor, lo que afecta a la orientacion de la textura generada.
- Formato y entorno: probado solo en Linux con CUDA; no se publica soporte para Windows, macOS ni GPU de menor memoria.
- Repositorio ligero y sin trazas de uso: 0 descargas y 0 likes en el momento de la consulta; tamaño de repo 0,0 GB al no incluir los pesos de forma.
- Licencia Apache 2.0 permisiva, pero los pesos de forma de terceros (VAST-AI/TripoSG) tienen sus propias condiciones, no detalladas en la informacion disponible; conviene revisarlas antes de uso comercial.
- Separacion de entrenamiento y evaluacion: el autor indica que las voletas de checkpoint se seleccionaron sin usar el conjunto de evaluacion, pero no desglosa protocolos ni tamaños de conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusting-studio/Spark3D-v1
- Repositorio base (VAST-AI/TripoSG): https://huggingface.co/VAST-AI/TripoSG
- Pesos de la red de textura: https://huggingface.co/rusting-studio/Spark3D-v1/resolve/main/model.safetensors
- Ejemplo GLB (camion): https://huggingface.co/rusting-studio/Spark3D-v1/resolve/main/samples/fire-engine.glb
- Galeria de 16 comparaciones (PDF): https://huggingface.co/rusting-studio/Spark3D-v1/resolve/main/media/gallery.pdf
- Checksums SHA256: https://huggingface.co/rusting-studio/Spark3D-v1/blob/main/SHA256SUMS
- Puntuaciones por objeto: https://huggingface.co/rusting-studio/Spark3D-v1/resolve/main/eval/objects.csv
- Codigo de evaluacion: https://huggingface.co/rusting-studio/Spark3D-v1/blob/main/tools/shape/check_paint.py
- Curva de desarrollo: https://huggingface.co/rusting-studio/Spark3D-v1/resolve/main/eval/development.jsonl
