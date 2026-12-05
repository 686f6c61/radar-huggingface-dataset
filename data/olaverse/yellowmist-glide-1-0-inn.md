# olaverse/YellowMIST-Glide-1.0-INN

## Resumen

YellowMIST-Glide-1.0-INN es un modelo de prediccion de siguiente palabra y autocompletado disenado especificamente para teclados de movil y campos de texto en lenguas indoarias que los teclados comerciales suelen atender mal. Lo desarrolla olaverse (Olaverse Labs) y pertenece a la familia YellowMIST Glide, donde cada modelo cubre una region o grupo de escritura; esta variante, etiquetada internamente como "brahmic-north", cubre 24 lenguas escritas principalmente en alfabetos brahmicos (devanagari, bengali, gujarati, gurmukhi, oriya).

El modelo es un decoder estilo GPT-2 de 8 capas, dimension 320, 5 cabezas de atencion y 512 tokens de contexto, con 15.160.640 parametros totales. Su proposito no es la generacion libre de texto sino la prediccion de continuaciones cortas en el contexto de escritura incremental, con un objetivo de latencia de aproximadamente 20 ms por sugerencia en dispositivos moviles.

Su relevancia actual radica en la combinacion de tamano minimo (~20 MB en int8 ONNX), ejecucion on-device sin GPU y cobertura de 24 lenguas de bajos recursos, un nicho practicamente desatendido por los modelos generativos grandes. Se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales de teclados y apps de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX), fp32 (ONNX y PyTorch) |
| Idiomas soportados | 24 lenguas indoarias: anp, asm, awa, ben, bho, bpy, brx, doi, gom, guj, hin, hne, mag, mai, mar, mni, new, npi, ori, ory, pan, san, snd, thl |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch checkpoint (next.pt), tokenizer BPE byte-level de 16.384 tokens |

Detalles adicionales de arquitectura: 8 capas, dimension de modelo d=320, 5 cabezas de atencion, contexto de 512 tokens. Tamano del repositorio: 0,3 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder autoregresivo de estilo GPT-2 con 8 capas, dimension oculta de 320 y 5 cabezas de atencion. El tokenizador es un BPE byte-level con vocabulario de 16.384 tokens. El modelo se condiciona mediante un token de idioma especial que se antepone al prompt (por ejemplo, `hin_Deva`), lo que permite que una sola red cubra las 24 lenguas del grupo brahmico-norte sin necesidad de cabezas separadas por idioma.

El modelo esta pensado como un componente de prediccion de siguiente palabra dentro de un pipeline mas amplio: la libreria yellowmist anade la logica de finalizacion de palabras parciales (beam search sobre los fragmentos que las componen), la continuacion mientras el modelo mantiene confianza, un fallback a listas de palabras y bigramas (`bigram/<label>.tsv.gz`) y ajustes de calibracion por idioma (`calibration.json`). No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO; la model card menciona que es posible continuar el preentrenamiento y hacer fine-tuning con el cuaderno proporcionado.

## Capacidades

- Prediccion de siguiente palabra y autocompletado incremental en 24 lenguas indoarias.
- Finalizacion de palabras parcialmente escritas mediante beam search sobre los fragmentos que las componen.
- Generacion de texto corto condicionada a un token de idioma.
- Capacidad multilingue dentro del grupo brahmico-norte, con un unico modelo y token de idioma por lengua.
- Ejecucion on-device en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con la libreria yellowmist (Python, JavaScript y CLI) con parametro `eagerness` (0-1) para ajustar la agresividad de las sugerencias.
- Fallback a listas de palabras y bigramas por idioma cuando el modelo no alcanza confianza suficiente.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Teclados moviles en lenguas indoarias: integracion del modelo int8 ONNX (~20 MB) en el teclado de Android o iOS para ofrecer sugerencias de siguiente palabra con latencia de ~20 ms por sugerencia, cubriendo lenguas como hindi, bengali, marathi, nepali, gujarati, punyabi, oriya y asamés.
- Campos de texto en apps de mensajeria: autocompletado incremental en chats y correos para usuarios que escriben en devanagari, bengali o gurmukhi, con fallback a bigramas cuando el modelo no esta seguro.
- Procesamiento de texto en servidor ligero: despliegue via ONNX Runtime en entornos sin GPU para predecir continuaciones en pipelines de normalizacion o enriquecimiento de texto en lenguas de bajos recursos.
- Investigacion en PLN de bajos recursos: uso del checkpoint PyTorch (`next.pt`) y del cuaderno de fine-tuning para adaptar el modelo a dominios especificos (por ejemplo, terminologia medica o legal en hindi o bengali).
- Evaluacion comparativa de autocompletado: utilizacion del harness YellowMIST-Bench (next track) para medir la tasa de pulsaciones ahorradas con Tab frente a una linea base de bigramas, como referencia en estudios de usabilidad de teclados.
- Aplicaciones de accesibilidad: reduccion del numero de pulsaciones necesarias para escribir en lenguas indoarias, util para usuarios con movilidad reducida o en dispositivos de gama baja.
- Prototipado rapido con la CLI `yellowmist suggest`: pruebas de concepto de autocompletado sin escribir codigo de inferencia, utiles para validar la calidad por idioma antes de integrar en produccion.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (next track) sobre texto mecanografiado, medidos como porcentaje de pulsaciones ahorradas con Tab. "Default" es Glide con corte fijo de 0,4; "calibrated" son los ajustes de `calibration.json`; "bigram" es la linea base de lista de palabras + bigramas. "Calibrated right" es el porcentaje de sugerencias calibradas correctas.

