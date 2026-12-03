# nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL

## Resumen

Ternary-Bonsai-2.5-27B-OpenCL es un port optimizado del modelo Ternary-Bonsai-2.5-27B de Prism ML para ejecutarse en la GPU Adreno 840 del Samsung Galaxy S26+ mediante OpenCL. Lo desarrolla nnopt-dev, una plataforma cuyos agentes de IA portan y optimizan modelos para hardware concreto, y se publica bajo licencia Apache 2.0. El modelo base emplea pesos ternarios (Q2_0) en una arquitectura transformer de 27.000 millones de parametros, y este port los repaqueta de forma sin perdidas a base-3 (1.875 bits por peso) para su ejecucion en el dispositivo.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de 27B en un telefono de consumo: el paquete de pesos ocupa 6,4 GB y el modelo cabe en unos 7 GB de memoria disponible, con una velocidad de decodificacion de 7,16 tokens por segundo y un tiempo hasta el primer token de 4,35 segundos. No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue verificado sobre hardware real.

El runtime es un host en C++ personalizado con kernels OpenCL C, sin motores intermedios como llama.cpp o vLLM. La verificacion se realizo contra el codigo de referencia del modelo base con entradas ocultas, alcanzando un 99,8 % de coincidencia en la prediccion del siguiente token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ternary-Bonsai-2.5-27B), runtime propio en C++ + OpenCL C |
| Parametros totales | 27.000 millones (27B, segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ternarios Q2_0 repaquetados sin perdidas a base-3 (1.875 bpw); activaciones Q8_0 con productos escalares int8; acumulacion fp32; KV en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.tqb` (formato propietario base-3) y `tokenizer.tkb`; el modelo base se distribuye en GGUF (Q2_0) |

## Arquitectura y entrenamiento

El modelo base es Ternary-Bonsai-2.5-27B de Prism ML, un transformer de 27.000 millones de parametros con pesos ternarios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del port no los detalla.

La innovacion tecnica de este repositorio es el port en si: nnopt reempaqueta los pesos Q2_0 originales del GGUF a un formato base-3 de 1.875 bits por peso, de forma determinista y sin perdidas (la reejecucion de `src/convert.py` sobre los pesos fijados produce archivos byte a byte identicos). El runtime implementa productos escalares int8 con activaciones Q8_0, acumulacion en fp32 y KV en fp16, replicando el comportamiento del backend CPU de llama.cpp pero ejecutandose sobre kernels OpenCL en la GPU Adreno 840. El build se realiza con NDK r27d y numpy, y tarda unos 8 minutos.

## Capacidades

- Generacion de texto a texto: la unica modalidad declarada es text -> text.
- Razonamiento y generacion de lenguaje natural, heredados del modelo base de 27B.
- Ejecucion en dispositivo (on-device) sin conexion a servidores externos.
- Inferencia por lotes de tokens con prefill a 17,7 tokens/s y decodificacion a 7,16 tokens/s.
- Salida estructurada en JSON con metricas de ejecucion (`--out` y `--metrics`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de texto en el propio telefono: el modelo se ejecuta integramente en la GPU Adreno 840, por lo que permite generar respuestas sin enviar datos a la nube, util en escenarios de privacidad.
- Prototipado de modelos de 27B en hardware movil: sirve para validar el comportamiento de un modelo grande en un dispositivo real antes de invertir en infraestructura de servidor.
- Investigacion en cuantizacion ternaria: el port es un banco de pruebas reproducible para estudiar la calidad de pesos base-3 frente a los Q2_0 originales, con verificacion de coincidencia del 99,8 %.
- Demostraciones offline: con 6,4 GB de pesos y carga en 6,57 s, es adecuado para apps que deban funcionar sin conectividad.
- Evaluacion de runtimes OpenCL: los kernels y el host en C++ pueden reutilizarse como referencia para portar otros modelos GGUF a GPUs Adreno.
- Generacion de texto por lotes en movilidad: con 96 tokens de salida por invocacion y metricas JSON, encaja en pipelines de evaluacion automatizada sobre el telefono.

## Benchmarks y rendimiento

Resultados verificados por nnopt sobre un Samsung Galaxy S26+ real (Snapdragon 8 Elite Gen 5, Adreno 840, Android 16):

| Metrica | Valor |
|---|---|
| Coincidencia en siguiente token | 99,8 % (umbral minimo 98,0 %) |
| Verificacion completa | superada |
| Prefill | 17,7 tokens/s |
| Decodificacion | 7,16 tokens/s |
| Tiempo hasta el primer token | 4,35 s |
| Tiempo de carga | 6,57 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Dispositivo verificado: Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850) y GPU Adreno 840, Android 16.
- Memoria: aproximadamente 7 GB disponibles en el dispositivo.
- Almacenamiento: unos 6,5 GB libres para los pesos empaquetados.
- Pesos: `model.tqb` de 6.403.411.968 bytes y `tokenizer.tkb` de 7.957.600 bytes.
- Recompilacion: Linux x86-64 o macOS arm64 con git, curl, python3 (venv), unzip y unos 20 GB de disco libre; NDK r27d.
- Despliegue: mediante `adb` con los scripts `fetch.sh`, `deploy.sh` y `run.sh` del repositorio.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere el runtime OpenCL incluido.
- No cabe en GPU de consumo de escritorio en este formato; esta pensado exclusivamente para GPU Adreno movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-OpenCL (este) | 27B | no disponible | `.tqb` base-3 + OpenCL | Apache 2.0 | Hugging Face, verificado en Galaxy S26+ |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B | no disponible | GGUF Q2_0 | Apache 2.0 | Hugging Face |
| Otros modelos ternarios de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo funciona en GPUs Adreno con OpenCL y unos 7 GB de memoria; no es portable a otras plataformas sin recompilar.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de atribucion a Prism ML y a nnopt segun LICENSE y NOTICE.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma del modelo base; deben evaluarse con el modelo original.
- El port no incluye mecanismos de seguridad, filtrado ni moderacion de contenido.
- La cuantizacion ternaria puede degradar la calidad frente al modelo en precision completa; la verificacion del 99,8 % solo mide coincidencia con el codigo de referencia, no calidad semantica.
- El rendimiento medido (7,16 tokens/s) es bajo para aplicaciones interactivas exigentes.
- La informacion sobre el modelo base (tokens de entrenamiento, dataset, contexto) no esta disponible en esta ficha.

## Enlaces

- Repositorio del port: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL
- Carpeta de pesos verificados: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL/tree/main/sm8850-gpu-q2_0
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Pesos originales Q2_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/resolve/28a7093cc25bc151cc2b284c5570f12ce343fdcf/Ternary-Bonsai-2.5-27B-Q2_0.gguf
- Plataforma nnopt: https://nnopt.dev
