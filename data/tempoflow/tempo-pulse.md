# TempoFlow/tempo-pulse

## Resumen

TempoPulse v1 es un modelo de estimacion global de BPM (tempo) en audio, desarrollado por TempoFlow. Se trata de una red convolucional temporal (TCN) de tres cabezas, ultra ligera: 78.331 parametros y 153 KB en FP16, disenada para inferencia en navegador mediante un motor WASM en Rust de 13 KB sin dependencias externas. El modelo resuelve la deteccion rapida, privada y en dispositivo del tempo global de una pista musical, sin necesidad de ONNX Runtime, Essentia ni `SharedArrayBuffer`.

Su relevancia radica en la combinacion de tamano minimo y precision competitiva frente a su modelo profesor, el Transformer Beat This! (aproximadamente 77 MB). Mediante destilacion offline sobre 7.594 pistas de 30 segundos de FMA-small, TempoPulse v1 supera al profesor en el benchmark congelado de 270 pistas (63,0% frente a 56,3% en tolerancia de ±1 BPM). La arquitectura TCN con atencion pooling sobre una distribucion de 256 clases de tempo (30-285 BPM) permite ejecutar estimacion de BPM en cualquier navegador moderno con recursos minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN (Temporal Convolutional Network) de 3 cabezas: stem espectral 2D de 3 capas + 8 capas residuales dilatadas Conv1d (`k=5`, dilataciones 1..128) |
| Parametros totales | 78.331 |
| Parametros activos | no es MoE |
| Longitud de contexto | ventana de audio de 30 segundos (espectrograma Log-Mel a 50 fps) |
| Tipos de cuantizacion | FP16 (pesos BatchNorm-folded) y checkpoint PyTorch FP32 |
| Idiomas soportados | no aplica (modelo de audio, sin idioma) |
| Licencia | CC BY 4.0 para pesos; MIT para codigo de inferencia y binarios WASM |
| Formato de pesos | `.f16` (flat, 153 KB), `.pt` (PyTorch, ~360 KB), `.manifest.json` (8,6 KB), WASM SIMD (13 KB) y WASM escalar (10 KB) |

## Arquitectura y entrenamiento

La entrada es audio mono a 22.050 Hz convertido en espectrograma Log-Mel de 128 bins (`n_fft=1024`, `hop_length=441` a 50 fps, `power=1`, escala Slaney 30-11000 Hz, `log1p(1000 * mel / 32)`), identica a la del modelo Beat This!. El backbone combina un stem espectral 2D de 3 capas (128 a 1, con `C=32`) y 8 capas convolucionales 1D residuales dilatadas con kernel 5 y dilataciones de 1 a 128, lo que otorga un campo receptivo amplio sin atencion cuadratica.

El modelo tiene tres cabezas de salida: `beat_logits` y `downbeat_logits` a 50 fps, ambas destiladas desde Beat This! `final0`, y `tempo_logits` de 256 clases con attention pooling sobre una distribucion global de BPM en el rango 30-285, refinada con interpolacion parabolica de 3 puntos. El entrenamiento es destilacion offline sobre 7.594 pistas de 30 segundos de alta confianza extraidas de FMA-small (deduplicacion SHA-256 frente a los conjuntos de evaluacion), con aumento de escala de tempo sincronizada entre 0,80x y 1,25x.

## Capacidades

- Estimacion global de BPM en audio musical, con distribucion de probabilidad de 256 clases y refinamiento sub-BPM por interpolacion parabolica.
- Deteccion de beats y downbeats en frames a 50 fps, heredada por destilacion del modelo Beat This! `final0`.
- Inferencia en navegador mediante WASM SIMD (`+simd128`) con fallback escalar para dispositivos antiguos.
- Ejecucion sin runtime externo: sin ONNX Runtime, sin Essentia y sin `SharedArrayBuffer`, reduciendo requisitos de cabeceras de seguridad (COOP/COEP).
- Procesamiento en dispositivo con privacidad total: el audio no sale del cliente.
- Normalizacion de pesos con BatchNorm plegada, lo que elimina capas adicionales en inferencia.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling.

## Casos de uso

- Calculadora de BPM para Spotify o YouTube en web: el modelo procesa la pista o clip de 20-30 segundos directamente en el navegador mediante el WASM de 13 KB, ofreciendo un resultado en milisegundos sin enviar el audio al servidor.
- Herramienta DAW en el navegador: integracion como paso previo a la alineacion de loops o ajuste automatico de grilla temporal, con inferencia local y sin dependencias externas que compliquen el despliegue.
- Clasificacion y etiquetado de catalogos musicales: estimacion de BPM sobre lotes de pistas cortas (previews de 30 s) en pipelines de catalogacion, permitiendo generar playlists por rangos de tempo.
- Aplicaciones moviles web y PWA de musica: el modelo cabe en 153 KB de FP16, por lo que se puede empaquetar junto a la aplicacion sin penalizar la carga inicial ni el consumo de datos.
- Sincronizacion de juego o animacion al tempo: juegos web o experiencias interactivas que adaptan el ritmo de animaciones a la musica del usuario, estimando BPM en cliente en tiempo real a partir de captures del audio.
- Busqueda y recomendacion por tempo: motores de descubrimiento musical que permiten filtros como "pistas a 120-130 BPM para entrenar", procesando el catalogo en el cliente o en edge con un coste de computo minimo.

