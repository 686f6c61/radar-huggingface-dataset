# rawanai966/RMVPE-singing-pitch-ONNX

## Resumen

RMVPE (Robust Model for Vocal Pitch Estimation) es un estimador de pitch fundamental (F0) orientado a voz cantada y musica polifonica, desarrollado originalmente por Haojie Wei, Xueke Cao, Tangpeng Dan y Yueguo Chen (Interspeech 2023). El modelo recibe un espectrograma log-mel y predice un mapa de saliencia de 360 bins que se decodifica a valores de F0 en cents.

Este repositorio, publicado por el usuario rawanai966 el 26 de diciembre de 2026, contiene conversiones a ONNX del checkpoint original `rmvpe.pt` distribuido en `lj1995/VoiceConversionWebUI`. Se ofrecen seis grafos con la misma interfaz de entrada y salida: float32, opset 13, float16, int8 dinamico, int8 estatico (QDQ por canal, calibrado) e int4 weight-only. No hay reentrenamiento ni ajuste fino: solo exportacion y cuantizacion.

Es relevante porque permite ejecutar el estimador de pitch de referencia del ecosistema RVC (Retrieval-based Voice Conversion) fuera de PyTorch, en runtime ONNX, con una version int8 estatica de 98,6 MB que el autor reporta como indistinguible del float32 en su audio de prueba (0,25 cents de error mediano en canto, 99,96 % de acuerdo voiced/unvoiced) y 2,4 veces mas rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepU-Net (encoder/decoder convolucional) + Conv2d(16,3) + GRU bidireccional (384 -> 256) + Linear(512 -> 360) + sigmoide; configuracion `E2E(4, 1, (2, 2))` |
| Parametros totales | 90.423.165 (90,4 M) en float32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: espectrograma log-mel `(1, 128, frames)`; salida: saliencia `(1, frames, 360)`) |
| Tipos de cuantizacion | float32, float16, int8 dinamico, int8 estatico (QDQ, per-channel), int4 weight-only (escala float16 cada 32 pesos) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT (segun el repositorio de pesos de origen; el repositorio de codigo de los autores es Apache-2.0, ver advertencias) |
| Formato de pesos | ONNX (runtime onnxruntime) |

## Arquitectura y entrenamiento

El modelo es un estimador de F0 end-to-end que opera sobre espectrogramas log-mel. La arquitectura `E2E(4, 1, (2, 2))` combina un DeepU-Net convolucional con un GRU bidireccional de 384 a 256 unidades, seguido de una capa lineal de 512 a 360 y una activacion sigmoide que produce la saliencia por bin. El checkpoint original en float32 ocupa 181.184.272 bytes (`rmvpe.pt`, SHA-256 `6d62215f...c4ec193`).

No se dispone de informacion en la model card sobre el volumen de datos de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO; el modelo es un estimador de senal, por lo que esos metodos no son aplicables de forma convencional. Las innovaciones reportadas en el paper son la robustez en musica polifonica y un mejor comportamiento que CREPE en voz cantada con vibrato, rango amplio y ataques con aire. Las conversiones ONNX no modifican los pesos, la receta de mel, la salida de saliencia ni la convencion de decodificacion.

## Capacidades

- Estimacion de pitch fundamental (F0) a partir de audio, con salida en mapa de saliencia de 360 bins.
- Especializado en voz cantada: vibrato, rangos amplios y ataques con aire, segun la documentacion del autor.
- Robustez declarada en musica polifonica (nombre completo del modelo: "Robust Model for Vocal Pitch Estimation in Polyphonic Music").
- Integracion en pipelines de conversion de voz (RVC) como extractor de F0.
- Inferencia via ONNX Runtime en CPU y dispositivos con soporte ONNX.
- Salida voiced/unvoiced implicita en la decodificacion de la saliencia.
- No dispone de soporte de tool calling, agentes, vision, audio generativo ni capacidades multilingues de texto.

## Casos de uso

