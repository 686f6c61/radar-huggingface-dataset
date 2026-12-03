# zjwan461/Qwen3.8-27B-GSQ-RCO-NInfer

## Resumen

Qwen3.8-27B-GSQ-RCO-NInfer es un artefacto de pesos cuantizados del modelo multimodal Qwen3.8-27B, empaquetado en el contenedor propietario `.ninfer` del motor de inferencia NInfer. Lo publica el usuario zjwan461 y deriva del GGUF original de ISTA-DASLab, al que añade el torre de visión, la cabeza de borrador NextN (MTP) y una cabeza de propuesta indexada dentro de un único fichero por cuantización. No es un checkpoint estándar: no se puede cargar con transformers, safetensors, llama.cpp, vLLM ni sglang, y solo funciona con el fork de motor `zjwan461/ninfer-windows` 0.8.0 o superior.

El modelo base es un transformer de 27 000 millones de parámetros con 64 capas, de las cuales 48 son capas de atención lineal GDN (Gated DeltaNet) y 16 son de atención completa, con 24 cabezas de consulta y 4 de clave/valor de dimensión 256. Incluye una torre de visión de 27 capas con merger, lo que habilita entrada image-text-to-text. Se distribuye en tres cuantizaciones de 3 bits o menos (IQ3_S, IQ3_XXS e IQ2_S) que ocupan entre 10,86 y 12,73 GiB.

La relevancia de esta publicación es doble: por un lado, demuestra que un modelo de 27B multimodal puede caber en una GPU de consumo de 12 GiB (el autor cita la RTX 5060 Ti) gracias a cuantización mixta agresiva; por otro, ejemplifica un formato de pesos cerrado y dependiente de un motor concreto, lo que limita seriamente su portabilidad. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas de atención lineal GDN + 16 capas de atención completa, con torre de visión |
| Parámetros totales | 27 000 millones (según el nombre del modelo; no se detalla el desglose exacto) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible de forma explícita; los ejemplos usan `--max-context` de 4096 y 8192, configurables en tiempo de ejecución |
| Tipos de cuantización | IQ3_S (3,50 bits/peso), IQ3_XXS (3,06 bits/peso), IQ2_S (2,56 bits/peso); cuantización mixta con tensores IQ1_S e IQ1_M heredados del origen |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor nativo de NInfer); no compatible con GGUF, safetensors ni otros formatos |

## Arquitectura y entrenamiento

La información disponible no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se describe con precisión es la estructura de inferencia: el backbone de texto tiene 64 capas con 24 cabezas de consulta, 4 cabezas de clave/valor y dimensión de cabeza 256, combinando 48 capas de atención lineal GDN con 16 capas de atención completa. La torre de visión consta de 27 capas más un merger, con proyecciones en Q8/Q4/Q5 y normas y sesgos del merger en BF16.

El artefacto incorpora innovaciones orientadas a la velocidad de decodificación: una cabeza de borrador NextN (MTP) almacenada en bloques Q6_K, que permite decodificación especulativa con `--spec mtp`, y una cabeza de propuesta indexada de 131 072 filas en `q4_g64_fp16` que restringe la predicción del borrador mientras el modelo objetivo verifica contra el vocabulario completo de 248 320 filas. El motor también soporta borradores n-gram a nivel de host (`--ngram chain`). Los tensores de texto conservan los tipos de bloque del GGUF original salvo excepciones: la tabla de tokens se recuantiza a `q6_g64_fp16`, la proyección de salida GDN a `q5_g64_fp16` y un par gate/up de MLP originalmente en IQ1_M pasa a `q4_g64_fp16`.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural.
- Generación de código: el ejemplo de la model card muestra la escritura de una función Python para fusionar listas ordenadas.
- Comprensión de imágenes y vídeo: pipeline image-text-to-text con soporte de contenido mixto mediante ficheros de mensajes y el flag `--vision`.
- Decodificación especulativa con cabeza MTP y cabeza de propuesta indexada, que acelera la generación.
- Modo de razonamiento desactivable mediante `--no-thinking` (la model card menciona etiquetas think en la configuración del motor).
- Soporte de contexto configurable en tiempo de ejecución (`--max-context`), con ejemplos de 4096 y 8192 tokens.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en estación de trabajo local: con IQ3_S y una GPU de 12 GiB, el modelo puede generar funciones y parches en un editor o CLI sin depender de la nube, usando el modo texto con `--max-new` y contexto moderado.
- Análisis de capturas y diagramas: la torre de visión permite pasar imágenes junto a una pregunta mediante un fichero de mensajes JSON, útil para extraer texto de capturas, describir diagramas de arquitectura o revisar interfaces de usuario.
- Procesamiento de vídeo corto o fotogramas clave: el pipeline image-text-to-text admite contenido de vídeo, lo que sirve para resumir secuencias o describir escenas en herramientas de catalogación local.
- Prototipado de asistentes multimodales en Windows: al ejecutarse con `ninfer.exe` o `ninfer-serve.exe` sobre CUDA 13.x, encaja en entornos de desarrollo Windows con una RTX 5060 Ti sin necesidad de servidores Linux.
- Evaluación de cuantizaciones agresivas: investigadores pueden comparar IQ3_S, IQ3_XXS e IQ2_S sobre las mismas tareas para medir la degradación de calidad frente al ahorro de memoria, ya que los tres artefactos comparten componentes.
- Pruebas de decodificación especulativa: el par MTP más cabeza de propuesta permite medir la ganancia de throughput de la decodificación especulativa en tarjetas con poco ancho de banda, un escenario habitual en GPUs de consumo.
- Inferencia de contexto largo en una sola GPU: las variantes IQ3_XXS e IQ2_S liberan 1,5 y 1,9 GiB respectivamente, que pueden destinarse a ampliar la ventana de contexto en lugar de a pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí aporta ratios de velocidad de decodificación relativos medidos en la misma tarjeta y prompt: IQ3_S : IQ3_XXS : IQ2_S decodifican aproximadamente en proporción 1,00 : 1,13 : 1,17, ya que la decodificación está limitada por ancho de banda de memoria. No se ofrecen cifras absolutas de tokens por segundo.

