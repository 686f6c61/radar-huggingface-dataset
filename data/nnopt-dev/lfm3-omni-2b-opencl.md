# nnopt-dev/LFM3-Omni-2B-OpenCL

## Resumen

LFM3-Omni-2B-OpenCL es un port optimizado del modelo LiquidAI/LFM3-Omni-2B de Liquid AI, adaptado para ejecutarse en la GPU Adreno 840 de un Samsung Galaxy S26+ mediante un runtime propio en C++ con kernels OpenCL. El trabajo lo ha realizado nnopt-dev (nnopt.dev), una plataforma que emplea agentes de IA para portar y optimizar modelos a hardware concreto, bajo el identificador de trabajo NN-B774C1. El modelo original es any-to-any: acepta voz y texto y produce texto y voz, lo que habilita conversación por voz, ASR y TTS en el propio dispositivo.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo omnicanal de 2 000 millones de parámetros en un teléfono de gama alta con cuantización int8 y un pico de memoria de 1 796 MB, sin depender de la nube. El repositorio incluye los pesos ya cuantizados en formato binario propietario (build/weights.bin, int8 AWQ), el runtime compilado y scripts de despliegue vía adb. No se trata de un modelo nuevo entrenado desde cero, sino de una distribución de inferencia específica para hardware.

La información disponible no detalla la arquitectura interna del modelo base (transformer, MoE u otra), el número exacto de parámetros más allá de los 2B que indica el nombre, ni la longitud de contexto. Estos datos deben consultarse en la model card original de LiquidAI/LFM3-Omni-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Omni-2B; el port usa runtime C++ propio con kernels OpenCL) |
| Parametros totales | 2B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 AWQ con escalas fp16 por grupo de 64 para backbone, depth trunk y embeddings; fp16 en el resto; activaciones, acumulación, KV cache, normas y softmax en fp32 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial solo para organizaciones con ingresos anuales inferiores a 10 M USD (sección 5) |
| Formato de pesos | binario propietario build/weights.bin (int8 AWQ) más índice; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base LFM3-Omni-2B (tipo de transformer, posible uso de mezcla de expertos, mecanismos de atención o componentes específicos para audio). La model card del port no describe el entrenamiento original: no indica número de tokens, composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. Toda esa información corresponde a la model card de Liquid AI, que no forma parte del material proporcionado.

Lo que sí está documentado es la capa de optimización para el dispositivo. El port sustituye el motor de inferencia original por un runtime en C++ con kernels OpenCL escritos a medida para la GPU Adreno 840 del Snapdragon 8 Elite Gen 5 (SM8850). La cuantización int8 AWQ se aplicó sobre los pesos BF16 originales con escalas fp16 por grupo de 64, manteniendo en fp16 las partes sensibles y en fp32 la acumulación, el KV cache, las normas y el softmax para preservar la fidelidad numérica. El resultado se validó contra el código de referencia del modelo con entradas ocultas: coincidencia de siguiente token del 96,6 % en 10 de 10 casos, con umbrales de top-1 ≥ 93 %, coseno mínimo ≥ 0,97 y KL media ≤ 0,05 sobre logits int8.

## Capacidades

- Entrada multimodal de voz y texto, y salida de texto y voz (pipeline any-to-any).
- Conversación por voz (voice chat) con generación de respuesta hablada.
- Reconocimiento automático del habla (ASR) con latencia medida de 756 ms en el dispositivo.
- Síntesis de voz (TTS) a partir de texto.
- Modo chat de texto convencional.
- Generación de hasta 320 tokens nuevos por petición en la configuración de ejemplo (--max-new-tokens 320).
- Ejecución completamente local en el teléfono, sin conexión a servicios externos.
- No se documentan en el material disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión ni modo thinking.

## Casos de uso

