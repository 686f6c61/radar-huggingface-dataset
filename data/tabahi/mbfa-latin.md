# Tabahi/mbfa-latin

## Resumen
mbfa-latin (p4mbfa, grupo latin) es un modelo de alineacion forzada (forced alignment) y reconocimiento de fonemas basado en una CNN sin contexto, desarrollado por Tabahi dentro del proyecto zerzabar. Clasifica fotogramas de 5 ms a partir de un maximo de 120 ms de audio (campo receptivo de 38,9 ms), por lo que no puede aprender la fonotactica de ningun idioma concreto: la salida es local y la segmentacion se resuelve con un decodificador de Viterbi segmental sobre la secuencia de fonemas conocida.

El modelo cuenta con 14.875.189 parametros y tres cabezas: `ph` (208 etiquetas, tokens locales del grupo latin), `phg` (15 grupos de fonemas compartidos entre grupos de idiomas) y `tone` (22 tonos, presente pero no entrenado, ya que ningun idioma del grupo tiene capa tonal). Cubre 36 idiomas de escritura latina, incluidos espanol (es-419), portugues (pt-BR), ingles (en-US), frances, aleman, neerlandes, catalan, gallego y una cola de idiomas de menor recursos.

Es relevante como alternativa ligera y de codigo abierto para tareas de alineacion a nivel de fonema y palabra en pipelines TTS, ASR y correccion de pronunciacion, con puntuaciones publicadas sobre WildPhonemes y TIMIT y una licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sin contexto (context-free) para codificacion de fonemas y alineacion forzada; ventana clasificada de 120 ms, campo receptivo de 38,9 ms, paso de 5 ms |
| Parametros totales | 14.875.189 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 120 ms de audio por fotograma; la longitud total del audio no esta limitada por ventana, pero la segmentacion depende de la secuencia de fonemas proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 36: af, az, bs, ca, cs, cy, da, de, en-US, es-419, et, fi, fil, fr, ga, gl, hu, id, is, it, lb, lt, mi, ms, mt, nb, nl, pl, pt-BR, ro, sk, sl, sv, sw, tr, uz |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (inferencia) y checkpoint PyTorch Lightning (.ckpt, pickle) para reanudar entrenamiento |

## Arquitectura y entrenamiento
p4mbfa es el sucesor de CUPE / p3cupe. Se trata de una CNN que clasifica fotogramas individuales de 5 ms usando como maximo 120 ms de audio circundante, con lo que el campo receptivo efectivo es de 38,9 ms y el modelo queda limitado a evidencia acustica local. La salida se estructura en tres cabezas: `ph` con 208 etiquetas (tokens locales del grupo latin, incluyendo `<blank>`, `SIL`, `noise` y `<unk>`), `phg` con 15 grupos de fonemas compartidos por todos los grupos de idiomas y `tone` con 22 valores presente pero sin entrenar. Los limites entre fonemas se obtienen con un decodificador de Viterbi segmental sobre la secuencia de fonemas conocida, refinado a precision subfotograma en el cruce de posteriores vecinos.

Los pesos se entrenaron sobre FLEURS latin: 273,2 h del split de entrenamiento, 36 idiomas de escritura latina incluyendo ingles, con ruido de entrenamiento `noise_level` 0.05 (~26 dB SNR). El tronco y la cabeza `phg` parten del modelo `mbfa-fallback` (FLEURS, 63 idiomas sin ingles); `ph` y `tone` se entrenaron desde cero. El checkpoint seleccionado es el experimento `ma06a`, epoca 1, elegido por la metrica WildPhonemes `acc_25ms` en la mitad de ajuste (en, es, fr), mejor de 4 epocas. La mitad de holdout de WildPhonemes (hablantes de Common Voice con bordes de palabra corregidos manualmente) se uso solo para evaluacion, y TIMIT (400 clips de test) se puntuo una unica vez tras elegir el checkpoint; ni TIMIT ni Buckeye participaron en entrenamiento ni en seleccion. Las etiquetas corresponden a pronunciaciones de diccionario de zerzabar 0.1.7 (inventario gold `9438371ed6dd`), no a transcripciones foneticas de lo realmente pronunciado.

