# PepeR0nni/earbox-htdemucs-6s-onnx

## Resumen

Earbox-htdemucs-6s-onnx es una exportación a formato ONNX del modelo HTDemucs de 6 fuentes (htdemucs_6s), desarrollado originalmente por Alexandre Défossez en Meta AI Research dentro del repositorio facebookresearch/demucs. Este repositorio, publicado por el usuario PepeR0nni, redistribuye únicamente el núcleo de la red neuronal (la parte comprendida entre la STFT y la STFT inversa) para su uso en la aplicación EarBox, cuyo objetivo es aislar la pista de guitarra de una mezcla musical.

El modelo resuelve el problema de separación de fuentes musicales (source separation) descomponiendo una mezcla estéreo en seis stems: batería, bajo, otros, voz, guitarra y piano. La exportación ONNX permite ejecutar la inferencia sin depender de PyTorch, lo que facilita su integración en aplicaciones de escritorio o móviles con onnxruntime.

La relevancia de esta ficha es acotada: se trata de una conversión de formato de pesos ya existentes, no de un modelo nuevo. No hay datos publicados sobre entrenamiento propio, benchmarks ni idiomas; la información disponible se limita a la model card del autor y a las características técnicas de la exportación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HTDemucs (hybrid transformer Demucs), exportado a ONNX |
| Parámetros totales | no disponible (tamaño del archivo ONNX: 114 560 331 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; segmento de audio de 7,8 s a 44,1 kHz, estéreo |
| Tipos de cuantización | no disponible (solo se distribuye el ONNX en precisión original) |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

HTDemucs es un modelo híbrido que combina un transformer con componentes convolucionales para la separación de fuentes musicales en el dominio de la forma de onda. El modelo original htdemucs_6s separa la mezcla en seis stems (batería, bajo, otros, voz, guitarra y piano). En esta exportación solo se incluye el núcleo de la red entre la STFT y la STFT inversa; las transformadas de espectrograma las calcula la aplicación anfitriona (EarBox).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre procesos de RLHF o DPO, ya que esta ficha se limita a la conversión de formato. La exportación se realizó con torch.onnx.export, opset 17 y torch 2.15, y se verificó la paridad frente a PyTorch sobre una mezcla sintética con una diferencia absoluta máxima de 1,8e-4 entre onnxruntime y torch.

## Capacidades

- Separación de fuentes musicales en seis stems: batería, bajo, otros, voz, guitarra y piano.
- Aislamiento específico de la pista de guitarra, que es el caso de uso principal declarado por EarBox.
- Procesamiento de audio estéreo a 44,1 kHz en segmentos de 7,8 s.
- Inferencia sin PyTorch mediante onnxruntime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües ni de texto: es un modelo puramente de audio.
- No dispone de modo thinking, visión ni audio de entrada/salida más allá de la separación de stems.

## Casos de uso

- Aislamiento de guitarra para práctica: un guitarrista puede extraer la pista de guitarra de una canción para estudiar o tocar sobre la mezcla sin ella, usando el stem de guitarra que produce el modelo.
- Creación de pistas de acompañamiento: agrupando los stems restantes se puede generar una base instrumental para karaoke o para interpretación en directo.
- Remezcla y producción musical: los seis stems permiten reequilibrar niveles, aplicar efectos por instrumento o reconstruir la mezcla con un balance distinto.
- Análisis musicológico: separar componentes facilita el estudio de arreglos, transcripción o análisis de instrumentación en grabaciones.
- Integración en aplicaciones de escritorio: al ser ONNX, puede embeberse en apps nativas con onnxruntime sin arrastrar la dependencia de PyTorch, lo que reduce el tamaño del instalador.
- Procesamiento por lotes en servidores: la exportación ONNX permite ejecutar la separación en pipelines de audio-to-audio con aceleración por hardware (CPU o GPU compatible con onnxruntime).
- Educación y demostraciones: útil para mostrar en clase cómo funciona la separación de fuentes en un entorno reproducible y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada es la paridad numérica frente a PyTorch (diferencia absoluta máxima de 1,8e-4 sobre una mezcla sintética), que no constituye una evaluación de calidad de separación (SDR, SIR, SAR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo ONNX ocupa aproximadamente 114,5 MB, por lo que la huella en memoria es moderada.
- GPU recomendadas: no disponible; al ejecutarse con onnxruntime, puede usar CPU o GPU compatibles con los execution providers de onnxruntime (CUDA, DirectML, CoreML, etc.).
- ¿Cabe en GPU de consumo? Sí, por el tamaño del modelo (unos 115 MB) es previsible que quepa en cualquier GPU de consumo con varios GB de VRAM, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: onnxruntime (CPU o GPU), integración en la aplicación EarBox. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Earbox-htdemucs-6s-onnx | no disponible (ONNX de 114,5 MB) | segmento de 7,8 s, 44,1 kHz estéreo | MIT | ONNX | Hugging Face |
| HTDemucs 6s (original, Meta) | no disponible | segmento de 7,8 s, 44,1 kHz estéreo | MIT | PyTorch | GitHub facebookresearch/demucs |
| Demucs v4 (htdemucs, 4 stems) | no disponible | segmento de 7,8 s, 44,1 kHz estéreo | MIT | PyTorch | GitHub facebookresearch/demucs |

La comparativa se limita a variantes del mismo linaje, ya que no se dispone de datos de benchmarks que permitan contrastar con otros separadores (Spleeter, Open-Unmix, etc.). La diferencia principal frente al original es el formato (ONNX frente a PyTorch) y la omisión de las transformadas STFT, que deben calcularse externamente.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo entrenado por el autor del repositorio; la calidad depende enteramente de los pesos originales de htdemucs_6s.
- Solo se exporta el núcleo entre STFT e inversa: la aplicación debe implementar las transformadas de espectrograma, lo que añade complejidad de integración.
- El segmento de procesamiento es de 7,8 s; para pistas completas se requiere segmentación y concatenación con solapamiento, con el riesgo de artefactos en las uniones.
- No hay datos publicados de calidad de separación (SDR/SIR/SAR) ni de rendimiento en este repositorio.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la separación puede generar artefactos o contaminación entre stems en pasajes complejos.
- Sesgos conocidos: no documentados; el modelo original puede comportarse peor en géneros o instrumentaciones poco representadas en su entrenamiento.
- Licencia MIT permite uso comercial, pero se recomienda conservar la atribución a Meta Platforms y a Alexandre Défossez.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- No se especifican requisitos mínimos de hardware ni versiones compatibles de onnxruntime.

## Enlaces

- Hugging Face: https://huggingface.co/PepeR0nni/earbox-htdemucs-6s-onnx
- Repositorio original de Demucs: https://github.com/facebookresearch/demucs
- Model card original de htdemucs_6s (referencia en el repositorio de Demucs): no disponible como enlace directo en la información proporcionada.
