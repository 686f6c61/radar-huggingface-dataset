# rxdtech/pocket-tts-onnx

## Resumen

Pocket TTS ONNX es una exportación a formato ONNX del modelo Pocket TTS de Kyutai, un sistema de síntesis de voz (text-to-speech) compacto que incorpora clonación de voz zero-shot a partir de muestras de audio breves. La exportación corre a cargo del usuario rxdtech y está pensada para inferencia ligera sobre CPU mediante ONNX Runtime, con variantes cuantizadas en INT8 que reducen el peso de los componentes principales del pipeline. El modelo base es kyutai/pocket-tts y la licencia es CC-BY-4.0.

El repositorio empaqueta varios bundles por idioma (inglés, alemán, francés, italiano, portugués y español), cada uno con su propio tokenizador, condicionador de texto y pesos del decodificador Mimi. La arquitectura separa el Flow LM en dos grafos ONNX: un transformador condicionador que produce vectores de condicionamiento y una red de flujo que realiza la integración de Euler para muestrear latentes. Esta división permite controlar la temperatura y el número de pasos LSD de forma externa.

Su relevancia actual radica en que ofrece TTS multilingüe con clonación de voz en un paquete desplegable sin GPU, con soporte de streaming y decodificación paralela en hilo de fondo. El tamaño total del repositorio es de 13,6 GB, aunque la inferencia se realiza cargando únicamente el bundle del idioma deseado en la precisión elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow LM dividido en dos grafos ONNX (flow_lm_main como transformador condicionador y flow_lm_flow como red de flujo con integración de Euler), más codificador y decodificador Mimi y un condicionador de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (flow_lm_main, flow_lm_flow y mimi_decoder) y FP32 (mimi_encoder y text_conditioner permanecen en FP32) |
| Idiomas soportados | en, de, fr, it, pt, es |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (grafos .onnx), tokenizador SentencePiece (tokenizer.model), estados de voz en .safetensors y arrays .npy |

## Arquitectura y entrenamiento

La exportación reproduce la arquitectura de Pocket TTS de Kyutai, un sistema TTS que combina un condicionador de texto, un Flow LM y el códec neuronal Mimi (codificador y decodificador). En este repositorio, el Flow LM se divide en `flow_lm_main`, que actúa como transformador y genera los vectores de condicionamiento, y `flow_lm_flow`, que contiene únicamente la red de flujo y ejecuta la integración de Euler para muestrear latentes. El bucle de flujo se controla externamente, lo que habilita el ajuste de temperatura mediante escalado del ruido y la selección del número de pasos LSD para intercambiar velocidad por calidad.

Los bundles por idioma se ofrecen en dos configuraciones: variantes de 6 capas (english_2026-04, german, italian, portuguese, spanish) y variantes de 24 capas (german_24l, french_24l, italian_24l, portuguese_24l, spanish_24l). Las primeras son considerablemente más pequeñas y rápidas. La inferencia ajusta automáticamente el número de hilos (`intra_op_num_threads=min(cpu_count, 4)`, `inter_op_num_threads=1`) para evitar la sobre-suscripción en las multiplicaciones de matrices secuenciales del bucle autorregresivo, lo que según la model card aporta una mejora de velocidad de aproximadamente 2x frente a la configuración por defecto de ONNX Runtime.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Síntesis de voz multilingüe en inglés, alemán, francés, italiano, portugués y español mediante bundles específicos por idioma.
- Clonación de voz zero-shot a partir de una muestra de audio de referencia, de un archivo de estado de prompt en `.safetensors` o de un array de embeddings precalculado.
- Voces integradas predefinidas por bundle, cargadas desde los metadatos de cada paquete (por ejemplo, "alba").
- Control de diversidad y expresividad mediante el parámetro de temperatura (valores de ejemplo: 0,3, 0,7 y 1,0).
- Ajuste de la relación velocidad-calidad mediante el número de pasos LSD (`lsd_steps`, con valores de ejemplo 1 y 4).
- Modo streaming con chunking adaptativo que comienza en 2 frames para minimizar el tiempo hasta el primer audio.
- Decodificación paralela en hilo de fondo para generación offline, solapando la generación del bucle de flujo con la decodificación Mimi en bloques de 12 frames.
- Interfaz de línea de comandos mediante `generate.py` para generar audio desde texto con voz integrada o muestra de referencia.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz para clonación.

## Casos de uso

