# sbdhkfl/whisper-tiny-stt

## Resumen
`whisper-tiny-stt` es un ajuste fino (full fine-tune) del modelo de reconocimiento automatico del habla `openai/whisper-tiny`, publicado por el usuario `sbdhkfl` dentro de su proyecto personal "Laptop AI Suite", una coleccion de diez modelos diminutos entrenados sobre un portatil con Intel i7-1260P, 16 GB de RAM y sin GPU CUDA. El modelo resuelve la tarea de transcripcion de voz a texto (ASR) en ingles y esta pensado para escenarios en los que la inferencia debe ejecutarse en CPU con recursos muy limitados.

Se trata de un modelo encoder-decoder tipo Transformer con 37.760.640 parametros y un repositorio de apenas 0,2 GB, lo que lo hace desplegable en equipos sin GPU dedicada. La relevancia practica es limitada pero concreta: sirve como ejemplo reproducible de un pipeline de fine-tuning de ASR completo (entrenamiento, evaluacion y publicacion) y como modelo base ligero para transcripcion de enunciados cortos en ingles.

El entrenamiento propiamente dicho es minimo (65 filas de entrenamiento, 28 pasos, 199 segundos), por lo que debe interpretarse mas como una prueba de concepto reproducible que como un modelo listo para produccion. La licencia MIT facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; Whisper-tiny usa ventanas de audio de 30 segundos, aunque el dato no aparece en la model card |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun la model card: "English short utterances"); lista oficial de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-tiny |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | hf-internal-testing/librispeech_asr_dummy |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento
El modelo parte de `openai/whisper-tiny`, la variante mas pequena de la familia Whisper de OpenAI, con arquitectura Transformer encoder-decoder orientada a reconocimiento automatico del habla. El autor indica que se realizo un ajuste fino completo (full fine-tune) de todos los pesos sobre el dataset publico `hf-internal-testing/librispeech_asr_dummy`. No se reporta informacion sobre datos adicionales, tecnicas de RLHF/DPO, decodificacion especulativa ni innovaciones de atencion.

Los hiperparametros y metricas de entrenamiento reportados por el autor son: 65 filas de entrenamiento, 4 filas de evaluacion, 28 pasos, perdida final de 3,043, tiempo de entrenamiento de 199 segundos y un WER de evaluacion de 0,04762 con normalizacion de mayusculas y puntuacion. Se trata de un proceso extremadamente corto, ejecutado integramente en CPU, que funcionalmente equivale a un smoke test reproducible del pipeline de fine-tuning mas que a un entrenamiento sustancial. No se especifica el numero de tokens de audio procesados.

## Capacidades
- Transcripcion de voz a texto (speech-to-text) en ingles, orientada a enunciados cortos.
- Generacion de texto derivada de la transcripcion (salida con puntuacion y mayusculas).
- Inferencia en CPU sin GPU, gracias a su tamano (37,7 M de parametros).
- Integracion con la libreria `transformers` mediante `WhisperProcessor` y `WhisperForConditionalGeneration`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio bidireccional ni modo de pensamiento.

## Casos de uso
- Transcripcion de notas de voz en un portatil sin GPU: el modelo procesa enunciados cortos en ingles directamente en CPU, con una huella de memoria minima (0,2 GB de repo).
- Prototipado de pipelines ASR reproducibles: al incluir codigo de entrenamiento, metricas y muestras de evaluacion en el repositorio del autor, sirve como plantilla para validar un flujo de fine-tuning completo en local.
- Demos academicas o docentes de ASR: permite ilustrar el funcionamiento de Whisper y el ciclo de ajuste fino en hardware modesto.
- Pruebas unitarias de integracion con `transformers`: su tamano reducido facilita tests rapidos de carga, tokenizacion de audio y decodificacion sin necesidad de recursos externos.
- Preprocesado de audio para busqueda o indexacion de grabaciones cortas en ingles (por ejemplo, dictados de una frase), donde un WER bajo en utterances cortos puede ser suficiente.
- Evaluacion comparativa de cuantizaciones o backends de inferencia: como modelo pequeno, permite medir latencias y throughput en CPU con distintos formatos.
- Filtrado rapido de audio en aplicaciones embebidas o con recursos restringidos donde no se puede desplegar un modelo ASR mayor.

## Benchmarks y rendimiento
El autor reporta una unica metrica interna de evaluacion, calculada sobre las 4 filas del split dummy de LibriSpeech, con normalizacion de mayusculas y puntuacion:

