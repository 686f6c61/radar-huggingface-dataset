# olaverse/YellowMIST-Punct-1.0-OA

## Resumen

YellowMIST-Punct-1.0-OA es un modelo especializado en restauracion de puntuacion y mayusculas (punctuation restoration y truecasing) para texto que carece de ambas, como la salida de sistemas de reconocimiento automatico del habla o mensajes rapidos de chat. Lo desarrolla Olaverse Labs y se distribuye con licencia Apache 2.0. El modelo deriva del encoder de caracteres YellowMIST-Encoder-15M-OA mediante fine-tuning supervisado.

Con 15.017.175 parametros, es un modelo diminuto disenado para inferencia en dispositivo (on-device) sobre CPU mediante ONNX Runtime. Cubre un grupo regional de escrituras: griego, hebreo, georgiano, armenio y thaana, con 14 idiomas evaluados. Emplea un tokenizador a nivel de caracter, lo que le permite procesar ortografias inusuales o texto sin marcas de tono sin romper el vocabulario.

Su relevancia radica en la relacion tamano-rendimiento: con un modelo aproximadamente 18 veces menor que XLM-RoBERTa, supera a este ultimo en F1 de puntuacion y mayusculas en griego (68,0 % frente a 61,2 % en puntuacion). Esta pensado para integrarse en pipelines ligeros de postprocesado de transcripciones donde el coste computacional y la latencia en CPU son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (transformer) con dos cabezas de clasificacion de tokens |
| Parametros totales | 15.017.175 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 255 caracteres por fragmento |
| Tipos de cuantizacion | INT8 (model.int8.onnx); pesos safetensors en el repo |
| Idiomas soportados | aii, div, ell, grc, hbo, heb, hye, hyw, kat, nqo, pnt, rmn, syc, syr, tzm, xmf, ydd |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo se construye sobre YellowMIST-Encoder-15M-OA, un encoder de caracteres de 15 millones de parametros. Sobre la representacion del encoder se anaden dos cabezas pequenas: una que predice el signo de puntuacion que sigue a cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que determina si el caracter es mayuscula. Al operar a nivel de caracter, evita las limitaciones de los tokenizadores subword con ortografias no estandar.

El entrenamiento consistio en 40.000 pasos con lotes de 64 fragmentos de hasta 256 caracteres extraidos del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma), con la puntuacion eliminada y el texto en minusculas. Los idiomas se muestrean en proporcion al tamano de su texto elevado a la potencia 0,3, lo que equilibra la representacion de idiomas con pocos datos. El modelo aprende `;` y `:` como comas (salvo el signo de interrogacion griego), mientras que comillas, parentesis y guiones se dejan intactos. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Restauracion de puntuacion: inserta el signo correcto tras cada caracter segun el idioma, incluyendo marcas propias de cada escritura (danda para hindi, ። y ፣ para amharico, ، y ؟ para escritura arabe, etc.).
- Truecasing: restaura las mayusculas donde la escritura las contempla.
- Procesamiento a nivel de caracter: tolera ortografias inusuales y ausencia de marcas de tono.
- Soporte multilingue para 17 codigos de idioma en el grupo de escrituras griega, hebrea, georgiana, armenia y thaana.
- Inferencia en dispositivo: ejecucion en CPU mediante ONNX Runtime con pesos INT8.
- Integracion via libreria yellowmist (Python, JavaScript, CLI) que selecciona automaticamente la region adecuada por idioma.
- No dispone de tool calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un sistema de reconocimiento del habla que produce texto sin puntuacion ni mayusculas, el modelo restaura ambos en fragmentos de hasta 255 caracteres, mejorando la legibilidad de subtitulos y actas.
- Normalizacion de mensajes de chat: en aplicaciones de mensajeria donde los usuarios escriben en minusculas y sin puntuar, el modelo puede reformatear el texto antes de almacenarlo o mostrarlo en un visor de conversaciones.
- Preprocesado para traduccion automatica: insertar puntuacion y mayusculas antes de pasar el texto a un traductor mejora la calidad de la segmentacion de frases en el sistema downstream.
- Indexacion y busqueda de texto: restaurar la puntuacion facilita la division en frases y la construccion de indices para motores de busqueda sobre corpus sin formato.
- Accesibilidad: convertir salida de dictado o lectores de pantalla en texto puntuado para usuarios con discapacidad visual que consumen contenido via sintesis de voz.
- Edicion y publicacion de textos historicos: para lenguas como grc (griego antiguo) o hbo (hebreo biblico) presentes en el corpus, el modelo puede asistir en la puntuacion de transcripciones digitalizadas.
- Procesamiento en dispositivos con recursos limitados: al ejecutarse en CPU con ONNX Runtime INT8, es adecuado para aplicaciones moviles o embedded donde no hay GPU disponible.

