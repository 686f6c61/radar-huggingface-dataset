# nnopt-dev/Audio8-TTS-Realistic-0.6b-LiteRT

## Resumen

Audio8-TTS-Realistic-0.6b-LiteRT es un port optimizado para dispositivos Android del modelo de sintesis de voz Audio8-TTS-Realistic-Air, desarrollado originalmente por Edge0. El trabajo de portabilidad y optimizacion lo ha realizado nnopt (nnopt.dev) mediante su plataforma de agentes de IA que adaptan modelos a hardware concreto, en este caso un Samsung Galaxy S26+ con chip Snapdragon 8 Elite Gen 5 (SM8850). El resultado es un conjunto de 18 grafos TFLite compilados de forma anticipada (AOT) que ejecutan todas las etapas del pipeline TTS en la NPU Hexagon HTP v81 del dispositivo.

El modelo resuelve el problema de desplegar sintesis de voz neural realista en hardware movil sin depender de la nube, con una latencia de 2,42 segundos hasta el primer audio y un factor de tiempo real de 0,449. Esto lo hace relevante para aplicaciones Android que requieren TTS on-device con privacidad, funcionamiento offline y uso eficiente de la NPU.

El repositorio incluye los pesos cuantizados (grafos de decodificacion a16w8 con pesos int8 y activaciones int16, y el resto en fp16), las tablas del lado CPU, scripts de despliegue via adb y un informe de verificacion completo. El modelo base tiene aproximadamente 0,6 mil millones de parametros y la licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neural compilado a LiteRT/TFLite (18 grafos), arquitectura interna del modelo base no detallada |
| Parametros totales | aproximadamente 0,6 mil millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | a16w8 en grafos de decodificacion (pesos int8, activaciones int16); fp16 en prefill, LM head y codec |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (18 grafos AOT compilados para SM8850) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Edge0/Audio8-TTS-Realistic-Air. Lo que si se documenta es el proceso de portabilidad: nnopt compilo el pipeline completo en 18 grafos TFLite optimizados para la NPU Hexagon HTP v81 del Snapdragon 8 Elite Gen 5 (SM8850). La estrategia de precision es mixta: los grafos de decodificacion usan cuantizacion a16w8 (pesos int8, activaciones int16) para maximizar el rendimiento en NPU, mientras que el prefill, la LM head y el codec (encoder, post-modulo y decodificador streaming) se mantienen en fp16 para preservar calidad.

El runtime utilizado es LiteRT 2.3.1 con dispatch de Qualcomm y QNN 2.50.0. El tokenizador, el muestreo y el codigo de pegamento se ejecutan en CPU. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original. El port no emplea decodificacion especulativa.

## Capacidades

- Sintesis de voz texto-a-habla (text-to-speech) con salida en formato WAV.
- Ejecucion completamente on-device en NPU Qualcomm Hexagon, sin dependencia de red.
- Generacion determinista mediante semilla configurable (`--seed`).
- Salida de metricas de ejecucion en JSON (`--metrics`).
- Procesamiento de entrada desde fichero de texto (`--text-file`).
- Ejecucion de los 18 grafos al 100% en NPU (segun el informe de verificacion).
- No se documentan capacidades de clonacion de voz, control de emocion, multi-hablante ni otros modos especiales en la informacion disponible.

## Casos de uso

- Lectura de notificaciones y accesibilidad en Android: el modelo puede sintetizar texto a voz directamente en la NPU del dispositivo, permitiendo que aplicaciones de accesibilidad funcionen offline y sin enviar contenido del usuario a servidores externos.
- Asistentes de voz embebidos: con un RTF de 0,449 y 2,42 s hasta el primer audio, es adecuado para asistentes conversacionales en movil que necesitan respuestas habladas rapidas sin conexion.
- Navegacion GPS con instrucciones habladas: la sintesis on-device garantiza que las indicaciones de voz funcionen en zonas sin cobertura y con latencia predecible.
- Lectura de libros electronicos y articulos: integrable en aplicaciones de lectura que convierten texto en audio en tiempo real, con un consumo de memoria pico de 2.519 MB que cabe en dispositivos de gama alta.
- Aprendizaje de idiomas: reproduccion de pronunciacion de texto introducido por el usuario, con la ventaja de que el procesamiento es local y privado.
- Automatizacion de pruebas y demos en CI de aplicaciones Android: los scripts `deploy.sh` y `run.sh` permiten desplegar via adb y ejecutar sintesis con metricas reproducibles, util para validar pipelines TTS en dispositivos reales.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en el informe de verificacion son los siguientes:

