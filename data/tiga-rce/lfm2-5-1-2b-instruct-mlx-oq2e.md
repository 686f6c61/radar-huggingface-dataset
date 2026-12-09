# TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ2e

## Resumen

LFM2.5-1.2B-Instruct-MLX-oQ2e es una cuantizacion mixta del modelo LFM2.5-1.2B-Instruct de Liquid AI, publicada por el usuario TiGa-RCE en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales a formato MLX con cuantizacion de precision mixta realizada mediante la herramienta oQ (oMLX v0.8.6rc1), orientada a la inferencia eficiente en hardware Apple Silicon. El checkpoint resultante ocupa 0,409 GiB y emplea una media efectiva de 3,001 bits por peso.

El modelo base pertenece a la familia LFM2.5 de Liquid AI, disenada para despliegue en dispositivos con recursos limitados. Con 1.170.340.608 parametros totales, se posiciona en la gama de modelos pequenos capaces de ejecutarse en equipos de consumo. La cuantizacion aplicada combina bloques de 2 y 3 bits con grupos de 64 y 128 elementos, reservando una fraccion minima en BF16 para preservar la fidelidad de determinadas capas.

La relevancia de esta publicacion radica en su tamano reducido (0,4 GB) y su formato nativo para MLX, lo que permite ejecutar un modelo de instrucciones de 1.2B parametros en Macs con memoria unificada modesta. No obstante, la informacion disponible sobre el modelo base (licencia, idiomas, benchmarks) es practicamente inexistente en la ficha proporcionada, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de Liquid AI; arquitectura exacta no especificada en la informacion) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX con cuantizacion mixta: affine 2-bit grupo 64, affine 3-bit grupo 128, affine 3-bit grupo 64 y BF16; media efectiva 3,001 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM2.5-1.2B-Instruct. Por la nomenclatura y el autor (Liquid AI), se trata presumiblemente de un modelo de la familia LFM2.5, pero no se confirma en la ficha si emplea un transformer clasico, una arquitectura hibrida o un diseno SSM. Tampoco se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si documenta la model card es el proceso de cuantizacion. Se realizo con oQ (oMLX v0.8.6rc1), una herramienta de cuantizacion de precision mixta para MLX. La distribucion de bits es la siguiente: 0,436B parametros en affine 2-bit con grupo 64 (37,272% del total, 2,50 bits/peso efectivos), 0,600B en affine 3-bit con grupo 128 (51,249%, 3,25 bits/peso), 0,134B en affine 3-bit con grupo 64 (11,468%, 3,50 bits/peso) y una fraccion residual de 0,000B en BF16 (0,011%, 16 bits/peso). El resultado es un checkpoint de 0,409 GiB con una media de 3,001 bits por peso. La actualizacion del 9 de diciembre de 2026 indica una recuantizacion con oMLX v0.8.6rc1.

## Capacidades

- Generacion de texto e instrucciones: al derivar de un modelo con sufijo Instruct, se espera que siga instrucciones conversacionales, aunque no se detallan capacidades especificas en la informacion.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible.
- Vision: no disponible (no se indica que sea multimodal).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Macs con Apple Silicon: el checkpoint en MLX con 0,409 GiB permite ejecutar un modelo de 1.2B parametros en equipos con memoria unificada de 8 GB o superior, ideal para prototipado offline sin GPU dedicada.
- Asistentes de texto en aplicaciones de escritorio: al ser un modelo Instruct de tamano reducido, puede integrarse en herramientas nativas de macOS para generacion de texto, resumen o reescritura con baja latencia.
- Pruebas de cuantizacion y evaluacion de calidad: util para investigadores que quieran comparar el impacto de la cuantizacion mixta (2/3 bits) frente al modelo original en tareas de instrucciones.
- Despliegue en entornos con restricciones de memoria: el tamano de 0,4 GB lo hace apto para contenedores ligeros o dispositivos edge donde no cabe un modelo de mayor tamano.
- Generacion de borradores y autocompletado: por su perfil de instrucciones, puede emplearse en tareas de generacion corta donde la latencia prima sobre la profundidad de razonamiento.
- Educacion y experimentacion: sirve como modelo de referencia para aprender a trabajar con MLX y cuantizacion de precision mixta en el ecosistema Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB para los pesos en el formato cuantizado; el consumo real de memoria incluye el contexto y los buffers de inferencia, por lo que se recomienda al menos 2-4 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con soporte MLX; no se especifican GPUs NVIDIA.
- Cabe en consumer GPU: si, en equipos Apple con memoria unificada de 8 GB o superior; no se confirma compatibilidad con GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: MLX (libreria nativa), oMLX; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables ni resultados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La cuantizacion agresiva (media de 3,001 bits/peso) puede degradar la calidad respecto al modelo original en tareas que requieran precision numerica o razonamiento complejo.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para este checkpoint.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia: la licencia no esta indicada en la ficha, por lo que no se puede confirmar el uso comercial.
- El modelo es una cuantizacion de terceros (TiGa-RCE), no una publicacion oficial de Liquid AI; la calidad depende del proceso de oQ y de la version de oMLX empleada.
- La fecha de creacion (2026-12-09) y la actualizacion indican una recuantizacion reciente; conviene verificar la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ2e
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