## Capacidades
- Alineacion forzada de audio con una secuencia de fonemas conocida, con marcas de inicio y fin por segmento en milisegundos.
- Reconocimiento de fonemas por fotograma mediante `aligner.encode(wav)`, que devuelve los log posteriores de las tres cabezas (`ph`, `phg`, `tone`).
- Segmentacion con precision subfotograma en los cruces de posteriores vecinos.
- Reconocimiento de bordes de palabra: la evaluacion se hace sobre inicios de palabra a 25 ms de tolerancia.
- Multiidioma: 36 idiomas de escritura latina, con inventario de tokens compartido dentro del grupo latin.
- Salida de grupos de fonemas compartidos (`phg`, 15 etiquetas) reutilizable entre grupos de idiomas.
- Integracion con zerzabar para la conversion texto -> tokens (`zerzabar.G2P().phonemize` y `zerzabar.lang_group_inventory.to_local`).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un modelo acustico discriminativo.

## Casos de uso
- Alineacion de transcripciones en TTS: dado un texto y su audio sintetizado, se obtiene el inicio y fin en milisegundos de cada fonema, lo que permite construir duraciones objetivo por fonema para modelos TTS o para validar la salida de un sintetizador.
- Correccion de pronunciacion en datasets de ASR: a partir de la transcripcion de referencia y el audio, se comparan las duraciones y fronteras alineadas con las esperadas y se marcan clips con anomalias o inserciones.
- Aprendizaje de idiomas y evaluacion de acento: la alineacion por fonema permite visualizar que fonemas se pronuncian con duraciones atipicas y senalar en que puntos el hablante se aparta de la pronunciacion de diccionario.
- Creacion de corpus foneticos etiquetados: procesando audio de Common Voice o FLEURS con la transcripcion de zerzabar se generan segmentaciones a nivel de fonema y palabra sin anotacion manual, utiles para entrenar o evaluar otros modelos acusticos.
- Subtitulado y sincronizacion a nivel de palabra: las marcas temporales por fonema y el criterio de inicio de palabra a 25 ms permiten anclar subtitulos o karaoke al audio con precision de decenas de milisegundos.
- Ajuste fino para un nuevo grupo de idiomas: reutilizando el tronco y la cabeza `phg` compartida del checkpoint de entrenamiento `ma06a`, se puede entrenar un grupo nuevo reconstruyendo `ph_head` y `tone_head` (`reset_fine_heads: true`), con un coste muy inferior al entrenamiento desde cero.
- Investigacion en fonetica computacional: el campo receptivo de 38,9 ms garantiza que las decisiones no incorporan fonotactica, lo que convierte al modelo en una sonda de evidencia acustica local para estudios de percepcion y coarticulacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `wild_acc_25ms_tune` (WildPhonemes, mitad de ajuste: en, es, fr) | 62,11 % |
| `wild_acc_25ms_holdout` (WildPhonemes, otra mitad de hablantes) | 61,03 % |
| `timit_f1_25ms` (400 clips de test, ingles) | 72,84 % |
| `timit_f1_10ms` (400 clips de test, ingles) | 54,41 % |
| `timit_abs_err_ms` (error absoluto medio de fronteras emparejadas) | 15,69 ms |

