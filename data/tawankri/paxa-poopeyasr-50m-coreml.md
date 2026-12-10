# tawankri/paxa-poopeyasr-50m-coreml

## Resumen

Paxa PoopeyASR 50M Core ML es una conversión no oficial del modelo de reconocimiento automático del habla Paxa PoopeyASR 50M, desarrollado originalmente por Paxa Labs, al formato Core ML de Apple. La conversión la firma el usuario tawankri y está pensada para integrarse en VisaiThai, una aplicación de macOS para dictado en tailandés e inglés. El modelo original es un sistema CTC sobre caracteres de aproximadamente 50 millones de parámetros que transcribe audio en tailandés e inglés.

El modelo resuelve el problema del dictado local en dispositivos Apple sin depender de servicios en la nube. Al estar empaquetado como Core ML, puede ejecutarse sobre el Neural Engine, la GPU o la CPU del Mac, con un consumo de memoria muy contenido (en torno a 100-105 MB en el Neural Engine en la variante FP16). La conversión divide el grafo en una red de frames y un lector de sílabas, y ofrece dos variantes: pesos FP16 (102 MB) y pesos INT8 (52 MB).

Es relevante ahora porque demuestra un patrón de despliegue de ASR ligero y local en el ecosistema Apple, con cuantización INT8 que mantiene la precisión (diferencia de CER inferior a 0,3 puntos frente a FP16) y un rendimiento notable en el Neural Engine (7 ms por llamada de encoder en FP16). El modelo base mantiene su licencia CC BY-SA 4.0, por lo que la copia convertida conserva la cláusula ShareAlike.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre caracteres (reconocimiento del habla); conversión empaquetada como dos grafos Core ML (red de frames y lector de sílabas) |
| Parametros totales | aproximadamente 50 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa la locución completa, releyéndola cada 0,64 s) |
| Tipos de cuantizacion | FP16 (102 MB) e INT8 lineal simétrica por canal de salida con cómputo FP16 (52 MB) |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); código con avisos Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`), con `visai_model.json`, tokenizador y assets de front-end |

## Arquitectura y entrenamiento

El modelo original es un sistema de reconocimiento del habla con decodificación CTC sobre caracteres, de unos 50 millones de parámetros, entrenado por Paxa Labs para tailandés e inglés. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos deben consultarse en el paper original (arXiv:2612.05198) y en el repositorio de código de Paxa Labs.

La conversión a Core ML, realizada con coremltools 9.0 en formato ML Program con objetivo mínimo macOS 15 y cómputo FP16, sustituye el grafo único de clip completo por dos grafos: una red de frames con funciones estáticas por bucket de longitud (`f250`, `f500`, `f1000`, `f1500`) y un lector de sílabas con funciones `r32`, `r64`, `r128`, `r192` y máscaras de clave. Las entradas se rellenan hasta el siguiente bucket. El front-end de audio se calcula en Swift a partir de los parámetros originales (`Assets/frontend.bin`). La variante INT8 aplica cuantización `linear_symmetric` por canal de salida con `optimize.coreml` y solo se conserva si su CER se mantiene dentro de 0,3 puntos del FP16. Los pesos originales no se han reentrenado.

## Capacidades

- Reconocimiento automático del habla en tailandés e inglés con salida de texto a nivel de carácter (CTC).
- Transcripción de locuciones completas con relectura periódica cada 0,64 s mientras se habla.
- Ejecución local en Mac sobre Neural Engine, GPU o CPU, con selección del compute unit.
- Dos variantes de precisión: FP16 (mayor fidelidad) e INT8 (menor huella, 52 MB).
- Integración con la aplicación VisaiThai mediante descarga desde el repositorio o importación de carpeta de modelo.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá del ASR ni modo de razonamiento.

## Casos de uso

- Dictado local en macOS: la aplicación VisaiThai usa el modelo para transcribir voz a texto en tailandés e inglés sin enviar audio a la nube, aprovechando el Neural Engine para baja latencia (7 ms por llamada de encoder en FP16).
- Subtitulado y transcripción de reuniones en tailandés: el modelo procesa la locución completa releyéndola cada 0,64 s, lo que encaja con flujos de transcripción continua en el escritorio.
- Asistentes de voz para aplicaciones Mac: al ejecutarse como Core ML con ~100 MB de memoria pico en el Neural Engine, puede convivir con otras tareas del sistema en equipos de 8 GB.
- Accesibilidad: dictado para usuarios con dificultades motoras en entornos Apple, con la ventaja de que el procesamiento es local y no requiere conectividad.
- Prototipado de ASR bilingüe tailandés-inglés: investigadores pueden evaluar el modelo base y su conversión Core ML sobre el split de test FLEURS th_th con el scorer de VisaiThai.
- Despliegue en dispositivos con recursos limitados: la variante INT8 de 52 MB permite empaquetar el modelo en aplicaciones con restricciones de tamaño, manteniendo un CER cercano al FP16 (9,06 frente a 9,09 en Neural Engine).
- Evaluación comparativa de backends: útil para medir el impacto de Neural Engine, GPU y CPU en latencia y memoria sobre el mismo modelo.

## Benchmarks y rendimiento

Resultados sobre 100 clips del split de test FLEURS Thai (google/fleurs th_th, CC BY 4.0), con el scorer de VisaiThai (CER sobre caracteres). "Original" se refiere al modelo original en su framework (PyTorch/NeMo) sobre CPU Linux, con los mismos clips y scorer.

| Variante | Compute unit | CER original | CER Core ML | Encoder ms p50 | Ops en ANE | Memoria pico MB |
|---|---|---|---|---|---|---|
| fp16 | Neural Engine | 9,04 | 9,09 | 7,04 | 96,8 % | 105 |
| fp16 | GPU | 9,04 | 9,03 | 17,12 | - | 190 |
| fp16 | CPU | 9,04 | 9,06 | 41,01 | - | 1518 |
| w8 | Neural Engine | 9,04 | 9,06 | 23,71 | 80,0 % | 100 |
| w8 | GPU | 9,04 | 9,01 | 24,73 | - | 204 |
| w8 | CPU | 9,04 | 9,01 | 35,36 | - | 1514 |

El compute unit recomendado por el autor es el Neural Engine, donde el FP16 ejecuta el 96,8 % de las operaciones en la ANE con 7 ms por llamada de encoder. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser aplicables a un modelo ASR.

## Requisitos de hardware

- Memoria pico medida en Apple M1 de 8 GB: 105 MB (FP16 en Neural Engine), 190 MB (FP16 en GPU), 1518 MB (FP16 en CPU), 100 MB (INT8 en Neural Engine), 204 MB (INT8 en GPU), 1514 MB (INT8 en CPU).
- Hardware objetivo: Mac con Apple Silicon y macOS 15 o superior (objetivo mínimo de despliegue de la conversión).
- Cabe en equipos de consumo: el ejemplo de referencia es un Apple M1 con 8 GB de RAM.
- Compute units soportados: Neural Engine, GPU y CPU, seleccionables en la aplicación VisaiThai.
- Despliegue: aplicación VisaiThai (descarga desde el repositorio o importación de carpeta de modelo). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es Core ML.
- Latencia: encoder de 7,04 ms p50 en FP16 sobre Neural Engine; 17,12 ms en GPU y 41,01 ms en CPU. En INT8: 23,71 ms en Neural Engine, 24,73 ms en GPU y 35,36 ms en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparación natural sería con el modelo original `paxalabs/paxa-poopeyasr-50m` en PyTorch/NeMo, que sirve de referencia de precisión (CER 9,04 en el conjunto evaluado) y de licencia (CC BY-SA 4.0). Otros ASR ligeros multilingües o específicos de tailandés no están documentados en la información disponible.

| Modelo | Parametros | Contexto | CER (FLEURS th) | Licencia | Formato |
|---|---|---|---|---|---|
| Paxa PoopeyASR 50M Core ML (este) | ~50 M | no disponible | 9,01-9,09 | CC BY-SA 4.0 | Core ML |
| Paxa PoopeyASR 50M original | ~50 M | no disponible | 9,04 | CC BY-SA 4.0 | PyTorch/NeMo |
| Otros ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por los autores originales; la responsabilidad de validación recae en quien la despliega.
- Idiomas limitados a tailandés e inglés; no se documenta soporte de otros idiomas.
- El CER medido ronda el 9 % en FLEURS Thai, por lo que la precisión no es perfecta y puede degradarse en dominios, acentos o condiciones de audio distintas al conjunto de evaluación.
- La variante INT8 solo se conserva si su CER se mantiene dentro de 0,3 puntos del FP16; aun así, puede haber diferencias de transcripción frente al modelo original.
- Requiere macOS 15 o superior y hardware Apple; no es portable a otras plataformas sin reconversión.
- Licencia CC BY-SA 4.0 con cláusula ShareAlike: las obras derivadas deben distribuirse bajo la misma licencia, lo que condiciona el uso comercial y la redistribución.
- Riesgo de alucinación y errores de normalización textual: el scorer de VisaiThai aplica un normalizador de texto propio, por lo que los resultados pueden no ser directamente comparables con otros evaluadores.
- No se documentan sesgos específicos, pero al ser un modelo entrenado por un tercero, pueden existir sesgos en la cobertura dialectal o de género no recogidos en la información disponible.
- No apto para usos críticos sin validación humana (por ejemplo, transcripción médica o legal) dada la tasa de error observada.

## Enlaces

- Hugging Face (conversión Core ML): https://huggingface.co/tawankri/paxa-poopeyasr-50m-coreml
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paper: https://arxiv.org/abs/2612.05198
- Código: https://github.com/paxalabs/paxa-poopeyasr
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
