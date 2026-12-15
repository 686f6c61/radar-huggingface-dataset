# pacer12321/F2Edit

## Resumen

F²Edit es un adaptador de edición de vídeo guiada por texto diseñado para funcionar en streaming sobre el modelo base MiniMax-H3. Lo desarrollan Zhonghao Dai, Yunfeng Wu y Songhua Liu (Shanghai Jiao Tong University, Soochow University y The University of Hong Kong) y se publica bajo el identificador `pacer12321/F2Edit` en Hugging Face. El problema que resuelve es la edición de vídeo en tiempo real: en lugar de procesar el clip completo antes de editarlo, F²Edit modifica el vídeo a medida que llegan los fotogramas, en bloques de 17 frames, sin leer bloques futuros y sin entrenamiento causal.

Técnicamente, el editor es un LoRA junto con una pequeña cabeza de detección de región de edición acoplada a MiniMax-H3. Se entrena offline sobre clips completos y se refina con optimización de preferencias sobre sus propias muestras. Para el modo streaming solo cambia el patrón de atención entre tokens, y se apila encima un adaptador público de cuatro pasos. El resultado son ediciones estructurales (postura, forma, expresión) y de apariencia (reemplazo, recoloreado) con un coste acotado por bloque.

Su relevancia actual radica en que demuestra que un editor entrenado offline puede ejecutarse en streaming sin reentrenamiento, alcanzando 30,6 FPS en el denoiser y unos 24,0 FPS estimados para el pipeline completo sobre ocho GPU B200 a 1280 × 736. El repositorio ocupa 1,4 GB y acumula 23 descargas y 10 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA + cabeza de región de edición sobre MiniMax-H3 (modelo base de vídeo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana acotada de bloques pasados en modo streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | no disponible (tamaño del repo: 1,4 GB) |

## Arquitectura y entrenamiento

F²Edit no es un modelo generativo completo, sino un adaptador: un LoRA y una cabeza de región de edición montados sobre MiniMax-H3, el modelo base de vídeo de MiniMax. La innovación clave está en el mecanismo de streaming: cada fotograma objetivo atiende a la instrucción textual, a su propio fotograma fuente y a una ventana acotada de bloques pasados. Esto permite que un editor entrenado offline funcione sobre un flujo continuo con coste acotado por bloque de 17 frames, sin necesidad de entrenamiento causal ni de leer bloques futuros.

El entrenamiento se realiza offline sobre clips completos y después se refina mediante optimización de preferencias sobre muestras generadas por el propio modelo. Además, la cabeza de región de edición identifica las filas (tokens) que cambian; los pasos posteriores de denoising solo recalculan esas filas, mientras el resto conserva la fuente. Para la inferencia en streaming se apila un adaptador público de cuatro pasos. Se emplean ediciones estructurales donde los fotogramas objetivo leen fotogramas fuente completos, en lugar de características fuente posición a posición, lo que habilita cambios de postura, forma y estado de objetos.

## Capacidades

- Edición de vídeo guiada por texto en streaming, bloque a bloque (chunks de 17 fotogramas).
- Ediciones estructurales: cambio de postura, forma y estado de objetos (por ejemplo, pasar de agachado a erguido, o cambiar la forma de una taza).
- Ediciones de apariencia: reemplazo de objetos y recoloreado (por ejemplo, sustituir cajas de almacenamiento por baúles antiguos o cambiar lava roja a verde).
- Edición de expresiones faciales y orientación de la cabeza.
- Funcionamiento sin leer bloques futuros y sin entrenamiento causal.
- Coste acotado por bloque gracias a la cabeza de región de edición y a la atención sobre ventana pasada.
- Soporte de instrucciones en inglés únicamente.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento.

## Casos de uso

- Edición de vídeo en directo o casi en tiempo real: el modelo procesa el flujo en bloques de 17 frames con una ventana acotada de contexto pasado, lo que permite aplicar instrucciones de edición mientras el vídeo llega, sin esperar al clip completo.
- Retoque de postura y expresión en grabaciones de estudio: con instrucciones como "cambia la postura a estar totalmente erguido" o "cambia la expresión a una sonrisa amplia", el editor modifica fotogramas concretos leyendo fotogramas fuente completos, adecuado para ajustes estructurales sobre material ya rodado.
- Reemplazo de objetos en vídeo de producto: instrucciones de sustitución (por ejemplo, cambiar cajas por baúles) aprovechan la cabeza de región de edición para recalcular solo las filas que cambian en los pasos tardíos de denoising.
- Recoloreado de elementos en escenas: cambios de color globales o localizados (lava roja a verde) se aplican por bloques, útil en postproducción ligera o en demostraciones interactivas.
- Prototipado de efectos de edición interactiva: al ser un LoRA sobre MiniMax-H3 con un adaptador de cuatro pasos, encaja en flujos de investigación que necesitan editar clips cortos con instrucciones de una frase.
- Evaluación comparativa de edición de vídeo: el modelo se ha probado sobre IVE-Bench con ediciones de reemplazo y recoloreado, por lo que sirve como referencia en experimentos de edición guiada por texto en streaming.
- Integración en pipelines de vídeo-to-video: la etiqueta de pipeline `video-to-video` y la librería `f2edit` permiten incorporarlo como etapa de transformación en cadenas de procesamiento de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí aporta cifras de rendimiento en inferencia:

| Escenario | Métrica | Valor |
|---|---|---|
| 1280 × 736, bloques de 17 frames, 8× B200 | FPS del denoiser | 30,6 |
| 1280 × 736, bloques de 17 frames, 8× B200 | FPS estimado del pipeline completo | 24,0 |
| 2× A100 | FPS del pipeline completo | 2,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: ocho B200 para el rendimiento máximo reportado (30,6 FPS en el denoiser, 24,0 FPS estimados de pipeline completo a 1280 × 736).
- Alternativa de menor coste: dos A100 alcanzan 2,4 FPS para el pipeline completo.
- Cabe en GPU de consumo: no disponible; no se documentan pruebas en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: no disponible; la model card menciona la librería `f2edit` y un adaptador público de cuatro pasos, pero no detalla vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los FPS anteriores son la única referencia de throughput publicada; no se reporta latencia por bloque.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base es MiniMax-H3 (`MiniMaxAI/MiniMax-H3`), sobre el que F²Edit actúa como adaptador LoRA; no se han encontrado en la información disponible alternativas de edición de vídeo en streaming con las que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés (`en`); no se documenta soporte multilingüe.
- Licencia: `minimax-h3-community-license-agreement` (licencia "other"), lo que implica restricciones específicas de la comunidad de MiniMax-H3; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- Dependencia del modelo base: al ser un adaptador LoRA sobre MiniMax-H3, hereda las limitaciones y la licencia del modelo base.
- Riesgo de alucinación y artefactos de edición: no se documentan evaluaciones cuantitativas de fidelidad ni de sesgos en la información disponible.
- Contexto de streaming acotado: cada fotograma objetivo solo atiende a una ventana acotada de bloques pasados, por lo que ediciones que requieran coherencia a largo plazo más allá de esa ventana no están garantizadas.
- Coste de hardware elevado para el rendimiento máximo: los 30,6 FPS requieren ocho B200; en dos A100 el pipeline cae a 2,4 FPS.
- Madurez: el repositorio tiene 23 descargas y 10 likes, con creación en diciembre de 2026 y actualización cinco días después; no hay evidencia de despliegue en producción.
- No se documentan opciones de cuantización ni formatos de pesos alternativos, lo que limita el despliegue en entornos con VRAM reducida.

## Enlaces

- Hugging Face: https://huggingface.co/pacer12321/F2Edit
- Paper (arXiv): https://arxiv.org/abs/2612.13358
- Página del proyecto: https://pacer12321.github.io/F2Edit/
- Código (GitHub): https://github.com/pacer12321/F2Edit
- ModelScope: https://modelscope.cn/models/kane331/F2Edit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