## Benchmarks y rendimiento

Evaluacion sobre un benchmark congelado de 270 pistas: 150 extractos electronicos de GiantSteps y 120 canciones completas de Incompetech, sin solapamiento con el conjunto de entrenamiento, con tolerancia estricta de ±1 BPM y ±4% sin credito por errores de octava.

| Modelo | Tamano (modelo + runtime) | ALL (270) ±1 BPM | ALL (270) ±4% | ALL Acc2 | Errores de octava | GiantSteps ±4% / Acc2 | Incompetech ±1 / ±4% |
|---|---:|---:|---:|---:|---:|---:|---:|
| Beat This! `final0` (profesor, 2x24 s) | ~77 MB (PyTorch) | 56,3% (152) | 74,4% (201) | 91,5% | 46 | 81,3% / 95,3% | 53,3% / 65,8% |
| Exp 1 Dual-Head TCN Baseline | 129 KB | 54,8% (148) | 71,9% (194) | 90,0% | 49 | — | — |
| TempoPulse v1 (Exp 2) | 166 KB | 63,0% (170) | 78,9% (213) | 92,6% | 37 | 88,7% / 98,7% | 57,5% / 66,7% |

## Requisitos de hardware

- VRAM: practicamente nula en el navegador (inferencia CPU sobre WASM); para el checkpoint PyTorch de ~360 KB en FP32 se puede ejecutar en CPU sin GPU.
- GPU: no requiere GPU; cualquier CPU x86-64 o ARM con SIMD128 es suficiente. En entornos de servidor se puede usar vLLM no aplica; usar Torch o ejecucion directa con el runtime WASM.
- GPU de consumo: no aplica, el modelo no esta pensado para aceleracion GPU.
- Despliegue: WASM (SIMD o escalar) en cualquier navegador moderno, Node.js u otros runtimes WASM; PyTorch para evaluacion o procesamiento en servidor.
- Latencia y throughput: no se han publicado cifras concretas de latencia en la informacion disponible; el autor indica inferencia "rapida" en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TempoPulse v1 | 78.331 (153 KB FP16) | 30 s | TCN de 3 cabezas, destilacion | CC BY 4.0 (pesos) / MIT (codigo) | Hugging Face + repo GitHub + demo web |
| Beat This! `final0` | no disponible (~77 MB en PyTorch) | 2x24 s | Transformer para beat/downbeat | MIT | GitHub CPJKU/beat_this |
| Exp 1 Dual-Head TCN Baseline | ~129 KB | 30 s | TCN de 2 cabezas | no disponible | Referenciado en la model card |

Frente a Beat This!, TempoPulse v1 es aproximadamente 460 veces mas ligero en almacenamiento (166 KB frente a ~77 MB incluyendo runtime) y obtiene mejor precision global en el benchmark congelado (±1 BPM: 63,0% frente a 56,3%), aunque este disenado para tempo global y no para rejillas frame-accurate en musica con tempo variable. Respecto al baseline Dual-Head TCN, la tercera cabeza de tempo y el attention pooling mejoran la precision ±1 BPM en 8,2 puntos (63,0% frente a 54,8%) y reducen los errores de octava de 49 a 37.

## Limitaciones y advertencias

- Disenado para estimacion global de BPM en musica de tempo constante o moderadamente estable (previews de 20-30 s o canciones pop, electronica, hip-hop, rock). Para musica con tempo muy variable (por ejemplo, clasica con rubato) se recomienda un beat tracker completo como Beat This!.
- La deteccion de beats/downbeats a nivel de frame es una herencia destilada y no sustituye a un tracker dedicado cuando se necesita una rejilla precisa en canciones completas.
- Riesgo de errores de octava (mitad/doble del tempo real): 37 errores de octava sobre 270 pistas en el benchmark. El rango de tempo cubierto es 30-285 BPM.
- La evaluacion es limitada (270 pistas) y no se han publicado resultados en corpus adicionales como GTZAN o Ballroom; la precision en dominios no representados en FMA-small esta por verificar.
- Licencia CC BY 4.0 para los pesos: el uso comercial es libre, pero exige atribucion visible con enlace a TempoFlow (por ejemplo, "Powered by TempoPulse by TempoFlow"). El codigo y los binarios WASM son MIT.
- El audio de entrenamiento proviene de FMA-small y no se redistribuye; los pesos derivados estan sujetos a la atribucion indicada por el autor.
- No soporta capacidades de lenguaje ni de vision; cualquier tarea fuera de analisis de audio no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/TempoFlow/tempo-pulse
- Repositorio GitHub: https://github.com/tempoflow-pro/tempo-pulse
- Demo en produccion: https://tempoflow.pro
- Demo Spotify BPM: https://tempoflow.pro/spotify-bpm
- Demo YouTube BPM: https://tempoflow.pro/youtube-bpm
- Modelo profesor Beat This!: https://github.com/CPJKU/beat_this
- Dataset FMA-small: https://github.com/mdeff/fma