- Asistentes de voz sin conexión: el modelo procesa audio de entrada y devuelve audio de salida en el propio Galaxy S26+, con un factor de tiempo real de 0,619, lo que permite conversaciones fluidas sin enviar datos a la nube.
- Transcripción de reuniones y notas de voz: el modo ASR con 756 ms de latencia por petición sirve para dictado y transcripción en movilidad, manteniendo el audio en el dispositivo por privacidad.
- Respuestas habladas para accesibilidad: personas con dificultades visuales o motoras pueden interactuar por voz y recibir respuestas sintetizadas localmente, sin depender de conectividad.
- Atención al cliente en kioscos o dispositivos empotrados: al ser un modelo de 2B con 1 796 MB de pico de memoria, cabe en hardware móvil de gama alta y puede gestionar diálogos de voz multi-turno en entornos con red restringida.
- Pruebas de integración de modelos omnicanal en Android: el repositorio incluye deploy.sh, fetch.sh y run.sh, lo que facilita evaluar el modelo en un pipeline de CI para dispositivos Android antes de adoptar la versión completa en BF16.
- Prototipado de aplicaciones de voz en investigación: investigadores pueden medir latencia, throughput y calidad de un modelo any-to-any en hardware real de consumo, usando el report.html y REPRO.md como referencia reproducible.
- Demos de portabilidad de modelos: sirve como ejemplo de cómo un agente de optimización adapta un modelo de Liquid AI a una GPU Adreno concreta, útil para equipos que evalúan estrategias de despliegue on-device.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento en el dispositivo, no benchmarks académicos de calidad (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de calidad en la información disponible.

| Metrica | Antes | Despues | Mejora |
|---|---|---|---|
| Coincidencia de siguiente token (int8 vs referencia) | no disponible | 96,6 % (10/10 casos) | cumple umbral top-1 ≥ 93 % |
| Factor de tiempo real en voz | 0,748 | 0,619 | +20,9 % |
| Tiempo por petición | 443 ms | 374 ms | 1,2x más rápido |
| Tiempo de carga | 2,03 s | 606 ms | 3,4x más rápido |
| Memoria pico | 3 390 MB | 1 796 MB | 47 % menos |
| Latencia ASR | 827 ms | 756 ms | 1,1x más rápido |

## Requisitos de hardware

- Dispositivo verificado: Samsung Galaxy S26+ con Android 16 y chip Snapdragon 8 Elite Gen 5 (SM8850), GPU Adreno 840.
- Requisito de GPU: teléfono con Adreno y soporte de OpenCL 3.0.
- Espacio libre en el teléfono: aproximadamente 4,1 GB.
- Memoria pico en ejecución: 1 796 MB.
- Herramientas necesarias: adb para el despliegue y, para recompilar, el NDK r27d, cabeceras OpenCL y numpy (los descarga build.sh).
- Opciones de despliegue: runtime propio incluido en el repositorio (no usa vLLM, llama.cpp, Ollama ni TGI); los scripts deploy.sh y run.sh gestionan la instalación y ejecución.
- No cabe en GPU de consumo de escritorio en el formato distribuido, ya que el runtime está compilado para Adreno y OpenCL móvil; no se documenta soporte para otras plataformas.
- Throughput y latencia: 374 ms por petición y factor de tiempo real de 0,619 en voz, medidos en el dispositivo indicado.

## Comparativa con modelos similares

No se dispone de información sobre alternativas comparables en el material proporcionado. El modelo base LiquidAI/LFM3-Omni-2B podría compararse con otros modelos any-to-any de tamaño similar, pero no se han facilitado datos de parámetros, contexto, rendimiento ni licencia de esos posibles competidores. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-Omni-2B-OpenCL (este) | 2B | no disponible | LFM Open License v1.0 | Hugging Face, runtime para Adreno |
| Alternativas any-to-any de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El port está verificado únicamente en un Samsung Galaxy S26+ con Adreno 840 y OpenCL 3.0; no hay garantía de funcionamiento en otros dispositivos, aunque compartan GPU.
- La licencia LFM Open License v1.0 restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 M USD; por encima de ese umbral se requiere licencia adicional de Liquid AI.
- Los pesos se distribuyen en un formato binario propietario (build/weights.bin) y no en safetensors ni GGUF, lo que limita su uso fuera del runtime incluido.
- La cuantización int8 introduce una coincidencia de siguiente token del 96,6 %, no del 100 %; puede haber divergencias en generaciones largas o dominios alejados de la validación.
- No se documentan sesgos conocidos, riesgo de alucinación específico, idiomas soportados ni limitaciones de contexto; deben consultarse en la model card del modelo base.
- El repositorio tiene un tamaño de 2,4 GB y solo 28 descargas, con nula tracción comunitaria; no hay evidencia de uso en producción más allá de la verificación de nnopt.
- No se documentan capacidades de tool calling, agentes, visión ni modo thinking; no deben asumirse.
- La fecha de creación indicada (2026-12-02) es posterior a la de esta ficha; conviene verificar la vigencia de los datos en la página de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/LFM3-Omni-2B-OpenCL
- Carpeta del port: https://huggingface.co/nnopt-dev/LFM3-Omni-2B-OpenCL/tree/main/sm8850-gpu-int8
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Plataforma nnopt: https://nnopt.dev
- Licencia LFM Open License v1.0: archivo LICENSE y NOTICE incluidos en el repositorio
