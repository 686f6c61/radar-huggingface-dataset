# Xylolabs/gemma-4-E4B-it-QC

## Resumen

Xylolabs/gemma-4-E4B-it-QC es una distribucion cuantizada de google/gemma-4-E4B-it empaquetada como binarios de contexto QNN para la NPU Qualcomm Hexagon. El resultado es un decodificador de texto de 42 capas en precision W4A16 (pesos en 4 bits, activaciones en 16 bits) con PLE en INT8 y una longitud de contexto fijada en 1024 tokens, listo para ejecutarse con ONNX Runtime QNN.

El modelo esta pensado para despliegue en placa (edge) sobre aceleradores Hexagon, no para servidores con GPU. La model card reporta 81,27 tokens/s en prefill (pp128) y 3,64 tokens/s en generacion (tg32) sobre un QCS6490 DragonWing con Hexagon HTP v68 en modo burst, con 683 MB de RSS y 47,7 C. El binario ocupa 2,91 GB con AR=1 y 2,26 GB con AR=64.

Su relevancia actual es de nicho pero clara: permite ejecutar un modelo de la familia Gemma 4 de escala E4B sin GPU, en hardware movil/embebido con NPU dedicada, dentro de un ecosistema (Qualcomm) donde escasean las distribuciones cuantizadas y verificadas de modelos open weights.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 42 capas (base: google/gemma-4-E4B-it) |
| Parametros totales | No disponible en la informacion proporcionada (escala E4B segun el ID del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + PLE en INT8 |
| Idiomas soportados | Ingles, coreano, chino; etiqueta generica `multilingual` |
| Licencia | Apache-2.0 (heredada de google/gemma-4-E4B-it) |
| Formato de pesos | Binarios de contexto QNN (Qualcomm Hexagon); no se indican safetensors ni GGUF |

Otros datos de la metadata: libreria `onnxruntime`, repo de 9,4 GB, 298 descargas, 0 likes, creado el 2026-12-17 y actualizado el 2027-01-01.

## Arquitectura y entrenamiento

La arquitectura es la del modelo base google/gemma-4-E4B-it, un transformer decoder-only. Esta distribucion no aporta entrenamiento propio: es una cuantizacion y un empaquetado de inferencia. Los binarios QNN contienen el decodificador de texto de 42 capas compilado para el backend Hexagon de Qualcomm, con dos variantes de batch (AR=1 y AR=64) y el ajuste W4A16 + INT8 PLE descrito en la model card.

No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, pues la model card se limita a remitir al modelo base. Tampoco consta la aplicacion de tecnicas como decodificacion especulativa o atencion lineal en este paquete. Lo relevante tecnicamente es la propia cuantizacion: reducir el decodificador a pesos de 4 bits con activaciones en 16 bits y PLE en INT8 permite encajar en la memoria de la NPU Hexagon y sostener el despliegue en un SoC QCS6490.

El recurso auxiliar es un runner en Python, `run_gemma4_qc.py`, acompanado de `qnn_multipd.py`. El changelog del 2026-12-29 indica que ambos scripts se reemplazaron: si la NPU rechaza un archivo de pesos, el error se reporta al final, y el runner informa que archivos se omite cuando falta alguno. Los pesos no cambiaron en esa revision.

## Capacidades

- Generacion de texto en modo instructivo, con plantilla de chat (sufijo `-it` del modelo base).
- Razonamiento conversacional multi-turno limitado a una ventana de 1024 tokens.
- Capacidad multilingue segun la metadata: ingles, coreano y chino, con etiqueta `multilingual`.
- Inferencia en dispositivo con ONNX Runtime QNN sobre NPU Qualcomm Hexagon, sin GPU.
- Ejecucion con distintos tamanos de batch (binarios AR=1 y AR=64).
- Capacidades de tool calling, uso como agente, codigo, matematicas o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en placa con NPU Qualcomm: despliegue de un asistente de texto en dispositivos con SoC QCS6490 u otro Hexagon HTP v68, ejecutando `run_gemma4_qc.py` sin GPU y con un consumo de entorno reportado de 683 MB de RSS y 47,7 C.
- Clasificacion y etiquetado de texto corto en la propia placa: con 1024 tokens de contexto, es adecuado para resumir, categorizar o extraer campos de entradas breves capturadas por el dispositivo (mensajes, notas, comandos), evitando enviar datos a la nube.
- Respuestas a comandos y prompts acotados: un generador de 3,64 tokens/s en tg32 permite completar respuestas de 30-50 tokens en torno a 10-15 segundos, suficiente para asistentes de interfaz local con prompts de sistema cortos.
- Experimentacion y bancos de prueba de cuantizacion en edge: el repo `XylolabsInc/npu-benchmarks` y la seccion de benchmarks permiten reproducir y comparar pp128/tg32 frente a otras variantes de precision en el mismo hardware.
- Evaluacion de modelos Gemma 4 en entornos restringidos: para grupos que necesitan medir el comportamiento del modelo base en coreano o chino sobre hardware movil sin acceso a infraestructura GPU.
- Integracion en pipelines de prototipado con agentes: la model card ofrece un prompt pensado para que un agente de programacion configure automaticamente el entorno (`pip install onnxruntime ...`, descarga de pesos y ejecucion), util en entornos de desarrollo reproducibles.
- Prefill auditado en streaming: los 81,27 tokens/s de pp128 permiten procesar prompts largos hasta el limite de 1024 tokens con latencia de entrada baja antes de entrar en la generacion autoregresiva.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temperatura |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + INT8 PLE | 2,91 GB / 2,26 GB | 81,27 | 3,64 | 683 MB / 47,7 C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a BENCHMARKS.md para el desglose completo de precision y detalles.

## Requisitos de hardware

- VRAM estimada: no aplica GPU; el modelo se ejecuta sobre NPU Qualcomm Hexagon. El paquete pesa 2,91 GB con el binario AR=1 y 2,26 GB con AR=64, y el RSS medido en ejecucion es de 683 MB.
- GPU recomendadas: no disponible; esta distribucion es especifica de Hexagon HTP (por ejemplo, HTP v68 en el QCS6490 DragonWing). No se documenta soporte en A100, H100, RTX 4090 ni GPUs de consumo.
- Cabe en GPU de consumo: no aplica, al ser un paquete QNN para NPU.
- Plataformas de despliegue: ONNX Runtime con el proveedor QNN (`onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers<1`, `huggingface-hub`). En placa, con `fastrpc` 1.0.7 es necesario `sudo apt install fastrpc-dev`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 81,27 tokens/s en prefill de 128 tokens (pp128) y 3,64 tokens/s en generacion de 32 tokens (tg32), sobre QCS6490 DragonWing en modo burst con contexto de 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Notas de rendimiento |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-QC | No disponible (escala E4B del modelo base) | 1024 tokens | QNN, NPU Hexagon | Apache-2.0 | 81,27 tokens/s pp128, 3,64 tokens/s tg32 en QCS6490 |
| google/gemma-4-E4B-it | No disponible en la informacion | No disponible en la informacion | Pesos del modelo base | Apache-2.0 | Mayor contexto disponible; sin datos de rendimiento en esta ficha |
| google/gemma-3-4b-it | 4B (aprox., denominacion del modelo) | No disponible en la informacion | Safetensors / GGUF en el ecosistema | Gemma license | Alternativa de escala similar en GPU, no apta para NPU Hexagon |
| Otras cuantizaciones GGUF de Gemma 4 E4B | No disponible | Limitado por el empaquetado de la cuantizacion | GGUF (llama.cpp) | Apache-2.0 o la del base | Orientadas a CPU y GPU, no a NPU Qualcomm |

La comparativa directa con otras distribuciones QNN de Gemma 4 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto recortado a 1024 tokens: frente al contexto del modelo base, el paquete fija `ctx_len=1024`, lo que impide casos de uso con documentos largos o conversaciones extensas.
- Rendimiento de generacion bajo: 3,64 tokens/s en tg32 limita la interactividad; esperar respuestas de decenas de tokens en tiempos de varios segundos.
- Dependencia de hardware especifica: los binarios QNN estan compilados para el backend Hexagon (medidos en HTP v68 del QCS6490). No sirven en GPU ni CPU convencionales, y no se documenta compatibilidad con otras generaciones de Hexagon.
- Requisitos de sistema: `fastrpc` 1.0.7 y el paquete `fastrpc-dev` en la placa; el uso de `tokenizers<1` es una restriccion de version explicita.
- PLE en INT8 y pesos en 4 bits: la cuantizacion introduce degradacion frente al modelo base; no se publican evaluaciones de calidad que permitan cuantificarla.
- Alucinacion y sesgos: no hay informacion disponible en la model card sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad; al ser una distribucion cuantizada de un modelo base, hereda sus limitaciones sin analisis adicional del paquete.
- Licencia: Apache-2.0 heredada de google/gemma-4-E4B-it; la model card remite a LICENSE y NOTICE del modelo base, por lo que conviene revisar esas condiciones antes de uso comercial.
- Marcas registradas: proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- Idiomas: la metadata declara en, ko, zh y `multilingual`, pero no hay evaluacion multilingue publicada en esta ficha.
- Adopcion baja: 298 descargas y 0 likes en la metadata, con actualizacion reciente de scripts; validar en produccion antes de depender del runner.
- Cambios de API en el runner: la revision del 2026-12-29 reemplazo `run_gemma4_qc.py` y `qnn_multipd.py`, con un cambio de comportamiento en el manejo de errores por archivos de pesos ausentes. Los pesos permanecen iguales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-QC
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revision del modelo base citada: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
