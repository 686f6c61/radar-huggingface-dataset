# SpeechAntiSpoofingBenchmarks/Ishiki-Deepfake-0.5

## Resumen

Ishiki-Deepfake-0.5 es un modelo de deteccion de audio sintetico (anti-spoofing) de 318 millones de parametros desarrollado por Ishiki Labs. Su tarea es clasificar fragmentos de voz como bona fide (humana) o falsificados (generados por sistemas de sintesis de voz o clonacion), un problema critico para la verificacion de identidad y la seguridad en sistemas de autenticacion por voz. La revision empaquetada en SpeechAntiSpoofingBenchmarks corresponde al checkpoint completo de 318M de `ishiki-labs/ishiki-deepfake-0.5` (revision `e318dc00`), preparado para su evaluacion en la Speech Anti-Spoofing Arena.

El modelo se distribuye como un modulo PyTorch con pesos en safetensors de 1,3 GB de tamano total de repositorio, licencia MIT y pipeline de `audio-classification`. La arquitectura combina un tronco wav2vec2 con modulos de clasificacion tipo AASIST, una combinacion habitual en tareas de deteccion de deepfakes de voz. El protocolo de inferencia opera sobre audio a 16 kHz con una ventana de 64.600 muestras (aproximadamente 4 segundos), y la puntuacion se invierte respecto a la salida original del modelo para que valores mas altos indiquen mayor probabilidad de voz genuina.

