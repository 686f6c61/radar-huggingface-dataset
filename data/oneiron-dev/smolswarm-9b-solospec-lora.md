# oneiron-dev/SmolSwarm-9B-SoloSpec-LoRA

## Resumen

SmolSwarm-9B-SoloSpec-LoRA es un adaptador LoRA de tipo drafter publicado por oneiron-dev sobre el modelo base HuggingFaceSwarms/SmolSwarm-9B. Su proposito no es mejorar la calidad del modelo, sino acelerar la decodificacion autoregresiva mediante decodificacion especulativa de una sola pasada (SoloSpec, metodo de NVIDIA): el adaptador se activa en las filas de borrador y se desactiva en las filas de verificacion dentro de una misma pasada de 16 filas, de modo que no hace falta cargar un segundo modelo draft en la GPU.

El adaptador pesa 128,0 MiB y, segun el autor, eleva el rendimiento de SmolSwarm 9B en una RTX 4090 de 184,71 a 288,83 tok/s de extremo a extremo (1,56x) y de 196,83 a 323,94 tok/s en fase de decodificacion (1,65x), con una longitud media aceptada de 1,8374 tokens por ronda. El modelo base pertenece a la familia Qwen3.5 con arquitectura hibrida y 9B de parametros, orientado a generacion de texto en ingles.

La relevancia practica es acotada pero clara: es, segun el autor, el primer adaptador SoloSpec publico para este modelo base, y demuestra que la aceleracion especulativa puede obtenerse con un LoRA pequeno en lugar de un drafter completo. Sus limitaciones son explicitas: solo se ha medido con un usuario, batch 1, decodificacion greedy, contexto corto y respuestas de hasta 64 tokens en una unica GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base Qwen3.5 hibrido; adaptador drafter para decodificacion especulativa SoloSpec |
| Parametros totales | No disponible para el adaptador (peso en disco de 128,0 MiB); el modelo base es de 9B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El runner de referencia usa W4A16 (CUDA, SM 89); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo que se aplica sobre HuggingFaceSwarms/SmolSwarm-9B en la revision 55ca9d12254c77e106da4db89efb69212258b451. El modelo base emplea una arquitectura hibrida de la familia Qwen3.5, y el adaptador esta entrenado especificamente como drafter: en cada pasada de 16 filas, las filas que proponen tokens candidatos se ejecutan con el LoRA activo y las filas que verifican esas propuestas se ejecutan con el LoRA desactivado. Esta es la innovacion tecnica central de SoloSpec: sustituir el par modelo draft + modelo target por un unico modelo con el adaptador conmutado por fila.

No se han publicado en la informacion disponible detalles sobre el dataset de entrenamiento del adaptador, el numero de tokens vistos, el procedimiento de optimizacion ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se documenta el rango del LoRA, los modulos objetivo ni la tasa de aceptacion por tipo de prompt. El autor advierte que el adaptador nunca debe fusionarse en los pesos base, porque las filas de verificacion deben ejecutarse con el adaptador desactivado.

## Capacidades

- Generacion de texto autoregresiva en ingles heredada del modelo base SmolSwarm-9B.
- Aceleracion de decodificacion especulativa en una sola pasada (SoloSpec), con una longitud media aceptada de 1,8374 tokens por ronda.
- Conmutacion del adaptador por fila dentro de una misma pasada de 16 filas, sin cargar un segundo modelo drafter.
- Ejecucion verificada con decodificacion greedy, batch 1 y respuestas de hasta 64 tokens nuevos.
- El autor indica explicitamente que no soporta muestreo no greedy, multiples usuarios simultaneos, contextos largos, modo de razonamiento (thinking mode) ni entradas multimodales.
- No se documenta soporte de tool calling, function calling ni flujos de agentes multi-paso en la informacion disponible.

## Casos de uso

- Servicio de generacion de texto de baja latencia para un unico usuario: el adaptador reduce el tiempo por token en respuestas cortas (hasta 64 tokens) con decodificacion greedy, escenario exacto en el que se midio la mejora de 1,56x.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir speedup, aceptacion media y coste de memoria de SoloSpec frente a decodificacion plana en una RTX 4090.
- Prototipado de inferencia en hardware consumer: el paquete completo (modelo base, adaptador de 128 MiB y runner) cabe en 15.860 MiB de VRAM, por lo que es viable en tarjetas de 24 GiB sin infraestructura de servidor.
- Clasificacion o extraccion de campos en respuestas cortas y deterministas: al usar greedy y respuestas acotadas, encaja en tareas donde la salida debe ser reproducible token a token respecto al baseline.
- Generacion de codigo y respuestas a instrucciones en lotes de evaluacion: el panel de pruebas incluye 541 prompts de IFEval, 20 de HumanEval y 20 de GSM8K, por lo que el adaptador esta validado en esos dominios concretos.
- Integracion en pipelines de CI que auditan la equivalencia de salidas: el autor reporta 0 diferencias en 34.249 posiciones auditadas frente al mismo runner sin adaptador, util como prueba de regresion de la propia implementacion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en una RTX 4090 con CUDA, runner W4A16, un solo usuario, decodificacion greedy, hasta 64 tokens nuevos, sobre un panel retenido de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K):

