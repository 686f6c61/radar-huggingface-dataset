# Xylolabs/INTELLECT-4-Strata

## Resumen
INTELLECT-4-Strata es una version cuantizada en formato Strata de PrimeIntellect/INTELLECT-4, un modelo MoE de 284B parametros, publicada por Xylolabs para cuatro chips Tenstorrent Blackhole (configuracion P300x2 / TT-QuietBox 2). El objetivo no es mejorar el modelo base, sino comprimirlo hasta 116,9 GB de pesos calibrados a 2 y 3 bits manteniendo una divergencia KL media de 0,259 frente a los pesos originales y una tasa de coincidencia top-1 del 83,9%.

Resuelve un problema practico de despliegue: hacer viable un MoE de 284B en aceleradores Tenstorrent con memoria por chip limitada (27,3 GiB medidos en el benchmark) y particionado tp4-ep4, sirviendose de vLLM y del stack tt-model. Es relevante ahora porque demuestra una ruta de cuantizacion y serving especifica para hardware no NVIDIA, con metricas de calidad frente al original y mediciones de rendimiento en chips reales en lugar de estimaciones.

El modelo es solo texto, un unico usuario, con un presupuesto conjunto de 4.096 tokens para prompt y respuesta. La licencia de los pesos es MIT y la atribucion figura en el fichero NOTICE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (derivado de DeepSeek V4 segun etiquetas; base PrimeIntellect/INTELLECT-4) |
| Parametros totales | 284B |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en el despliegue Strata (prompt y respuesta conjuntos) |
| Tipos de cuantizacion | 2 y 3 bits, calibrados (Strata, con modelopt; cuantizacion GPTQ/BFP Tensix segun el repositorio tensix-bfp-gptq) |
| Idiomas soportados | no disponible en la model card (benchmark medido con prosa en ingles) |
| Licencia | MIT (pesos; atribucion en NOTICE) |
| Formato de pesos | Pesos Strata para Tenstorrent Blackhole, integrados en el paquete tt-model; repositorio de 116,9 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) de 284B parametros totales; las etiquetas del repositorio lo asocian a DeepSeek V4 y al linaje INTELLECT-4 de PrimeIntellect. Sobre esa arquitectura, Xylolabs aplica una cuantizacion de 2 y 3 bits calibrada en formato Strata, con particionado tp4-ep4 (tensor parallel 4, expert parallel 4) optimizado para cuatro chips Tenstorrent Blackhole en una TT-QuietBox 2 (P300x2). El metodo tambien usa componentes del repositorio tensix-bfp-gptq.

No se detalla en la informacion disponible el regimen de entrenamiento del modelo base (tokens de entrenamiento, composicion del dataset, RLHF/DPO). Sobre la cuantizacion si se informa de como se ajustaron los codigos: 128 fragmentos de 2.048 tokens que no forman parte del conjunto de test. La evaluacion de calibracion se hace con divergencia KL respecto a los pesos originales en 180 posiciones, con entre 272 y 496 tokens previos, medida directamente en los chips. El checker predictor por defecto (MTP) esta desactivado en las mediciones de rendimiento.

## Capacidades
- Generacion de texto autoregresiva en el despliegue Strata (pipeline text-generation).
- Razonamiento y conocimiento general heredados del modelo base INTELLECT-4; no se documentan capacidades adicionales verificadas para la version cuantizada.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente en la model card (solo se sugiere un prompt para que un agente ejecute el despliegue).
- No se documenta capacidad multimodal: el despliegue es explicitamente solo texto.
- Un unico usuario simultaneo y 4.096 tokens combinados de prompt y respuesta.
- Inferencia restringida a hardware Tenstorrent Blackhole mediante tt-model y vLLM; no se ofrece checkpoint portatil para GPU convencional.

## Casos de uso
- Inferencia local en laboratorio con TT-QuietBox 2: ejecutar un MoE de 284B en 27,3 GiB de memoria por chip con `tt-model serve` y validar resultados frente al modelo original mediante la KL publicada.
- Evaluacion de calidad de cuantizacion: reproducir el protocolo de divergencia KL en 180 posiciones y comparar el impacto de 2 y 3 bits en tareas de wiki, chat y datos reservados.
- Serving de un solo usuario en entornos de investigacion donde no se dispone de GPU de gran memoria y se prioriza la independencia de proveedor de hardware.
- Prototipos de generacion de texto en ingles con prompts dentro del presupuesto de 4.096 tokens, por ejemplo resumenes o continuaciones de prosa tecnica.
- Analisis de eficiencia energetica: usar las mediciones de 153,7 W y 15,08 J/token (a 10,19 tok/s) para estudiar coste por token en aceleradores Tenstorrent.
- Integracion en pipelines internos via endpoint HTTP (puerto 20000) expuesto por tt-model, util para pruebas de regresion de cuantizacion antes de desplegar los pesos completos.
- Investigacion de formatos de cuantizacion de bajo bit (2-3 bits) aplicados a MoE grandes, con codigos ajustados en datos fuera de test.

