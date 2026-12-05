# olaverse/YellowMIST-Glide-1.0-OA

## Resumen

YellowMIST-Glide-1.0-OA es un modelo de predicción de siguiente palabra y autocompletado diseñado específicamente para teclados y campos de texto en dispositivos móviles. Lo desarrolla olaverse (Olaverse Labs) y forma parte de la familia YellowMIST, donde cada variante "Glide" cubre un grupo regional o de escritura concreto. Esta versión, identificada como "other-alphabets" (OA), cubre 17 idiomas escritos en alfabetos distintos del latino, muchos de ellos mal atendidos por los teclados de telefonía convencionales: griego (moderno, antiguo y póntico), hebreo (incluido yidis y judeoárabe), armenio (oriental y occidental), georgiano, siríaco (clásico, asirio y arameo occidental), tifinag, maldivo, nko y romaní.

El modelo es deliberadamente diminuto: 15.160.640 parámetros totales, un decodificador estilo GPT-2 de 8 capas con dimensión 320, 5 cabezas de atención y una ventana de contexto de 512 tokens. Se distribuye en formato ONNX (int8 y fp32) y en un checkpoint de PyTorch, con un tokenizador BPE a nivel de byte de 16.384 tokens. La versión int8 ocupa aproximadamente 20 MB, lo que permite ejecución en el propio dispositivo con ONNX Runtime sobre CPU y una latencia declarada de unos 20 ms por sugerencia.

Su relevancia radica en el nicho: no compite con los grandes modelos generativos, sino que resuelve un problema concreto de accesibilidad lingüística en teclados móviles para lenguas de bajos recursos. La licencia Apache 2.0 facilita su integración comercial en aplicaciones de teclado, y el ecosistema incluye una librería (`yellowmist`) con versiones Python y JavaScript, un benchmark propio (YellowMIST-Bench) y un cuaderno de ajuste fino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador transformer estilo GPT-2 (8 capas, d=320, 5 cabezas) |
| Parámetros totales | 15.160.640 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | int8 (ONNX) y fp32 (ONNX); checkpoint PyTorch fp32 |
| Idiomas soportados | 17: aii, div, ell, grc, hbo, heb, hye, hyw, kat, nqo, pnt, rmn, syc, syr, tzm, xmf, ydd |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp32), PyTorch (`next.pt`), tokenizador JSON |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2, con 8 capas, dimensión oculta de 320 y 5 cabezas de atención, sobre una ventana de contexto de 512 tokens. El tokenizador es un BPE a nivel de byte con un vocabulario de 16.384 tokens, y el prompt se construye anteponiendo un token de idioma (por ejemplo `ell_Grek`) al texto ya tecleado, de modo que un único modelo cubre los 17 idiomas mediante condicionamiento por token de lenguaje.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Sí se indica que el benchmark se evalúa sobre texto reservado que nunca se solapa con el de entrenamiento (sin tramos compartidos de 13 palabras), y que la librería complementa al modelo con una búsqueda en haz sobre las piezas que completan la palabra a medio escribir, un fallback a listas de palabras y bigramas (`bigram/<label>.tsv.gz`) y ajustes de calibración por idioma (`calibration.json`). El parámetro `eagerness` (0-1) controla cuántas sugerencias se muestran, con 0.5 como valor calibrado por defecto.

## Capacidades

- Predicción de siguiente palabra y autocompletado de texto tecleado, orientado a teclados y cajas de texto en móvil.
- Completado de palabra a medio escribir mediante búsqueda en haz sobre las piezas del tokenizador.
- Generación de texto autorregresiva básica (decodificador causal), aunque el uso previsto es la sugerencia corta.
- Soporte multilingüe para 17 idiomas en alfabetos no latinos: griego (ell, grc, pnt), hebreo (heb, ydd, hbo), armenio (hye, hyw), georgiano (kat, xmf), siríaco (syr, syc, aii), tifinag (tzm), maldivo (div), nko (nqo) y romaní (rmn).
- Condicionamiento por token de idioma, lo que permite que un solo modelo sirva a varios idiomas sin cambiar de pesos.
- Ejecución en dispositivo (on-device) con ONNX Runtime sobre CPU.
- Fallback a lista de palabras y bigramas cuando el modelo no alcanza confianza suficiente.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados móviles para lenguas de bajos recursos: integración del modelo int8 (~20 MB) en el cliente de teclado para ofrecer sugerencias en griego, hebreo, armenio, georgiano o siríaco, idiomas habitualmente sin soporte de autocompletado de calidad.
- Autocompletado en campos de texto de aplicaciones: sugerir la siguiente palabra mientras el usuario escribe, con latencia de ~20 ms por sugerencia y ejecución local que evita enviar el texto a un servidor.
- Composición en lenguas históricas o litúrgicas: griego antiguo (grc), siríaco clásico (syc) o judeoárabe (hbo) en herramientas de edición y estudio, donde el modelo alcanza hasta un 12,7% de pulsaciones ahorradas en hbo con calibración.
- Aplicaciones de accesibilidad: reducción del número de pulsaciones necesarias para usuarios con dificultades motoras, gracias al ahorro de teclas medido en el benchmark (entre 0,5% y 12,7% según idioma).
- Entornos sin conectividad o con requisitos de privacidad: al ejecutarse en CPU con ONNX Runtime, el modelo funciona offline y mantiene el texto del usuario en el dispositivo.
- Escritura en escrituras de derecha a izquierda y alfabetos complejos: hebreo, siríaco y nko, donde el autocompletado basado en listas de palabras resulta insuficiente y el modelo aporta contexto.
- Base para ajuste fino en dominios concretos: el cuaderno de fine-tuning permite continuar el preentrenamiento o adaptar el modelo a vocabulario especializado (médico, legal, técnico) en cualquiera de los 17 idiomas.
- Investigación en modelado de lenguaje de bajos recursos: modelo pequeño y reproducible para experimentar con tokenización por byte, condicionamiento multilingüe y evaluación de autocompletado.