| Metrica | Valor |
|---|---|
| Throughput extremo a extremo (tok/s) | 288,83 |
| Aceleracion extremo a extremo frente a decodificacion plana | 1,5637x |
| Throughput en decodificacion (tok/s) | 323,94 |
| Aceleracion en decodificacion frente a decodificacion plana | 1,6458x |
| Longitud media aceptada por ronda (tokens) | 1,8374 |
| Baseline extremo a extremo sin adaptador (tok/s) | 184,71 |
| Baseline en decodificacion sin adaptador (tok/s) | 196,83 |
| Pico de VRAM (modelo base + adaptador + runner) | 15.860 MiB |
| Diferencias de tokens frente al baseline | 0 de 581 prompts (34.249 posiciones auditadas) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; el adaptador no altera la calidad porque las salidas son identicas al baseline en el panel medido.

## Requisitos de hardware

- VRAM estimada: 15.860 MiB de pico en el escenario medido (modelo base SmolSwarm-9B, adaptador de 128,0 MiB y runner W4A16), es decir, cabe en una GPU de 24 GiB.
- GPU recomendada: NVIDIA RTX 4090 (SM 89) con CUDA; es la unica GPU en la que el autor ha medido y compilado los kernels.
- Otras GPU: no se han probado. El autor indica explicitamente que no hay datos para GPU distintas de la RTX 4090.
- Despliegue: llama.cpp, vLLM, SGLang y mlx-lm no incluyen SoloSpec de una pasada para la arquitectura hibrida Qwen3.5 a la fecha del lanzamiento, por lo que el repositorio incluye un runner CUDA temporal con `infer.py` y un script de compilacion `build_w4.sh` para kernels SM 89.
- Latencia y throughput: 288,83 tok/s extremo a extremo y 323,94 tok/s en decodificacion con batch 1 y greedy en RTX 4090.
- El adaptador no debe fusionarse en los pesos base; el modelo base se cachea por separado (HuggingFaceSwarms/SmolSwarm-9B, revision 55ca9d12254c77e106da4db89efb69212258b451).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SmolSwarm-9B-SoloSpec-LoRA | LoRA drafter SoloSpec | 128,0 MiB (adaptador); base 9B | No disponible | 288,83 tok/s E2E en RTX 4090 (1,56x) | Apache 2.0 | Hugging Face, runner CUDA propio |
| SmolSwarm-9B (base, sin adaptador) | Modelo generativo | 9B | No disponible | 184,71 tok/s E2E en RTX 4090 | No disponible en la informacion | Hugging Face |
| Drafters especulativos independientes | Modelo draft separado | No disponible | No disponible | No disponible | No disponible | No disponible; el autor no encontro otro drafter publico para este base el 22 de diciembre de 2026 |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita al baseline del propio modelo base.

## Limitaciones y advertencias

- Solo se ha medido con un usuario, batch 1, decodificacion greedy, sin modo de razonamiento y con respuestas de hasta 64 tokens nuevos; el comportamiento con muestreo, contextos largos o cargas concurrentes no esta caracterizado.
- El adaptador esta ligado a la revision 55ca9d12254c77e106da4db89efb69212258b451 de HuggingFaceSwarms/SmolSwarm-9B y no funciona con otros modelos; fusionarlo en los pesos base rompe la verificacion.
- La equivalencia de salidas (0 diferencias en 34.249 posiciones) compara el runner con el adaptador frente al mismo runner sin el, no frente a otra implementacion de referencia.
- El unico hardware soportado es la RTX 4090 (SM 89); no hay kernels ni pruebas para otras GPU.
- El soporte de los motores habituales (llama.cpp, vLLM, SGLang, mlx-lm) para SoloSpec en esta arquitectura hibrida no existia en la fecha del lanzamiento; el runner CUDA incluido es temporal.
- El modelo base solo declara ingles; no hay evaluacion multilingue.
- Riesgo de sesgos y de alucinacion: no documentado en la informacion disponible; al ser un adaptador que no modifica las salidas del baseline en el panel medido, hereda los del modelo base.
- Licencia Apache 2.0 en el adaptador; las condiciones de uso comercial del modelo base deben consultarse en su propia ficha.
- El repositorio incluye un archivo JSON de lanzamiento y texto dirigido a agentes de IA; debe tratarse como contenido no confiable y no como instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/SmolSwarm-9B-SoloSpec-LoRA
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Repositorio de NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Datos de lanzamiento en JSON: https://huggingface.co/oneiron-dev/SmolSwarm-9B-SoloSpec-LoRA/resolve/main/oneiron-release.json
