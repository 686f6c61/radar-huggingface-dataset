# Professorminta/soloni-bambara-onnx

## Resumen

Soloni Bambara ONNX es una conversion a ONNX int8 del modelo de reconocimiento automatico del habla RobotsMali/soloni-114m-tdt-ctc-v3, especializado en bambara (codigo de idioma `bm`). La conversion la ha realizado el usuario Professorminta (Minta Services), que ha exportado unicamente la rama CTC del modelo original a formato ONNX y la ha cuantizado a int8, sin reentrenamiento alguno. El autor del modelo original es RobotsMali.

El modelo resuelve la transcripcion de voz a texto en bambara, un idioma con escasos recursos, y se distribuye pensado para su uso con el runtime sherpa-onnx como modelo NeMo CTC. El caso de uso declarado por el autor es proponer una transcripcion en bambara a partir de una grabacion de voz en data.mintaservices.com, que posteriormente una persona revisa y corrige.

Es relevante por su enfoque de despliegue ligero: los pesos ocupan 131 MB en dos partes alojadas en GitHub, y la calidad medida sobre el conjunto RobotsMali/nyana-eval (45 frases, 182 segundos) es de 34,6 % de tasa de error de palabra (WER) y 18,3 % de tasa de error de caracter (CER), lo que indica que requiere correccion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT-CTC (NeMo CTC, rama CTC exportada a ONNX) |
| Parametros totales | 114M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio a 16 kHz mono, 80 caracteristicas) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | bambara (bm) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (dos partes: model.int8.onnx.0 y model.int8.onnx.1) |

## Arquitectura y entrenamiento

El modelo base es RobotsMali/soloni-114m-tdt-ctc-v3, un modelo de reconocimiento automatico del habla de aproximadamente 114 millones de parametros con arquitectura TDT-CTC (Token-and-Duration Transducer combinada con CTC). Esta conversion exporta unicamente la rama CTC a ONNX y la cuantiza a int8, por lo que no se ha realizado ningun reentrenamiento ni ajuste fino durante la conversion.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la propia arquitectura TDT-CTC del modelo base y de la cuantizacion int8 aplicada en la exportacion.

## Capacidades

- Reconocimiento automatico del habla (ASR) en bambara: transcribe audio de 16 kHz mono a texto en bambara.
- Extraccion de 80 caracteristicas acusticas, segun la integracion NeMo CTC de sherpa-onnx.
- Ejecucion ligera mediante cuantizacion int8 en formato ONNX.
- Integracion con el runtime sherpa-onnx como modelo NeMo CTC.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de pensamiento.
- Capacidad multilingue limitada al bambara (bm); no se declaran otros idiomas.

## Casos de uso

- Transcripcion de grabaciones de voz en bambara para revision humana: el modelo propone un texto a partir del audio y una persona corrige las palabras erroneas, tal como plantea el autor en data.mintaservices.com.
- Herramienta de dictado asistido en bambara: integrado en una interfaz que muestra la transcripcion automatica para que el usuario la edite, aprovechando el bajo coste de despliegue de un modelo int8 de 131 MB.
- Generacion de subtitulos preliminares para contenido en bambara: el modelo produce una transcripcion base que despues se revisa, adecuada por su formato ONNX y su integracion con sherpa-onnx.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la cuantizacion int8 y el runtime sherpa-onnx permiten ejecutar inferencia en CPU.
- Digitalizacion de archivos orales en bambara: transcripcion inicial de grabaciones para su indexacion y posterior correccion humana.
- Aplicaciones de bajo consumo o dispositivos con recursos limitados: el tamano reducido del modelo cuantizado facilita su inclusion en herramientas de escritorio o moviles que usen sherpa-onnx.
- Evaluacion comparativa de ASR en idiomas de bajos recursos: sirve como linea base medible (WER 34,6 %, CER 18,3 % sobre nyana-eval) para experimentos con bambara.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| RobotsMali/nyana-eval (45 frases, 182 s) | WER | 34,6 % |
| RobotsMali/nyana-eval (45 frases, 182 s) | CER | 18,3 % |

No se han publicado resultados de benchmarks adicionales ni comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos cuantizados int8 ocupan 131 MB, por lo que el modelo es muy ligero en memoria.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse con sherpa-onnx, que soporta ejecucion en CPU.
- Cabe en GPU de consumo: si, dado el tamano de 131 MB en int8, aunque el autor no publica requisitos de GPU concretos.
- Opciones de despliegue: sherpa-onnx (como modelo NeMo CTC). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ASR ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soloni Bambara ONNX (esta ficha) | 114M (modelo base) | no disponible (ASR) | WER 34,6 %, CER 18,3 % en nyana-eval | CC BY 4.0 | Hugging Face (pesos en GitHub) |
| RobotsMali/soloni-114m-tdt-ctc-v3 | 114M | no disponible | no disponible en esta informacion | no disponible en esta informacion | Hugging Face (modelo base) |
| Otros modelos ASR en bambara | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad limitada: WER del 34,6 % y CER del 18,3 % sobre nyana-eval; el propio autor indica que se requiere correccion humana.
- Riesgo de transcripcion erronea (alucinacion en ASR): el modelo puede proponer palabras incorrectas que deben revisarse antes de su uso.
- Cobertura linguistica restringida al bambara (bm); no se declara soporte de otros idiomas.
- Restricciones de licencia: CC BY 4.0, que exige atribucion; debe reconocerse la autoria de RobotsMali (modelo base) y de la conversion a ONNX.
- La conversion solo exporta la rama CTC; se pierden las capacidades de la rama TDT del modelo base.
- Los pesos no estan alojados en Hugging Face, sino en GitHub (rama `modele-bambara`), en dos ficheros que deben concatenarse; se proporciona un SHA-256 para verificar la integridad.
- Requiere audio a 16 kHz mono con 80 caracteristicas; entradas con otras caracteristicas pueden degradar el rendimiento.
- No se han publicado datos de sesgos, latencia ni rendimiento en hardware concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Professorminta/soloni-bambara-onnx
- Modelo base: https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc-v3
- Pesos en GitHub (rama `modele-bambara`): https://github.com/Professor-minta/Mande-IA/tree/modele-bambara
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Plataforma de uso declarada: https://data.mintaservices.com
- Conjunto de evaluacion: RobotsMali/nyana-eval (referenciado en la model card)