- Conversion de voz (RVC) en produccion: extraer F0 de la voz fuente con `rmvpe_int8_static.onnx` antes de la etapa de sintesis, reduciendo el coste frente a PyTorch y manteniendo la precision de float32 segun las mediciones del autor.
- Afinacion automatica de pistas vocales: el mapa de saliencia por frames permite corregir desviaciones de cents en grabaciones de canto, aprovechando la precision reportada de 0,25 cents de error mediano en el archivo int8 estatico.
- Transcripcion melodica y extraccion de partituras: convertir F0 por frame en notas MIDI para herramientas de transcripcion o analisis musical.
- Analisis de vibrato y tecnicas vocales: la resolucion en cents y el seguimiento de ataques con aire facilitan metricas de expresion vocal en investigacion de canto.
- Pipelines de audio en tiempo real en movil: el archivo int8 estatico de 98,6 MB con 2,4 veces mas velocidad que float32 esta pensado para ejecucion en telefono; si el tamano es restrictivo, el autor recomienda FCPE (11,3 MB) como alternativa.
- Deteccion de voz cantada frente a hablada en catalogacion musical: la salida voiced/unvoiced (99,96 % de acuerdo frente a float32 en las pruebas del autor) sirve para segmentar pistas.
- Ejecucion en entornos sin PyTorch: despliegue en backends que solo aceptan ONNX Runtime (servicios en contenedor ligero, aplicaciones de escritorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas proporcionadas por el autor son internas, comparando los grafos ONNX frente al float32 de referencia:

| Metrica | Valor reportado (`rmvpe_int8_static.onnx` frente a float32) |
|---|---|
| Error mediano en canto | 0,25 cents |
| Frames sonoros dentro de 50 cents | 100 % |
| Acuerdo voiced/unvoiced | 99,96 % |
| Reduccion de tamano | 3,7 veces (98,6 MB frente a 362,1 MB) |
| Ganancia de velocidad | 2,4 veces |
| `rmvpe_fp16.onnx` frente a float32 | 0,01 cents mediano, sin ganancia de velocidad en CPU |
| `rmvpe_op13.onnx` frente a `rmvpe_e2e.onnx` | 0,01 cents (numericamente identico) |
| FCPE (modelo alternativo del mismo autor) frente a RMVPE | 2,84 cents de seguimiento en canto, 250 veces tiempo real |

## Requisitos de hardware

- VRAM/tamano en disco segun variante: float32 362,1 MB; opset 13 361,7 MB; float16 180,9 MB; int8 dinamico 98,7 MB; int8 estatico 98,6 MB; int4 weight-only 51,8 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano y arquitectura convolucional+GRU, el modelo es ejecutable en CPU y en GPUs consumer con soporte ONNX Runtime.
- Cabe en GPU consumer (por ejemplo, RTX 4090, RTX 3060 o superiores) con amplio margen; el autor enfatiza despliegue en telefono, lo que implica que tambien cabe en hardware movil con ONNX Runtime, especialmente en la variante int8 estatica.
- Opciones de despliegue: ONNX Runtime (unica libreria declarada en el repo); no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio de este tipo).
- Latencia y throughput: 2,4 veces mas rapido que float32 para `rmvpe_int8_static.onnx` (sin cifras absolutas de ms por segundo de audio). Para `rmvpe_fp16.onnx` no hay ganancia en CPU. El archivo int4 weight-only es mas lento que float32, no mas rapido, por el desempaquetado en grafo.
- Nota tecnica del autor: `rmvpe_fp16.onnx` requiere nivel de optimizacion de ONNX Runtime EXTENDED o inferior.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMVPE (este repo, ONNX) | 90,4 M | 98,6 MB (int8 estatico) / 362,1 MB (fp32) | F0 robusto en musica polifonica y canto | MIT (ver advertencias) | Hugging Face, ONNX |
| FCPE (rawanai966/FCPE-pitch-ONNX) | no disponible | 11,3 MB | F0 ligero; 250x tiempo real, 2,84 cents frente a RMVPE en canto | no disponible en la informacion | Hugging Face |
| CREPE (mencionado por el autor) | no disponible | no disponible | F0 monofonico; el autor indica que RMVPE es notablemente mejor en canto | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Ambiguedad de licencia: el repositorio de pesos de origen declara MIT, mientras que el repositorio de codigo de los autores (Dream-High/RMVPE) es Apache-2.0; nada publicado aguas arriba documenta cual rige el checkpoint. La model card nombra ambas sin reconciliarlas.
- `rmvpe_int4_weightonly.onnx` no es una ruta de despliegue: solo cuantiza pesos, ningun runtime Android ejecuta convoluciones de 4 bits en este grafo y resulta mas lento que float32.
- `rmvpe_fp16.onnx` exige nivel de optimizacion EXTENDED o inferior en ONNX Runtime y no aporta velocidad en CPU.
- Las metricas del autor (0,25 cents, 99,96 %, 2,4x) provienen de su audio de prueba y calibracion; no hay evaluacion independiente publicada en la informacion disponible.
- Posible alucinacion de pitch en pasajes no vocales o polifonia densa: el modelo es un estimador estadistico de saliencia y no se documentan umbrales de confianza alternativos.
- Sin soporte documentado para usos ajenos a estimacion de F0; no es un generador de audio ni un conversor de voz completo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (26-27 de diciembre de 2026) sin validacion comunitaria.
- La model card añade un aviso institucional exigiendo mantener la referencia a Licencia MIT en redistribuciones; las clausulas MIT/IAC standard se aplican sobre las variantes derivadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rawanai966/RMVPE-singing-pitch-ONNX
- Modelo FCPE alternativo: https://huggingface.co/rawanai966/FCPE-pitch-ONNX
- Paper RMVPE (Interspeech 2023): https://arxiv.org/abs/2306.15412
- Pesos originales: https://huggingface.co/lj1995/VoiceConversionWebUI
- Codigo RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Codigo de los autores: https://github.com/Dream-High/RMVPE
- Licencia Apache-2.0 del repo de autores: https://github.com/Dream-High/RMVPE/blob/main/LICENSE
- Licencia MIT del proyecto RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/blob/main/LICENSE