| Idioma | Default saved | Calibrated saved | Calibrated right | Bigram saved | Notas |
|---|---|---|---|---|---|
| hin_Deva | 3,9% | 7,2% | 54,5% | 1,1% | |
| ben_Beng | 2,4% | 7,7% | 44,2% | 2,4% | |
| mar_Deva | 1,5% | 5,1% | 49,4% | 1,4% | |
| npi_Deva | 2,1% | 6,0% | 48,8% | 1,6% | |
| guj_Gujr | 1,1% | 3,5% | 46,7% | 0,7% | |
| pan_Guru | 2,6% | 6,8% | 54,0% | 0,9% | |
| ory_Orya | 0,5% | 4,2% | 44,4% | 0,9% | |
| asm_Beng | 1,5% | 5,6% | 46,3% | 1,5% | |
| san_Deva | 0,3% | 1,6% | 26,3% | 0,2% | |
| mai_Deva | 2,2% | 6,8% | 50,8% | 1,9% | |
| new_Deva | 0,7% | 4,7% | 42,1% | 1,3% | |
| bho_Deva | 2,1% | 5,4% | 49,1% | 1,2% | |
| ori_Orya | 1,2% | 5,3% | 54,5% | 1,5% | |
| hne_Deva | 0,7% | 3,0% | 55,3% | 0,8% | |
| anp_Deva | 4,3% | 9,3% | 47,6% | 1,7% | |
| gom_Deva | 0,3% | 2,4% | 26,0% | 0,7% | muestra pequena (13 parrafos) |
| mni_Beng | 0,6% | 3,8% | 35,6% | 1,1% | FLORES |
| brx_Deva | 0,0% | 2,0% | 25,5% | 0,4% | SMOL |
| mag_Deva | 0,9% | 3,9% | 41,2% | 0,4% | FLORES |
| awa_Deva | 6,1% | 12,4% | 49,4% | 3,9% | |
| doi_Deva | 0,4% | 3,6% | 45,8% | 0,6% | SMOL |
| snd_Deva | 0,6% | 1,4% | 27,0% | 0,0% | web (GlotCC), muestra pequena (11 parrafos) |
| bpy_Beng | 1,8% | 11,2% | 66,5% | 6,0% | |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ONNX ocupa aproximadamente 20 MB y se ejecuta en CPU mediante ONNX Runtime.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo pero no aporta ventaja practica frente a CPU.
- Cabe en cualquier dispositivo consumer: moviles de gama baja, Raspberry Pi, navegadores (via ONNX Runtime Web) y portatiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (Python, JavaScript, CLI via `yellowmist`), libreria `yellowmist` en pip y npm, o inferencia directa con `onnxruntime` cargando `model.int8.onnx` o `model.onnx`.
- Latencia estimada: aproximadamente 20 ms por sugerencia en dispositivo, segun la model card.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-INN | 15,16 M | 512 | Autocompletado on-device, 24 lenguas indoarias | Apache 2.0 | Hugging Face, ONNX |
| GPT-2 small | 124 M | 1024 | Generacion de texto general | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Generacion de texto destilada | Apache 2.0 | Hugging Face |
| Modelos de teclado comerciales (Gboard, SwiftKey) | no disponible | no disponible | Autocompletado integrado | propietaria | Solo en apps |

La comparativa con modelos genericos no es directa: YellowMIST-Glide esta especializado en prediccion de siguiente palabra para teclados y prioriza latencia y tamano sobre capacidades generativas. No se dispone de datos publicos de benchmarks comparables frente a otros modelos de autocompletado on-device en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para prediccion de siguiente palabra y autocompletado; no es adecuado para generacion libre de texto, razonamiento, codigo ni matematicas.
- Cobertura limitada a 24 lenguas indoarias del grupo brahmico-norte; no soporta otras lenguas ni escrituras.
- Contexto maximo de 512 tokens, suficiente para escritura incremental pero insuficiente para documentos largos.
- Riesgo de sugerencias incorrectas o inapropiadas en contextos ambiguos; la calibracion por idioma y el fallback a bigramas mitigan pero no eliminan este riesgo.
- Algunas lenguas tienen muestras de evaluacion muy pequenas (por ejemplo, gom_Deva con 13 parrafos, snd_Deva con 11 parrafos), por lo que las metricas de YellowMIST-Bench para esos idiomas deben interpretarse con cautela.
- No se han publicado datos sobre sesgos, composicion del corpus de entrenamiento ni evaluaciones de seguridad; se recomienda auditar antes de desplegar en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos de los datos de entrenamiento subyacentes (no detallados en la model card).
- El modelo depende de la libreria yellowmist para aprovechar el pipeline completo (beam search, fallback, calibracion); usarlo directamente con ONNX Runtime requiere reimplementar esa logica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-INN
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