## Benchmarks y rendimiento

Calidad frente a los pesos originales (medida en chips; menor KL es mejor):

| Pesos | Tamano | KL WikiText | KL chat | KL held-out | KL media (rango 95%) | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Calibrados, 2 y 3 bits | 116,9 GB | 0,596 | 0,046 | 0,134 | 0,259 (0,167 a 0,370) | 83,9% |

Rendimiento en TT-QuietBox 2 (180 W por chip, un usuario, MTP desactivado, CPU boost off, prosa en ingles, tt-strata v0.1.6):

| Prompt | Respuesta | TTFT | Velocidad de prompt | Generacion | Potencia | J/token | Memoria por chip |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 512 | 128 | 1,96 s | 261,0 tok/s | 10,19 tok/s | 153,7 W | 15,08 | 27,3 GiB |

No hay resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la informacion disponible. Las cifras de KL y throughput anteriores son las unicas publicadas por el autor.

## Requisitos de hardware
- Memoria medida: 27,3 GiB por chip en el benchmark oficial.
- Hardware objetivo: cuatro chips Tenstorrent Blackhole en una TT-QuietBox 2 (P300x2), con particionado tp4-ep4.
- Consumo de referencia: 153,7 W en total a 10,19 tok/s (ficha de 180 W por chip).
- No se documenta despliegue en GPU de consumo ni en GPU de centro de datos; el formato de pesos es especifico de Tenstorrent.
- Opciones de despliegue: tt-model (comandos `pull`, `serve`, `check`) y vLLM sobre Blackhole; no se mencionan llama.cpp, Ollama ni TGI.
- Prestaciones: TTFT de 1,96 s con prompt de 512 tokens y respuesta de 128; 261 tok/s de procesado de prompt; 10,19 tok/s de generacion; 15,08 J/token.
- Repositorio de 116,9 GB, descargado automaticamente por el paquete tt-model en el primer arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| INTELLECT-4-Strata (Xylolabs) | 284B MoE | 4.096 tokens | KL 0,259 frente al original; 10,19 tok/s en TT-QuietBox 2 | MIT | Hugging Face (Xylolabs) |
| PrimeIntellect/INTELLECT-4 | 284B MoE | no disponible | Referencia de calidad (original sin cuantizar) | no disponible en esta ficha | Hugging Face (PrimeIntellect) |
| Alternativas cuantizadas en GGUF de MoE saperti Alibaba Qwen3-MoE o DeepSeek V4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directamente documentada es contra los pesos originales de INTELLECT-4, de los que esta version se separa una KL media de 0,259 y coincide en el token top-1 el 83,9% de las veces. No hay datos para comparar con otros modelos de la misma categoria en esta informacion.

## Limitaciones y advertencias
- Solo texto y un unico usuario; no hay soporte documentado de vision ni de concurrencia.
- Presupuesto estricto de 4.096 tokens para prompt y respuesta juntos, muy por debajo de contextos habituales de modelos comparables; los prompts largos quedan fuera de alcance.
- Los idiomas soportados no se documentan y el benchmark se realizo con prosa en ingles; se desconoce el comportamiento en castellano.
- La cuantizacion a 2 y 3 bits degrada la salida: KL media de 0,259 y rango de hasta 0,370 implican divergencia apreciable respecto al original, especialmente en WikiText (0,596).
- Riesgo de alucinacion inherente al modelo base y no mitigado por la cuantizacion; no se publican evaluaciones de seguridad ni de sesgos.
- Dependencia de hardware propietario: los pesos solo son utilizables en Tenstorrent Blackhole con tt-model/tt-strata v0.1.6, lo que impide reutilizarlos en GPU convencional.
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-29; es un artefacto reciente y poco validado por la comunidad.
- Aunque la licencia de los pesos es MIT, la atribucion debe respetarse segun NOTICE; el proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.
- En produccion conviene validar el endpoint en un entorno controlado: el despliegue recomendado expone un servidor HTTP sin mención de autenticacion o limitacion de concurrencia.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Xylolabs/INTELLECT-4-Strata
- Repositorio del modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Paquete tt-model de estos pesos: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- tt-model manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks y metodo: https://huggingface.co/Xylolabs/INTELLECT-4-Strata/blob/main/BENCHMARKS.md
- Licencia MIT: https://huggingface.co/Xylolabs/INTELLECT-4-Strata/blob/main/LICENSE
- Atribucion: https://huggingface.co/Xylolabs/INTELLECT-4-Strata/blob/main/NOTICE
