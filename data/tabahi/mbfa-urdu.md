# Tabahi/mbfa-urdu

## Resumen
`Tabahi/mbfa-urdu` es un modelo de alineamiento forzado (*forced alignment*) de fonemas y codificador de caracteristicas foneticas basado en una CNN sin contexto, desarrollado por Tabahi como instancia especializada para urdu (abjad) dentro del ecosistema `zerzabar`. No es un modelo generativo: recibe audio de 16 kHz y una secuencia de telefonos predefinida, y produce marcas temporales por segmento con precision por debajo de la trama de 5 ms. El modelo pertenece a la familia `p4mbfa` (sucesora de CUPE / p3cupe) y cuenta con 14.757.314 parametros almacenados en safetensors.

La arquitectura usa un campo receptivo de 38,9 ms y clasifica cada trama a partir de como maximo 120 ms de audio, de modo que no puede aprender restricciones fonotacticas dependientes del contexto amplio de la lengua. Las fronteras de telefono se obtienen mediante un decodificador de Viterbi segmental sobre la secuencia de telefonos conocida, refinado a precision sub-trama en el cruce de posteriores vecinos. Incorpora tres cabeceras: `ph` (93 etiquetas: tokens locales del grupo abjad, incluyendo `<blank>`, `SIL`, `noise` y `<unk>`), `phg` (15 grupos foneticos compartidos entre grupos linguisticos) y `tone` (22 valores compartidos, presenta pero no entrenada).

Entrenado sobre FLEURS Urdu (6,3 h), seleccionado en WildPhonemes con 67,31 % de acierto de arranque de palabra dentro de 25 ms en la mitad de ajuste y 67,33 % en *holdout*. Es relevante ahora porque representa un componente ligero (repo de 0,1 GB) orientado a produccion de transcripciones temporalmente precisas y a la creacion de datos foneticos por idioma, y porque el grupo abjad permite reutilizacion cruzada entre lenguas escritas con alfabeto consonantico. Solo tiene 54 descargas y 2 *likes* en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sin contexto (context-free) para clasificacion de tramas con cabeceras `ph`, `phg` y `tone`; decodificacion Viterbi segmental |
| Parametros totales | 14.757.314 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; campo receptivo de 38,9 ms y como maximo 120 ms de audio |
| Tipos de cuantizacion | no disponible (solo se documenta `model.safetensors` en precision de entrenamiento) |
| Idiomas soportados | ur (urdu) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors; checkpoint de entrenamiento `.ckpt` PyTorch Lightning (pickle) en el repo |

## Arquitectura y entrenamiento
El modelo es un codificador CNN de fonemas sin contexto (`p4mbfa`, sucesor de CUPE / p3cupe) para el grupo linguistico **abjad** de `zerzabar`. Cada trama de 5 ms se clasifica a partir de un maximo de 120 ms de audio, con un campo receptivo de 38,9 ms; por construccion, no puede aprender la fonotactica completa de una lengua. Las fronteras de telefono se obtienen con un decodificador de Viterbi segmental sobre la secuencia de telefonos conocida, refinado a precision sub-trama en el cruce de posteriores vecinos. Hay tres cabeceras: `ph` (93 etiquetas), `phg` (15 grupos foneticos compartidos) y `tone` (22 valores compartidos, presentes pero no entrenados, ya que ninguna lengua del grupo abjad tiene capa de tono).

Segun la model card, se parte de `mbfa-abjad` (FLEURS: arabe, persa, pashtun, sindhi y urdu) y se ajusta solo con Urdu. El entrenamiento usa el split de entrenamiento de FLEURS Urdu con 6,3 h y `noise_level` 0,02. El checkpoint corresponde al experimento `mu01a`, epoca 2, seleccionado entre 5 epocas por acierto WildPhonemes de arranque de palabra dentro de 25 ms en la mitad de ajuste. La seleccion de checkpoint usa WildPhonemes (grabaciones de Common Voice con bordes de palabra corregidos manualmente) en la mitad de hablantes que sintoniza; la otra mitad es *holdout*. La propia model card advierte que Urdu esta presente en entrenamiento y sintonizacion, por lo que su metrica no representa una lengua no vista. Las etiquetas no son transcripciones foneticas de lo dicho, sino pronunciaciones de diccionario de `zerzabar` 0.1.7 (inventario oro `9438371ed6dd`). No se documentan datos de RLHF, DPO ni cuantizacion.

