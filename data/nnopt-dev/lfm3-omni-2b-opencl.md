# nnopt-dev/LFM3-Omni-2B-OpenCL

## Resumen

LFM3-Omni-2B-OpenCL es un port optimizado del modelo multimodal LiquidAI/LFM3-Omni-2B de Liquid AI, adaptado por nnopt-dev para ejecutarse en la GPU Adreno 840 del Samsung Galaxy S26+ mediante un runtime propio en C++ con kernels OpenCL. El modelo original es un modelo "any-to-any" de 2B parametros que procesa entrada de voz y texto y genera salida de texto y voz, cubriendo tareas de chat de voz, reconocimiento automatico del habla (ASR) y sintesis de voz (TTS).

La relevancia de esta ficha no esta en el modelo base, sino en el trabajo de portabilidad: nnopt ha convertido los pesos BF16 originales a INT8 con cuantizacion AWQ (escalas fp16 por grupo de 64) para el backbone, el tronco de profundidad y los embeddings, manteniendo fp16 en el resto y fp32 en activaciones, acumulacion, cache KV, normalizaciones y softmax. El resultado es un paquete de 2,35 GB de pesos que corre integramente en un telefono Android 16, sin motores de inferencia externos.

El repositorio incluye tanto el runtime (fuentes C++ y kernels OpenCL, con binario Android precompilado) como los pesos convertidos y un script de despliegue via adb. Esta verificado contra el codigo de referencia del modelo original en 10 de 10 casos, con una tasa de coincidencia de siguiente token del 96,6% y un factor de tiempo real de voz de 0,619.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal any-to-any (voz + texto) de Liquid AI; runtime propio nnopt en C++ con kernels OpenCL |
| Parametros totales | 2B (modelo base LFM3-Omni-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 AWQ con escalas fp16 por grupo de 64 (backbone, tronco de profundidad, embeddings); fp16 en el resto; activaciones, acumulacion, cache KV, normas y softmax en fp32 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial solo para organizaciones con ingresos anuales inferiores a 10 millones de dolares (seccion 5) |
| Formato de pesos | `build/weights.bin` propietario (INT8 AWQ) mas `mel.bin`; no es safetensors ni GGUF |
| Tamano del repositorio | 2,4 GB (pesos: 2,35 GB) |
| Dispositivo objetivo | Samsung Galaxy S26+, Snapdragon 8 Elite Gen 5 (SM8850), GPU Adreno 840, Android 16 |
| Precision de computo | Pesos INT8/fp16, activaciones fp32 |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B es un modelo multimodal de Liquid AI disenado para entrada y salida de voz y texto. La informacion disponible no detalla la arquitectura interna del modelo original (si es transformer puro, hibrido o MoE), ni los datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO. Estos datos deberian consultarse en la model card de LiquidAI/LFM3-Omni-2B.

La innovacion tecnica de este repositorio es el port a OpenCL: nnopt ha escrito un runtime en C++ con kernels OpenCL especificos para la GPU Adreno 840, sin usar llama.cpp, vLLM ni ningun otro motor. La conversion a INT8 AWQ se realizo a partir de los pesos BF16 originales, con escalas fp16 por grupo de 64 para preservar precision en el backbone, el tronco de profundidad y los embeddings. Las activaciones, la acumulacion, la cache KV, las normalizaciones y el softmax se mantienen en fp32 para evitar degradacion numerica. El proceso de optimizacion (job NN-B774C1) incluye verificacion contra el codigo de referencia del modelo original sobre entradas ocultas.

## Capacidades

- Chat de voz bidireccional (entrada de audio, salida de audio y texto).
- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto.
- Sintesis de voz (TTS): generacion de audio a partir de texto.
- Procesamiento de texto: chat y generacion de texto.
- Modalidades: voz y texto de entrada; texto y voz de salida (pipeline any-to-any).
- Ejecucion on-device en GPU movil (Adreno 840) sin conexion a servidores externos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz on-device: el modelo puede gestionar conversaciones habladas completas en el telefono, con un factor de tiempo real de 0,619, lo que permite respuestas de voz fluidas sin enviar audio a la nube y sin coste de latencia de red.
- Transcripcion de reuniones y notas de voz: la funcion ASR con latencia de 756 ms permite convertir grabaciones de audio en texto localmente, util para aplicaciones de productividad que requieren privacidad.
- Lectura de textos en voz alta (TTS): integrable en apps de accesibilidad, lectores de noticias o navegacion por voz, generando audio en el propio dispositivo.
- Interfaces conversacionales para automocion o wearables: al ejecutarse en GPU movil con 1.796 MB de memoria pico, es viable en dispositivos con recursos limitados donde no cabe un modelo mayor.
- Prototipado de agentes de voz embebidos: desarrolladores pueden desplegar el runtime via adb y probar flujos de voz completos en hardware real antes de integrar en una app Android.
- Investigacion en eficiencia de inferencia movil: el repositorio sirve como referencia reproducible (REPRO.md, report.html) para estudiar cuantizacion INT8 AWQ y kernels OpenCL en GPUs Adreno.
- Demos de voz offline en ferias o entornos sin conectividad: el modelo funciona sin red, lo que permite demostraciones de IA conversacional en dispositivos aislados.

## Benchmarks y rendimiento

Resultados verificados por nnopt en un Samsung Galaxy S26+ real, comparando con el codigo de referencia del modelo original:

| Metrica | Resultado | Referencia / umbral |
|---|---|---|
| Casos de verificacion superados | 10 de 10 | Coincidencia con referencia |
| Coincidencia de siguiente token | 96,6% | Umbral top-1 >= 93% |
| Peor similitud coseno | no disponible (dentro del umbral) | Umbral >= 0,97 |
| KL media | no disponible (dentro del umbral) | Umbral <= 0,05 |
| Factor de tiempo real de voz | 0,619 (mejora +20,9%) | Version inicial 0,748; umbral +20% |
| Tiempo por peticion | 374 ms | Version inicial 443 ms (1,2x mas rapido) |
| Tiempo de carga | 606 ms | Version inicial 2,03 s (3,4x mas rapido) |
| Memoria pico | 1.796 MB | Version inicial 3.390 MB (47% menos) |
| Latencia ASR | 756 ms | Version inicial 827 ms (1,1x mas rapido) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dispositivo verificado: Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850) y GPU Adreno 840, Android 16.
- Requisito de GPU: telefono con Adreno y soporte OpenCL 3.0.
- Espacio libre en el dispositivo: aproximadamente 4,1 GB.
- Memoria pico en ejecucion: 1.796 MB.
- Pesos: 2,35 GB en INT8 AWQ.
- Herramientas de despliegue: adb, scripts `fetch.sh`, `deploy.sh` y `run.sh` incluidos en el repositorio.
- Recompilacion: requiere los pesos originales de LiquidAI/LFM3-Omni-2B; `build.sh` descarga su propio NDK r27d, cabeceras OpenCL y numpy.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles; el runtime es propietario de nnopt y especifico para OpenCL/Adreno.
- Latencia y throughput: 374 ms por peticion, 756 ms de latencia ASR, factor de tiempo real de voz 0,619 en el dispositivo verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| LFM3-Omni-2B-OpenCL (este) | 2B | no disponible | Voz + texto (any-to-any) | LFM Open License v1.0 (comercial < 10M USD) | GPU Adreno via OpenCL, on-device |
| LiquidAI/LFM3-Omni-2B (base) | 2B | no disponible | Voz + texto (any-to-any) | LFM Open License v1.0 | Servidor/GPU estandar (BF16) |
| Otros modelos any-to-any de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar con alternativas equivalentes en tamano y modalidad con datos de rendimiento. La comparativa mas directa es con el modelo base original, del que este repositorio es una conversion cuantizada y portada.

