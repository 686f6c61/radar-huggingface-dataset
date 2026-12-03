# udgamlabs/TinyRealm-45M

## Resumen

TinyRealm-45M es un modelo de mundo ("world model") interactivo de 45 millones de parámetros desarrollado por Udgam Labs. Su función es generar el siguiente fotograma de un entorno navegable a partir de una acción de control del usuario, sin motor de juego ni geometría 3D: cada píxel procede de la red neuronal. El modelo se distribuye como un único grafo ONNX de 92,4 MB en float16 que empaqueta cuatro mundos distintos (Red-Rock Canyon, Neon Skyway, Aurora Fjord y Volcanic Trench) a resolución de 256 × 256 píxeles.

La relevancia de este lanzamiento es su enfoque de despliegue: está diseñado para ejecutarse íntegramente en el navegador mediante WebGPU y ONNX Runtime Web, a aproximadamente 20 fotogramas por segundo en la GPU del propio usuario, sin servidor. Esto lo convierte en un caso práctico de inferencia de difusión en el borde (edge) con un presupuesto de cómputo muy reducido.

Técnicamente combina un transformer con memoria de atención (caché KV de 16 fotogramas), un muestreador de difusión con rectified flow y solo 3 pasos de eliminación de ruido por fotograma, y un decodificador que produce la imagen RGB final. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con memoria de atención (caché KV) y difusión con rectified flow; grafo ONNX único que integra muestreador, actualización de memoria y decodificador |
| Parámetros totales | 45 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Memoria de los últimos 16 fotogramas (12 capas, 8 cabezas, 16 × 65 tokens, 64 dimensiones) |
| Tipos de cuantización | float16 (único formato publicado) |
| Idiomas soportados | no disponible (modelo de imagen/vídeo, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, float16); ficheros de memoria semilla en float16 crudo |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas y 8 cabezas de atención que opera sobre un espacio latente de 16 × 16 con 32 canales, y que mantiene estado entre fotogramas mediante una caché de claves y valores de los últimos 16 fotogramas. Cada fotograma se genera con un esquema de difusión de rectified flow en solo 3 pasos de eliminación de ruido, partiendo de ruido gaussiano estándar de forma [1, 32, 16, 16]. La acción del usuario se codifica como un vector de 5 dimensiones ([steer, pitch, throttle, boost, strafe]) que condiciona la generación, y un decodificador transforma el latente en una imagen RGB de 3 × 256 × 256.

El entrenamiento se realizó sobre escenas 3D construidas específicamente para cada uno de los cuatro mundos, y el autor valida el condicionamiento por acción con un modelo separado de dinámica inversa (entrenado sobre las escenas reales) que predice las teclas pulsadas a partir de pares de fotogramas consecutivos, comparando los resultados del modelo con las escenas reales en vuelos no vistos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplicable a un modelo de este tipo).

## Capacidades

- Generación de vídeo interactivo condicionada por acción: produce el siguiente fotograma a partir del estado de memoria y de un vector de control de 5 dimensiones.
- Cuatro entornos distintos en un solo fichero ONNX: Red-Rock Canyon (b0), Neon Skyway (b1), Aurora Fjord (b2) y Volcanic Trench (b3), cada uno con su memoria semilla.
- Control continuo de navegación: dirección (steer), inclinación (pitch), aceleración (throttle), boost y desplazamiento lateral (strafe).
- Persistencia de estado entre fotogramas mediante caché KV, lo que permite vuelos coherentes de al menos 128 fotogramas.
- Inferencia en el navegador con WebGPU (Chrome y Edge) y en Python con ONNX Runtime.
- Rendimiento aproximado de 20 fotogramas por segundo en GPU de consumo.
- No soporta tool calling, agentes, texto ni entrada multimodal de lenguaje; es exclusivamente image-to-video condicionado por acción.

## Casos de uso