Su relevancia actual reside en el auge de modelos de sintesis de voz de alta calidad que hacen cada vez mas dificil distinguir audio real de generado, y en la existencia de un benchmark abierto (Speech Anti-Spoofing Arena) que permite comparar este detector frente a alternativas bajo un protocolo comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tronco wav2vec2 con modulos de clasificacion tipo AASIST (detalles internos no disponibles) |
| Parametros totales | 318 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de lenguaje; ventana de audio de 64.600 muestras a 16 kHz (aprox. 4,04 s), con repeticion en mosaico para clips mas cortos |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (dependiente del idioma del audio de entrada; no se especifica cobertura) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model_318m_full.safetensors`) y configuracion en `config.json` |

## Arquitectura y entrenamiento

El modelo se estructura en torno a un tronco wav2vec2 (extractor de representaciones de audio auto-supervisado) seguido de modulos de clasificacion derivados de AASIST, un sistema anti-spoofing que modela relaciones espectrales y temporales del habla. El repositorio incluye el codigo de inferencia del autor original (`create_predictor` empaquetado como un `nn.Module`), los modulos de runtime vendorizados y un motor TensorRT opcional para acelerar el tronco wav2vec2. La puntuacion de salida se niega respecto a la salida upstream para que valores mas altos correspondan a voz bona fide; segun la model card, el protocolo coincide con el `create_predictor` original con una correlacion de Spearman de 1.0 en clips reales.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste fino con preferencias o refuerzo. El trabajo asociado, *Weight-Space Programming for Audio Models: LLMs Can Directly Edit Audio Model Weights and Compress Them* (Ishiki Labs, 2026), sugiere que el modelo se obtuvo o comprimio mediante edicion de pesos guiada por modelos de lenguaje, pero los detalles tecnicos de ese proceso no se documentan en la informacion disponible.

## Capacidades

- Clasificacion binaria de audio como bona fide o falsificado (anti-spoofing / deteccion de deepfake de voz).
- Deteccion de audio generado por sistemas de sintesis de voz y clonacion.
- Procesamiento de audio a 16 kHz con ventana fija de 64.600 muestras; los clips mas cortos se repiten en mosaico para completar la ventana.
- Inferencia por lotes mediante `score_batch`, con puntuaciones continuas (mayor valor = mayor probabilidad de voz genuina).
- Aceleracion opcional del tronco wav2vec2 mediante motor TensorRT.
- No es un modelo generativo: no produce texto, codigo, razonamiento, vision, tool calling ni capacidades de agente.
- Capacidades multilingues: no documentadas; el rendimiento puede variar segun el idioma del audio de entrada.

## Casos de uso

- Verificacion de identidad en banca telefonica: el modelo puede puntuar las grabaciones de voz de un cliente para detectar intentos de suplantacion con voz sintetica antes de autorizar operaciones, usando la ventana de aprox. 4 segundos del protocolo.
- Moderacion de contenido en plataformas de audio: integrado en un pipeline de subida de audios, permite marcar clips sospechosos de ser generados artificialmente para revision humana, con inferencia por lotes que reduce el coste por hora de audio.
- Deteccion de fraude en llamadas de voz: como filtro previo en centralitas o sistemas IVR, el detector puede marcar llamadas con audio sintetico para escalar a revision o bloquear la transaccion.
- Evaluacion comparativa de detectores: el empaquetado para la Speech Anti-Spoofing Arena permite ejecutar este checkpoint bajo un protocolo comun y compararlo con otros sistemas anti-spoofing en condiciones equivalentes.
- Auditoria de datasets de voz: antes de entrenar modelos de reconocimiento de voz o de hablante, el detector puede filtrar muestras sinteticas que contaminarian el conjunto de datos.
- Investigacion en forense de audio: como linea base reproducible (licencia MIT, pesos abiertos) para estudiar la robustez de detectores frente a distintos generadores de voz, incluyendo el analisis de su rendimiento por idioma o dominio.
- Control de calidad en produccion de locuciones: verificar que un lote de audios entregado por un proveedor no contiene fragmentos generados por sintesis de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la puntuacion reproduce la salida del `create_predictor` original con una correlacion de Spearman de 1.0 en clips reales, lo que valida la fidelidad del empaquetado, no el rendimiento del modelo frente a otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para los pesos en precision original (318M parametros), mas el overhead de activaciones y del tronco wav2vec2; se estima un uso total en torno a 2-4 GB en funcion del tamano de lote y de la longitud del audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para produccion de alto volumen, GPU de datacenter como A100 o H100 permiten procesar lotes grandes de clips de 4 segundos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; tambien es viable en CPU para volumenes bajos.
- Opciones de despliegue: PyTorch nativo (wrapper `IshikiDeepfake`), motor TensorRT opcional para el tronco wav2vec2; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificacion de audio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| Ishiki-Deepfake-0.5 | 318M | Audio 16 kHz, ventana de 64.600 muestras | MIT | Hugging Face (upstream y copia Arena) | No disponible |
| Alternativas anti-spoofing (p. ej. AASIST, RawNet2) | No disponible | Audio de voz | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el rendimiento puede degradarse en idiomas, acentos o condiciones acusticas poco representadas en el entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, con implicaciones directas en sistemas de autenticacion.
- Limitaciones de contexto: la ventana fija de 64.600 muestras (aprox. 4 segundos) y el mosaico para clips cortos implican que clips mas largos deben segmentarse manualmente; no se documenta el comportamiento en audio de mas de una ventana.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el credito del modelo corresponde a Ishiki Labs y el empaquetado a SpeechAntiSpoofingBenchmarks.
- Caveats para produccion: no se publican metricas de error (EER, AUC) ni evaluaciones por dominio; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion muy limitada y poca validacion externa. El codigo vendorizado elimina imports faltantes de `edits`/`models` y un modulo `fairseq` falso, lo que conviene revisar antes de desplegar. Las fechas de creacion y actualizacion (diciembre de 2026) son posteriores a la fecha habitual de consulta, lo que debe tenerse en cuenta al verificar la procedencia.

## Enlaces

- Hugging Face (copia Arena): https://huggingface.co/SpeechAntiSpoofingBenchmarks/Ishiki-Deepfake-0.5
- Modelo base upstream: https://huggingface.co/ishiki-labs/ishiki-deepfake-0.5
- Speech Anti-Spoofing Arena: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
- Codigo del paper (Weight-Space Programming): https://github.com/ishikilabsinc/audiowsp
