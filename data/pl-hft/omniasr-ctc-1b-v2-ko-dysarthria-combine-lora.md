# PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-combine-lora

## Resumen

omniasr-ctc-1b-v2-ko-dysarthria-combine-lora es un adaptador LoRA (PEFT) publicado por el usuario PL-HFT sobre el modelo base Meta Omnilingual ASR `omniASR_CTC_1B_v2`, un encoder fairseq2 con cabeza de salida CTC de aproximadamente 1.046 millones de parametros. El adaptador especializa el reconocimiento automatico del habla (ASR) en coreano, cubriendo tanto habla con disartria (procedente de AI-Hub 013) como habla tipica (AI-Hub 109), un escenario poco cubierto por los modelos ASR generalistas.

El problema que resuelve es concreto: los sistemas ASR comerciales degradan su precision de forma severa ante habla disartrica (trastornos neuromotores del habla), lo que excluye a estos hablantes de asistentes de voz, subtitulado automatico y herramientas de accesibilidad. Este adaptador entrena unicamente 70.778.880 parametros (6,76% del total) congelando el encoder base y la cabeza CTC, lo que reduce el coste de entrenamiento y permite distribuir un artefacto de solo 0,3 GB que se combina con el checkpoint oficial de Meta en tiempo de carga.

Es relevante ahora porque demuestra que el ajuste fino parametrizado eficiente (LoRA de rango 64) sobre un modelo multilingue de 1B permite obtener CER del 2,11% en un test de disartria coreana, manteniendo un rendimiento razonable en habla tipica (5,7% CER) y en dominios externos como discurso de conferencia (16,49% CER). La licencia Apache 2.0 facilita su uso comercial, aunque la dependencia del checkpoint base de Meta y del ecosistema fairseq2 condiciona el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder fairseq2 con cabeza de salida CTC (modelo base omniASR_CTC_1B_v2) + adaptador LoRA |
| Parametros totales | 1.046.453.936 (modelo base); 70.778.880 entrenables en el adaptador (6,7637%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentos de audio de hasta 29,5 s a 16 kHz en entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base en su formato nativo) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, 576 tensores); checkpoint base nativo `.pt` de Meta |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un encoder transformer fairseq2 con cabeza CTC, el modelo `omniASR_CTC_1B_v2` de Meta. La LoRA tiene rango 64, alpha 128, dropout 0,05 y sin sesgos entrenables; afecta a 288 proyecciones del encoder que corresponden a `q_proj`, `k_proj`, `v_proj`, `output_proj` e `inner_proj`. El fichero safetensors preserva los 576 tensores del adaptador de forma identica a como los genero el entrenador, y el loader mantiene la computacion en float32 de la LoRA, casteando la actualizacion antes de sumarla a la proyeccion base. La cabeza CTC y todos los parametros del modelo base permanecen congelados.

El entrenamiento se ejecuto sobre el corpus combinado de PL-HFT: 321.135 enunciados (514,37 horas) en entrenamiento y 38.459 enunciados (64,77 horas) en validacion, combinando habla disartrica de AI-Hub 013 y habla tipica de AI-Hub 109. Se realizaron 5.020 actualizaciones del optimizador (una epoca nominal) con AdamW fusionado, learning rate 1e-4, 350 pasos de warmup, decaimiento lineal, weight decay 0,01 y norma de gradiente maxima 1,0, sobre una NVIDIA A100-SXM4-80GB. El batch efectivo fue de 64 enunciados (micro-batch 8 con acumulacion de 8). La seleccion del checkpoint se hizo por menor perdida CTC de validacion (4,57254 en el paso 5.020), con CER 4,92% y WER 17,33% en validacion. El audio de entrada se procesa a 16 kHz mono en segmentos de hasta 29,5 segundos.

## Capacidades

- Reconocimiento automatico del habla en coreano, con enfasis en habla disartrica.
- Transcripcion de habla tipica coreana con calidad razonable (CER 5,7% en AI-Hub 109).
- Robustez en dominios externos de habla formal (CER 16,49% en discurso de conferencia AI-Hub 71627).
- Decodificacion CTC nativa mediante el decodificador del modelo base.
- Procesamiento por lotes (`batch_size` configurable en la pipeline de transcripcion).
- No soporta tool calling, function calling, agentes, vision, audio generativo ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingue limitada al coreano en este adaptador (el modelo base es multilingue, pero el ajuste se ha realizado solo en ko).

## Casos de uso

