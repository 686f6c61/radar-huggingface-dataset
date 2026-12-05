# olaverse/YellowMIST-Glide-1.0-SEA

## Resumen

YellowMIST-Glide-1.0-SEA es un modelo de prediccion de la siguiente palabra (next-word prediction) y autocompletado disenado especificamente para teclados y campos de texto en movil. Lo desarrolla Olaverse (Olaverse Labs) y esta pensado para lenguas del sudeste asiatico que los teclados comerciales suelen atender mal: tailandes, birmano, jemer, lao, tibetano (bod y dzo), shan, mon, karen (ksw) y blang. Forma parte de la familia YellowMIST Glide, donde cada modelo cubre una region o grupo de escritura; este cubre el grupo "sea-unsegmented" con 10 idiomas.

Tecnicamente es un decoder estilo GPT-2 muy pequeno: 8 capas, dimension de modelo 320, 5 cabezas de atencion y una ventana de contexto de 512 tokens. Con 15.160.640 parametros totales, el repo ocupa unos 0,3 GB y la version int8 en ONNX ronda los 20 MB, lo que permite ejecucion en dispositivo (CPU) con una latencia de aproximadamente 20 ms por sugerencia segun el autor.

Su relevancia esta en el nicho: no compite en razonamiento general ni en generacion de texto abierta, sino en reducir pulsaciones de teclado en lenguas de bajos recursos mediante un modelo neuronal diminuto con fallback a listas de palabras y bigramas. La licencia Apache 2.0 y el soporte de ONNX Runtime lo hacen facil de integrar en aplicaciones moviles o de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parametros totales | 15.160.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 ONNX (recomendado on-device) y fp32 ONNX; checkpoint PyTorch fp32 |
| Idiomas soportados | blk, bod, dzo, khm, ksw, lao, mnw, mya, shn, tha |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (.pt), tokenizer.json (BPE byte-level, 16.384 tokens) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer autorregresivo de estilo GPT-2 con 8 capas, dimension de modelo 320, 5 cabezas de atencion y contexto de 512 tokens. Usa un tokenizer BPE byte-level con vocabulario de 16.384 tokens. La inferencia se hace sobre ONNX Runtime en CPU, tomando los logits de la ultima posicion para predecir el siguiente token. El prompt se construye anteponiendo un token de idioma (por ejemplo, `tha_Thai`) al texto ya escrito, lo que permite que un unico modelo cubra los 10 idiomas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible. Si se describe el ecosistema de inferencia: la libreria `yellowmist` anade una pequena busqueda por haces para completar la palabra a medio escribir, continua generando mientras el modelo tiene confianza, recurre a una lista de palabras con bigramas (`bigram/<label>.tsv.gz`) como fallback y aplica ajustes de calibracion por idioma (`calibration.json`). El parametro `eagerness` (0-1) controla cuantas sugerencias se muestran, con 0.5 como valor calibrado por defecto. Existe tambien un cuaderno de fine-tuning para continuar el preentrenamiento o ajustar el modelo a texto propio.

## Capacidades

- Prediccion de la siguiente palabra y autocompletado de texto en 10 lenguas del sudeste asiatico y del tibetano.
- Completado de palabras a medio escribir mediante busqueda por haces sobre las piezas BPE que las componen.
- Generacion de texto corto autorregresiva limitada al contexto de 512 tokens.
- Soporte multilingue en un unico modelo mediante tokens de idioma explicitos.
- Ejecucion on-device en CPU con ONNX Runtime, sin necesidad de GPU.
- Integracion con la libreria `yellowmist` (Python, JavaScript y CLI) y uso directo con ONNX Runtime.
- Fallback a lista de palabras y bigramas cuando el modelo no alcanza el umbral de confianza.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio; la model card no menciona ninguna.

## Casos de uso

- Teclados moviles para lenguas de bajos recursos: el modelo se integra en el teclado y sugiere la siguiente palabra o completa la palabra en curso con un coste de ~20 MB y ~20 ms por sugerencia, lo que encaja en el presupuesto de latencia de un teclado en tiempo real.
- Autocompletado en campos de busqueda o formularios: dado el texto parcial introducido, el modelo propone continuaciones y el fallback a bigramas cubre los casos en que la red no es fiable, reduciendo pulsaciones en birmano o tailandes.
- Aplicaciones de mensajeria en regiones con escrituras no segmentadas: al no depender de segmentacion de palabras, el modelo funciona sobre texto continuo tipico de tailandes, lao o jemer, donde los teclados occidentales fallan.
- Asistentes de escritura para lenguas tibetanas (bod, dzo): aunque las tasas de ahorro son bajas, el modelo ofrece sugerencias calibradas donde la alternativa es escribir todo manualmente.
- Procesamiento local en dispositivos sin conectividad: al ejecutarse en CPU con ONNX int8, permite autocompletado en moviles de gama baja o entornos sin red, sin enviar texto del usuario a servidores.
- Investigacion en modelado de lenguas de bajos recursos: el checkpoint PyTorch y el cuaderno de fine-tuning permiten continuar el preentrenamiento o ajustar el modelo a nuevos corpus y evaluar con el harness YellowMIST-Bench.
- Prototipado rapido de funciones de autocompletado: la CLI `yellowmist suggest` y las APIs de Python y JavaScript permiten validar la calidad de sugerencias antes de integrarlas en produccion.

