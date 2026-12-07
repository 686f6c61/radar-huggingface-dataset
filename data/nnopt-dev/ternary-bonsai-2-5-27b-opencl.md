# nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL

## Resumen

Ternary-Bonsai-2.5-27B-OpenCL es un port de inferencia del modelo Ternary-Bonsai-2.5-27B (desarrollado por Prism ML) para ejecutarse en la GPU Adreno 840 del Samsung Galaxy S26+ bajo OpenCL. No se trata de un modelo nuevo, sino de un runtime propio escrito en C++ y kernels OpenCL por nnopt (job NN-0753C1) que carga los pesos ternarios originales del modelo base empaquetados en base-3 (1,875 bits por peso) y ejecuta la generación de texto íntegramente en el móvil, sin llama.cpp ni ningún otro motor. El repositorio incluye tanto el código fuente del runtime como los pesos ya convertidos (`model.tqb`, 6,40 GB) y el tokenizador (`tokenizer.tkb`).

El modelo base es un transformer de 27.000 millones de parámetros con pesos ternarios (Q2_0), pensado para despliegue en dispositivo. Este port demuestra que es viable ejecutar un modelo de ese tamaño en hardware móvil de gama alta con una fidelidad de siguiente token del 99,8 % respecto al código de referencia. La relevancia actual reside en que valida la inferencia local de modelos grandes en teléfonos, sin servidor ni conexión.

La licencia es Apache 2.0, igual que la del modelo original, y el port está verificado sobre un dispositivo real con métricas publicadas (prefill 17,7 tok/s, decode 7,16 tok/s, TTFT 4,35 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ternary-Bonsai-2.5-27B); runtime de inferencia propio en C++ y kernels OpenCL C |
| Parametros totales | 27 000 millones (heredado del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria Q2_0 repaquetada sin perdida a base-3 (1,875 bpw); activaciones Q8_0 con productos punto int8; acumulacion fp32; KV en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.tqb` (ternario empaquetado propietario de nnopt) y `tokenizer.tkb`; origen GGUF Q2_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27B con cuantizacion ternaria nativa (Q2_0), orientado a inferencia de bajo consumo. Este repositorio no entrena ni modifica los pesos: los repaqueta de forma lossless desde el GGUF original (`Ternary-Bonsai-2.5-27B-Q2_0.gguf`, sha256 `84496171...`) a un formato base-3 de 1,875 bits por peso mediante `src/convert.py`, y proporciona un runtime que ejecuta las operaciones en la GPU Adreno 840. La conversion es determinista: repetirla sobre los pesos fijados produce ficheros byte a byte identicos (mismos sha256).

La innovacion tecnica del port es el motor de ejecucion: un host en C++ con kernels OpenCL C que implementan los productos punto int8 sobre pesos ternarios, con acumulacion fp32 y KV en fp16, replicando el comportamiento numerico de llama.cpp en CPU pero sobre GPU movil. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto texto a texto (unica modalidad declarada).
- Inferencia local en dispositivo, sin conexion ni servidor.
- Ejecucion en GPU movil Adreno 840 bajo OpenCL.
- Fidelidad numerica alta: 99,8 % de acuerdo en el siguiente token frente al codigo de referencia del modelo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistentes de texto offline en movil: el modelo corre integramente en el telefono, lo que permite generar texto sin enviar datos a la nube y sin coste de API, adecuado para aplicaciones de privacidad estricta.
- Prototipado de inferencia en dispositivo: sirve como referencia reproducible (con `REPRO.md` y `report.html`) para equipos que quieran medir el rendimiento real de un 27B ternario en GPU Adreno.
- Demostraciones de IA local en ferias o entornos sin conectividad: al no requerir red, el modelo puede ejecutarse en un Galaxy S26+ autonomo.
- Validacion de pipelines de cuantizacion ternaria: el proceso de conversion determinista permite verificar que un GGUF Q2_0 se repaqueta sin perdida antes de desplegarlo en produccion.
- Benchmarking de hardware movil: las metricas de prefill (17,7 tok/s), decode (7,16 tok/s) y TTFT (4,35 s) permiten comparar GPU de telefonos de gama alta.
- Investigacion sobre eficiencia energetica y de memoria: con ~7 GB de memoria disponible y 6,5 GB de almacenamiento, el caso sirve para estudiar los limites de un 27B ternario en un dispositivo de bolsillo.

## Benchmarks y rendimiento

Resultados verificados por nnopt sobre un Samsung Galaxy S26+ real (Snapdragon 8 Elite Gen 5, Adreno 840, Android 16):

| Metrica | Valor |
|---|---|
| Acuerdo en siguiente token | 99,8 % (umbral >= 98,0 %) |
| Prefill | 17,7 tokens/s |
| Decode | 7,16 tokens/s |
| Time to first token | 4,35 s |
| Tiempo de carga | 6,57 s |
| Verificacion completa | superada |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Dispositivo verificado: Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850) y GPU Adreno 840.
- Memoria: aproximadamente 7 GB disponibles en el dispositivo.
- Almacenamiento: unos 6,5 GB libres (pesos `model.tqb` de 6.403.411.968 bytes mas tokenizador).
- Telefono con GPU Adreno y soporte OpenCL; no se garantiza en otras GPU moviles.
- Recompilacion: Linux x86-64 o macOS arm64 con git, curl, python3 (venv), unzip, NDK r27d y ~20 GB de disco libre; el build tarda unos 8 minutos.
- Despliegue: `fetch.sh` y `deploy.sh` via adb, mas `run.sh` con flags `--prompt-file`, `--max-new-tokens`, `--out` y `--metrics`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: usa un runtime propio.
- No cabe en GPU de consumo de escritorio en este formato; el destino es GPU movil Adreno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-OpenCL (este) | 27B ternario | no disponible | Apache 2.0 | GPU Adreno 840 via OpenCL |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B ternario | no disponible | Apache 2.0 | GGUF, llama.cpp |
| Modelos densos de 27B en fp16 | 27B | variable | variable | GPU de escritorio o servidor |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada mas alla del modelo base del que deriva.

## Limitaciones y advertencias

- Es un port de hardware, no un modelo nuevo: la calidad de generacion depende integramente del modelo base de Prism ML.
- Solo se ha verificado en un Samsung Galaxy S26+; el comportamiento en otros dispositivos Adreno no esta garantizado.
- Requiere ~7 GB de memoria y ~6,5 GB de almacenamiento, lo que excluye a la mayoria de telefonos de gama media.
- El formato de pesos (`model.tqb`) es propietario de nnopt y no es interoperable con llama.cpp ni con otras herramientas estandar.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion del modelo base en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse el NOTICE y la atribucion a Prism ML y nnopt.
- El rendimiento es bajo en terminos absolutos (7,16 tok/s de decode): adecuado para demostraciones y uso interactivo ligero, no para cargas de produccion de alto throughput.
- La ventana de contexto no esta documentada, lo que limita la planificacion de casos de uso con prompts largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL
- Carpeta del port: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL/tree/main/sm8850-gpu-q2_0
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Pesos originales Q2_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/resolve/28a7093cc25bc151cc2b284c5570f12ce343fdcf/Ternary-Bonsai-2.5-27B-Q2_0.gguf
- Plataforma nnopt: https://nnopt.dev
