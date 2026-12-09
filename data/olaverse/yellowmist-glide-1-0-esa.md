# olaverse/YellowMIST-Glide-1.0-ESA

## Resumen

YellowMIST-Glide-1.0-ESA es un modelo de prediccion de la siguiente palabra (autocompletado) de tamano muy reducido, desarrollado por Olaverse Labs dentro de la familia YellowMIST. Su proposito es alimentar sugerencias de teclado y cajas de texto en dispositivos moviles para lenguas africanas que los teclados comerciales cubren deficientemente. Este checkpoint concreto agrupa 44 lenguas del grupo latino de Africa central, oriental y meridional (etiqueta de region `latn-africa-central-east-south`).

Tecnicamente es un decoder estilo GPT-2 de 8 capas, dimension oculta 320, 5 cabezas de atencion y 15.160.640 parametros totales, con una ventana de contexto de 512 tokens. Se distribuye en ONNX (int8 y fp32) y en un checkpoint PyTorch, y esta pensado para ejecutarse en CPU mediante ONNX Runtime, con un tamano aproximado de 20 MB en int8 y una latencia de sugerencia de unos 20 ms.

El modelo es relevante por su enfoque de eficiencia extrema y cobertura linguistica: en lugar de un LLM generalista, ofrece un componente especializado de autocompletado on-device con ajuste por idioma y respaldo mediante listas de palabras y bigramas. Su licencia Apache 2.0 facilita la integracion en productos comerciales. Nota: el autor indica que el modelo se ha movido al repositorio `olaverse/YellowMIST-Glide-1.0` (carpeta `ESA/`) y que la mayoria de idiomas usan ahora `olaverse/YellowMIST-Glide-1.1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX) y fp32 (ONNX); checkpoint PyTorch |
| Idiomas soportados | 44 lenguas (afr, crs, dik, dov, eng, gaz, her, kam, kik, kin, kua, kwn, lin, lua, lub, lug, luo, mas, mfe, naq, nbl, ndc, nde, ndo, nso, nya, nyn, plt, rcf, run, seh, sgc, sid, sna, som, sot, ssw, swh, teo, tsn, tso, ven, xho, zul) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (next.pt), tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de tipo GPT-2 con 8 capas, dimension de modelo 320 y 5 cabezas de atencion, con un vocabulario byte-level BPE de 16.384 tokens. El modelo recibe como prompt un token especial de idioma seguido del texto ya tecleado, y devuelve logits sobre el vocabulario en la ultima posicion, que se usan para predecir la siguiente pieza de texto. La ventana de contexto es de 512 tokens, suficiente para el caso de uso de autocompletado en cajas de texto y teclados.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se describe el pipeline de inferencia completo que anade la libreria `yellowmist`: finalizacion de la palabra a medio escribir mediante una pequena busqueda en haz sobre las piezas que la componen, continuacion mientras el modelo mantiene confianza, respaldo a una lista de palabras y bigramas (`bigram/<label>.tsv.gz`) y aplicacion de ajustes calibrados por idioma desde `calibration.json`. Tambien se ofrece un cuaderno de fine-tuning para continuar el preentrenamiento y ajustar los modelos YellowMIST con texto propio.

## Capacidades

- Prediccion de la siguiente palabra y autocompletado de texto en 44 lenguas africanas de script latino.
- Finalizacion de palabras parcialmente tecleadas mediante busqueda en haz sobre las piezas del tokenizador.
- Generacion de texto condicionada por un token de idioma explicito.
- Ajuste de "eagerness" (0-1) para mostrar mas o menos sugerencias, con un valor calibrado por idioma (0,5 por defecto).
- Ejecucion on-device en CPU mediante ONNX Runtime, sin necesidad de GPU.
- API de alto nivel en Python y JavaScript a traves de la libreria `yellowmist`, ademas de CLI.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados moviles para lenguas africanas: integracion del modelo int8 (~20 MB, ~20 ms por sugerencia) en el teclado de Android o iOS para ofrecer prediccion de siguiente palabra en idiomas como suajili, zulu o xhosa, donde los teclados comerciales rinden mal.
- Autocompletado en cajas de texto de aplicaciones: la libreria `yellowmist` permite llamar a `suggest()` con el idioma del usuario y el texto tecleado, mostrando sugerencias solo cuando la confianza supera el umbral calibrado.
- Mensajeria y redes sociales en dispositivos de gama baja: al ejecutarse en CPU con ONNX Runtime y un peso de ~20 MB, es viable en telefonos sin acelerador neural dedicado.
- Formularios y busquedas con asistencia de escritura: el modelo completa palabras a medio escribir y puede reducir pulsaciones en campos de busqueda o comentarios, con respaldo a bigramas cuando el modelo no es concluyente.
- Aplicaciones de accesibilidad: usuarios con dificultades motoras se benefician de sugerencias agresivas (eagerness alto) que reducen el numero de pulsaciones necesarias.
- Fine-tuning para dominio especifico: mediante el cuaderno proporcionado se puede ajustar el modelo con vocabulario de un sector (salud, agricultura, educacion) en una lengua concreta para mejorar la tasa de acierto.
- Investigacion linguistica de bajo recurso: sirve como linea base reproducible para medir autocompletado en lenguas africanas con el arnes YellowMIST-Bench.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (next track) sobre texto tecleado, en porcentaje de pulsaciones ahorradas con Tab. "Default" es Glide con corte fijo de 0,4; "calibrated" son los ajustes enviados en `calibration.json`; "bigram" es la linea base de lista de palabras mas bigramas.

| Idioma | default ahorrado | calibrated ahorrado | calibrated acierto | bigram ahorrado |
|---|---|---|---|---|
| afr_Latn | 1,7% | 3,7% | 48,0% | 2,2% |
| swh_Latn | 2,7% | 3,4% | 52,8% | 2,5% |
| som_Latn | 4,7% | 7,8% | 48,8% | 4,1% |
| plt_Latn | 3,7% | 7,8% | 56,2% | 4,1% |
| kin_Latn | 5,4% | 9,1% | 54,0% | 4,8% |
| xho_Latn | 1,7% | 3,4% | 67,0% | 3,9% |
| zul_Latn | 1,5% | 6,0% | 45,2% | 4,3% |
| nya_Latn | 3,3% | 7,2% | 48,7% | 4,4% |
| sna_Latn | 2,0% | 4,6% | 54,0% | 3,3% |
| sot_Latn | 3,1% | 5,4% | 42,7% | 1,8% |
| gaz_Latn | 2,1% | 3,7% | 38,2% | 2,8% |
| lug_Latn | 2,9% | 4,9% | 59,5% | 3,9% |
| run_Latn | 4,5% | 7,6% | 44,8% | 3,7% |
| crs_Latn | 1,1% | 2,7% | 30,5% | 1,3% |
| lin_Latn | 12,4% | 15,9% | 60,3% | 2,7% |
| tso_Latn | 1,4% | 3,9% | 53,8% | 2,9% |
| nde_Latn | 0,3% | 2,5% | 25,5% | 2,0% |

No se han publicado en la informacion disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el modelo int8 ocupa aproximadamente 20 MB en memoria.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja practica.
- Cabe en cualquier dispositivo consumer: telefonos moviles, Raspberry Pi, navegadores (via ONNX Runtime Web) y equipos de sobremesa basicos.
- Opciones de despliegue: ONNX Runtime (CPU), libreria `yellowmist` en Python o JavaScript, CLI `yellowmist suggest`, y el checkpoint PyTorch `next.pt` para fine-tuning.
- Latencia y throughput estimados: aproximadamente 20 ms por sugerencia en CPU con el modelo int8, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-ESA | 15,16 M | 512 | Autocompletado on-device, 44 lenguas africanas | Apache 2.0 | ONNX + PyTorch en Hugging Face |
| YellowMIST-Glide-1.1 | no disponible en la informacion | no disponible | Version posterior de la misma familia | Apache 2.0 (segun repositorio citado) | Hugging Face |
| YellowMIST-Glide-1.0 (repositorio unificado) | no disponible en la informacion | no disponible | Version consolidada con carpeta ESA/ | Apache 2.0 (segun repositorio citado) | Hugging Face |

No se dispone en la informacion proporcionada de datos sobre modelos de terceros comparables (por ejemplo, modelos de autocompletado de teclados comerciales) con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en prediccion de siguiente palabra; no es un LLM generalista y no debe usarse para razonamiento, codigo o generacion larga.
- Ventana de contexto limitada a 512 tokens, adecuada para autocompletado pero no para documentos extensos.
- Cobertura linguistica restringida a las 44 lenguas listadas; no soporta otras lenguas fuera de ese conjunto.
- Riesgo de alucinacion y de sugerencias incorrectas, especialmente en lenguas con menos datos (por ejemplo, `nde_Latn` con 25,5% de acierto calibrado o `crs_Latn` con 30,5%).
- La calidad depende del ajuste por idioma; usar valores de `eagerness` distintos de los calibrados puede degradar la experiencia.
- El repositorio original esta marcado como movido; conviene usar el repositorio unificado o la version 1.1 para nuevos desarrollos.
- No se detallan en la model card los sesgos del dataset de entrenamiento ni la composicion de los datos, lo que limita la evaluacion de riesgos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos de los recursos auxiliares (listas de palabras, bigramas) si se redistribuyen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-ESA
- Repositorio unificado: https://huggingface.co/olaverse/YellowMIST-Glide-1.0
- Version 1.1: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