## Capacidades
- Codificacion de fonemas por trama de 5 ms para el grupo abjad.
- Alineamiento forzado (*forced alignment*) de una secuencia de telefonos conocida sobre audio de 16 kHz mono.
- Segmentacion de fonemas con fronteras refinadas a precision sub-trama.
- Salida de posteriores por trama para las tres cabeceras (`ph`, `phg`, `tone`) mediante `aligner.encode(wav)`.
- Reutilizacion potencial con otras lenguas del grupo abjad, ya que `zerzabar` mapea todos los miembros a los mismos tokens; segun la model card, "untested".
- No es un modelo generativo: no hay generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, modo *thinking*, audio generativo ni capacidades multilingues fuera de los tokens del grupo abjad.

## Casos de uso
- Alineamiento de transcripciones de voz en productos de ASR para urdu: dado un audio y la secuencia de telefonos que produce el componente G2P (`zerzabar.G2P().phonemize`), el modelo devuelve `token`, `start_ms` y `end_ms` por segmento, lo que permite subtitulado o resaltado de palabras sincronizado.
- Creacion de datos foneticos etiquetados temporalmente para entrenar o evaluar modelos de reconocimiento de voz en urdu: la salida de `aligner.encode(wav)` da posteriores por trama que pueden usarse como pseudoetiquetas o como referencia de alineamiento.
- Verificacion de pronunciacion en herramientas de aprendizaje de idiomas: al comparar la secuencia de telefonos esperada con las marcas temporales obtenidas, se detectan segmentos omitidos o desplazados.
- Evaluacion y *benchmarking* de pipelines G2P: con WildPhonemes como referencia humana, el modelo mide la coincidencia de arranques de palabra dentro de 25 ms (67,31 % en ajuste y 67,33 % en *holdout*), util para comparar inventarios o versiones de `zerzabar`.
- Fuerza bruta de diccionarios foneticos sobre corpus de Common Voice: al procesar clips ya transcritos en bloque, se generan alineamientos por palabra y telefono sin necesidad de un modelo de ASR completo.
- Despliegue en entornos con poca memoria: el repo ocupa 0,1 GB y el modelo tiene 14,7 M de parametros, por lo que puede ejecutarse en CPU para procesar lotes de audio en un servidor modesto.
- Reentrenamiento del tronco para una nueva lengua del grupo abjad: la model card indica que, cargando el checkpoint `.ckpt` y con `reset_fine_heads: true`, se reconstruyen `ph_head` y `tone_head` para un grupo nuevo y se conserva el tronco y la cabecera `phg` compartida.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `wild_acc_25ms_tune` | 67,31 |
| `wild_acc_25ms_holdout` | 67,33 |

