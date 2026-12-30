# Xylolabs/Qwen3-1.7B-QC

## Resumen

Qwen3-1.7B-QC es una distribucion cuantizada de Qwen/Qwen3-1.7B empaquetada como context binaries de QNN para la NPU Hexagon de Qualcomm, publicada por Xylolabs. No es un modelo entrenado desde cero: el autor toma los pesos originales del checkpoint `70d244cc86cc` de Qwen3-1.7B y los compila a un formato ejecutable por el backend ONNX Runtime QNN, de modo que la inferencia se realiza en la NPU (Hexagon HTP v68) en lugar de la CPU o la GPU.

El artefacto relevante es un decoder GQA de 28 capas en precision W4A16 con cache KV en UINT8 y una longitud de contexto fijada en 1024 tokens. El autor reporta 79 aciertos sobre 92 preguntas de prueba frente a 82 del modelo original, lo que da una medida concreta de la perdida de calidad introducida por la cuantizacion y el recorte de contexto.

Su interes practico es la ejecucion local en hardware de borde de Qualcomm: el binario de 781,5 MB (con `AR=64`) o 1,09 GB (con `AR=1`) se ejecuta en una placa QCS6490 DragonWing con un consumo de memoria RSS de 207 MB y una temperatura de 50,4 grados centigrados, rendimientos difiles de alcanzar con las alternativas en CPU para un modelo de 1,7 mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autoregresivo con GQA, 28 capas; base Qwen3-1.7B compilada a QNN context binaries |
| Parametros totales | 1,7 mil millones (heredados de Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos de 4 bits, activaciones de 16 bits) con cache KV en UINT8 |
| Idiomas soportados | Ingles, chino, coreano y japones (en los metadatos de Hugging Face); la model card solo lista en, zh y ko |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries para ONNX Runtime QNN (`onnxruntime-qnn`); binarios de 1,09 GB (`AR=1`) y 781,5 MB (`AR=64`) |
| Tamano del repositorio | 2,5 GB |
| Libreria y backend | `onnxruntime`, backend `qnn`, orientado a la NPU Hexagon (HTP v68) |

## Arquitectura y entrenamiento

Se trata de un decoder de 28 capas con atencion de consulta agrupada (GQA), derivado integramente de Qwen/Qwen3-1.7B en la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. Xylolabs no entrena ni afina el modelo: su aportacion es la conversion del checkpoint a context binaries de QNN ejecutables sobre la NPU Hexagon, junto con el runner `run_qnn_llm.py` que gestiona la carga de pesos y las llamadas al backend.

La cuantizacion aplicada es W4A16 para los pesos de las matrices y UINT8 para la cache de claves y valores, con un limite de contexto de 1024 tokens. No se documenta en la model card el metodo de calibracion, el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; todos esos datos corresponden al modelo base Qwen3-1.7B, que esta documentado aparte en su propia model card.

La model card menciona un proceso de calibracion en la frase sobre los datos de validacion: cuatro de 96 preguntas se excluyeron porque su contenido aparecia en los prompts de calibracion. Ese es el unico detalle metodologico disponible. El changelog del 29 de diciembre de 2026 indica que se sustituyo `run_qnn_llm.py`: ahora, si la NPU rechaza un archivo de pesos, el runner termina con error en lugar de colgar la placa, e informa de los archivos que omite. Los pesos no cambiaron.

## Capacidades

- Generacion de texto autoregresiva en la NPU Hexagon mediante ONNX Runtime QNN.
- Procesamiento multilingue en ingles, chino, coreano y japones.
- Razonamiento y generacion de codigo heredados de Qwen3-1.7B, sujetos al recorte de contexto de 1024 tokens.
- Ejecucion en el backend de ONNX Runtime QNN sobre la NPU, con dos modos de atencion agrupada (`AR=1` y `AR=64`) segun el perfil de memoria.
- Distintos tamaños de binario segun el modo de atencion, lo que permite elegir entre menor huella (781,5 MB) y mayor capacidad de procesamiento en batch.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, modo thinking con etiquetas think, vision, audio ni entrega de salidas estructuradas.

## Casos de uso

- Asistente conversacional en el dispositivo: con 1024 tokens de contexto se pueden mantener interacciones de varias vueltas en una placa QCS6490 o hardware industrial equivalente, sin enviar datos a la nube, porque el modelo corre integramente en la NPU local.
- Procesamiento de texto en el borde en entornos sin conectividad: generacion de resumenes cortos, clasificacion o redaccion asistida sobre documentos breves, aprovechando que el modelo solo consume 207 MB de RSS y se ejecuta a 50,4 grados centigrados.
- Prototipado de modelos en hardware Snapdragon o Dragonwing: utilidad como banco de pruebas de ONNX Runtime QNN antes de pasar a modelos mayores, con el repositorio `XylolabsInc/npu-benchmarks` como referencia de medida.
- Evaluacion de cuantizacion: el dato de 79 aciertos sobre 92 frente a 82 del original permite cuantificar la degradacion introducida por W4A16 y el limite de 1024 tokens en una tarea concreta de validacion.
- Agentes de codificacion que asisten en la puesta en marcha del despliegue: la model card esta disenada para que un agente de codigo ejecute e instale la pila (`onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`) y arranque el runner.
- Integracion en dispositivos embebidos con hitos de latencia y memoria estrictos: los valores de `pp128` de 190,69 tokens por segundo y `tg32` de 6,73 tokens por segundo permiten dimensionar aplicaciones de lectura o etiquetado por lotes.
- Pruebas de portabilidad multilingue (en, zh, ko, ja) en un entorno de baja memoria, a condicion de que las entradas y salidas quepan en la ventana de 1024 tokens.