## Benchmarks y rendimiento

Resultados de YellowMIST-Bench (pista de siguiente palabra) sobre texto reservado. "Default" es Glide con umbral fijo de 0,4; "calibrado" usa los ajustes de `calibration.json`; "bigram" es la línea base de lista de palabras más bigramas. Las columnas indican porcentaje de pulsaciones ahorradas y porcentaje de aciertos de la sugerencia calibrada.

| Idioma | Ahorro default | Ahorro calibrado | Acierto calibrado | Ahorro bigram | Texto de test |
|---|---|---|---|---|---|
| ell_Grek | 1,3% | 4,2% | 48,9% | 2,9% | no disponible |
| heb_Hebr | 0,6% | 0,8% | 40,0% | 0,4% | no disponible |
| kat_Geor | 1,8% | 3,5% | 47,1% | 3,2% | no disponible |
| hye_Armn | 2,4% | 4,5% | 45,0% | 3,4% | no disponible |
| div_Thaa | 3,1% | 3,9% | 54,3% | 2,8% | no disponible |
| ydd_Hebr | 0,8% | 1,4% | 54,5% | 1,1% | no disponible |
| hyw_Armn | 0,5% | 0,5% | 66,7% | 1,2% | no disponible |
| grc_Grek | 1,3% | 3,2% | 39,8% | 2,5% | no disponible |
| hbo_Hebr | 2,7% | 12,7% | 54,3% | 11,7% | no disponible |
| syr_Syrc | 1,0% | 2,9% | 34,2% | 1,4% | no disponible |
| syc_Syrc | 0,1% | 0,7% | 13,1% | 0,5% | web (GlotCC) |
| xmf_Geor | 0,3% | 3,8% | 33,3% | 2,8% | Wikipedia |
| tzm_Tfng | 0,3% | 1,6% | 33,3% | 0,9% | web (GlotCC), muestra pequeña (9 párrafos) |
| aii_Syrc | 0,5% | 3,9% | 34,4% | 2,8% | no disponible |
| nqo_Nkoo | 0,0% | 1,0% | 18,9% | 0,7% | FLORES |
| pnt_Grek | 0,4% | 2,6% | 32,8% | 2,0% | Wikipedia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso habitual; el modelo está pensado para CPU. La versión int8 ocupa ~20 MB en disco y un consumo de memoria del orden de decenas de MB en ejecución; la fp32, unas cuatro veces más.
- GPU recomendadas: no se especifican; el despliegue previsto es en CPU con ONNX Runtime. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) podría ejecutarlo, pero no aporta ventaja frente a CPU para este tamaño.
- Cabe en cualquier dispositivo consumer: móviles, tablets y portátiles sin GPU dedicada; los 15,1 M de parámetros y los ~20 MB int8 lo permiten.
- Opciones de despliegue: ONNX Runtime (recomendado, con `graph_optimization_level = ORT_ENABLE_BASIC`), librería `yellowmist` en Python y JavaScript, CLI `yellowmist suggest`, y checkpoint PyTorch para ajuste fino. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~20 ms por sugerencia según la model card, en CPU con la versión int8. No se publican cifras de throughput.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, la línea base incluida en el propio benchmark (lista de palabras más bigramas) sirve de comparación interna: el modelo calibrado supera al bigram en 15 de los 16 idiomas evaluados, con la excepción de hyw_Armn (0,5% frente a 1,2%). No se dispone de comparaciones con otros modelos de autocompletado en dispositivo.

## Limitaciones y advertencias

- Modelo de 15,1 M de parámetros y 512 tokens de contexto: no es adecuado para generación de texto largo, razonamiento complejo, código ni matemáticas.
- El ahorro de pulsaciones es modesto en varios idiomas (0,5% en hyw_Armn, 0,7% en syc_Syrc, 0,8% en heb_Hebr) y el porcentaje de acierto calibrado baja hasta el 13,1% en syc_Syrc y el 18,9% en nqo_Nkoo.
- Un idioma (rmn_Grek) no está evaluado por falta de texto reservado que supere los controles de calidad; cinco idiomas se evalúan sobre texto alternativo (FLORES, Wikipedia, SMOL, web) o muestras pequeñas (tzm_Tfng con 9 párrafos).
- Riesgo de alucinación y sugerencias incorrectas: el modelo predice siguiente palabra y puede proponer términos inexistentes o inadecuados; la librería mitiga con umbral de confianza y fallback a bigramas.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre texto web y de referencia puede reflejar sesgos de esas fuentes, especialmente en lenguas con corpus limitados.
- Limitaciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los datos de entrenamiento subyacentes, no detalladas en la model card.
- Dependencia del ecosistema `yellowmist` para obtener el comportamiento completo (búsqueda en haz, calibración, fallback); el uso directo con ONNX Runtime solo devuelve logits del siguiente token.
- El formato de pesos principal es ONNX; no se distribuyen GGUF ni otros formatos habituales en el ecosistema llama.cpp.
- Solo 16 descargas y 0 likes en el momento de la ficha: ecosistema joven, con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.0-OA
- Documentación: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Cuaderno de ajuste fino: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Cuaderno en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