## Benchmarks y rendimiento

Resultados sobre documentos web reservados del corpus YellowMIST (nunca usados en entrenamiento), con entrada en minusculas y sin puntuacion. F1 de puntuacion exige el signo correcto en la posicion correcta.

| Metrica | Valor |
|---|---|
| F1 medio de puntuacion | 53,2 % |
| F1 medio de mayusculas | 79,4 % |

Comparativa con XLM-RoBERTa (1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase, ~18 veces mayor):

| Idioma | Puntuacion (este modelo) | Puntuacion (XLM-R) | Mayusculas (este modelo) | Mayusculas (XLM-R) |
|---|---|---|---|---|
| ell_Grek | 68,0 % | 61,2 % | 84,7 % | 81,8 % |

Resultados por idioma (F1 de puntuacion y mayusculas, marcas en test):

| Idioma | F1 puntuacion | F1 mayusculas | Marcas en test |
|---|---|---|---|
| kat_Geor | 66,2 % | no disponible | 2339 |
| hyw_Armn | 57,1 % | 74,4 % | 1553 |
| ydd_Hebr | 55,0 % | no disponible | 1304 |
| grc_Grek | 62,7 % | 89,5 % | 1167 |
| hye_Armn | 57,5 % | 68,7 % | 1119 |
| ell_Grek | 60,0 % | 73,6 % | 1045 |
| heb_Hebr | 63,1 % | no disponible | 1043 |
| div_Thaa | 78,9 % | no disponible | 813 |
| xmf_Geor | 29,6 % | no disponible | 576 |
| hbo_Hebr | 13,6 % | no disponible | 535 |
| aii_Syrc | 57,5 % | no disponible | 80 |
| syr_Syrc | 64,8 % | no disponible | 55 |
| tzm_Tfng | 50,0 % | no disponible | 6 |
| pnt_Grek | 28,6 % | 90,9 % | 6 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en INT8; el modelo pesa aproximadamente 0,2 GB en el repositorio.
- GPU recomendadas: no requiere GPU; el diseno es para CPU. Cualquier GPU moderna puede ejecutarlo pero no aporta ventaja significativa.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y embedded.
- Opciones de despliegue: ONNX Runtime (recomendado, con model.int8.onnx), libreria yellowmist (Python, JavaScript, CLI), PyTorch para los pesos safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 15M de parametros en CPU con INT8, se espera latencia de milisegundos por fragmento de 255 caracteres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 puntuacion (ell_Grek) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-OA | 15M | 255 caracteres | 68,0 % | Apache 2.0 | Hugging Face, ONNX |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278M (18x) | no disponible | 61,2 % | no disponible | Hugging Face |
| Modelos de puntuacion basados en BERT multilingue | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- F1 de puntuacion medio del 53,2 %: la restauracion es imperfecta y puede introducir signos incorrectos, especialmente en idiomas con pocos datos (hbo_Hebr 13,6 %, xmf_Geor 29,6 %, pnt_Grek 28,6 %).
- Limitacion de contexto: solo procesa fragmentos de hasta 255 caracteres; textos mas largos deben dividirse en trozos cortados por espacios.
- `;` y `:` se aprenden como comas (salvo el signo de interrogacion griego), lo que puede alterar el significado en contextos donde estos signos son relevantes.
- Comillas, parentesis y guiones no se restauran; se dejan como estan.
- Idiomas con muy pocas marcas en test (tzm_Tfng con 6, pnt_Grek con 6, syr_Syrc con 55) ofrecen resultados poco fiables estadisticamente.
- Riesgo de alucinacion de puntuacion: al predecir signo por caracter, puede insertar marcas donde el texto original no las tenia.
- Sesgos: no se documentan sesgos especificos, pero la distribucion del corpus (documentos web) puede infrarrepresentar registros formales o historicos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el corpus de entrenamiento pueden tener condiciones adicionales no detalladas.
- No soporta tool calling, agentes ni multi-step reasoning; es exclusivamente un modelo de clasificacion de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-OA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-OA
- Modelo de comparacion XLM-RoBERTa: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
