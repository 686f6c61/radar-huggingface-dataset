# shaohao011/LynnReal-Hand-Fast-preview

## Resumen
LynnReal-Hand-Fast es un modelo del mundo (world model) generativo de vídeo controlado por manos, desarrollado por shaohao011 y publicado bajo el paraguas del proyecto LynnReal. Genera vídeo a partir de una imagen inicial, un prompt de texto, un vídeo de movimiento de manos y trayectorias de cámara alineadas, produciendo clips causales por fragmentos (chunk-by-chunk) con un anclaje fijo del primer fotograma. El modelo se presenta como una variante "Fast" especializada en muestreo, derivada por ajuste fino del modelo base LynnReal-Hand-Base-1.0.

Técnicamente se apoya en un backbone transformer causal de 33.138.827.904 parámetros (aproximadamente 33B) con solo tres pasos de muestreo por fragmento, contexto deslizante W2 (fragmento actual más el anterior) y una resolución por defecto de 960 × 540 con 17 fotogramas RGB por fragmento completo. Incorpora un codificador compacto de manos, un VAE nativo H3 y un decodificador Ultra-Fast-VAE, además de componentes de condicionamiento Qwen para imagen y texto.

Su relevancia radica en la generación de vídeo en streaming con latencia baja y control fino de manos y cámara, un caso de uso poco cubierto por los modelos de imagen-a-vídeo convencionales. El modelo se publica con licencia comunitaria minimax-h3-community y requiere un entorno de inferencia específico (runtime LynnReal-Hand) validado únicamente sobre una GPU NVIDIA H200.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal autorregresivo para generación de vídeo (backbone de 33B especializado en muestreo), con codificador de manos, VAE nativo H3 y decodificador Ultra-Fast-VAE |
| Parámetros totales | 33.138.827.904 (aprox. 33B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | Contexto deslizante W2: fragmento actual más fragmento anterior generado, con anclaje fijo del primer fotograma; longitud en tokens no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community (license: other) |
| Formato de pesos | safetensors (repositorio de 262,2 GB) |

## Arquitectura y entrenamiento
El modelo emplea un backbone transformer causal orientado a la generación de vídeo por fragmentos, con un esquema autorregresivo de streaming. Cada fragmento completo produce 17 fotogramas RGB a 960 × 540, y el contexto se gestiona mediante una ventana deslizante W2 que condiciona cada fragmento con el fragmento actual y el anterior, manteniendo un anclaje fijo del primer fotograma para preservar la coherencia temporal. El muestreo está especializado en tres pasos por fragmento con un desplazamiento (shift) de 3 y un calendario fijo; cambiar el calendario requiere una nueva exportación del modelo.

El paquete incluye el transformer especializado en muestreo, parámetros de condicionamiento temporal en streaming, el VAE nativo H3, el codificador de imagen y texto Qwen, tokenizador y vocabulario, procesador, scheduler, el codificador de manos emparejado y el decodificador Ultra-Fast-VAE. Los componentes de condicionamiento nativos (VAE y Qwen) provienen de la release oficial de MiniMax H3. El transformer incorpora únicamente las tablas de modulación AdaLN requeridas por su calendario de muestreo por defecto, omitiendo las matrices de proyección aprendidas por bloque, lo que reduce el tamaño de descarga y la memoria de parámetros residentes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de vídeo imagen-a-vídeo condicionada por texto, movimiento de manos y poses de cámara.
- Control fino de manos mediante un codificador compacto de manos dedicado.
- Control de cámara mediante arreglos de poses alineadas.
- Generación causal y por fragmentos (chunk-by-chunk) con streaming de vídeo.
- Generación en pocos pasos: tres pasos de muestreo por fragmento.
- Decodificación acelerada mediante Ultra-Fast-VAE.
- Inferencia estándar y acelerada a través del runtime LynnReal-Hand, con ruta optimizada que incluye compilación y captura de grafos CUDA.
- Soporte de vídeo de referencia opcional para comparación visual.
- Entrada de vídeo de manos con 124, 158, 243 o 260 fotogramas, preservando la tasa de fotogramas de entrada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual en la información disponible.

## Casos de uso
- Generación de vídeo con control de manos para animación de personajes: el modelo toma una imagen inicial y un vídeo de movimiento de manos para producir un clip coherente a 960 × 540, adecuado para previsualización de animaciones o prototipado de secuencias manipulativas.
- Previsualización de escenas con cámara controlada: gracias a las poses de cámara alineadas, se pueden generar tomas con movimientos de cámara definidos por el usuario, útil en previsualización cinematográfica y storyboarding.
- Streaming de vídeo en tiempo casi real: con 17,94 FPS sostenidos y 0,743 s de respuesta media por fragmento en una H200, el modelo sirve para aplicaciones interactivas que requieren retroalimentación visual continua.
- Investigación en modelos del mundo: el esquema causal con contexto W2 y anclaje del primer fotograma permite estudiar coherencia temporal y deriva en generación autorregresiva de vídeo.
- Generación de datos sintéticos para entrenamiento de modelos de percepción: se pueden producir clips con movimientos de manos y cámara etiquetados, útiles para aumentar datasets de visión por computador.
- Demostraciones interactivas de control de personajes: la combinación de prompt de texto, manos y cámara facilita interfaces donde el usuario dirige una escena mediante gestos capturados en vídeo.
- Evaluación comparativa de decodificadores de vídeo: la inclusión de Ultra-Fast-VAE y del VAE nativo H3 permite comparar calidad y latencia de decodificación en un mismo pipeline.

## Benchmarks y rendimiento
La model card reporta una medición de rendimiento del runtime acelerado empaquetado a 960 × 540 sobre una NVIDIA H200:

| Métrica | Valor |
|---|---:|
| Throughput sostenido | 17,94 FPS |
| Respuesta media por fragmento | 0,743 s |
| Memoria GPU máxima asignada | 34,51 GiB |

La medición usa tres pasos de muestreo, contexto W2 con anclaje fijo del primer fotograma y 17 fotogramas RGB por fragmento completo. El tiempo incluye codificación online de manos, generación, decodificación y entrega de fotogramas por CPU; el throughput sostenido incluye además las actualizaciones de la caché de historial. La ejecución de referencia de 243 fotogramas emplea un calentamiento y tres repeticiones medidas. Se excluyen la preparación de condicionamiento, la carga de pesos, la compilación, la captura de grafos CUDA, el calentamiento y la codificación MP4. Los 34,51 GiB corresponden a una asignación en caliente, no a un requisito de GPU en arranque en frío. El informe técnico cita un resultado separado de 18,03 FPS.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 34,51 GiB de memoria GPU máxima asignada en caliente según la medición oficial; no es un requisito de arranque en frío.
- GPU recomendada: una NVIDIA H200 visible para el decodificador Fast compilado por defecto y la ruta de inferencia acelerada.
- Otras configuraciones de GPU no están validadas por esta release.
- No se indica que el modelo quepa en GPU de consumo; con 33B de parámetros y 262,2 GB de repositorio, el despliegue en GPU consumer no está soportado según la información disponible.
- Opciones de despliegue: runtime LynnReal-Hand (comandos `lynnreal-hand prepare` e `lynnreal-hand infer`), con ruta acelerada mediante `--accelerated`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Entorno de referencia: Linux, Python 3.10, PyTorch 2.9.1 con CUDA 12.8 y FlashAttention-3; FFmpeg necesario para entrada y salida de vídeo.
- Latencia y throughput: 0,743 s de respuesta media por fragmento y 17,94 FPS sostenidos en H200 con la ruta acelerada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparativa rigurosa. La siguiente tabla recoge únicamente los datos disponibles del modelo y marca como no disponible la comparación con alternativas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LynnReal-Hand-Fast | 33B | W2 (fragmento actual + anterior) | 17,94 FPS en H200 | minimax-h3-community | Hugging Face |
| Alternativas de imagen-a-vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Release de solo inferencia con calendario fijo de tres pasos, shift 3 y contexto W2; un calendario de muestreo distinto requiere una nueva exportación.
- El transformer incluye solo las tablas AdaLN del calendario por defecto; modificar el calendario exige reexportar el modelo.
- Validado únicamente sobre una NVIDIA H200; otras GPU no están validadas.
- La memoria de 34,51 GiB es una medición en caliente y depende de activaciones, cachés y decodificación; el requisito real en producción puede variar.
- Requiere mantener disponible el vídeo original de manos para la codificación online.
- La licencia minimax-h3-community es de tipo "other"; deben revisarse las condiciones para uso comercial en el archivo LICENSE del repositorio.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas en la información disponible.
- El modelo está orientado a generación de vídeo, no a tareas de texto, código o razonamiento; no se documentan capacidades de tool calling ni de agentes.
- La información sobre cuantización es no disponible, lo que limita las opciones de despliegue en hardware con menos VRAM.

## Enlaces
- [Hugging Face: shaohao011/LynnReal-Hand-Fast-preview](https://huggingface.co/shaohao011/LynnReal-Hand-Fast-preview)
- [Artículo en arXiv](https://arxiv.org/pdf/2611.21479)
- [Página del paper en Hugging Face](https://huggingface.co/papers/2611.21479)
- [Vídeo en YouTube](https://youtu.be/OdywWF0srpU)
- [Repositorio de código LynnReal](https://github.com/LynnReal-AI/LynnReal)
- [Guía de inferencia](https://github.com/LynnReal-AI/LynnReal/blob/main/docs/inference.md)
- [Guía de instalación](https://github.com/LynnReal-AI/LynnReal/blob/main/docs/installation.md)
- [Preparación de datos](https://github.com/LynnReal-AI/LynnReal/blob/main/docs/data.md)
- [Metodología de benchmark](https://github.com/LynnReal-AI/LynnReal/blob/main/docs/benchmark.md)
- [Modelo base: shaohao011/LynnReal-Hand-Base-1.0](https://huggingface.co/shaohao011/LynnReal-Hand-Base-1.0)
