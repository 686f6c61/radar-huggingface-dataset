# sunbv56/bambu-thanhoa-v3

## Resumen

Bambu Thần Hỏa v3 (ONNX) es un modelo de síntesis de voz (text-to-speech) en vietnamita, desarrollado por el usuario sunbv56 como un fine-tune de la arquitectura StyleTTS2 sobre el modelo base Achilles822/bambu-breeze. El modelo se ha entrenado para producir una voz masculina en vietnamita (con variante Nam - Bắc), a partir de 3 horas de audio y 8 épocas de entrenamiento GAN, y se distribuye en formato ONNX FP32 (opset 17) para ejecución en CPU con onnxruntime, sin necesidad de PyTorch.

El paquete incluye un modelo de síntesis de 302 MB y un vector de estilo/embedding de voz de 1.152 bytes (shape 256 en float32). Es relevante porque ofrece un pipeline TTS ligero y desplegable en entornos sin GPU, orientado a la generación de voz vietnamita con un coste computacional reducido, lo que facilita su integración en aplicaciones de lectura, narración o accesibilidad en ese idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (síntesis de voz neuronal con GAN), exportada a ONNX opset 17 |
| Parámetros totales | no disponible (tamaño del fichero ONNX: 302.225.071 bytes, FP32) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; el modelo procesa texto de entrada) |
| Tipos de cuantización | FP32 (no se distribuyen versiones cuantizadas) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | other |
| Formato de pesos | ONNX (onnx/bambu_synth_thanhoa_v3.onnx) y NumPy .npy para el embedding de voz (voices/vi_thanhoa_v3.npy) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StyleTTS2, un sistema de síntesis de voz neuronal que combina un generador de mel-espectrogramas con un discriminador entrenado de forma adversarial (GAN), junto con módulos de predicción de duración y alineamiento de texto. El autor exporta el generador a ONNX FP32 (opset 17) para ejecutarlo con onnxruntime en CPU, reutilizando el componente `bambu_bert.onnx` del modelo base sin requerir PyTorch en inferencia.

El fine-tune se realizó sobre 1.237 clips de entrenamiento y 30 de validación, durante 8 épocas GAN en una GPU Kaggle T4. Los índices reportados muestran convergencia: `val_mel` pasó de 0,2868 a 0,1347 y `val_dur` de 0,8444 a 0,5448 en la época 8 (marcada como mejor checkpoint, `ep08`). La pérdida del discriminador se mantuvo estable en el rango 3,9001–3,9191. El modelo se entrenó con 3 horas de audio en vietnamita para una voz masculina (Nam - Bắc).

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita con voz masculina.
- Generación de audio a partir de texto mediante el pipeline `text-to-speech`.
- Control de estilo/identidad de voz mediante un embedding vectorial de 256 dimensiones (`vi_thanhoa_v3.npy`).
- Ejecución en CPU mediante onnxruntime, sin dependencia de PyTorch.
- Predicción de duración de fonemas integrada (módulo de duración de StyleTTS2).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multimodal.

## Casos de uso

- Narración de contenidos en vietnamita: el modelo puede convertir artículos, libros o guiones en audio con una voz masculina consistente, usando el embedding de voz incluido para mantener el timbre entre fragmentos.
- Accesibilidad y lectura de pantalla: integración en aplicaciones que lean texto en vietnamita en voz alta, aprovechando la ejecución en CPU para funcionar en dispositivos sin GPU.
- Generación de audiolibros o pódcast sintéticos: producción por lotes de narraciones largas dividiendo el texto en segmentos y sintetizando cada uno con el mismo vector de voz.
- Asistentes de voz locales: componente TTS en asistentes o chatbots en vietnamita que necesiten funcionar en entornos con recursos limitados.
- Prototipado de doblaje o locución: generación rápida de borradores de voz para vídeos o demos antes de una grabación profesional.
- Sistemas de información pública: anuncios automatizados en vietnamita (transporte, comercio, avisos) desplegados en servidores CPU sin aceleración hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (como MMLU, HumanEval o GSM8K, no aplicables a TTS) en la información disponible. El autor reporta métricas internas de entrenamiento:

| Métrica | Inicial | Época 8 (mejor) |
|---|---|---|
| val_mel | 0,2868 | 0,1347 |
| val_dur | 0,8444 | 0,5448 |
| train mel | 0,1873 (ep01) | 0,1461 |
| train dur | 0,5842 (ep01) | 0,5123 |
| t4_narr (duración de narración, clip de 18–24 palabras) | 5,42 s | 4,45 s (referencia real: 4,43 s) |
| loss_d | — | estable en 3,9001–3,9191 |

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU (el modelo se distribuye para onnxruntime en CPU); en GPU, el fichero ONNX FP32 de 302 MB requeriría aproximadamente 0,3–1 GB de VRAM según el runtime y los buffers intermedios.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una Kaggle T4, pero la inferencia está pensada para CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos ~1 GB de memoria libre podría ejecutar el ONNX, aunque el diseño apunta a CPU.
- Opciones de despliegue: onnxruntime (CPU), con el fichero `onnx/bambu_synth_thanhoa_v3.onnx` y el embedding `voices/vi_thanhoa_v3.npy`, más el `bambu_bert.onnx` del modelo base.
- Latencia y throughput: el autor reporta una duración de narración de 4,45 s para un clip de 18–24 palabras, cercana a la referencia real de 4,43 s; no se detallan valores de throughput ni latencia por token en la información disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Bambu Thần Hỏa v3 (ONNX) | StyleTTS2 | vietnamita | other | ONNX + .npy | Hugging Face (sunbv56/bambu-thanhoa-v3) |
| Achilles822/bambu-breeze | StyleTTS2 | vietnamita (según modelo base) | no disponible | no disponible | Hugging Face (modelo base) |
| Otros TTS vietnamitas (p. ej. VietTTS, VinAI) | no disponible | vietnamita | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento de alternativas en la información suministrada.

## Limitaciones y advertencias

- El modelo solo soporta vietnamita; no se documenta soporte multilingüe.
- La licencia es "other": no se detallan los términos exactos, por lo que debe revisarse el fichero de licencia antes de cualquier uso comercial.
- El entrenamiento se basa en 3 horas de audio y 8 épocas, un volumen reducido que puede limitar la generalización a estilos, acentos o dominios no representados.
- No se han publicado evaluaciones subjetivas (MOS) ni benchmarks externos; las métricas reportadas son internas de entrenamiento.
- Riesgo de artefactos o pronunciación incorrecta en textos fuera del dominio de entrenamiento (números, siglas, extranjerismos).
- El modelo está orientado a una única voz masculina (Nam - Bắc); no se documentan otras voces.
- Al ser un fine-tune sobre un modelo base con licencia no especificada, pueden aplicarse restricciones heredadas del modelo original.
- No se documenta el comportamiento en textos muy largos ni la gestión de pausas o prosodia compleja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunbv56/bambu-thanhoa-v3
- Modelo base: https://huggingface.co/Achilles822/bambu-breeze
