# spotnack/spotnacksplat-sm8750-qnn

## Resumen

SpotnackSplat es una conversión no oficial del modelo TripoSplat (VAST-AI) para ejecutar generación de Gaussian splats a partir de una imagen completamente en local sobre la NPU Hexagon de un Qualcomm Snapdragon 8 Elite (SM8750, Hexagon V79). Forma parte de la aplicación Spotnack y permite transformar una fotografía en 262.144 Gaussian splats sin conexión a servidor, en un tiempo típico de 5 a 9 minutos.

El paquete incluye el transformer de flujo (370 M de parámetros), los decodificadores de octree y de Gaussians, el codificador de imagen DINOv3 ViT-H (841 M) y el VAE de FLUX.2, todos compilados a binarios de contexto QNN en FP16 para la NPU, más BiRefNet en ONNX FP32 para eliminación de fondo en CPU. En total son 51 archivos que ocupan 5,1 GB.

Su relevancia radica en demostrar que un pipeline de image-to-3D con difusión y Gaussian splatting puede caber y ejecutarse en un smartphone de gama alta, con fidelidad declarada por debajo del 0,7 % respecto al modelo original en FP32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: transformer de flujo (difusión) + decodificadores de octree y Gaussian + DINOv3 ViT-H (encoder) + FLUX.2 VAE + BiRefNet |
| Parámetros totales | No disponible como cifra única; componentes: 370 M (flow transformer), 841 M (DINOv3 ViT-H), 84 M (FLUX.2 VAE), decodificadores no especificados |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; secuencias de tokens de 4101 (DINOv3) y 12294 (transformer), con padding a múltiplos de 32 |
| Tipos de cuantización | FP16 (pesos y aritmética generados por el compilador QNN); BiRefNet en FP32; entrada ONNX FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT + DINOv3 License (compuesta, "mit-and-dinov3-license") |
| Formato de pesos | ONNX + binarios de contexto QNN (.bin) para NPU; ONNX estándar para BiRefNet |

## Arquitectura y entrenamiento

SpotnackSplat no es un modelo entrenado desde cero, sino una conversión de TripoSplat a un formato ejecutable en la NPU Hexagon. El pipeline combina un transformer de flujo de 370 M de parámetros (context refiner, head y cuatro partes de bloques conjuntos), decodificadores de octree a 512 y 8192 celdas, y decodificadores de Gaussians de dos bloques por parte. La imagen de entrada se codifica con DINOv3 ViT-H (841 M parámetros) y el VAE de FLUX.2 (84 M), y el fondo se elimina con BiRefNet antes de la generación.

Los binarios de contexto QNN se compilaron a partir de ONNX en FP32, y el compilador de Qualcomm baja los pesos a FP16. Los recuentos de tokens se rellenaron a múltiplos de 32 (4101 a 4128 en DINOv3, 12294 a 12320 en el transformer) para evitar que el compilador duplicase almacenamiento de pesos. El pipeline usa 10 pasos de muestreo por defecto con guidance scale 3,0. No se dispone de información sobre los datos de entrenamiento, si hubo RLHF/DPO ni número de tokens de pre-entrenamiento.

## Capacidades

- Generación de Gaussian splats 3D (262.144 splats) a partir de una única imagen (image-to-3D).
- Eliminación automática de fondo con BiRefNet antes del proceso de reconstrucción.
- Ejecución completamente offline en el dispositivo.
- Muestreo configurable (10 pasos por defecto; 20 no muestran diferencias visibles según la documentación).
- Control mediante seed (los resultados varían entre semillas).
- No se documentan capacidades de texto, código, matemáticas, tool calling ni agentes: es un modelo puramente de image-to-3D.

## Casos de uso

- Captura de productos para comercio electrónico: un usuario fotografía un objeto con el móvil y obtiene un splat 3D listo para previsualizar desde cualquier ángulo, sin subir la imagen a un servidor y con privacy-by-design.
- Escaneo de escenas y objetos de tamaño medio en arqueología o patrimonio: con 10 pasos de muestreo y ~5-9 minutos por objeto, es adecuado para trabajo de campo sin conexión.
- Modelado rápido en aplicaciones de diseño o AR móvil: generar un asset 3D preliminar a partir de una foto para reexportarlo o retocarlo en tools externos.
- Prototipado iterativo en desarrollo de apps móviles: evaluar calidad de reconstrucción con distintos seeds y números de pasos en el propio dispositivo.
- Generación de contenido de realidad aumentada: 262.144 Gaussian splats son un presupuesto razonable para renderizado en tiempo real en móvil con el formato Gaussian.
- Demostraciones de IA en dispositivo para responsables técnicos: mostrar pipelines de difusión + 3D sin depender de conectividad ni de cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni benchmarks 3D estándar como PSNR, SSIM o Chamfer distance).