`wild_*` mide el porcentaje de inicios de palabra colocados dentro de la tolerancia de 25 ms respecto a la referencia revisada manualmente, sobre 36 idiomas que incluyen las 36 lenguas del grupo latin. Los datos de TIMIT corresponden a ingles, con el texto fonemizado por zerzabar 0.1.7 y alineado por el modelo. El checkpoint seleccionado sustituye al experimento `ma04a` epoca 6, que obtenia 59,38 % en WildPhonemes holdout y 71,72 % de F1@25 ms en TIMIT sobre los mismos clips. No se han publicado resultados de benchmarks en la informacion disponible para comparar frente a otros alineadores externos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion suministrada; con 14.875.189 parametros en `model.safetensors` (repo de 0,2 GB, incluyendo el checkpoint de entrenamiento), la carga en float32 ocupa en torno a 60 MB de pesos.
- GPU recomendadas: el modelo cabe sin dificultad en cualquier GPU consumer contemporanea (RTX 3060, RTX 4070, RTX 4090) y no requiere A100 ni H100.
- Uso en CPU: viable, al tratarse de una CNN con campo receptivo de 120 ms y paso de 5 ms; no se han publicado medidas de latencia.
- Opciones de despliegue: el codigo de referencia es el paquete `p4mbfa/` del repositorio `tabahi/bfa_models` mediante la clase `MbfaAligner`; no se han documentado integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El coste por segundo de audio puede estimarse en 200 fotogramas por segundo con independencia de la longitud total del audio, gracias al caracter local de la CNN.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbfa-latin | 14.875.189 | CNN sin contexto + decodificador de Viterbi segmental | 36 (grupo latin) | AGPL-3.0 | Hugging Face (`Tabahi/mbfa-latin`) |
| mbfa-fallback | no disponible | Mismo tronco y cabeza `phg`, entrenado en FLEURS con 63 idiomas sin ingles | 63 | no disponible | Hugging Face (referenciado como origen del tronco) |
| ma04a epoca 6 (experimento previo) | no disponible | Mismo esquema, sustituido por `ma06a` | grupo latin | no disponible | Referenciado en la model card |
| CUPE / p3cupe | no disponible | Predecesor del mismo enfoque | no disponible | no disponible | Referenciado en la model card |
| Otros alineadores forzados (MFA, WhisperX) | no disponible | No evaluados en la informacion suministrada | no disponible | no disponible | No disponible |

No se dispone en la informacion suministrada de comparativas directas con alineadores como Montreal Forced Aligner o soluciones basadas en Whisper; la unica referencia interna es la del predecesor del mismo grupo de autor.

## Limitaciones y advertencias
- Licencia AGPL-3.0: el uso en productos o servicios en red obliga a liberar el codigo correspondiente bajo los terminos de la AGPL; no es apta para integracion propietaria sin revision legal.
- El modelo requiere la secuencia de fonemas como entrada: no transcribe audio libre, solo alinea una secuencia conocida.
- Las etiquetas son pronunciaciones de diccionario generadas por zerzabar 0.1.7, no transcripciones foneticas reales, por lo que puede penalizar variantes de pronunciacion o acentos que se aparten del inventario.
- La cabeza de tonos (`tone`, 22 etiquetas) esta presente pero no entrenada en este grupo: no se deben interpretar sus salidas.
- La ventana maxima de 120 ms con campo receptivo de 38,9 ms implica que la calidad depende de evidencia acustica local, sin modelar la fonotactica ni la prosodia global.
- Otros miembros del grupo de idiomas distintos de los 36 indicados pueden alinearse segun el mapeo de zerzabar, pero no se han probado.
- El error absoluto medio de fronteras en TIMIT es de 15,69 ms, y F1@10 ms cae al 54,41 %, cifras insuficientes para aplicaciones que requieran resolucion superior a diez milisegundos.
- El checkpoint `.ckpt` de entrenamiento es un pickle: segun advierte el propio autor, solo debe cargarse si se confia en el repositorio.
- No hay informacion sobre sesgos por idioma o variedad dialectal, ni sobre el reparto de horas por idioma dentro de las 273,2 h de FLEURS latin; es razonable esperar un rendimiento peor en los idiomas con menos datos del grupo (por ejemplo, lb, mi, is, ga o mt).
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe el riesgo de forzar fronteras optimistas cuando la secuencia de fonemas proporcionada no coincide con el audio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tabahi/mbfa-latin
- Repositorio de codigo de inferencia (`p4mbfa/`): https://github.com/tabahi/bfa_models
- Proyecto zerzabar (G2P e inventarios de idiomas): https://github.com/tabahi/zerzabar
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/google/fleurs
- DOI del modelo: 10.57967/hf/12101
- WildPhonemes: no disponible como enlace en la informacion suministrada
- TIMIT: no disponible como enlace en la informacion suministrada
- El unico resultado adicional de la busqueda web (Google Translate) no esta relacionado con el modelo y se descarta.