`wild_*` mide el porcentaje de arranques de palabra colocados dentro de la tolerancia de 25 ms respecto a la referencia revisada por humanos en WildPhonemes (Common Voice, nunca usado en entrenamiento). La mitad de hablantes selecciono el checkpoint y la otra mitad es *holdout*. Segun la model card, `mbfa-abjad` obtiene 67,18 en los mismos clips de retencion de Urdu, por lo que ambos son equivalentes en esta prueba. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros, que no aplican a un modelo de alineamiento forzado.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 14,7 M de parametros en safetensors (repo de 0,1 GB) el peso reside holgadamente en memoria, pero no se documenta la huella exacta ni la cuantizacion.
- GPU recomendadas: no disponibles; no se especifican modelos de GPU en la model card ni en los metadatos.
- Cabe en GPU de consumo: no disponible como dato declarado; por tamano, 14,7 M de parametros estan dentro del rango de cualquier GPU moderna, pero no hay confirmacion del autor.
- Opciones de despliegue: inferencia oficial mediante la libreria `p4mbfa` del repositorio `https://github.com/tabahi/bfa_models` (`p4mbfa.inference.MbfaAligner.from_pretrained("Tabahi/mbfa-urdu")`), que descarga solo `config.json` y `model.safetensors`; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WildPhonemes Urdu (25 ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tabahi/mbfa-urdu` | 14.757.314 | campo receptivo 38,9 ms; max. 120 ms | 67,33 (holdout) | AGPL-3.0 | Hugging Face, repo 0,1 GB |
| `mbfa-abjad` | no disponible | no disponible | 67,18 en los mismos clips de retencion de Urdu | no disponible | citado en la model card, no enlazado |
| CUPE / p3cupe (familia previa) | no disponible | no disponible | no disponible | no disponible | mencionado como predecesor de `p4mbfa` |
| WildPhonemes | no aplica (conjunto de datos) | no aplica | referencia humana revisada | no disponible | usado para ajuste y evaluacion |

La model card solo compara con `mbfa-abjad` (67,18 frente a 67,33) y menciona CUPE / p3cupe como predecesor arquitectonico. No hay datos publicados de competidores como MFA o Montreal Forced Aligner en la informacion disponible, por lo que la comparativa se limita a los elementos citados.

## Limitaciones y advertencias
- El modelo no asigna la misma precision a todas las lenguas: solo fue entrenado y ajustado sobre Urdu; el uso con otros miembros del grupo abjad esta "untested" segun la propia model card.
- La metrica de Urdu no es una medida de generalizacion a una lengua no vista, porque Urdu esta presente en entrenamiento y en la mitad de ajuste de WildPhonemes.
- Las etiquetas son pronunciaciones de diccionario de `zerzabar` 0.1.7 (inventario `9438371ed6dd`), no transcripciones foneticas de lo que realmente se dijo; la exactitud depende de la calidad del G2P previo.
- El modelo solo produce alineamientos sobre una secuencia de telefonos conocida; no reconoce voz ni genera texto, por lo que no sirve como ASR completo.
- La cabecera `tone` (22 valores) esta presente pero no entrenada: ningun idioma del grupo abjad tiene capa de tono.
- La licencia AGPL-3.0 impone obligaciones de copyleft incluso en uso en red: debe revisarse si se integra en un servicio compartido.
- El checkpoint `ckpt/urdu_fleurs6h_mu01a_e2_wild_acc_25ms=67.31.ckpt` es un pickle de PyTorch Lightning; la model card advierte que solo debe cargarse si se confia en el repositorio.
- Requiere `zerzabar` 0.1.7 o posterior (17 tokens mas que la version previa; 93 etiquetas).
- No se documentan sesgos, tasas de alucinacion, cuantizaciones, hardware probado ni latencias; cualquier estimacion de rendimiento en produccion debe obtenerse por medicion propia.
- El audio de entrada debe ser mono a 16000 Hz; no se documenta soporte para otras frecuencias de muestreo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tabahi/mbfa-urdu
- Repositorio de inferencia y entrenamiento (`p4mbfa/`): https://github.com/tabahi/bfa_models
- Ecosistema `zerzabar` (G2P y diccionarios de telefonos): https://github.com/tabahi/zerzabar
- Conjunto de datos de entrenamiento (FLEURS): https://huggingface.co/datasets/google/fleurs
- Checkpoint de entrenamiento: `Tabahi/mbfa-urdu` -> archivo `ckpt/urdu_fleurs6h_mu01a_e2_wild_acc_25ms=67.31.ckpt`
- WildPhonemes: citado en la model card como conjunto de ajuste y evaluacion; no se proporciona enlace en la informacion disponible.