## Benchmarks y rendimiento

El autor publica resultados del harness YellowMIST-Bench (pista "next"), midiendo el porcentaje de pulsaciones ahorradas con la tecla Tab sobre texto reservado. "Default" es Glide con un corte fijo de 0.4; "calibrated" son los ajustes enviados en `calibration.json`; "bigram" es una linea base de lista de palabras mas bigramas.

| Idioma | default saved | calibrated saved | calibrated right | bigram saved | Notas |
|---|---|---|---|---|---|
| tha_Thai | 2,1 % | 11,1 % | 46,6 % | 6,9 % | glide + fallback bigrama |
| mya_Mymr | 0,5 % | 15,6 % | 58,1 % | 12,5 % | glide + fallback bigrama |
| khm_Khmr | 0,2 % | 0,7 % | 58,1 % | 7,6 % | solo glide |
| lao_Laoo | 1,7 % | 6,3 % | 41,6 % | 2,1 % | glide + fallback bigrama |
| bod_Tibt | 0,0 % | 0,1 % | 27,3 % | 0,9 % | solo glide |
| dzo_Tibt | 0,0 % | 0,0 % | 50,0 % | 0,1 % | solo glide |
| shn_Mymr | 2,8 % | 4,3 % | 39,3 % | 14,9 % | muestra pequena (11 parrafos) |
| mnw_Mymr | 0,3 % | 0,7 % | 34,7 % | 4,8 % | Wikipedia |
| ksw_Mymr | 0,2 % | 0,4 % | 50,0 % | 177,7 % | web (GlotCC) |
| blk_Mymr | 0,0 % | 0,6 % | 31,8 % | 0,8 % | Wikipedia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU. En GPU, el consumo seria minimo (por debajo de 1 GB incluso en fp32).
- GPU recomendadas: no requiere GPU. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja practica frente a CPU.
- Cabe en cualquier dispositivo consumer: el int8 ONNX ocupa unos 20 MB y el repo completo 0,3 GB; funciona en moviles de gama baja.
- Opciones de despliegue: ONNX Runtime (CPU), libreria `yellowmist` (Python, JavaScript, CLI), y el checkpoint PyTorch para fine-tuning.
- Latencia y throughput: aproximadamente 20 ms por sugerencia segun el autor, en CPU con el modelo int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Glide-1.0-SEA | 15,2 M | 512 | Next-word prediction on-device, 10 lenguas SEA/Tibet | Apache 2.0 | Hugging Face, ONNX y PyTorch |
| Modelos Glide de otras regiones (familia YellowMIST) | ~15 M (por region) | 512 | Mismo enfoque, otras agrupaciones de idiomas | Apache 2.0 | Hugging Face |
| Modelos de autocompletado de teclados comerciales (p. ej. Gboard) | no disponible | no disponible | Autocompletado propietario | propietaria | no disponible |
| Modelos de lenguaje pequenos genericos (p. ej. destilaciones de GPT-2) | variable | variable | Generacion de texto general | variable | Hugging Face |

No hay datos publicados que permitan comparar directamente con alternativas de la misma categoria en las mismas lenguas; la comparativa con teclados comerciales no es posible por falta de informacion publica.

## Limitaciones y advertencias

- Modelo muy pequeno (15 M de parametros): su capacidad de generar texto coherente mas alla de la siguiente palabra es limitada; no debe usarse para generacion abierta.
- El contexto maximo es de 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- El rendimiento es muy desigual entre idiomas: el ahorro calibrado va del 0,0 % en dzo_Tibt al 15,6 % en mya_Mymr; en varias lenguas el fallback a bigramas supera al modelo neuronal (por ejemplo, shn_Mymr con 14,9 % frente a 4,3 %).
- Algunos resultados se basan en muestras pequenas (shn_Mymr con 11 parrafos) o en texto web (ksw_Mymr), lo que reduce la fiabilidad de las cifras.
- Riesgo de alucinacion y de sugerencias incorrectas: el diseno mitiga esto con umbrales de confianza y fallback, pero no lo elimina.
- Posibles sesgos derivados de la composicion del corpus de entrenamiento, no documentada en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre calidad o idoneidad para produccion.
- No soporta tool calling, agentes, vision ni audio; cualquier uso fuera del autocompletado queda fuera de su diseno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-SEA
- Documentacion: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