Datos de rendimiento declarados por el autor:

| Métrica | Valor |
|---|---|
| Fidelidad respecto al original FP32 | Tolerancia del 0,7 % por parte en comparación con PyTorch FP32 |
| Tiempo de conversión (Xiaomi 15 Ultra, ~8,8 GB RAM libres) | ~287 s (con padding ~455 s en comparativa en caliente) |
| Tiempo en teléfono con poca memoria libre | ~509 s |
| Pasos de muestreo por defecto | 10 |
| Guidance scale por defecto | 3,0 |
| Memoria NPU durante conversión | 5,8 GB (3,85 GB si las partes se cargan una a una) |
| Descarga del modelo | 5,1 GB |

## Requisitos de hardware

- Chip: exclusivamente Qualcomm Snapdragon 8 Elite (SM8750, Hexagon V79). Los binarios QNN no se cargan en otros chips.
- RAM: 16 GB recomendados. Con ~8,8 GB libres el transformer permanece cargado en NPU (pico 5,8 GB). Con menos memoria libre las partes se cargan secuencialmente (pico 3,85 GB) y el proceso es más lento.
- Almacenamiento: 5,1 GB libres para los archivos del modelo (el repo ocupa 5,4 GB).
- GPU recomendadas: no disponible. Es un modelo diseñado específicamente para NPU Hexagon; no se documenta ejecución en GPU de escritorio (A100, H100, RTX 4090) ni en consumer GPU.
- Opciones de despliegue: aplicación Spotnack para Android; formato QNN context binary para NPU + ONNX para BiRefNet en CPU. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a image-to-3D).
- Latencia y throughput estimados: entre 287 s y 509 s por conversión en Xiaomi 15 Ultra; el throughput en splats/minuto no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada/Salida | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpotnackSplat (este) | No especificado en conjunto (370M + 841M + 84M + decodificadores) | Imagen → Gaussian splats | 10 pasos por defecto | MIT + DINOv3 | Solo SM8750, 16 GB RAM |
| TripoSplat (original) | Mismos componentes, formato PyTorch FP32 | Imagen → Gaussian splats | No documentado en la información disponible | MIT (capas de TripoSplat) | Multiplataforma (PyTorch) |
| DINOv3 ViT-H | 841 M | Imagen → embeddings | No disponible | DINOv3 License | Uso general |
| FLUX.2 VAE | 84 M | Imagen ↔ latentes | No aplica | Apache-2.0 | Uso general |

## Limitaciones y advertencias

- Restricción de hardware muy estricta: solo Snapdragon 8 Elite (SM8750). Los binarios QNN no cargan en otras plataformas.
- Requisitos de memoria elevados: 16 GB de RAM con ~8,8 GB libres para el modo rápido; teléfonos de 12 GB no están probados.
- Resultados variables según la seed, igual que en el modelo original, incluyendo cómo se rellena la parte trasera no observable del objeto.
- Funciona mejor con un único objeto completamente en el encuadre y sobre fondo plano.
- Fidelidad del 0,7 % frente a PyTorch FP32 por parte; no hay métricas 3D objetivas (Chamfer, PSNR, SSIM) publicadas.
- Licencia compuesta: las capas de TripoSplat son MIT, BiRefNet MIT, VAE Apache-2.0, pero DINOv3 tiene una licencia propia que permite redistribución y uso comercial y prohíbe algunos usos finales; debe distribuirse junto con los pesos. Revisar LICENSE-dinov3 antes de uso comercial.
- Es una conversión no oficial, no avalada por los autores de TripoSplat, DINOv3 ni FLUX.2.
- Sin información sobre sesgos, idiomas ni evaluaciones de robustez frente a entradas fuere de distribución.

## Enlaces

- POST /spotnack/spotnacksplat-sm8750-qnn
