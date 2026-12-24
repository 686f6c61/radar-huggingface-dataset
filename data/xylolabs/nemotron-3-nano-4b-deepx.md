# Xylolabs/Nemotron-3-Nano-4B-DEEPX

## Resumen

Nemotron-3-Nano-4B-DEEPX es una exportación del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 de NVIDIA, empaquetada como grafos DXNN para la NPU DEEPX DX-M1. La publica el usuario Xylolabs y se distribuye con la librería dxrt, orientada a ejecutar inferencia en hardware de borde en lugar de en GPU. Es un proyecto comunitario independiente, sin afiliación con DEEPX ni con NVIDIA.

El modelo base es un transformer híbrido de tipo Nemotron 3 Nano con capas Mamba-2, de 4.000 millones de parámetros en precisión BF16. La adaptación del autor cuantiza a 8 bits mediante GPTQ todas las proyecciones y la cabeza de vocabulario, que se ejecutan en la NPU; el host (CPU) ejecuta el escaneo Mamba-2, la atención, las normalizaciones y las columnas de activación más grandes de las proyecciones down y out.

Su relevancia radica en demostrar inferencia de un LLM de 4B en una tarjeta M.2 NPU de bajo consumo con 3,36 GiB de memoria en tarjeta, alcanzando 9,2 tokens/s en decodificación y manteniendo una fidelidad alta frente al modelo BF16 (KL de 0,0030 en WikiText-2 y 96,8 % de coincidencia top-1). Existe además una variante `t6/` con mayor uso de 6 y 4 bits que decodifica un 13 % más rápido a costa de triplicar o cuadruplicar la divergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Mamba-2 y atención (modelo base NVIDIA Nemotron 3 Nano) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 2048 tokens en los ejemplos de ejecución publicados (el modelo base puede soportar más, no confirmado en esta ficha) |
| Tipos de cuantizacion | GPTQ de 8 bits en proyecciones y cabeza de vocabulario; variante `t6/` con mayoría de proyecciones a 6 bits y 14 a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | Grafos DXNN (`graphs/`), pack de inferencia (`pack/`), tokenizer JSON y columnas BF16 en host (`--outliers`, 2,35 GB) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-4B-BF16 emplea una arquitectura híbrida que combina capas Mamba-2 (modelo de estado espacial) con capas de atención, lo que reduce el coste de inferencia secuencial respecto a un transformer puro. No se dispone en la información proporcionada de los detalles del entrenamiento del modelo base: número de tokens, composición del dataset, ni si se aplicaron RLHF o DPO.

La contribución de esta exportación es el pipeline de cuantización y empaquetado. Todas las proyecciones lineales y la cabeza de vocabulario se cuantizan con GPTQ a 8 bits y se ejecutan íntegramente en la NPU DX-M1; las operaciones no lineales (escaneo Mamba-2, atención, normalizaciones) y las ocho columnas de activación más grandes de las proyecciones down y out se ejecutan en el host. Los grafos de prompt (16 y 128 filas) reutilizan los pesos de los grafos de decodificación en tarjeta, de modo que un prompt de 128 tokens tarda 2,3 s en lugar de 12,7 s procesándolo token a token. La variante `t6/` añade un esquema de cuantización mixto con mayor proporción de 6 y 4 bits.

## Capacidades

- Generación de texto en modo autoregresivo con decodificación voraz (greedy) en los benchmarks publicados.
- Modo de razonamiento con etiquetas think: el informe de benchmarks evalúa 7 respuestas con razonamiento además de 33 respuestas simples, con resultados idénticos al BF16.
- Ejecución en NPU de borde DX-M1 con soporte de prefill por grafos (16 y 128 filas) para reducir el tiempo al primer token.
- Capacidad multilingüe: no disponible (los idiomas del modelo no están documentados en la información proporcionada).
- Tool calling, function calling y uso agéntico: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en dispositivos de borde: ejecutar un LLM de 4B en una tarjeta M.2 NPU DX-M1 con 3,36 GiB de memoria en tarjeta, sin GPU dedicada, para asistentes integrados en equipos de consumo o industria.
- Prototipado de IA en el borde con consumo reducido: el perfil de 9,2-10,5 tokens/s es suficiente para generación de respuestas cortas o completado de texto en aplicaciones empotradas.
- Evaluación de cuantización y fidelidad: el paquete publica métricas KL y de coincidencia top-1 frente al BF16 sobre WikiText-2 y conversaciones de chat, útil para comparar decisiones de cuantización (build principal frente a `t6/`).
- Experimentación académica sobre arquitecturas híbridas Mamba-2 + atención en hardware no convencional, sirviendo como referencia reproducible de un despliegue completo con driver y runtime abiertos.
- Respuestas conversacionales cortas con el modo de razonamiento activado: el informe indica 7 aciertos sobre 7 preguntas con razonamiento, igual que el modelo BF16, lo que permite usar el modo de pensamiento en el borde.
- Integración en plataformas Linux empotradas mediante la CLI `dx_open_vlm` y el runtime de código abierto, como componente de texto de un agente local de bajo consumo.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con un host Ryzen 5 9600X y `dxm1-open 3.2.2`, sobre un prompt de WikiText-2 y 128 tokens de salida en greedy, media de 5 ejecuciones a 70 °C o menos. KL y top-1 frente al modelo BF16 sobre 6 ventanas de WikiText-2 y 12 respuestas de chat.

