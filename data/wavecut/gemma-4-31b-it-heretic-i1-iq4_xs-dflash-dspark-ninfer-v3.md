# WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3

## Resumen

Esta ficha describe un artefacto de inferencia empaquetado por WaveCut para el motor NInfer (en concreto su fork NInfer-all, rama `master`), que combina tres piezas: una cuantización IQ4_XS en formato GGUF del modelo Gemma 4 31B instruction-tuned en su variante "heretic" (abliterada, sin censura) de coder3101, y dos borradores de bloques (*drafters*) para decodificación especulativa, DFlash y DSpark. El modelo base es un transformer denso de 31.000 millones de parámetros con 60 bloques de anchura 5376 (50 de atención de ventana deslizante y 10 de atención completa) y un MLP GeGLU denso de anchura 21.504.

El artefacto no es un modelo nuevo: es un contenedor de inferencia optimizado. La cuantización IQ4_XS proviene del GGUF con matriz de importancia de mradermacher, y el empaquetado conserva los bloques byte a byte sin recuantizar; los drafters se añaden como componentes adicionales con proyecciones almacenadas en filas de 8 bits. La relevancia práctica es doble: por un lado, permite ejecutar un modelo de 31B con decodificación especulativa en una GPU de consumo (el autor apunta a RTX 3090); por otro, ofrece una variante abliterada que elimina la mayoría de los rechazos del modelo original, lo que exige controles de seguridad propios en cualquier despliegue.

El artefacto está publicado con licencia Apache 2.0 en la ficha, aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google, lo que introduce una ambigüedad relevante para uso comercial. El repositorio ocupa 20,3 GB y acumula 254 descargas y 1 "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (50 bloques de ventana deslizante y 10 de atención completa), MLP GeGLU denso, cabeza atada (*tied head*) |
| Parametros totales | 31B (según el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; el drafter DFlash usa ventana deslizante de 2048 posiciones en cuatro de sus cinco capas |
| Tipos de cuantizacion | IQ4_XS (GGUF con matriz de importancia) para los bloques del modelo; Q6_K para la tabla de tokens y la cabeza atada; Q8_G32 (8 bits, grupos de 32, escalas FP16) para las proyecciones de los drafters; FP32 para normas y escalares de capa; BF16 para las normas de los drafters y las tablas de la cabeza Markov de DSpark |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 en la ficha; el enlace de licencia apunta a la licencia de Gemma 4 de Google (ver limitaciones) |
| Formato de pesos | GGUF empaquetado como artefacto NInfer v3 (librería `ninfer`) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B instruction-tuned, un transformer denso de 60 bloques con anchura 5376. La atención alterna entre bloques de ventana deslizante (50) y de atención completa (10), un patrón habitual para reducir el coste de la atención en contextos largos manteniendo capacidad de recuperación global. El MLP es un GeGLU denso de anchura 21.504. La cabeza de salida está atada a la tabla de tokens y aplica un *soft cap* de 30 sobre los logits, detalle que también se usa en el drafter DFlash al proyectar con la cabeza atada del modelo.

Sobre el entrenamiento del modelo base no se proporciona información en la ficha: no hay número de tokens, composición del dataset ni detalles de RLHF o DPO. Lo que sí se documenta es el proceso de *abliteration* aplicado por coder3101 para producir la variante "heretic": según la model card citada, reduce los rechazos de 99/100 a 15/100 en un conjunto de 100 prompts de prueba, con una divergencia KL de 0,0434 respecto al modelo de Google en la versión BF16. Esas cifras no se volvieron a medir sobre este artefacto cuantizado.

La innovación técnica del artefacto es la decodificación especulativa con dos borradores alternativos. DFlash es un drafter de cinco capas de anchura 5376 (cuatro de ventana deslizante sobre 2048 posiciones y una de atención completa), MLP de anchura 10.752, 64 cabezas de consulta sobre 8 cabezas KV de 128 dimensiones; lee los estados ocultos del modelo tras los bloques 1, 12, 23, 35, 46 y 57 y propone un bloque de 16 posiciones (el último token más tokens de máscara) en una sola pasada por la cabeza atada. DSpark comparte el mismo esqueleto, fue reentrenado por Hikari07jp a partir del drafter DFlash de z-lab y añade una cabeza Markov de rango 256 con dos tablas BF16 de 262.144 × 256 que condicionan cada borrador al anterior. En cada ejecución se carga solo el drafter indicado.

## Capacidades

- Generación de texto en modo conversacional (*instruction-tuned*) y en modo de respuesta directa.
- Razonamiento y matemáticas: capacidades heredadas de Gemma 4 31B instruction-tuned, aunque no se documentan resultados concretos en la ficha.
- Generación de código: no se documenta de forma específica para este artefacto.
- Decodificación especulativa nativa mediante los borradores DFlash y DSpark, con bloques de 16 posiciones por pasada.
- Modo sin censura: la abliteración elimina la mayoría de los rechazos del modelo original, lo que amplía el rango de peticiones que el modelo responde.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Visión, audio u otras modalidades: no documentadas; el pipeline es `text-generation`.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto está pensado para ejecutarse en una RTX 3090 con NInfer-all, usando la cuantización IQ4_XS y los borradores para acelerar la generación. Es adecuado porque el tamaño del repositorio (20,3 GB) y la cuantización de 4 bits permiten cargar un modelo de 31B en 24 GB de VRAM.
- Aceleración de la generación en producción: los borradores DFlash y DSpark proponen bloques de 16 tokens que el modelo verifica en una pasada, lo que reduce el número de pasos de decodificación. Se usaría en servicios de generación de texto con latencia sensible, siempre que el backend sea NInfer-all.
- Evaluación de técnicas de *abliteration*: investigadores que comparan el comportamiento de un modelo abliterado frente al original pueden usar este artefacto para medir tasas de rechazo y divergencia de distribución, aunque deben tener en cuenta que las cifras publicadas corresponden a la versión BF16 y no a esta cuantización.
- Experimentación con decodificación especulativa en arquitecturas híbridas: el artefacto permite comparar DFlash (entrenado para la variante heretic) y DSpark (entrenado para el Gemma 4 31B original) sobre el mismo modelo cuantizado, lo que resulta útil para estudiar el impacto de entrenar el drafter sobre el modelo base frente a entrenarlo sobre la variante modificada.
- Generación de texto sin restricciones de contenido en entornos controlados: para casos de uso donde los rechazos del modelo original son un obstáculo (por ejemplo, investigación creativa o análisis de contenido sensible), la variante heretic responde a peticiones que el modelo de Google rechaza. Requiere salvaguardas propias.
- Integración en pipelines de texto con backend NInfer-all: el artefacto está empaquetado para la librería `ninfer` y se carga como un único fichero; se usaría en despliegues que ya utilicen ese motor, con la advertencia de que la rama upstream no soporta los borradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta, para la versión BF16 del tune heretic, una tasa de rechazos de 15/100 frente a 99/100 del modelo de Google y una divergencia KL de 0,0434 respecto al original. No hay datos de MMLU, HumanEval, GSM8K ni de velocidad de decodificación (tokens por segundo) para este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,3 GB, por lo que se necesita algo más de 20 GB de VRAM para cargar los pesos; con overhead de contexto y buffers de atención, el autor apunta a una RTX 3090 (24 GB) como objetivo.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado por el autor; también cabría en RTX 4090 (24 GB), A6000 (48 GB), A100 (40/80 GB) y H100 (80 GB), aunque no se documentan pruebas en estas.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más, como la RTX 3090 o la RTX 4090.
- Opciones de despliegue: NInfer-all (fork de NInfer, rama `master`, commit `3516fe5e` o posterior para los borradores), con imagen Docker `ghcr.io/iamwavecut/ninfer-all` o compilación desde los releases de GitHub. El NInfer upstream no soporta los borradores; las builds anteriores a `3516fe5e` ejecutan el fichero solo con decodificación plana y fallan al arrancar con `--spec dflash` o `--spec dspark`.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con bloques de 16 posiciones debería reducir el número de pasos respecto a la decodificación plana, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Gemma 4 31B it heretic, IQ4_XS, con DFlash y DSpark) | 31B denso | No disponible | Sin benchmarks; 15/100 rechazos en BF16 | Apache 2.0 en ficha; enlace a licencia de Gemma 4 | Hugging Face, requiere NInfer-all |
| `mradermacher/gemma-4-31B-it-heretic-i1-GGUF` (modelo base de este artefacto) | 31B denso | No disponible | Sin benchmarks en la información disponible | Apache 2.0 en ficha | Hugging Face, GGUF estándar |
| `coder3101/gemma-4-31B-it-heretic` (tune heretic original) | 31B denso | No disponible | 15/100 rechazos, KL 0,0434 frente a Google (BF16) | Apache 2.0 en ficha | Hugging Face |
| `google/gemma-4-31B-it` (modelo original) | 31B denso | No disponible | 99/100 rechazos en el conjunto de prueba de coder3101 | Licencia de Gemma 4 de Google | Hugging Face |