| Metrica | Valor |
|---|---|
| Cambio en tasa de error de palabras (ASR WER) | +0,4 puntos (umbral maximo +5,0) |
| WER absoluto del port | 4,67% |
| WER absoluto de referencia | 4,28% |
| Tiempo hasta el primer audio | 2,42 s |
| Factor de tiempo real (RTF) | 0,449 |
| Latencia | 2,42 s |
| Tiempo de carga | 2,23 s |
| Memoria pico | 2.519 MB |
| Grafos ejecutados en NPU | 18 de 18 (100%) |
| Decodificacion especulativa | no |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- Dispositivo verificado: Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850), Android 16.
- NPU requerida: Hexagon HTP v81 (Qualcomm). Los grafos estan compilados AOT especificamente para SM8850, por lo que no son portables a otros chips sin recompilacion.
- Memoria: aproximadamente 2.519 MB de pico durante la inferencia; se recomienda al menos 3 GB de almacenamiento libre para el despliegue.
- Runtime: LiteRT 2.3.1 con dispatch Qualcomm y QNN 2.50.0 (el runtime QNN se descarga desde Maven Central).
- Herramientas de host: adb, curl y unzip.
- Opciones de despliegue: scripts `fetch.sh`, `deploy.sh` y `run.sh` incluidos, que copian los grafos y bibliotecas al dispositivo via adb y ejecutan la sintesis.
- No se documenta soporte para GPU de escritorio, vLLM, llama.cpp, Ollama ni TGI; el modelo esta disenado exclusivamente para el dispositivo SM8850.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Audio8-TTS-Realistic-0.6b-LiteRT (este) | aproximadamente 0,6 B | no disponible | Apache 2.0 | LiteRT/TFLite en NPU SM8850 | Port verificado en Galaxy S26+, RTF 0,449 |
| Edge0/Audio8-TTS-Realistic-Air (base) | aproximadamente 0,6 B | no disponible | Apache 2.0 | Framework original de Edge0 | Modelo de referencia sin optimizar para movil |
| Otros modelos TTS on-device | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria en terminos de rendimiento medido.

## Limitaciones y advertencias

- El port esta compilado AOT exclusivamente para el Snapdragon 8 Elite Gen 5 (SM8850); no funcionara en otros chips sin recompilacion.
- Requiere un dispositivo fisico con la NPU Hexagon HTP v81; no hay ruta de ejecucion en escritorio ni en emulador documentada.
- La memoria pico de 2.519 MB limita su uso a dispositivos de gama alta con RAM suficiente.
- El WER del port (4,67%) es ligeramente superior al de referencia (4,28%), aunque dentro del umbral aceptable de +5,0 puntos.
- No se documentan los idiomas soportados ni sesgos conocidos del modelo base.
- Riesgo de alucinacion o artefactos de sintesis no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el runtime QNN de Qualcomm se distribuye bajo su propia licencia, que debe revisarse por separado.
- El modelo base es propiedad de Edge0; este repositorio solo contiene el trabajo de portabilidad de nnopt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Audio8-TTS-Realistic-0.6b-LiteRT
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air
- Carpeta del port SM8850: https://huggingface.co/nnopt-dev/Audio8-TTS-Realistic-0.6b-LiteRT/tree/main/sm8850-npu-a16w8
- Plataforma nnopt: https://nnopt.dev