- Audiolibros y narración automatizada: el modelo genera voz a partir de texto con voces integradas o clonadas, y el modo offline con decodificación paralela permite procesar textos largos maximizando el throughput en CPU.
- Asistentes de voz en tiempo real: el modo streaming con chunking adaptativo y bajo tiempo hasta el primer audio permite integrar el modelo en interfaces conversacionales donde la respuesta hablada debe comenzar de inmediato.
- Localización de contenidos a seis idiomas: los bundles para en, de, fr, it, pt y es permiten doblar o narrar el mismo contenido en distintos mercados sin cambiar de infraestructura, cargando el bundle correspondiente.
- Clonación de voz para personalización de marca: a partir de una muestra de referencia breve se puede mantener una identidad vocal consistente en anuncios, tutoriales o mensajes corporativos.
- Sistemas de accesibilidad: conversión de texto a voz en aplicaciones de lectura para personas con discapacidad visual, ejecutable en CPU sin depender de servicios en la nube.
- Prototipado y demos sin GPU: al ser una exportación ONNX con variantes INT8 y bundles de 6 capas, es viable desplegar TTS en portátiles o entornos de CI con CPU convencional.
- Generación de voces para videojuegos y contenidos interactivos: el control de temperatura y de pasos LSD permite ajustar expresividad y latencia según el presupuesto de cómputo de cada escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta observaciones cualitativas de rendimiento: los bundles de 6 capas son mucho más pequeños y rápidos que los de 24 capas, las variantes INT8 reducen sustancialmente el tamaño de `flow_lm_main`, `flow_lm_flow` y `mimi_decoder`, y el ajuste de hilos de ONNX Runtime aporta aproximadamente 2x de velocidad frente a la configuración por defecto en máquinas multinúcleo. No se proporcionan cifras de latencia, throughput ni métricas de calidad (MOS, WER, similitud de voz).

## Requisitos de hardware

- Inferencia sobre CPU mediante ONNX Runtime; el diseño de la exportación está orientado explícitamente a CPU, con variantes INT8 para los componentes principales.
- VRAM estimada para GPU: no disponible; la model card no documenta despliegue en GPU.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no documentada; el foco declarado es la inferencia en CPU.
- Opciones de despliegue: ONNX Runtime a través de la librería `pocket-tts-onnx`, con interfaz Python (`PocketTTSOnnx`) y script de línea de comandos `generate.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; se indica que el ajuste de hilos aporta aproximadamente 2x de mejora y que el streaming reduce el tiempo hasta el primer audio mediante chunking adaptativo desde 2 frames.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros sistemas TTS en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural, se puede contrastar con el modelo base del que deriva:

| Modelo | Formato | Idiomas | Clonación de voz | Licencia | Despliegue |
|---|---|---|---|---|---|
| rxdtech/pocket-tts-onnx | ONNX (INT8/FP32) | en, de, fr, it, pt, es | Sí, zero-shot | CC-BY-4.0 | ONNX Runtime en CPU |
| kyutai/pocket-tts | Pesos originales de Kyutai | no disponible | Sí, zero-shot | no disponible | Framework original de Kyutai |

No se dispone de información sobre otros modelos TTS comparables (parámetros, contexto, rendimiento) en los datos proporcionados.

## Limitaciones y advertencias

- No se documentan en la información disponible los sesgos conocidos del modelo; al tratarse de un sistema de voz, es esperable que la calidad y el timbre varíen según el idioma, el acento y las características de la muestra de referencia, pero no se aportan datos concretos.
- Riesgo de alucinación en el sentido de artefactos de síntesis, pronunciación incorrecta o inestabilidad en la voz clonada; la model card no cuantifica este riesgo.
- La longitud de contexto no está especificada, por lo que no se conoce el límite práctico de texto por petición ni el comportamiento en entradas muy largas.
- La cobertura lingüística se limita a los seis idiomas con bundle disponible; no hay soporte documentado para otros idiomas.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero es necesario verificar las condiciones del modelo base kyutai/pocket-tts, cuya licencia no se detalla en la información proporcionada.
- La clonación de voz plantea riesgos de suplantación de identidad y uso indebido; conviene aplicar controles de consentimiento y trazabilidad en producción.
- El repositorio incluye archivos heredados en la raíz de `onnx/` por compatibilidad; las integraciones nuevas deben usar los directorios por idioma bajo `onnx/<language>/`.
- El tamaño total del repositorio es de 13,6 GB, aunque la carga efectiva depende del bundle y la precisión seleccionados.
- No se documentan garantías de calidad ni métricas objetivas de evaluación, lo que dificulta la validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxdtech/pocket-tts-onnx
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
