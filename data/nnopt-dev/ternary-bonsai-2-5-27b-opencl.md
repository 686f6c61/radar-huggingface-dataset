# nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL

## Resumen

Ternary-Bonsai-2.5-27B-OpenCL es un port del modelo Ternary-Bonsai-2.5-27B (desarrollado por Prism ML) realizado por nnopt, que incluye un runtime propio en C++ y kernels OpenCL para ejecutar el modelo en la GPU Adreno 840 del Samsung Galaxy S26+ (SoC Snapdragon 8 Elite Gen 5). El repositorio no contiene un modelo nuevo: contiene los pesos originales en cuantización ternaria Q2_0, reempaquetados sin pérdida en base-3 (1,875 bits por peso), junto con el código fuente y un binario Android precompilado para ejecutarlo en el dispositivo.

El interés de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de 27.000 millones de parámetros en un móvil de consumo, sin llama.cpp ni otros motores estándar, mediante un runtime OpenCL a medida. El modelo base es de tipo transformer con pesos ternarios, lo que reduce drásticamente el tamaño (6,40 GB empaquetados) y permite que quepa en memoria de un teléfono de gama alta con 12 GB de RAM. La licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base Ternary-Bonsai-2.5-27B; no se detalla en la información disponible) |
| Parametros totales | 27.000 millones (según el nombre del modelo; no se especifica el desglose) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria Q2_0 (1,875 bpw en base-3); activaciones Q8_0 con productos escalares int8; acumulación fp32; KV en fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.tqb` (pesos ternarios empaquetados en base-3, 6.403.411.968 bytes) y `tokenizer.tkb` (7.957.600 bytes); convertidos desde GGUF Q2_0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, cabezas de atención, mecanismo de atención, etc.), ni los datos de entrenamiento, ni si hubo RLHF o DPO. El modelo base es `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, del que este repositorio toma los pesos en cuantización ternaria Q2_0. La innovación destacable de este port es el runtime: un host en C++ con kernels OpenCL C escritos específicamente para la GPU Adreno 840, sin dependencia de llama.cpp. La conversión de los pesos Q2_0 a base-3 es sin pérdida y determinista (reproducible byte a byte con el mismo sha256).

El proceso de verificación compara la salida del port con el código de referencia del modelo original sobre entradas ocultas, obteniendo un 99,8 % de acuerdo en el siguiente token (umbral mínimo del 98,0 %). El modelo se ejecuta con precisión original ternaria y activaciones Q8_0, lo que mantiene la fidelidad numérica respecto al modelo base.

## Capacidades

- Generación de texto (modalidad texto a texto).
- Conversación multi-turno en la aplicación Edgi (según la model card, permite chatear con el modelo o adjuntar una foto y preguntar sobre ella, aunque la modalidad declarada del port es solo texto).
- Ejecución totalmente offline en el dispositivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional offline en móvil: el modelo se ejecuta íntegramente en la GPU del teléfono sin conexión a red, lo que permite usar un asistente de 27B parámetros en entornos sin cobertura o con requisitos de privacidad estrictos.
- Aplicaciones de privacidad sensible: al no enviar datos a la nube, es adecuado para consultas sobre documentos o imágenes personales en el propio dispositivo (la app Edgi permite adjuntar fotos).
- Prototipado de inferencia en dispositivos edge: desarrolladores que quieran evaluar el rendimiento de un modelo grande en hardware móvil pueden usar este port como referencia reproducible con métricas verificadas (17,7 tokens/s de prefill, 7,16 tokens/s de decode).
- Investigación en cuantización ternaria: el repositorio incluye el script de conversión `src/convert.py` y los pesos empaquetados, útil para estudiar el impacto de la cuantización ternaria en la calidad de generación.
- Integración en pipelines de CI/CD para Android: el script `deploy.sh` y el binario precompilado permiten automatizar el despliegue y la verificación del modelo en dispositivos reales mediante adb.
- Benchmarking de runtimes OpenCL: el código fuente y las métricas de latencia (4,35 s hasta el primer token, 6,57 s de carga) sirven para comparar el rendimiento de kernels OpenCL propios frente a otras alternativas en GPU Adreno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de inferencia verificadas en el Samsung Galaxy S26+:

| Metrica | Valor |
|---|---|
| Acuerdo en siguiente token | 99,8 % (umbral mínimo 98,0 %) |
| Prefill | 17,7 tokens/s |
| Decode | 7,16 tokens/s |
| Tiempo hasta el primer token | 4,35 s |
| Tiempo de carga | 6,57 s |

## Requisitos de hardware

- VRAM/memoria: aproximadamente 7 GB de memoria disponible en el dispositivo; 6,5 GB de almacenamiento libre para los pesos empaquetados.
- GPU recomendadas: GPU Adreno 840 del Snapdragon 8 Elite Gen 5 (Samsung Galaxy S26+, verificado). La model card indica que la app Edgi funciona en Galaxy S25 o S26 (versiones Snapdragon) y OnePlus 13 con 12 GB de RAM.
- No cabe en GPU de consumo de escritorio con el runtime incluido, ya que el binario es para Android/Adreno; el modelo base GGUF podría ejecutarse con llama.cpp en otras plataformas, pero no se documenta en esta información.
- Opciones de despliegue: runtime propio de nnopt (C++ + OpenCL) mediante `fetch.sh`, `deploy.sh` y `run.sh` con adb; la app Edgi en Google Play. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: prefill 17,7 tokens/s, decode 7,16 tokens/s, TTFT 4,35 s, carga 6,57 s (medidos en Galaxy S26+).
- Para recompilar: Linux x86-64 o macOS arm64 con git, curl, python3 (venv), unzip y unos 20 GB de disco libre; NDK r27d y numpy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-OpenCL (este) | 27B | No disponible | 7,16 tok/s decode en Adreno 840 | Apache 2.0 | Hugging Face + app Edgi |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B | No disponible | No disponible | Apache 2.0 | Hugging Face (GGUF Q2_0) |
| Otros modelos ternarios de 27B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva este port.

## Limitaciones y advertencias

- El repositorio es un port específico para GPU Adreno 840 (Snapdragon 8 Elite Gen 5); no es portable a otras GPU sin recompilar y adaptar los kernels OpenCL.
- Requiere un dispositivo Android con unos 7 GB de memoria disponible y 6,5 GB de almacenamiento libre; no funciona en móviles de gama media.
- La modalidad declarada es texto a texto; la mención a adjuntar fotos en la app Edgi no está respaldada por una modalidad de visión documentada en el port.
- No se documentan idiomas soportados, sesgos conocidos ni riesgo de alucinación; al ser un modelo de 27B en cuantización ternaria, es razonable esperar degradación de calidad frente a versiones en fp16, aunque no hay datos publicados que lo cuantifiquen.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es propiedad de Prism ML y el port es obra de nnopt; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- El rendimiento de decode (7,16 tokens/s) es bajo para aplicaciones interactivas exigentes; el TTFT de 4,35 s puede resultar perceptible en conversaciones.
- No se documenta soporte de tool calling, agentes ni contexto largo; no se debe asumir su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Carpeta del port: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL/tree/main/sm8850-gpu-q2_0
- nnopt: https://nnopt.dev
- App Edgi en Google Play: https://play.google.com/store/apps/details?id=com.edgi.app
- Pesos originales Q2_0 (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/resolve/28a7093cc25bc151cc2b284c5570f12ce343fdcf/Ternary-Bonsai-2.5-27B-Q2_0.gguf
