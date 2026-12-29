# Xylolabs/Qwen3-VL-2B-Vision-DX-M1

## Resumen

Qwen3-VL-2B-Vision-DX-M1 es una exportación cuantizada a INT8 del vision encoder (vision tower) de Qwen/Qwen3-VL-2B-Instruct, empaquetada como grafos DXNN para el acelerador NPU DEEPX DX-M1. La publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se distribuye bajo licencia Apache 2.0 heredada del modelo base. No es un modelo de texto completo: es el codificador visual que produce los tokens de imagen que después consume el decoder de texto, que vive en un repositorio separado (Xylolabs/Qwen3-VL-2B-DEEPX).

El interés de esta ficha está en que demuestra una ruta de despliegue de visión en NPU de borde: los grafos INT8 cubren las capas lineales y el host ejecuta LayerNorm, RoPE, atención y GELU mediante dx-open-runtime. El encoder opera como standalone para entradas de 448 x 448 píxeles y devuelve 196 tokens de 2048 dimensiones más tres bloques de características DeepStack, con una similitud coseno media de 0.9939 frente a PyTorch en float64.

El repositorio ocupa 1.2 GB, se creó el 15 de diciembre de 2026, se actualizó el 28 de diciembre de 2026 y registra 72 descargas y 0 likes. Su pipeline declarado es image-feature-extraction, así que el uso previsto es la extracción de características de imagen para alimentar un decoder multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer del vision tower de Qwen3-VL-2B-Instruct, exportado como grafos DXNN (105 grafos) para NPU DX-M1 |
| Parametros totales | no disponible (corresponde al vision tower del modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como texto; entrada de imagen fija de 448 x 448 píxeles que produce 196 tokens de 2048 dimensiones |
| Tipos de cuantizacion | INT8 en las capas lineales ejecutadas en NPU; LayerNorm, RoPE, atención y GELU en el host |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Grafos DXNN con directorio de paquetes (`pack` y `graphs`) para dx-open-runtime; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es una reexportación cuantizada del vision tower de Qwen/Qwen3-VL-2B-Instruct (revisión del modelo base 89644892e4d8). Xylolabs convierte las capas lineales del vision transformer a particiones INT8 y las compila en 105 grafos DXNN que se ejecutan en la NPU DEEPX DX-M1 a través de dx-open-runtime (rama cpp-runtime-3.2.2) y del controlador dxm1-open. Las operaciones no linealizadas y las que dependen de precisión o de posiciones —LayerNorm, RoPE, atención y GELU— se ejecutan en el host, lo que explica que el tiempo de CPU (2.24 s por imagen) domine ampliamente sobre el tiempo de firmware de la NPU (0.205 s en 1,336 llamadas).

La entrada debe preprocesarse con el image processor de Qwen/Qwen3-VL-2B-Instruct, redimensionando la imagen a 448 x 448 píxeles con interpolación bicúbica y generando parches. La salida (`image.out.f32`) contiene cuatro bloques float32 de 196 x 2048: los tokens de imagen y tres bloques de características DeepStack. No se detalla en la información disponible el dataset de entrenamiento, la composición de datos ni si hubo RLHF o DPO, porque ese entrenamiento pertenece al modelo base de Qwen y este repositorio no lo replica; la exportación solo incluye cuantización y compilación.

## Capacidades

- Extracción de características de imagen: genera tokens visuales de 196 posiciones por imagen de 448 x 448 con dimensión 2048.
- Salidas DeepStack: devuelve tres bloques adicionales de características multinivel que el decoder de Qwen3-VL consume para inferencia multimodal.
- Ejecución en NPU de borde: las capas lineales se descargan a la NPU DX-M1 con un consumo de memoria de dispositivo de 408.5 MB y 808 MB de memoria de host para outliers.
- Integración con el decoder: pensado para encadenarse con Qwen3-VL-2B-DEEPX, que contiene el decoder de texto del modelo base.
- Uso como encoder independiente: el repositorio indica que el tower corre como encoder standalone para entradas de 448 x 448.
- No incluye generación de texto ni razonamiento por sí mismo; esas capacidades dependen del decoder separado.
- Soporte de tool calling, agentes o thinking mode: no disponible en este artefacto (corresponden al modelo base completo, no a esta exportación del vision tower).

## Casos de uso

- Inferencia multimodal en dispositivos de borde: se combina este encoder con Qwen3-VL-2B-DEEPX para construir un pipeline de visión-lenguaje sobre NPU DX-M1, con 408.5 MB de memoria de dispositivo, apto para equipos empotrados con presupuesto de memoria y consumo muy ajustado.
- Búsqueda y recuperación visual: el encoder produce embeddings de 196 x 2048 que pueden indexarse en una base vectorial para recuperación de imágenes o clustering por similitud visual, sin necesidad de ejecutar un LLM en el mismo dispositivo.
- Clasificación y moderación de imágenes en tiempo casi real: la salida de tokens visuales se puede pasar a un cabezal ligero o al decoder para clasificar contenido sensible en cámaras o puertas de acceso con NPU integrada.
- Automatización industrial y control de calidad: encodear frames de cámara a 448 x 448 y comparar la firma visual contra plantillas para detección de defectos, con el host ejecutando únicamente las capas no lineales.
- Aplicaciones de accesibilidad en hardware barato: descripción de escenas para usuarios con discapacidad visual en dispositivos con un módulo DX-M1 M.2 conectado por PCIe 3.0 x4.
- Reproducción y auditoría de cuantización: el repositorio permite comparar los tokens generados por los grafos INT8 frente a la referencia en float64 (coseno medio 0.9939), útil para validar pipelines de cuantización de vision towers antes de llevarlos a producción.
- Investigación sobre partición de operadores NPU/host: el diseño (lineales en NPU, atención y LayerNorm en host) sirve como plantilla para estudiar el reparto de carga en aceleradores de borde.

## Benchmarks y rendimiento

Las únicas métricas publicadas son las del propio autor para el encoder en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, dxm1-open 3.1.0, imágenes de 448 x 448, mediana de 80 codificaciones sobre 8 imágenes de COCO val2017, comparadas contra PyTorch en float64:

| Metrica | Valor |
|---|---:|
| Tiempo de codificacion (1 imagen) | 2.24 s |
| Tiempo de firmware en NPU | 0.205 s (1,336 llamadas) |
| Memoria de dispositivo | 408.5 MB (105 grafos) |
| Memoria de host para outliers | 808 MB |
| Coseno medio (196 tokens) | 0.9939 |
| Coseno DeepStack 1-3 | 0.9997 / 0.9967 / 0.9958 |

No se han publicado resultados de benchmarks de tareas de visión-lenguaje (por ejemplo MMLU, GSM8K o HumanEval) en la información disponible. Tampoco se comparan las métricas de este encoder con otros encoders cuantizados.

## Requisitos de hardware

- NPU DEEPX DX-M1 (módulo M.2, PCIe 3.0 x4, firmware 2.7.6) con el controlador dxm1-open 3.1.0 y dx-open-runtime (rama cpp-runtime-3.2.2).
- Memoria de dispositivo reservada: 408.5 MB para los 105 grafos DXNN.
- Memoria de host: aproximadamente 808 MB para outliers de cuantización, más el espacio del proceso.
- No cabe en GPU de consumo como alternativa directa: no hay pesos en safetensors, GGUF ni formato ejecutable con vLLM, llama.cpp, Ollama o TGI; el producto requiere la ruta DXNN con runtime propio.
- Compilador C++20 con OpenMP (`g++ -O3 -std=c++20 -march=native -fopenmp`) para compilar `src/vit.cpp` y `dx_open_rt.cpp`.
- Host de referencia en los benchmarks: Ryzen 5 9600X con Linux.
- Latencia publicada: 2.24 s por imagen de 448 x 448 (mediana de 80 codificaciones), de los cuales 0.205 s corresponden al firmware de la NPU; el resto es cálculo de host y transferencias.
- Throughput: aproximadamente 0.45 imágenes por segundo en la configuración medida; no se publica throughput con lotes mayores ni con varias NPUs.
- Requisito de dependencia Python para el preprocesado: transformers (`AutoImageProcessor` de Qwen/Qwen3-VL-2B-Instruct) y Pillow.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Vision-DX-M1 | Vision tower de Qwen3-VL-2B, INT8 | Imagen fija 448 x 448, 196 tokens x 2048 | Coseno 0.9939 vs PyTorch float64; 2.24 s por imagen en DX-M1 | apache-2.0 | Hugging Face, runtime dx-open-runtime |
| Qwen/Qwen3-VL-2B-Instruct (modelo base completo) | 2B (no se desglosa vision tower) | Entrada multimodal; longitud de contexto no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face, safetensors, transformers |
| Xylolabs/Qwen3-VL-2B-DEEPX (decoder de texto) | Decoder de Qwen3-VL-2B | No disponible | no disponible | apache-2.0 (segun el encoder; verificar en su card) | Hugging Face, dx-open-runtime |
| Otros vision encoders cuantizados INT8 para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos frente a envases alternativos (ONNX Runtime, OpenVINO u otras cuantizaciones del mismo vision tower) en la información consultada.

## Limitaciones y advertencias

- Es un artefacto parcial: solo el vision tower. La generación de texto requiere el repositorio separado Qwen3-VL-2B-DEEPX; no funciona de forma autónoma como modelo multimodal conversacional.
- Entrada fija de 448 x 448 píxeles: no se indica soporte para resoluciones dinámicas, parches múltiples ni alta resolución, lo que degrada el detalle en imágenes densas en texto o escenas pequeñas.
- La cuantización INT8 introduce error respecto a PyTorch: coseno medio de 0.9939 en los tokens y hasta 0.9958 en DeepStack 3, por lo que tareas sensibles a matices visuales finos pueden degradarse.
- Rendimiento limitado por el host: 2.24 s por imagen frente a 0.205 s de NPU; el cuello de botella son las operaciones ejecutadas en CPU, no el acelerador.
- Requiere hardware propietario DEEPX DX-M1 y controladores específicos; no es portable a GPU de consumo ni a ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI).
- Memoria de host para outliers de 808 MB, superior a la memoria de dispositivo; en placas de borde con poca RAM puede ser un límite real.
- Verificar la licencia y avisos sobre uso comercial: la licencia Apache 2.0 proviene de Qwen/Qwen3-VL-2B-Instruct; el aviso del repositorio indica que Qwen no está siendo redistribuido completo, pero conviene revisar NOTICE y las condiciones del modelo base antes de producción.
- Sesgos de visión: al derivar de Qwen3-VL-2B-Instruct hereda sus sesgos de dataset de imágenes y texto; no se documentan análisis de sesgo en esta información.
- Riesgo de alucinación: la salida de este encoder son características, no texto; cualquier alucinación la produce el decoder posterior, pero los errores de percepción del encoder (coseno < 1) pueden propagarse.
- Soporte de idiomas: no disponible; no aplica directamente al encoder visual.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DX-M1 y DEEPX son marcas registradas de dicha empresa.
- Repositorio reciente y poco validado: 72 descargas, 0 likes, creado el 15 de diciembre de 2026; la documentación indica que los benchmarks se pueden reproducir con BENCHMARKS.md, pero no hay validación externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Vision-DX-M1
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct (revisión 89644892e4d85e24eaac8bacfd4f463576704203)
- Decoder de texto asociado: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DEEPX
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-2b-vision-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime (rama cpp-runtime-3.2.2)
- Controlador dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Suite dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Fichero de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- Aviso legal: NOTICE (en el repositorio del modelo)
- Licencia: LICENSE (Apache License 2.0, en el repositorio del modelo)
