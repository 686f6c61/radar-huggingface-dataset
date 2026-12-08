# smdesai/re-use

## Resumen

RE-USE (Core AI V3) es un port optimizado para Apple Silicon del modelo de mejora de voz `nvidia/NVIDIA-NemotronLabs-RE-USE`, un sistema de mejora de habla universal basado en la arquitectura SEMamba con 9,36 millones de parametros. El autor del port es el desarrollador independiente `smdesai`, que adapta el modelo original de NVIDIA a un formato ejecutable de forma nativa en dispositivos iOS mediante el runtime Core AI, con kernels Metal especificos para los escaneos selectivos bidireccionales de Mamba.

El modelo resuelve el problema de la mejora de senal de voz (speech enhancement): toma una grabacion de audio con ruido de fondo y devuelve una version limpia del habla, tarea clasica de audio-a-audio. La relevancia de esta version concreta no esta en la investigacion del modelo base, sino en la ingenieria de despliegue: consigue ejecutar un modelo de mejora de voz en el hardware grafico de un iPhone sin transposiciones de layout NHWC, con pesos Mamba empaquetados y compilacion AOT (ahead-of-time) para 11 arquitecturas de chip distintas.

El repositorio ocupa apenas 0,1 GB y contiene tanto los bundles fuente `.aimodel` como los binarios compilados `.aimodelc` para GPU, ademas de los pesos Mamba compartidos en FP16 y FP32. Es un artefacto de despliegue, no un modelo entrenado desde cero: no aporta pesos nuevos, sino una recompilacion y empaquetado del modelo original de NVIDIA bajo la licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SEMamba (Mamba state-space model con escaneos selectivos bidireccionales) |
| Parametros totales | 9,36 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (GEMMs y codecs) y FP32 (escaneos y normalizaciones); pesos Mamba empaquetados en f16 y f32 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.aimodel` (bundles fuente Core AI), `.aimodelc` (bundles AOT compilados), `.f16` y `.f32` (pesos Mamba empaquetados) |
| Tamano del repositorio | 0,1 GB |
| Pipeline | audio-to-audio |
| Plataforma objetivo | iOS 27.0+, GPU Apple Silicon |

## Arquitectura y entrenamiento

El modelo subyacente es SEMamba, un sistema de mejora de voz que combina bloques Mamba (modelos de espacio de estados selectivos) con escaneos bidireccionales para procesar la senal de audio en ambas direcciones temporales. Esta version concreta no reentrena el modelo: parte de los pesos de `nvidia/NVIDIA-NemotronLabs-RE-USE` y los reempaqueta para el runtime Core AI de Apple. La innovacion tecnica del port es el layout NHWC sin transposiciones, los escaneos selectivos Metal fusionados (con `dt_proj`, broadcast SIMDgroup y epilogos de LayerNorm integrados), bloques TF-Mamba con `k=6` por dispatch y pesos Mamba empaquetados para minimizar el coste de carga.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, la composicion de los datos ni si hubo fases de RLHF o DPO. La model card del port no documenta el proceso de entrenamiento del modelo base, solo el proceso de compilacion y empaquetado. Se incluyen dos variantes de precision: `v3_mixed_fp16` (GEMMs y codecs en FP16, escaneos y normas en FP32) y `v3_fp32` (paridad exacta en FP32).

## Capacidades

- Mejora de voz universal (speech enhancement): elimina ruido de fondo y artefactos de una grabacion de habla.
- Procesamiento audio-a-audio: entrada y salida son senales de audio, no texto.
- Escaneos bidireccionales: procesa la senal en ambas direcciones temporales, lo que mejora la coherencia de la reconstruccion.
- Ejecucion en GPU de dispositivos iOS mediante Metal 4 y el runtime Core AI.
- Dos modos de precision: FP16 mixto (mas rapido, menor huella) y FP32 (paridad exacta).
- Compilacion AOT para 11 arquitecturas de chip Apple (h13g a h19p).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; el modelo no es un LLM.

## Casos de uso

- Limpieza de notas de voz en apps iOS: el modelo puede procesar grabaciones de voz del usuario en el propio dispositivo antes de transcribirlas o compartirlas, eliminando ruido ambiental sin enviar el audio a un servidor.
- Preprocesado para reconocimiento automatico del habla en el movil: al mejorar la relacion senal-ruido localmente, se reduce la tasa de error de los sistemas ASR que se ejecutan a continuacion en el mismo dispositivo.
- Llamadas y videoconferencias en tiempo real: integrado en el pipeline de captura de audio de una app de comunicacion, limpia la senal del microfono antes de codificarla y transmitirla.
- Accesibilidad auditiva: mejora del audio capturado por el microfono del iPhone para personas con dificultades de audicion, presentando una senal mas inteligible en auriculares.
- Grabacion de entrevistas y podcasts en movilidad: limpieza de audio capturado en entornos ruidosos (calles, cafes, transporte) directamente en el dispositivo, sin necesidad de un servicio en la nube.
- Procesado por lotes en el dispositivo: al ser un modelo de 9,36 M de parametros, cabe holgadamente en la memoria de un iPhone y permite procesar varios archivos de audio en segundo plano con bajo consumo.
- Prototipado de investigacion en audio: sirve como referencia de despliegue de modelos Mamba en Metal para quienes investigan arquitecturas de espacio de estados en dispositivos moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas de calidad de mejora de voz (PESQ, STOI, SI-SDR) ni comparaciones con el modelo base de NVIDIA. Tampoco se documentan latencias ni throughput medidos.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en la memoria unificada de los chips Apple Silicon. Los pesos ocupan aproximadamente 2,7 MiB (auxiliares FP32) mas 14,0 MiB (GEMM FP16) o 28,0 MiB (GEMM FP32), y los bundles compilados entre 2,6 MiB (FP16 mixto) y 5,0 MiB (FP32).
- GPU recomendadas: GPU integrada de los chips Apple listados en la compilacion AOT (`h13g`, `h14g`, `h14p`, `h15g`, `h15p`, `h16g`, `h16p`, `h17g`, `h17p`, `h18p`, `h19p`).
- Cabe en cualquier iPhone con iOS 27.0 o superior y una de las arquitecturas de chip soportadas; el modelo es demasiado pequeno para requerir hardware de escritorio.
- Opciones de despliegue: runtime Core AI de Apple con bundles `.aimodelc` compilados con `--platform iOS --preferred-compute gpu`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smdesai/re-use (este) | 9,36 M | Mejora de voz | iOS (Core AI, Metal) | OpenMDW-1.1 | Hugging Face, 0 descargas |
| nvidia/NVIDIA-NemotronLabs-RE-USE | 9,36 M | Mejora de voz | Generica (framework original) | OpenMDW-1.1 | Hugging Face |
| SEMamba (modelo de investigacion) | no disponible | Mejora de voz | Generica (PyTorch) | no disponible | Repositorio de investigacion |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. No se documentan metricas que permitan una comparacion cuantitativa con otros sistemas de mejora de voz.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: hereda todas las limitaciones del modelo base de NVIDIA, que no estan documentadas en esta ficha.
- Solo funciona en iOS 27.0 o superior y en las arquitecturas de chip listadas; no es portable a otras plataformas sin recompilar.
- No se documentan sesgos conocidos, pero al ser un modelo de audio entrenado con datos no especificados, puede degradar el habla de determinados acentos, idiomas o condiciones acusticas.
- Riesgo de artefactos y alucinacion auditiva: los modelos de mejora de voz pueden introducir distorsiones o inventar componentes de senal en grabaciones muy degradadas.
- La licencia OpenMDW-1.1 esta etiquetada como `other`; conviene revisar sus terminos antes de un uso comercial, ya que las condiciones de redistribucion y uso no se detallan en la model card.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- No se documentan limites de contexto ni de duracion de audio; se desconoce como se comporta con grabaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smdesai/re-use
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Repositorio con scripts de exportacion, motor Metal 4 y app iOS REUSEDemo: https://github.com/smdesai/re-use
