# sirpibeyond/lama-web-onnx

## Resumen

LaMa-web-onnx es una compilación del modelo de inpainting Big-LaMa preparada específicamente para ejecutarse en navegador mediante ONNX Runtime Web con el backend WebGPU. Lo publica el usuario sirpibeyond como componente del Space "Gemini Logo Remover", una demostración que elimina logotipos de imágenes usando la GPU del propio visitante en lugar de servidores remotos. El modelo deriva de Carve/LaMa-ONNX (`lama_fp32.onnx`, licencia Apache-2.0), que a su vez implementa la arquitectura Big-LaMa del repositorio original de Samsung AI (advimman/lama).

No se trata de un modelo de lenguaje ni de un transformer generativo de texto: es una red convolucional de inpainting de imágenes con entrada y salida fijas de 256×256 píxeles. Su relevancia actual reside en la optimización del grafo para WebGPU, que permite inferencia local en el navegador a unos 0,5 segundos por fotograma en una GPU de portátil (RTX 2050), sin dependencias de servidor y con una fidelidad numérica respecto a PyTorch Big-LaMa de 0,002 en escala 0–255.

El repositorio ocupa 0,2 GB y contiene únicamente los pesos y el grafo ONNX optimizado. No se han publicado métricas de benchmarks ni información sobre el conjunto de entrenamiento en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de inpainting (Big-LaMa), grafo ONNX optimizado con onnxsim |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1×3×256×256) |
| Tipos de cuantizacion | no disponible (el autor indica que parte de `lama_fp32.onnx`; el tag `base_model:quantized` sugiere algún grado de cuantización, sin detalle) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo único para ONNX Runtime Web / WebGPU) |

## Arquitectura y entrenamiento

Big-LaMa es una red de inpainting basada en convoluciones con componentes de transformada de Fourier (FFT/DFT) en su interior, diseñada para rellenar regiones enmascaradas de una imagen de forma coherente con el contexto circundante. El modelo original fue desarrollado por Samsung AI Center Moscú y publicado en el paper "Resolution-robust Large Mask Inpainting with Fourier Convolutions" (WACV 2022). La compilación aquí presentada no reentrena el modelo: parte de los pesos de Carve/LaMa-ONNX y aplica tres transformaciones al grafo para hacerlo compatible y rápido en WebGPU.

Las modificaciones concretas son: (1) fijar la entrada a 1×3×256×256 y aplicar constant folding con onnxsim, lo que elimina unas 14.000 nodos de shape en tiempo de ejecución; (2) sustituir operadores `Slice` invertidos de la FFT inversa (que WebGPU dimensiona un elemento por debajo) por `Gather` con índices constantes; y (3) convertir los `Einsum("ij,jk->ik")` de la DFT en `MatMul`. No se documentan datos de entrenamiento, número de tokens (no aplica) ni procesos de RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Inpainting de imágenes: rellena regiones marcadas por una máscara binaria (1 = rellenar) con contenido coherente con el entorno.
- Eliminación de objetos o logotipos: caso de uso principal del Space que acompaña al modelo.
- Entrada y salida de tamaño fijo: imagen float32 [1,3,256,256] en rango 0–1 y máscara float32 [1,1,256,256]; salida float32 [1,3,256,256] en rango 0–255.
- Ejecución en navegador con WebGPU mediante ONNX Runtime Web, sin backend remoto.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del inpainting.

## Casos de uso

- Eliminación de logotipos y marcas de agua en imágenes: el modelo recibe la imagen y una máscara que cubre el logotipo, y devuelve la imagen con la zona rellenada; es exactamente el escenario del Space "Gemini Logo Remover".
- Edición fotográfica en el navegador: integrar el modelo en una aplicación web de retoque que permita al usuario pintar una máscara y ver el resultado en menos de un segundo por fotograma en una GPU de portátil.
- Limpieza de imágenes para datasets: eliminar objetos no deseados o marcas superpuestas antes de usar las imágenes en pipelines de entrenamiento, con procesamiento local y sin subir datos a un servidor.
- Restauración de fotografías con elementos dañados o superpuestos: rellenar zonas pequeñas con contenido plausible a partir del contexto, útil para digitalización de archivos.
- Prototipado rápido de funciones de inpainting: al ser un grafo ONNX autocontenido de 0,2 GB, sirve para validar la integración de ONNX Runtime Web en una aplicación antes de pasar a un modelo mayor o a un servicio dedicado.
- Demostraciones educativas de inferencia en GPU del cliente: muestra cómo ejecutar un modelo de visión en WebGPU sin infraestructura de servidor, útil para talleres y artículos técnicos.
- Preprocesado en aplicaciones de privacidad: eliminar rostros o identificadores visuales de imágenes antes de compartirlas, ejecutando todo en el dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es la velocidad de inferencia: aproximadamente 0,5 segundos por fotograma en una RTX 2050 de portátil con WebGPU. La fidelidad numérica respecto a PyTorch Big-LaMa es de 0,002 en escala 0–255.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el grafo es de 0,2 GB y la entrada/salida es de 256×256, por lo que la huella es reducida y cabe en GPUs integradas y de gama media.
- GPU recomendadas: cualquier GPU compatible con WebGPU (Chrome/Edge recientes); el autor cita una RTX 2050 de portátil como referencia con 0,5 s por fotograma.
- GPU de consumo: sí, cabe en GPUs de portátil y de sobremesa de gama media; no requiere A100 ni H100.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (caso previsto); también puede ejecutarse con onnxruntime en Python u otros runtimes ONNX, aunque las optimizaciones del grafo están pensadas para WebGPU.
- Latencia y throughput: ~0,5 s por fotograma en RTX 2050 con WebGPU; el resto de configuraciones no está documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| sirpibeyond/lama-web-onnx | ONNX optimizado para WebGPU | 256×256 fija | Apache-2.0 | Hugging Face (0 descargas) |
| Carve/LaMa-ONNX | ONNX base (fp32) | no disponible | Apache-2.0 | Hugging Face |
| Big-LaMa (advimman/lama) | PyTorch original | resolución variable | Apache-2.0 | GitHub |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Resolución fija de 256×256: no procesa imágenes de mayor tamaño sin redimensionar, lo que puede degradar el resultado en imágenes grandes.
- Modelo especializado en inpainting: no genera texto, no razona y no soporta tool calling; no debe evaluarse como un LLM.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo de visión pueden aparecer artefactos o rellenos poco realistas en regiones grandes o con texturas complejas.
- Riesgo de resultados inconsistentes: el inpainting puede producir contenido plausible pero no fiel a la escena original; no es adecuado para reconstrucción forense o médica.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Carve/LaMa-ONNX y del Big-LaMa original.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- Dependencia de WebGPU: el rendimiento óptimo requiere un navegador y una GPU compatibles; en otros backends las optimizaciones del grafo pueden no aportar la misma ventaja.
- Idiomas: no aplica, pero la documentación está solo en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirpibeyond/lama-web-onnx
- Modelo base: https://huggingface.co/Carve/LaMa-ONNX
- Space asociado: https://huggingface.co/spaces/sirpibeyond/gemini-logo-remover
- Repositorio original Big-LaMa: https://github.com/advimman/lama
- Paper de Big-LaMa (WACV 2022): no disponible en la información proporcionada