| Metrica | Valor |
|---|---|
| Eval WER | 0,04762 |
| Final loss | 3,043 |
| Train rows | 65 |
| Eval rows | 4 |
| Steps | 28 |
| Train seconds | 199 |

No se han publicado resultados de benchmarks estandar (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR, ni WER completo en LibriSpeech test-clean/test-other) en la informacion disponible. Las muestras de evaluacion incluidas en la model card muestran cuatro predicciones; conviene notar errores en algunas de ellas (por ejemplo, "wraps" por "raps" y "Brienne" por "Brion"), lo que sugiere que la metrica agregada sobre solo 4 muestras no debe extrapolarse.

## Requisitos de hardware
- VRAM estimada: minimale; el repositorio ocupa 0,2 GB en safetensors con 37,7 M de parametros, por lo que la inferencia cabe holgadamente en memoria CPU (del orden de varios cientos de MB, dato exacto no disponible).
- GPU recomendadas: no requerida; el autor lo entreno y valido en un Intel i7-1260P con 16 GB de RAM y sin GPU CUDA. Cualquier GPU moderna (A100, H100, RTX 4090 o inferiores) ejecutaria el modelo de forma trivial, aunque no aporta apenas ventaja frente a CPU.
- Cabida en consumer GPU: si, en cualquier GPU consumer con al menos unos pocos GB de memoria; tambien funciona en CPU integrada.
- Opciones de despliegue: `transformers` (es la unica documentada en la model card). Por ser un modelo Whisper estandar en safetensors, en principio es convertible a otros runtimes (ONNX, llama.cpp, vLLM), aunque el autor no documenta dichas integraciones. No se documenta soporte explicito en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se conoce el tiempo de entrenamiento (199 segundos para 28 pasos en el portatil del autor), no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Estado |
|---|---|---|---|---|
| sbdhkfl/whisper-tiny-stt | 37,7 M | no disponible | MIT | Ajuste fino minimo (28 pasos) |
| openai/whisper-tiny (modelo base) | 37,7 M | no disponible | no disponible en esta informacion | Modelo oficial de referencia, ampliamente usado |
| openai/whisper-base | no disponible en esta informacion | no disponible | no disponible en esta informacion | Variante superior de la familia Whisper |

La unica comparacion directa segura es con su modelo base `openai/whisper-tiny`, que comparte arquitectura y numero de parametros (37,7 M). Distingue a este ajuste la licencia MIT del repositorio publicado y los datos de entrenamiento reducidos; no hay datos de rendimiento comparativos entre ambos en la informacion disponible. Cualquier comparacion adicional (por ejemplo, con Whisper-base o modelos ASR alternativos) no puede sustentarse con los datos proporcionados.

## Limitaciones y advertencias
- Entrenamiento insuficiente: solo 65 filas de entrenamiento y 28 pasos implican que el modelo probablemente no mejora de forma sustancial al modelo base; la evaluacion sobre 4 filas no es estadisticamente significativa.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al haber sido ajustado sobre una muestra diminuta de LibriSpeech (audio de lectura en ingles), no se ha evaluado su comportamiento con otras voces, acentos o condiciones acusticas.
- Riesgo de alucinacion: los modelos Whisper son propensos a alucinar texto en segmentos de silencio o ruido; no se documenta en la model card ningun mecanismo de mitigacion.
- Limitaciones de idioma: el autor explota solo enunciados cortos en ingles; no se garantiza soporte plurilingue aunque el modelo base Whisper-tiny lo incluye de forma limitada, ni se ha validado.
- Limitaciones de audio largo: el modelo esta orientado a enunciados cortos; no se documenta el manejo de grabaciones largas ni de segmentacion.
- Restricciones de licencia: licencia MIT en el repositorio, sin restricciones documentadas para uso comercial; conviene verificar la licencia del modelo base `openai/whisper-tiny` antes de uso comercial.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes, fue creado en diciembre de 2026 y carece de validaciones externas; no es adecuado como unico componente ASR en produccion sin evaluacion propia de WER con el audio objetivo.
- Las muestras de evaluacion del autor contienen errores de transcripcion que ilustran la variabilidad del modelo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sbdhkfl/whisper-tiny-stt
- Repositorio del autor (Laptop AI Suite): https://github.com/sbdhkfl/laptop-ai-suite
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset de entrenamiento citado: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