## Limitaciones y advertencias

- Licencia restrictiva: la LFM Open License v1.0 solo permite uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dolares (seccion 5). Verificar antes de uso en produccion.
- Dependencia de hardware: el runtime esta verificado unicamente en Samsung Galaxy S26+ con Adreno 840; otros telefonos Adreno con OpenCL 3.0 podrian funcionar pero no estan validados.
- Perdida de precision por cuantizacion: la coincidencia de siguiente token es del 96,6%, no del 100%; puede haber divergencias en generaciones largas o entradas atipicas.
- Formato de pesos propietario (`weights.bin`): no es compatible con ecosistemas estandar (safetensors, GGUF) ni con motores convencionales.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingue sin consultar la model card del modelo base.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin este dato.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas de fidelidad para este port.
- Sesgos: no documentados en la informacion disponible; deben evaluarse en el modelo base.
- Memoria pico de 1.796 MB: deja margen limitado en telefonos con poca RAM disponible para otras apps.
- Repositorio con pocas descargas (55) y sin likes: menor validacion comunitaria que el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/LFM3-Omni-2B-OpenCL
- Carpeta del port: https://huggingface.co/nnopt-dev/LFM3-Omni-2B-OpenCL/tree/main/sm8850-gpu-int8
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Plataforma nnopt: https://nnopt.dev
- Licencia LFM Open License v1.0: ver archivo LICENSE en el repositorio
