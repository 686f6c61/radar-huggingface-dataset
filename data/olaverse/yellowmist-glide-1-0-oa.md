# olaverse/YellowMIST-Glide-1.0-OA

## Resumen

YellowMIST-Glide-1.0-OA es un modelo de prediccion de siguiente palabra (autocompletado) disenado especificamente para teclados y cajas de texto en dispositivos. Lo desarrolla Olaverse Labs dentro de la familia YellowMIST Glide, que segmenta su cobertura por region o grupo de escritura; esta variante, identificada como "other-alphabets" (OA), cubre 17 idiomas que emplean alfabetos distintos del latino, como griego, hebreo, armenio, georgiano, siríaco y n'ko, entre otros.

El modelo resuelve un problema concreto: los teclados de telefonos moviles ofrecen un autocompletado deficiente para lenguas de bajos recursos y escrituras no latinas. Con aproximadamente 15,16 millones de parametros y un tamano de unos 20 MB en formato int8 ONNX, esta pensado para ejecutarse en el propio dispositivo con una latencia de unos 20 ms por sugerencia, sin depender de la nube.

Arquitectonicamente es un decoder estilo GPT-2 de 8 capas, dimension 320, 5 cabezas de atencion y una ventana de contexto de 512 tokens. Se distribuye bajo licencia Apache 2.0 y esta disponible en ONNX (int8 y fp32) y en un checkpoint PyTorch. Es relevante ahora porque demuestra que un modelo diminuto, bien calibrado por idioma, puede mejorar la experiencia de escritura en lenguas que los grandes asistentes ignoran.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 |
| Parametros totales | 15.160.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX) |
| Idiomas soportados | 17: aii, div, ell, grc, hbo, heb, hye, hyw, kat, nqo, pnt, rmn, syc, syr, tzm, xmf, ydd |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.int8.onnx, model.onnx), PyTorch (next.pt), safetensors |

Detalles adicionales de arquitectura: 8 capas, dimension del modelo d=320, 5 cabezas de atencion. Tokenizador byte-level BPE con 16.384 tokens. Tamano del repositorio: 0,3 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo GPT-2 con 8 capas, dimension 320 y 5 cabezas de atencion, con una ventana de contexto de 512 tokens. Emplea un tokenizador byte-level BPE de 16.384 tokens. La inferencia se realiza mediante ONNX Runtime sobre CPU, con un grafo optimizado para despliegue en dispositivo.

El prompt de inferencia se construye anteponiendo un token de idioma (por ejemplo `ell_Grek`) al texto ya escrito, y se toma el logit de la ultima posicion para predecir la siguiente pieza. La libreria yellowmist anade logica adicional: finaliza la palabra a medio escribir mediante una pequena busqueda en haz sobre las piezas que la componen, continua generando mientras el modelo muestra confianza, recurre a una lista de palabras y bigramas como respaldo y aplica ajustes de calibracion por idioma desde `calibration.json`.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un cuaderno de ajuste fino para continuar el preentrenamiento y afinar los modelos YellowMIST sobre texto propio.

## Capacidades

