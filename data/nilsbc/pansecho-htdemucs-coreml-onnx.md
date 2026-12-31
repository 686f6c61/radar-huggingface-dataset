# nilsbc/pansecho-htdemucs-coreml-onnx

## Resumen

`pansecho-htdemucs-coreml-onnx` es una conversion de formato de los modelos HTDemucs, HTDemucs 6s y HTDemucs FT de Meta, preparada por el usuario nilsbc para ejecutarse en el proveedor Core ML de ONNX Runtime. No es un modelo nuevo: los pesos son identicos a los originales, pero se ha reorganizado la red para que la transformada de Fourier quede fuera del grafo y Core ML pueda procesar el modelo completo en una sola pieza.

El modelo resuelve separacion de fuentes musicales (source separation) en audio a 44,1 kHz estereo, extrayendo pistas de bateria, bajo, otros y voz (o guitarra y piano en la variante de 6 stems). La conversion esta pensada para la aplicacion PansEcho en Macs con Apple Silicon, que descarga el fichero solo cuando el usuario lo solicita.

La relevancia practica es que permite ejecutar HTDemucs accelerado por GPU en Apple Silicon con ONNX Runtime, con una fidelidad numerica verificada de -115 a -127 dB frente a la red original de Meta en doble precision, y un tiempo de ejecucion de 0,07 a 0,08 s por cada 7,8 s de audio en un M4 Max. No hay datos publicados de entrenamiento ni benchmarks propios: es una conversion con fines de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (transformer hibrido sobre espectrograma) convertido a ONNX para Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 7,8 s a 44,1 kHz estereo |
| Tipos de cuantizacion | no disponible; pesos en float32 |
| Idiomas soportados | no aplica (modelo de audio) |
| Licencia | research-use-only (pesos de Meta, no cubiertos por MIT) |
| Formato de pesos | ONNX (seis ficheros .onnx; entre 116 MB y 177 MB cada uno) |

## Arquitectura y entrenamiento

HTDemucs es una arquitectura hibrida que combina un encoder-decoder en el dominio temporal con un transformer aplicado sobre el dominio frecuencial del espectrograma. En esta conversion, la transformada de Fourier queda fuera del grafo ONNX: la entrada se compone de dos tensores, `mix` (forma [1, 2, 343980]) y `spec` (forma [1, 4, 2048, 336], con partes real e imaginaria como canales, n_fft 4096, hop 1024, ventana Hann periodica normalizada). La salida devuelve `freq` ([1, S*4, 2048, 336]) y `time` ([1, S*2, 343980]), y cada stem se reconstruye invirtiendo su parte de `freq` mas su parte de `time`.

La conversion no cambia los numeros de los pesos. Las adaptaciones son estructurales: las convoluciones 1D largas se ejecutan como filas de bloques, las matrices del transformer se reescriben como convoluciones 1x1 y las medias sobre millones de valores se calculan en dos pasos, porque Core ML a veces obtenia resultados erroneos con la GPU cargada. Los modelos originales fueron entrenados por Meta; el repositorio no proporciona datos sobre tokens, composicion del dataset ni si hubo RLHF o DPO, y no es aplicable: el autor indica que HTDemucs y HTDemucs FT se entrenaron sobre MUSDB18, de uso educativo.

El repositorio incluye seis ficheros: `htdemucs_nostft.onnx` (4 stems, 176,6 MB), `htdemucs_6s_nostft.onnx` (6 stems, 116,3 MB) y cuatro ficheros de HTDemucs FT, uno por stem (drums, bass, other, vocals), de 176,6 MB cada uno. HTDemucs FT son cuatro redes, cada una especializada en un stem; se toma de cada red solo su stem correspondiente.

## Capacidades

- Separacion de fuentes musicales en cuatro stems (bateria, bajo, otros, voz) con HTDemucs y HTDemucs FT.
- Separacion en seis stems (anade guitarra y piano) con HTDemucs 6s.
- Procesamiento de audio estereo a 44,1 kHz con ventana fija de 7,8 s y formas de tensor fijas (float32).
- Inferencia accelerada por GPU en Apple Silicon mediante el proveedor Core ML de ONNX Runtime.
- Integracion en aplicaciones de escritorio con descarga bajo demanda del fichero de modelo (caso PansEcho).
- No soporta tool calling, agentes, razonamiento multilingue ni vision: es un modelo puramente de audio-a-audio.

## Casos de uso