- Demos interactivas en el navegador: el modelo se ejecuta íntegramente en el cliente con WebGPU, sin backend, lo que permite publicar experiencias jugables en una página estática o en Hugging Face Spaces sin coste de servidor.
- Prototipado rápido de mecánicas de juego: permite validar sensación de control y respuesta de cámara antes de construir arte o física reales, usando el modelo como sustituto del motor.
- Investigación en world models: sirve como banco de pruebas ligero para estudiar condicionamiento por acción, coherencia temporal y evaluación con modelos de dinámica inversa.
- Educación y divulgación: un ejemplo autocontenido de difusión con rectified flow, caché KV y despliegue ONNX que cabe en 92,4 MB y se explica en pocas líneas de código.
- Pruebas de inferencia en el borde: referencia para medir latencia y throughput de modelos de difusión pequeños en GPU de consumo y en WebGPU.
- Generación de datos sintéticos de navegación: vuelos sintéticos con acciones conocidas para aumentar datasets de robótica o conducción simulada de bajo coste.
- Benchmarking de runtimes: comparación de ONNX Runtime Web frente a ONNX Runtime nativo con el mismo grafo y los mismos pesos.

## Benchmarks y rendimiento

La información disponible describe una evaluación de fidelidad al control mediante un modelo de dinámica inversa sobre 10 vuelos no vistos por mundo, de 128 fotogramas cada uno, pero no se publican cifras numéricas de esa evaluación en el material proporcionado. Tampoco hay resultados de MMLU, HumanEval, GSM8K ni métricas de vídeo (FVD, PSNR, SSIM).

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX ocupa 92,4 MB en float16; con activaciones y caché KV (12 × 1 × 8 × 1040 × 64 en float16 por tensor, dos tensores) el consumo es del orden de unos cientos de MB, manejable en cualquier GPU de consumo moderna.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chrome o Edge; en el ecosistema NVIDIA, desde una RTX 3060 en adelante es holgada. No se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del modelo y la resolución de 256 × 256.
- Opciones de despliegue: ONNX Runtime Web con WebGPU (navegador), ONNX Runtime en Python, y cualquier runtime compatible con ONNX (por ejemplo, ejecución nativa en CPU o GPU).
- Latencia y throughput: aproximadamente 20 fotogramas por segundo en la GPU del usuario dentro de Chrome, según el autor. No se detalla latencia por fotograma ni hardware de referencia exacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / memoria | Salida | Licencia | Despliegue |
|---|---|---|---|---|---|
| TinyRealm-45M | 45 M | 16 fotogramas de caché KV | 256 × 256, condicionado por acción | Apache 2.0 | ONNX, WebGPU en navegador |
| Modelos de world model de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de difusión de vídeo generalistas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables de la misma categoría (world models interactivos condicionados por acción de tamaño reducido), por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Alcance cerrado: solo genera los cuatro mundos entrenados; no generaliza a entornos nuevos ni a otras resoluciones distintas de 256 × 256.
- Sin entrada de texto ni de imagen: no acepta prompts, imágenes de referencia ni instrucciones en lenguaje natural; el control es exclusivamente el vector de acción de 5 dimensiones.
- Horizonte temporal limitado: la memoria cubre 16 fotogramas, por lo que la coherencia a largo plazo puede degradarse en vuelos muy prolongados.
- Riesgo de deriva y artefactos: al ser un modelo generativo, pueden aparecer inconsistencias geométricas o alucinaciones visuales en el entorno imaginado.
- Sesgos: no se documentan sesgos; al entrenarse sobre escenas 3D sintéticas, los sesgos de contenido son limitados, pero no hay evaluación al respecto en la información disponible.
- Rendimiento dependiente del navegador y de la GPU: WebGPU no está disponible en todos los navegadores ni en todos los sistemas; el rendimiento de 20 fps es una cifra del autor sin desglose de hardware.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones de los assets de las escenas y del código del repositorio de GitHub.
- Formato único: solo se publican pesos en float16 ONNX; no hay versiones cuantizadas a int8 ni GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/TinyRealm-45M
- Demo en el navegador (Space): https://huggingface.co/spaces/udgamlabs/TinyRealm-45M
- Código en GitHub: https://github.com/udgamlabs/tinyrealm
- Página del proyecto: https://udgamlabs.com/models/tinyrealm
- ONNX Runtime Web (CDN usado en el ejemplo): https://cdn.jsdelivr.net/npm/onnxruntime-web@1.30.0/dist/ort.webgpu.min.mjs