| Metrica | Main build | `t6/` |
|---|---:|---:|
| Decodificacion | 9.2 tokens/s (109.2 ms) | 10.5 tokens/s (95.0 ms) |
| Tiempo al primer token, prompt de 128 / 512 tokens | 2.27 / 9.46 s | 2.23 / 9.38 s |
| WikiText-2 KL / top-1 | 0.0030 / 96.8% | 0.0089 / 95.4% |
| Chat KL / top-1 | 0.0021 / 98.7% | 0.0082 / 96.6% |
| Respuestas, 33 sin y 7 con razonamiento (BF16: 29, 7) | 29, 7 | 29, 7 |
| Memoria en tarjeta, con grafos de prompt | 3.36 GiB, 8-bit | 2.53 GiB, mayoritariamente 6-bit |

La build principal es la precisa: la variante `t6/` decodifica un 13 % más rápido pero triplica o cuadruplica la KL, logrando las mismas respuestas. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4); la memoria en tarjeta es de 3,36 GiB en la build principal y 2,53 GiB en `t6/`.
- Memoria en host: 2,35 GB de columnas BF16 mapeadas con `--outliers` para las proyecciones down y out.
- CPU host: Ryzen 5 9600X en las mediciones; se recomienda una CPU con al menos 6 hilos (`--threads 6`).
- Requiere Linux, el driver `dxm1-open` y Python con `pip install 'tokenizers<1'`.
- No se especifica compatibilidad con GPU NVIDIA/AMD ni con CUDA; la ejecución se reparte entre NPU y host CPU.
- Latencia y throughput: 9,2 tokens/s en decodificación (109,2 ms por token) en la build principal; 10,5 tokens/s (95,0 ms) en `t6/`; primer token en 2,27 s con prompt de 128 tokens.
- Opciones de despliegue: runtime `dx-open-runtime` compilado con Cargo (CLI `dx_open_vlm`); no hay soporte documentado de vLLM, llama.cpp, Ollama o TGI para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-DEEPX | 4B (base) | 2048 tokens en ejemplos publicados | GPTQ 8 bits / mixta 6-4 bits (`t6/`) | NPU DEEPX DX-M1 + host | NVIDIA Nemotron Open Model License |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible en esta ficha | BF16 sin cuantizar | GPU convencional (CUDA) | NVIDIA Nemotron Open Model License |
| Otras alternativas de 4B en el borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de terceros para comparar directamente contra este modelo en el mismo hardware o tarea.

## Limitaciones y advertencias

- La longitud de contexto documentada en los ejemplos de ejecución es de 2048 tokens; el modelo base puede soportar más, pero no está confirmado aquí.
- Los benchmarks publicados se limitan a KL, coincidencia top-1 y conteos de respuestas correctas en 40 preguntas; no sustituyen a evaluaciones estándar de razonamiento o código.
- La build `t6/` tiene una fidelidad notablemente menor (KL 3-4 veces mayor); para aplicaciones sensibles conviene usar la build principal.
- La ejecución divide el trabajo entre NPU y CPU, lo que implica dependencia del host para el escaneo Mamba-2, la atención y las proyecciones con outliers; el rendimiento puede variar con la CPU.
- La cuantización GPTQ a 8 bits puede degradar ligeramente la calidad frente al BF16; los datos medidos muestran 29/33 respuestas simples y 7/7 con razonamiento, iguales al BF16, pero no se documenta un análisis exhaustivo.
- La licencia es la NVIDIA Nemotron Open Model License, no una licencia de código abierto estándar; es imprescindible revisar los términos de uso comercial en el fichero LICENSE y NOTICE antes de producción.
- El software (driver `dxm1-open` y runtime `dx-open-runtime`) está vinculado a hardware DX-M1; no hay portabilidad documentada a otras plataformas.
- Proyecto comunitario independiente: no cuenta con respaldo ni soporte de DEEPX Co., Ltd. ni de NVIDIA Corporation.
- Riesgo de alucinación inherente a un modelo de 4B; no se han documentado evaluaciones de seguridad, sesgos ni robustez frente a prompt injection.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-DEEPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE y NOTICE dentro del repositorio del modelo