- Aplicaciones de escritorio de separacion de pistas en macOS: PansEcho descarga el ONNX solo cuando el usuario pide separar una cancion y ejecuta la red en la GPU del Mac; la ventana fija de 7,8 s permite trocear pistas largas en bloques consecutivos.
- Karaoke y eliminacion de voz en editores de audio para consumidor: usando el stem `vocals` de HTDemucs FT se obtiene la voz aislada y el resto como instrumental, con la fidelidad numerica de la conversion (-115 a -127 dB respecto a la red original).
- Produccion musical y remezclas: la variante de 6 stems separa guitarra y piano ademas de los cuatro stems base, adecuada para extraer lineas concretas antes de re-procesarlas en un DAW.
- Preprocesado de datasets musicales: procesado por lotes de canciones con ONNX Runtime para generar stems limpios con los que entrenar o evaluar modelos de transcripcion o etiquetado.
- Investigacion en music information retrieval: experimentos reproducibles en Mac con Apple Silicon, evitando dependencias de PyTorch y usando la version de Core ML para benchmarking comparativo.
- Herramientas de analisis de mezcla: calculo de energia por stem en 7,8 s consecutivos (0,07-0,08 s de inferencia por bloque en M4 Max) para detectar cambios de instrumentacion o analizar la estructura de una cancion.
- Prototipado rapido en entornos sin GPU dedicada: al ejecutarse en el proveedor Core ML, permite probar HTDemucs en portatiles Apple sin CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la fidelidad numerica de la conversion frente a la red original de Meta en doble precision:

| Metrica | Valor |
|---|---|
| Diferencia maxima respecto a Meta en doble precision | -115 a -127 dB |
| Diferencia en el stem piano casi silencioso (cancion de prueba) | -90 dB |
| Tiempo de inferencia por red (7,8 s de audio, M4 Max) | 0,07-0,08 s |
| Entorno medido | M4 Max, macOS 26, ONNX Runtime 1.30.0 |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ha medido en Apple Silicon con Core ML, no con CUDA. Los ficheros van de 116 MB a 177 MB cada uno, por lo que la memoria necesaria es pequena.
- GPU recomendadas: Apple Silicon con GPU compatible con Core ML (medido en M4 Max); otras macros y versiones de macOS no se probaron.
- Compatibilidad con GPU de consumidor: no hay datos para RTX, A100 o H100; el formato es ONNX, por lo que podria ejecutarse con otros proveedores de ONNX Runtime, pero no esta verificado.
- Opciones de despliegue: ONNX Runtime con el proveedor Core ML (probado); otros proveedores (CUDA, CPU, DirectML) no estan documentados.
- Latencia y throughput: 0,07-0,08 s por red para 7,8 s de audio (HTDemucs y HTDemucs FT individuales). HTDemucs FT requiere ejecutar cuatro redes, una por stem, con lo que el coste se multiplica aproximadamente por cuatro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| pansecho-htdemucs-coreml-onnx | no disponible | 7,8 s, 44,1 kHz estereo | ONNX (Core ML) | research-use-only | Conversion de HTDemucs para Apple Silicon |
| HTDemucs original (Meta) | no disponible | 7,8 s, 44,1 kHz estereo | PyTorch | pesos research-use-only, codigo MIT | Referencia de fidelidad; requiere PyTorch |
| HTDemucs FT original (Meta) | no disponible | 7,8 s, 44,1 kHz estereo | PyTorch | pesos research-use-only, codigo MIT | Cuatro redes, una por stem; fidelidad mayor en cada stem |
| HTDemucs 6s original (Meta) | no disponible | 7,8 s, 44,1 kHz estereo | PyTorch | pesos research-use-only, codigo MIT | Seis stems (anade guitarra y piano) |

No se dispone de datos de parametros, contexto ni benchmarks de ninguno de los modelos comparados en la informacion proporcionada; los modelos de Meta se listan como referencia de origen, no como comparativa de rendimiento.

## Limitaciones y advertencias

- Licencia restringida: los pesos no estan cubiertos por la licencia MIT del codigo de Demucs; el autor de Meta indico que son "solo para propositos cientificos". El uso comercial queda fuera del ambito de la licencia y debe evaluarse caso por caso.
- HTDemucs y HTDemucs FT se entrenaron sobre MUSDB18, de uso educativo, lo que anade una restriccion adicional sobre el uso de los pesos.
- El repositorio no esta hecho ni avalado por Meta.
- Formas de tensor fijas: la entrada debe ser exactamente de 7,8 s (343980 muestras estereo), por lo que las pistas largas requieren segmentacion y recomposicion manual.
- Solo probado en M4 Max con macOS 26 y ONNX Runtime 1.30.0; otros Mac y versiones mas antiguas de macOS no se han validado.
- La conversion puede introducir degradacion con prints concretos: el ejemplo documentado baja a -90 dB en un stem de piano casi silencioso, frente a -115/-127 dB en el resto.
- No hay informacion sobre sesgos ni sobre calidad en generos musicales distintos de los representados en MUSDB18.
- Riesgo de hallucination no aplica en la generacion de texto, pero si el riesgo de artefactos y bleeding entre stems en material fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/nilsbc/pansecho-htdemucs-coreml-onnx
- Issue sobre licencia de pesos en Demucs: https://github.com/facebookresearch/demucs/issues/327
- Repositorio oficial de Demucs (Meta): https://github.com/facebookresearch/demucs