- Subtitulado automatico para contenido coreano con hablantes con disartria: el CER del 2,11% en el test de AI-Hub 013 lo hace viable para generar subtitulos en directo o en diferido de videos divulgativos o educativos protagonizados por personas con trastornos del habla.
- Herramientas de accesibilidad y comunicacion aumentativa: integrado en un asistente de voz personal, permite a usuarios con disartria dictar texto o controlar aplicaciones, aprovechando que el adaptador fue entrenado especificamente con ese tipo de habla.
- Transcripcion de actas clinicas o sesiones de logopedia: el modelo puede transcribir sesiones grabadas en consulta (segmentos de hasta 29,5 s) para su posterior revision por el especialista, con la ventaja de que el adaptador ocupa solo 0,3 GB.
- Generacion de subtitulos para clases y conferencias en coreano: aunque el CER sube al 16,49% en discurso de conferencia, sigue siendo util como primera pasada para luego revisar manualmente, reduciendo el coste de transcripcion.
- Investigacion en ASR y trastornos del habla: sirve como punto de partida reproducible (configuracion y manifiesto de exportacion publicados) para experimentar con otras tecnicas de adaptacion o combinaciones de datasets.
- Pipeline de transcripcion por lotes en servidores: al ser un adaptador PEFT sobre un modelo de 1B, puede desplegarse en infraestructura con GPU moderada y ejecutar la transcripcion de archivos de audio en lote con `pipeline.transcribe([...], batch_size=N)`.
- Normalizacion y minado de corpus de voz coreana: el modelo puede pretranscribir grandes volumenes de audio para su posterior filtrado o anotacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Dataset de evaluacion | Split | CER (%) | WER (%) |
|---|---|---|---|
| Korean Combined Dysarthria + Typical Speech Test (AI-Hub 013 + 109) | test | 4,3 | 15,69 |
| Korean Dysarthria Speech Test (AI-Hub 013) | test | 2,11 | 7,24 |
| Korean Typical Speech Test (AI-Hub 109) | test | 5,7 | 20,96 |
| External Korean Lecture Speech Test (AI-Hub 71627) | test | 16,49 | 42,53 |
| Validacion interna (38.459 enunciados) | validation | 4,92 | 17,33 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR en los mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 1.046 millones de parametros; en float32 requiere aproximadamente 4,2 GB solo para los pesos, mas activaciones y buffers de audio. El adaptador LoRA anade unos 0,28 GB en float32.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A100-SXM4-80GB. Para inferencia, una GPU con 8-16 GB de VRAM (RTX 3080/4080, RTX 4090, A10, L4) deberia ser suficiente con el modelo base en float16 o bfloat16, aunque no se han publicado mediciones.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas, dado el tamano del modelo base; no confirmado por el autor.
- Opciones de despliegue: el autor proporciona un loader propio (`load_omniasr.load_pipeline`) sobre fairseq2 y PEFT, con soporte de CPU y CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniasr-ctc-1b-v2-ko-dysarthria-combine-lora (este) | 1.046 M (70,8 M entrenables) | Segmentos hasta 29,5 s | Coreano | Apache 2.0 | Hugging Face (adaptador) |
| omniASR_CTC_1B_v2 (base, Meta) | 1.046 M | No disponible | Multilingue | No disponible en la informacion | Checkpoint oficial de Meta |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s | Multilingue (incluye coreano) | MIT | Abierto |
| Modelos ASR especificos para disartria coreana | No disponible | No disponible | Coreano | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en los conjuntos de evaluacion usados por el autor.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); conviene tratarlos con cautela.
- El adaptador solo cubre coreano; no hereda las capacidades multilingues del modelo base para otros idiomas.
- El rendimiento cae notablemente en dominios alejados del entrenamiento: CER del 16,49% y WER del 42,53% en discurso de conferencia externo (AI-Hub 71627).
- El entrenamiento uso segmentos de hasta 29,5 s; audios mas largos deben trocearse, lo que puede introducir errores en las fronteras.
- Dependencia estricta del checkpoint base oficial de Meta (`omniASR_CTC_1B_v2`) y del ecosistema fairseq2, lo que complica el despliegue en entornos que no lo soporten.
- Riesgo de alucinacion en ASR: en segmentos con ruido o silencios largos el decodificador CTC puede generar texto espurio; se recomienda validacion humana en aplicaciones criticas.
- Sesgos potenciales: el corpus combina AI-Hub 013 y 109, por lo que el rendimiento puede variar segun edad, genero, dialecto o grado de disartria no representados en el entrenamiento.
- La licencia Apache 2.0 del adaptador no exime de verificar las condiciones del checkpoint base de Meta para uso comercial.
- El repositorio tiene muy poca traccion (36 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PL-HFT/omniasr-ctc-1b-v2-ko-dysarthria-combine-lora
- Checkpoint base oficial de Meta (omniASR_CTC_1B_v2): https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- Model card en coreano (referenciada en el README): ./README.ko.md
- Configuracion de entrenamiento: ./metadata/training_config.yaml
- Manifiesto de exportacion: ./metadata/export_manifest.json
- Metricas de evaluacion: ./metadata/evaluation_metrics.json
