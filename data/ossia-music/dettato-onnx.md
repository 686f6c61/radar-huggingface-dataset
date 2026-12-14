# ossia-music/dettato-onnx

## Resumen

Dettato ONNX es una exportación independiente a formato ONNX del sistema de transcripción musical automática Dettato 2.0.1, desarrollado originalmente por KobiMusic y empaquetado por el proyecto Ossia. El modelo convierte audio en representaciones MIDI multi-instrumento, es decir, identifica qué notas se tocan, cuándo, con qué intensidad y con qué instrumento, a partir de una señal de audio mono a 16 kHz. No es un modelo de lenguaje: es un conjunto de cuatro grafos ONNX especializados (transcriber, evidence, grouper y drums) que trabajan en cadena bajo la orquestación del programa anfitrión.

La relevancia de esta ficha radica en que se trata de un artefacto de inferencia (no de entrenamiento), pensado para despliegue local en CPU mediante ONNX Runtime con opset 17. El repositorio pesa 0,2 GB y contiene pesos en FP32 derivados de los checkpoints Safetensors originales. El proyecto Ossia mantiene esta exportación de forma independiente a KobiMusic y la publica bajo licencia Apache 2.0, aunque el propio autor advierte de que algunos datasets de entrenamiento del grouper y del módulo de percusión tienen términos no comerciales.

El modelo resuelve el problema de la transcripción polifónica multi-instrumento (audio-to-MIDI) con un enfoque modular: un extractor de características tipo transcriber, un módulo de evidencia por nota, un clasificador de instrumentos y un módulo específico de percusión. La longitud de contexto no aplica en el sentido de los LLM; el transcriber procesa ventanas de 8 segundos con saltos de 4 segundos, y el módulo de percusión usa núcleos de 20 segundos con hasta 2 segundos de contexto a cada lado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 4 grafos ONNX (transcriber, evidence, grouper, drums) derivados de checkpoints PyTorch; no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de 8 s con saltos de 4 s en el transcriber; núcleos de 20 s con hasta 2 s de contexto por lado en drums |
| Tipos de cuantizacion | FP32 (exportación sin cuantizar); no se documentan otras variantes |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | Apache 2.0 (con aviso de términos no comerciales en algunos datasets upstream) |
| Formato de pesos | ONNX (opset 17); checkpoints originales en Safetensors |

## Arquitectura y entrenamiento

La arquitectura es un pipeline modular de cuatro componentes. El transcriber recibe audio mono a 16 kHz con forma [1, 128000] (8 segundos) y devuelve seis mapas de probabilidad más características ocultas y de tallo (stem) a 50 Hz. El módulo evidence toma por nota entradas enteras (instrumento, pitch, velocidad) y flotantes (onset, duración) junto con vectores ev, ctx y grid de 769, 8 y 28 valores por nota, y devuelve logits keep, don, dur_ratio e ins. El grouper recibe audio de 16 kHz [1, 408000], notas [1, 768, 12], máscara [1, 768] y características [1, 768, 3, 368], y produce logits de instrumento, embeddings y estados ocultos. El módulo drums opera sobre audio a 44,1 kHz y 16 kHz y devuelve una puntuación de router y predicciones de kit, kit_vel, drum, timpani y vel a 50 Hz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esta ficha describe una exportación, no el entrenamiento original. La innovación técnica destacable es la separación en etapas con decodificación de picos y agrupación de pistas en el host, más la exportación fiel a ONNX validada con entradas sintéticas: error absoluto máximo inferior a 0,000001 en probabilidades de transcripción, 0,00002 en logits de evidencia y 0,001 en salidas de percusión frente a PyTorch, con coincidencia del 100 % en la clase de instrumento superior en las 128 notas de prueba.

## Capacidades

- Transcripción de audio a MIDI multi-instrumento con detección de notas, onset, duración e intensidad.
- Estimación de evidencia por nota (keep, don, dur_ratio) para filtrar y refinar candidatos.
- Clasificación y agrupación de instrumentos por pista mediante el grouper y su cabecera de clasificación.
- Transcripción de percusión con batería, timpani y velocidades específicas.
- Procesamiento por lotes de tamaño uno, orientado a inferencia local.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo de texto.
- No tiene capacidades multilingües ni de visión; su dominio es exclusivamente audio musical.