## Benchmarks y rendimiento

Resultados medidos por el autor en una placa QCS6490 DragonWing con Hexagon HTP v68, modo `burst` y `ctx_len=1024`:

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temperatura |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1,09 GB / 781,5 MB | 190,69 | 6,73 | 207 MB / 50,4 grados centigrados |

Precision de la cuantizacion frente al modelo base, en la tarea de validacion del autor:

| Modelo | Aciertos | Preguntas evaluadas |
|---|---|---|
| Qwen3-1.7B (original) | 82 | 92 |
| Qwen3-1.7B-QC | 79 | 92 |

El autor indica que 4 de 96 preguntas del conjunto se excluyeron porque su contenido aparece en los prompts de calibracion. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm, en concreto HTP v68 segun las medidas del autor (placa QCS6490 DragonWing). El modelo no esta pensado para GPU de escritorio ni para CPU generica; el backend `onnxruntime-qnn` asume el runtime QNN de Qualcomm.
- VRAM o memoria: los binarios ocupan 1,09 GB (`AR=1`) o 781,5 MB (`AR=64`) en disco y, al cargarse en la NPU, el proceso completo se queda en 207 MB de RSS segun la medida del autor.
- GPUs recomendadas: no aplica; no hay GPU NVIDIA soportada en esta distribucion. Dispositivos compatibles: SoCs de Qualcomm con Hexagon HTP v68, como la serie QCS6490 y la plataforma DragonWing.
- Cabida en GPU de consumo: no aplica. La huella es compatible con placas embebidas de Qualcomm, no con el ecosistema CUDA.
- Opciones de despliegue: ONNX Runtime con paquete `onnxruntime-qnn`, mas `fastrpc` (el autor menciona la version 1.0.7 en la placa y recomienda `sudo apt install fastrpc-dev`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`; la descarga se hace con `hf download Xylolabs/Qwen3-1.7B-QC --local-dir qwen3-1.7b-qc`.
- Latencia y throughput estimados: 190,69 tokens por segundo en prefill (`pp128`) y 6,73 tokens por segundo en generacion (`tg32`) sobre QCS6490 en modo `burst`.
- Advertencia de ejecucion: la version antigua de `run_qnn_llm.py` podia colgar la placa si la NPU rechazaba un archivo de pesos; conviene usar la version posterior al 29 de diciembre de 2026.

## Comparativa con modelos similares

| Aspecto | Qwen3-1.7B-QC | Qwen/Qwen3-1.7B (original) | Alternativas GGUF de Qwen3-1.7B | Otros builds QNN para Hexagon |
|---|---|---|---|---|
| Parametros | 1,7 mil millones | 1,7 mil millones | 1,7 mil millones | no disponible |
| Contexto | 1024 tokens (fijo) | El definido en la model card original | Segun la implementacion del runner | no disponible |
| Cuantizacion | W4A16 + UINT8 KV, compilado a QNN | FP16/BF16 | Q4_0, Q4_K_M, Q5_K_M, Q8_0 u otros | no disponible |
| Backend de ejecucion | NPU Hexagon via ONNX Runtime QNN | GPU o CPU con transformers | CPU o GPU con llama.cpp | NPU Hexagon via ONNX Runtime QNN |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 | no disponible |
| Rendimiento medido | 190,69 tok/s prefill y 6,73 tok/s generacion en QCS6490 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de la misma categoria mas alla del propio modelo base y de las variantes GGUF genericas, cuyo rendimiento no esta cuantificado aqui.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: 79 aciertos sobre 92 frente a 82 del Qwen3-1.7B original.
- La ventana de contexto esta limitada a 1024 tokens, muy por debajo del contexto nativo de Qwen3-1.7B, lo que restringe tareas de documentos largos o conversaciones extensas.
- El backend es exclusivo de hardware Qualcomm con Hexagon HTP v68 en las pruebas realizadas; no hay garantia de funcionamiento en otros SoCs, y no esta soportado en GPU CUDA.
- La model card no documenta sesgos, riesgo de alucinacion ni calidad por idioma; solo se confirma listado multilingue (en, zh, ko, ja) sin evaluacion reportada por idioma.
- La licencia Apache-2.0 proviene de Qwen/Qwen3-1.7B; el autor remite al archivo NOTICE del repositorio para la atribucion. Es un proyecto comunitario independiente, sin afiliacion ni respaldo de Qualcomm Incorporated.
- Las marcas Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Conviene ejecutar la version actualizada de `run_qnn_llm.py` (posterior al 29 de diciembre de 2026): las versiones anteriores podian bloquear la placa ante un error de la NPU.
- El proyecto tiene 433 descargas y 0 likes en el momento de la consulta; carece de validacion independiente y de resultados de benchmarks publicados fuera del propio autor.
- La model card es escasa en detalles de calibracion y del conjunto de validacion, por lo que el dato de 79 sobre 92 no es reproducible sin acceso al conjunto y a los prompts de calibracion.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-qc/
- Repositorio de benchmarks en NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de la herramienta: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg (activo de marca referenciado en la model card)
- Documento de benchmarks completo: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