## Requisitos de hardware

- VRAM estimada para pesos: 12,73 GiB (IQ3_S), 11,24 GiB (IQ3_XXS) y 10,86 GiB (IQ2_S), más el espacio adicional para contexto y cachés KV.
- GPU objetivo citada por el autor: RTX 5060 Ti de 12 GiB, con Windows y CUDA 13.x.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GiB o más con las variantes IQ3_XXS e IQ2_S; IQ3_S deja muy poco margen para contexto en una tarjeta de 12 GiB.
- GPU de centro de datos (A100, H100): no se documentan requisitos ni ganancias específicas; el motor está orientado a single-GPU y el fork es para Windows.
- Opciones de despliegue: exclusivamente `ninfer.exe` y `ninfer-serve.exe` del fork `zjwan461/ninfer-windows` 0.8.0 o superior. No hay soporte para vLLM, llama.cpp, Ollama, TGI, transformers ni sglang.
- La cabeza de propuesta (`--lm-head-draft`) consume 0,33 GiB adicionales de pesos y aporta una ganancia de solo unos pocos por ciento en una tarjeta de 12 GiB según el autor.
- Latencia y throughput absolutos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-GSQ-RCO-NInfer | 27B | Configurable, ejemplos de 4k-8k | IQ3_S, IQ3_XXS, IQ2_S | Apache 2.0 | `.ninfer` solo con ninfer-windows |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF (base) | 27B | No disponible | GGUF con bloques mixtos | Apache 2.0 | GGUF, compatible con llama.cpp |
| Modelos multimodales de ~27B en GGUF estándar | ~27B | Variable | Q4_K_M y similares | Variable | GGUF, amplio soporte de runtimes |

La comparación directa con alternativas de la misma categoría es limitada porque la información proporcionada no incluye otros modelos concretos con sus especificaciones. La diferencia clave frente al GGUF de origen es que este artefacto integra visión, MTP y cabeza de propuesta en un solo fichero, pero pierde la portabilidad entre motores.

## Limitaciones y advertencias

- Formato cerrado: los ficheros `.ninfer` solo los lee el fork `zjwan461/ninfer-windows` 0.8.0 o superior; ningún otro runtime puede cargarlos y sin ese repositorio los pesos son inutilizables.
- Dependencia de un fork no oficial: el motor upstream NInfer no tiene ruta de matrices por bloques GGUF, por lo que una compilación upstream falla al cargar estos artefactos.
- Cuantización muy agresiva: IQ2_S presenta, según el propio autor, un coste de calidad claramente visible; IQ3_XXS también degrada algo la calidad. No se publican métricas de esa degradación.
- Prefill potencialmente lento en las variantes pequeñas: IQ3_XXS e IQ2_S conservan más tensores de 1 bit y algunas matrices usan la ruta de desquantización más GEMM en BF16, por lo que conviene medir el prefill antes de usarlas con prompts largos.
- Contexto efectivo incierto: la longitud de contexto nativa del modelo base no se documenta; los valores de 4096 y 8192 son ejemplos de configuración del motor, no límites confirmados.
- Idiomas soportados no declarados: no hay información sobre cobertura multilingüe ni sobre calidad por idioma.
- Sesgos y alucinaciones: no se documentan análisis específicos; al ser un modelo de 27B cuantizado a 2-3 bits, el riesgo de alucinación y de degradación en tareas de razonamiento fino es mayor que en el modelo en BF16.
- Tool calling y comportamiento de agente no verificados en la información disponible.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base y del GGUF de origen antes de un uso comercial en producción.
- El repositorio no está afiliado a Alibaba ni a ISTA-DASLab; es una redistribución de artefactos convertidos por un tercero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjwan461/Qwen3.8-27B-GSQ-RCO-NInfer
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Fork de motor para Windows: https://github.com/zjwan461/ninfer-windows
- Releases del fork (binarios precompilados): https://github.com/zjwan461/ninfer-windows/releases