- Prediccion de siguiente palabra y autocompletado de texto para teclados y cajas de entrada.
- Finalizacion de palabras a medio escribir mediante busqueda en haz sobre las piezas del tokenizador.
- Generacion de texto autoregresiva basica (pipeline text-generation).
- Soporte multilingue para 17 idiomas con escrituras no latinas (griego, hebreo, armenio, georgiano, siríaco, n'ko, tifinagh, entre otras).
- Ejecucion en dispositivo (on-device) con ONNX Runtime sobre CPU.
- Ajuste de "eagerness" (0-1) para mostrar mas o menos sugerencias segun la confianza.
- Respaldo mediante lista de palabras y bigramas cuando el modelo no alcanza el umbral de confianza.
- No dispone de tool calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Teclados moviles para lenguas de bajos recursos: el modelo ofrece autocompletado en griego, hebreo, armenio o georgiano con unos 20 ms por sugerencia, ejecutandose en el propio telefono sin conexion a la nube, lo que reduce la latencia y protege la privacidad del texto tecleado.
- Cajas de texto en aplicaciones de escritorio: integracion via la libreria yellowmist (Python, JavaScript o CLI) para sugerir la siguiente palabra en formularios, editores o chats, con calibracion por idioma que ajusta el umbral de confianza.
- Introduccion de texto en escrituras historicas o liturgicas: idiomas como `hbo_Hebr` (hebreo biblico) o `grc_Grek` (griego antiguo) se benefician de un autocompletado especifico; en `hbo_Hebr` la configuracion calibrada ahorra un 12,7 % de pulsaciones.
- Aplicaciones de accesibilidad: la finalizacion de palabras y el ahorro de pulsaciones ayudan a usuarios con dificultades motoras, ya que el modelo completa palabras parciales y sugiere continuaciones con un solo toque.
- Procesamiento de texto sin conexion en entornos con conectividad limitada: al pesar unos 20 MB en int8, el modelo puede empaquetarse dentro de una aplicacion movil o de escritorio y funcionar sin red.
- Ajuste fino para dominios especificos: mediante el cuaderno de ajuste fino se puede adaptar el modelo a vocabulario propio (medico, legal, tecnico) en cualquiera de los 17 idiomas cubiertos.
- Investigacion en modelado de lenguaje de bajos recursos: sirve como linea base ligera y reproducible para experimentos de prediccion de siguiente palabra en lenguas con pocos datos.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (next track) sobre texto tecleado. Se muestra el porcentaje de pulsaciones ahorradas con Tab: *default* es Glide con un corte fijo de 0,4; *calibrated* son los ajustes enviados en `calibration.json`; *bigram* es una linea base de lista de palabras mas bigramas. La columna "calibrated right" indica el porcentaje de aciertos de la sugerencia calibrada.

| Idioma | default saved | calibrated saved | calibrated right | bigram saved | Notas |
|---|---|---|---|---|---|
| ell_Grek | 1,3 % | 4,2 % | 48,9 % | 2,9 % | glide + bigram |
| heb_Hebr | 0,6 % | 0,8 % | 40,0 % | 0,4 % | glide + bigram |
| kat_Geor | 1,8 % | 3,5 % | 47,1 % | 3,2 % | glide + bigram |
| hye_Armn | 2,4 % | 4,5 % | 45,0 % | 3,4 % | glide + bigram |
| div_Thaa | 3,1 % | 3,9 % | 54,3 % | 2,8 % | solo glide |
| ydd_Hebr | 0,8 % | 1,4 % | 54,5 % | 1,1 % | glide + bigram |
| hyw_Armn | 0,5 % | 0,5 % | 66,7 % | 1,2 % | solo glide |
| grc_Grek | 1,3 % | 3,2 % | 39,8 % | 2,5 % | glide + bigram |
| hbo_Hebr | 2,7 % | 12,7 % | 54,3 % | 11,7 % | glide + bigram |
| syr_Syrc | 1,0 % | 2,9 % | 34,2 % | 1,4 % | glide + bigram |
| syc_Syrc | 0,1 % | 0,7 % | 13,1 % | 0,5 % | web (GlotCC) |
| xmf_Geor | 0,3 % | 3,8 % | 33,3 % | 2,8 % | Wikipedia |
| tzm_Tfng | 0,3 % | 1,6 % | 33,3 % | 0,9 % | web (GlotCC), muestra pequena |
| aii_Syrc | 0,5 % | 3,9 % | 34,4 % | 2,8 % | glide + bigram |
| nqo_Nkoo | 0,0 % | 1,0 % | 18,9 % | 0,7 % | FLORES |
| pnt_Grek | 0,4 % | 2,6 % | 32,8 % | 2,0 % | Wikipedia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden exclusivamente a la tarea de autocompletado.

## Requisitos de hardware

- VRAM estimada: el modelo int8 ocupa unos 20 MB; el fp32, aproximadamente el doble. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; esta disenado para ejecutarse en CPU mediante ONNX Runtime. Funciona en cualquier hardware capaz de correr ONNX Runtime, incluidos telefonos moviles.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (recomendado, con `graph_optimization_level = ORT_ENABLE_BASIC`), libreria yellowmist (Python, JavaScript y CLI), y el checkpoint PyTorch `next.pt` para ajuste fino. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: aproximadamente 20 ms por sugerencia en dispositivo segun la model card. No se detalla el throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencias de la misma familia, la model card menciona:

| Modelo | Cobertura | Notas |
|---|---|---|
| YellowMIST-Glide-1.0-OA | 17 idiomas (alfabetos no latinos) | Este modelo; movido a `olaverse/YellowMIST-Glide-1.0` carpeta `OA/` |
| YellowMIST-Glide-1.0 | Familia completa | Repositorio contenedor con las variantes por region |
| YellowMIST-Glide-1.1 | Mayor parte de idiomas | Version mas reciente recomendada por el autor |
| Linea base bigram | Por idioma | Lista de palabras + bigramas; comparada en la tabla de benchmarks |

No se dispone de comparaciones con modelos de terceros (parametros, contexto, licencia o rendimiento) en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en prediccion de siguiente palabra y autocompletado; no es adecuado para generacion de texto abierta, razonamiento, codigo ni tareas conversacionales.
- Contexto limitado a 512 tokens, suficiente para autocompletado pero no para documentos largos.
- Cobertura limitada a 17 idiomas con escrituras no latinas; no cubre lenguas de alfabeto latino.
- Rendimiento muy variable entre idiomas: el ahorro de pulsaciones calibrado va del 0,5 % (`hyw_Armn`) al 12,7 % (`hbo_Hebr`), y la precision de la sugerencia calibrada oscila entre el 13,1 % (`syc_Syrc`) y el 66,7 % (`hyw_Armn`).
- Algunos idiomas se evaluaron sobre muestras pequenas o dominios concretos (por ejemplo `tzm_Tfng` con 9 parrafos, o `nqo_Nkoo` sobre FLORES), por lo que las cifras pueden no ser representativas.
- Riesgo de sugerencias incorrectas o poco naturales en vocabulario especializado; la libreria mitiga esto con umbrales de confianza y respaldo bigrama.
- No se detallan en la informacion disponible los sesgos conocidos del modelo ni la composicion del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento, no detalladas.
- El repositorio ha sido movido a `olaverse/YellowMIST-Glide-1.0` (carpeta `OA/`); se mantiene por compatibilidad con versiones antiguas de la libreria yellowmist. Para nuevos desarrollos se recomienda `YellowMIST-Glide-1.1`.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-OA
- Repositorio contenedor: https://huggingface.co/olaverse/YellowMIST-Glide-1.0
- Version 1.1: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
