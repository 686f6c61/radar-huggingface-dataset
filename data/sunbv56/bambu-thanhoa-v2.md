# sunbv56/bambu-thanhoa-v2

## Resumen
Bambu Thần Hỏa v2 es un modelo de síntesis de voz (text-to-speech) en vietnamita, resultado de un fine-tune de la arquitectura StyleTTS2 sobre el modelo base Achilles822/bambu-breeze. Lo desarrolla el usuario sunbv56 y se distribuye en formato ONNX para ejecución en CPU con ONNX Runtime, sin dependencia de PyTorch en inferencia.

El repositorio contiene únicamente el sintetizador ajustado y el vector de estilo de voz (voice embedding), con un tamaño total de 0,6 GB. El modelo genera audio mono a 24 kHz a partir de texto vietnamita, y requiere descargar por separado el codificador PL-BERT (bambu_bert.onnx) y el código de runtime del modelo base, ya que el bloque PL-BERT permaneció congelado durante el fine-tune.

Su relevancia radica en que ofrece una voz masculina vietnamita (denominada "Nam - Bắc") lista para desplegar en entornos sin GPU, con un pipeline ONNX puro y un consumo de memoria reducido, lo que facilita su integración en servicios de lectura de texto o asistentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (sintetizador con decoder, predictor y PL-BERT congelado) |
| Parametros totales | no disponible (el archivo ONNX del sintetizador ocupa 302.225.071 bytes, 288,2 MiB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada variable T; el entrenamiento usó crops de hasta 400 frames, ~5,0 s a 24 kHz) |
| Tipos de cuantizacion | no disponible (exportación en FP32, opset 17) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | other |
| Formato de pesos | ONNX (opset 17) y NumPy float32 para el voice embedding (shape 256) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura StyleTTS2 del modelo base Achilles822/bambu-breeze. El sintetizador se exportó a ONNX sustituyendo TorchSTFT por ConvSTFT (conv1d/conv_transpose1d puros), eliminando weight_norm y pack_padded_sequence para batch size 1, y reemplazando InstanceNorm1d (affine=False) por una fórmula explícita de media y varianza para soportar el eje dinámico T. La entrada consta de input_ids (int64 [1, T]), bd (float32 [1, T, 768], salida de bambu_bert.onnx), style (float32 [1, 256]) y speed (float32 [1]); la salida es wav (float32 [N]) y frames (int64 [1, T]).

El fine-tune se realizó durante 10 épocas sobre los bloques decoder, predictor y el vector de estilo ref_s, con un discriminador GAN real (mpd + msd) y alineamiento monótono (maximum_path). Los bloques bert, bert_encoder y text_encoder permanecieron congelados, por lo que se reutiliza bambu_bert.onnx del modelo base. Se aplicó un norm clamp al vector ref_s (decoder [1,55, 1,95]; prosody [2,25, 2,75]) para estabilizar el timbre y la velocidad de lectura. La época publicada es la 10, con mel loss de 0,1552, dur loss de 0,5228, t4_dur de 4,42 s, dec_norm de 1,68 y pro_norm de 2,45. El pico de memoria durante el entrenamiento fue de 9,36 GB y el tiempo acumulado de 9446,1 s.

## Capacidades
- Síntesis de voz (text-to-speech) en vietnamita con voz masculina ("Thần Hỏa v2 — Nam - Bắc").
- Generación de audio mono a 24 kHz en formato float32.
- Control de velocidad de habla mediante el parámetro speed.
- Ejecución en CPU con ONNX Runtime, sin necesidad de PyTorch en inferencia.
- Integración con el runtime y el codificador PL-BERT del modelo base Achilles822/bambu-breeze.
- Integración documentada con el proyecto Cloud_TTS_Reader (variables BAMBU_ENABLED, BAMBU_AUTO_DOWNLOAD, BAMBU_MODEL_DIR).
- No dispone de soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso
- Lectura de texto en aplicaciones vietnamitas: el modelo convierte texto en audio a 24 kHz directamente en CPU, lo que permite desplegarlo en servidores sin GPU para servicios de lectura de noticias o artículos.
- Asistentes de voz en vietnamita: al ejecutarse con ONNX Runtime y un voice embedding de solo 256 dimensiones, se integra en pipelines de respuesta por voz con baja huella de memoria.
- Audiolibros y contenido narrado: la voz masculina fija y el control de velocidad (speed) permiten generar narraciones consistentes de forma automatizada.
- Integración en Cloud_TTS_Reader: el autor documenta la activación mediante BAMBU_ENABLED=1, BAMBU_AUTO_DOWNLOAD=1 y BAMBU_MODEL_DIR, con descarga automática de los archivos y carga perezosa del sintetizador.
- Sistemas de accesibilidad: conversión de texto a voz para personas con discapacidad visual en entornos vietnamitas, aprovechando la inferencia en CPU.
- Prototipado y demos locales: el pipeline ONNX completo (bambu_bert.onnx + bambu_synth_thanhoa_v2.onnx + voice embedding) se ejecuta en portátiles sin GPU, útil para pruebas de concepto de TTS vietnamita.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento por época (loss_g, loss_d, mel, dur, t4_dur, dec_norm, pro_norm), con los valores de la época 10 publicada: loss_g 22,2867, loss_d 3,8889, mel 0,1552, dur 0,5228, t4_dur 4,42 s, dec_norm 1,68 y pro_norm 2,45.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el sintetizador ONNX en FP32 ocupa 288,2 MiB y el voice embedding 1,1 KiB, por lo que el consumo de memoria es reducido.
- GPU recomendadas: no aplica, el modelo está exportado para CPU (CPUExecutionProvider de ONNX Runtime).
- Cabe en GPU consumer: sí, aunque el diseño apunta a ejecución en CPU; no se especifican requisitos de GPU.
- Opciones de despliegue: ONNX Runtime (CPU), con el runtime y bambu_bert.onnx del modelo base; integración con Cloud_TTS_Reader.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bambu Thần Hỏa v2 | no disponible (ONNX 288,2 MiB FP32) | no disponible (crops de ~5,0 s en entrenamiento) | no disponible (solo métricas de entrenamiento) | other | Hugging Face (sunbv56/bambu-thanhoa-v2) |
| Achilles822/bambu-breeze | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos TTS vietnamitas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- El modelo solo soporta vietnamita (vi); no hay soporte multilingüe documentado.
- El repositorio contiene únicamente el sintetizador y el voice embedding; es obligatorio descargar bambu_bert.onnx y el código de runtime del modelo base Achilles822/bambu-breeze para ejecutar inferencia.
- La licencia es "other" y no se detallan sus términos en la información disponible; conviene revisar las restricciones antes de un uso comercial.
- El fine-tune se realizó con crops de hasta 400 frames (~5,0 s a 24 kHz), por lo que la estabilidad en textos muy largos no está verificada.
- El vector ref_s está limitado por un norm clamp (decoder [1,55, 1,95]; prosody [2,25, 2,75]); salirse de ese rango puede degradar el timbre o la velocidad.
- No hay benchmarks publicados ni métricas de calidad subjetiva (MOS) en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/sunbv56/bambu-thanhoa-v2
- Modelo base: https://huggingface.co/Achilles822/bambu-breeze
- Repositorio Cloud_TTS_Reader: https://github.com/sunbv56/Cloud_TTS_Reader