## Casos de uso

- Transcripción de grabaciones para producción musical: el pipeline convierte una mezcla o stems en MIDI editable, con el transcriber procesando ventanas de 8 s y el grouper asignando instrumentos, lo que permite al productor corregir la partitura en el DAW.
- Generación de partituras para arreglistas: el módulo evidence filtra notas espurias y estima duraciones, de modo que el MIDI resultante es más limpio para notación y edición posterior.
- Análisis musicológico de grabaciones: la clasificación de instrumentos y la detección de percusión permiten estudiar la instrumentación de una pieza de forma automática y local.
- Herramientas de práctica musical: al extraer notas e instrumentos, se pueden generar pistas de acompañamiento o ejercicios a partir de una grabación de referencia.
- Sincronización audio-MIDI en directo: el procesamiento por ventanas de 4 s con solapamiento de 8 s permite un flujo casi en tiempo real en CPU, útil para visualizadores o controladores.
- Investigación en MIR (music information retrieval): el modelo sirve como línea base reproducible en ONNX para experimentos de transcripción polifónica sin depender de PyTorch.
- Integración en aplicaciones de escritorio: al ser ONNX Runtime con opset 17 y lote uno, se puede embeber en herramientas locales sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada es la fidelidad de exportación frente a PyTorch con entradas sintéticas: error absoluto máximo inferior a 0,000001 en probabilidades de transcripción, 0,00002 en logits de evidencia y 0,001 en salidas de percusión, con acuerdo total en la clase de instrumento superior en 128 notas de prueba.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,2 GB en FP32 y está pensado para CPU.
- GPU recomendadas: no se documentan; el autor valida en CPU con ONNX Runtime.
- Cabe en GPU de consumo: sí, por tamaño, aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime con soporte de opset 17; el host debe encargarse de afinación, decodificación de notas, extracción de características, agrupación de pistas y escritura MIDI.
- Latencia y throughput: no disponibles; se documenta lote de tamaño uno y ventanas de 8 s con saltos de 4 s, y núcleos de 20 s en percusión.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dettato ONNX (este) | Pipeline ONNX de transcripción multi-instrumento | 8 s (transcriber), 20 s (drums) | Apache 2.0 con avisos upstream | Hugging Face, 0 descargas |
| KobiMusic Dettato (original) | Checkpoints PyTorch/Safetensors | No disponible | No disponible en esta ficha | Hugging Face |
| fpp-ableton/dettato-onnx | Exportación ONNX previa | No disponible | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Las grabaciones reales pueden producir notas faltantes, golpes extra, nombres de instrumento incorrectos o partes fusionadas; hay que revisar el MIDI antes de puntuar.
- La percusión exige normalización de ganancia externa: multiplicar ambas entradas por 10^(-18/20) / (RMS + 1e-9) usando la RMS sobre toda la señal de 44,1 kHz; las fuentes por debajo de 40 kHz omiten el módulo de drums.
- El promedio de puntuaciones del router por longitud de núcleo y la decodificación tras unir núcleos puede diferir de la atención sobre la grabación completa.
- El proyecto upstream señala términos no comerciales para algunos datasets de entrenamiento del grouper y del módulo de percusión; hay que revisar las model cards originales antes de un uso comercial.
- Esta exportación es independiente de KobiMusic y no está respaldada por el autor original.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de uso.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática porque no aplican a este dominio.

## Enlaces

- Hugging Face: https://huggingface.co/ossia-music/dettato-onnx
- Modelo base transcriber: https://huggingface.co/kobimusic/dettato
- Modelo base evidence: https://huggingface.co/kobimusic/dettato-evidence
- Modelo base grouper: https://huggingface.co/kobimusic/dettato-grouper
- Modelo base drums: https://huggingface.co/kobimusic/dettato-drums
- Repositorio upstream Dettato 2.0.1: https://github.com/kobimusic/dettato/tree/097b0bd3061ff367e36d4f9a1b9970aa0a62ae1a
- Exportación ONNX de referencia: https://huggingface.co/fpp-ableton/dettato-onnx