La comparativa se limita a las variantes de la misma familia; no se dispone de datos de modelos de otros desarrolladores con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo abliterado, es esperable que se reduzcan las barreras de contenido sensible, pero no hay evaluación publicada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación para este artefacto ni para el modelo base.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto del modelo; los idiomas soportados no están disponibles en la ficha.
- Restricciones de licencia: la ficha declara Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google. Esta discrepancia debe resolverse antes de cualquier uso comercial, ya que la licencia de Gemma 4 puede imponer condiciones adicionales.
- Dependencia de un fork: el artefacto solo funciona con NInfer-all, el fork de iamwavecut; el NInfer upstream no lo soporta. Los borradores requieren la build `3516fe5e` o posterior, y las builds anteriores fallan con `--spec dflash` o `--spec dspark`.
- Modo sin censura: el modelo responde a peticiones que el Gemma 4 original rechaza; es imprescindible anteponer salvaguardas propias en producción.
- Cuantización: los bloques se conservan byte a byte del GGUF IQ4_XS, sin recuantizar, pero las métricas de calidad del modelo abliterado se midieron en BF16 y no se han verificado sobre esta cuantización.
- Estado del proyecto: la model card indica que el autor busca patrocinadores para cubrir el coste de alquiler de GPU de NInfer-all, lo que puede afectar a la continuidad del mantenimiento.

## Enlaces

- Ficha del artefacto en Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3
- Modelo base GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-i1-GGUF
- Tune heretic original: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Gemma 4 31B it original: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/manateelazycat/Gemma-4-31B-IT-Heretic-Draft-DFlash
- Drafter DSpark: https://huggingface.co/Hikari07jp/DSpark-Gemma-4-31B-draft
- Drafter DFlash de z-lab: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit con soporte de borradores: https://github.com/iamwavecut/ninfer-all/commit/3516fe5e3e262c3d3733d5ad1a6222a5e669747a
- Pull request de soporte de borradores: https://github.com/iamwavecut/ninfer-all/pull/517
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
