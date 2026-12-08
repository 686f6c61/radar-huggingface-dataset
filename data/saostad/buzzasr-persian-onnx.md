# saostad/buzzasr-persian-onnx

## Resumen

BuzzASR Persian ONNX es una exportación a formato ONNX Runtime con cuantización INT8 del modelo BuzzASR/persian, un ajuste fino completo de OpenAI Whisper-large-v3 para el idioma persa (farsi). El modelo original fue desarrollado por Lemn Lab en colaboración con EleutherAI, y esta versión ha sido empaquetada por el usuario saostad para su uso con la herramienta de dictado Dictate. El modelo resuelve el problema de reconocimiento automático de voz (ASR) en persa, un idioma con relativamente pocos recursos en el ecosistema Whisper.

La característica técnica más relevante de esta exportación es que BuzzASR reemplaza el tokenizador original de Whisper, lo que hace que whisper.cpp no pueda ejecutarlo; por ello se utiliza ONNX Runtime como motor de inferencia. La arquitectura subyacente es la de Whisper-large-v3 (transformer encoder-decoder), pero con un vocabulario y tokenizador adaptados al persa. El repositorio ocupa 1,6 GB e incluye los grafos ONNX del encoder y decoder, filtros mel, tokenizador y configuración de decodificación.

Esta ficha es relevante para desarrolladores que necesiten integrar ASR en persa en producción con un consumo de recursos reducido gracias a la cuantización INT8, y que requieran un formato portable (ONNX) que funcione fuera del ecosistema PyTorch/transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-large-v3 fine-tune) |
| Parametros totales | no disponible (hereda el tamaño de Whisper-large-v3, ~1550M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (mel [1, 128, 3000]); contexto de texto limitado por el decoder de Whisper |
| Tipos de cuantizacion | INT8 dinamica (MatMul y Gather) |
| Idiomas soportados | Persa (fa) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_int8.onnx, decoder_int8.onnx, con ficheros .data asociados) |

## Arquitectura y entrenamiento

El modelo base BuzzASR/persian es un ajuste fino completo de OpenAI Whisper-large-v3 realizado por Lemn Lab con EleutherAI, documentado en el paper arXiv:2609.09554. Whisper-large-v3 es un transformer encoder-decoder entrenado originalmente para ASR multilingue y traduccion de voz; el fine-tune adapta el modelo al persa y, de forma destacable, sustituye el tokenizador original de Whisper por uno propio, lo que rompe la compatibilidad con implementaciones que asumen el vocabulario estandar (como whisper.cpp).

Esta exportación ONNX aplica cuantización dinamica INT8 a las operaciones MatMul y Gather. El encoder recibe el espectrograma log-mel [1, 128, 3000] y produce las claves y valores de cross-attention de todas las capas del decoder (cross_k, cross_v [32, 1, 1500, 1280]). El decoder recibe los tokens, la cache de self-attention y las cross keys/values, y devuelve los logits de la ultima posicion [1, 53474] junto con la cache actualizada. El vocabulario de 53.474 tokens corresponde al tokenizador BPE byte-level propio de BuzzASR. La decodificacion es greedy simple; segun la model card, la penalizacion por repeticion y la prohibicion de 3-gramas repetidos del modelo original eliminaban repeticiones reales y obtenian peor puntuacion en las comprobaciones del autor, por lo que se descartaron. Los pesos se generaron con el script export-buzzasr-onnx.py del repositorio de Dictate.

## Capacidades

- Reconocimiento automatico de voz (ASR) en persa: transcripcion de audio a texto.
- Decodificacion greedy con cache de self-attention y cross-attention para inferencia eficiente.
- Incluye un detector de voz (voice-detector gate) en la configuracion de Dictate que solo decodifica ventanas cuando detecta habla.
- Front-end de audio integrado: filtros mel Slaney [128, 201] compatibles con el preprocesado de Whisper.
- Tokenizador BPE byte-level propio (tokenizer.json) con vocabulario de 53.474 tokens.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta vision ni audio mas alla de la transcripcion de voz.
- Capacidad multilingue limitada al persa (etiqueta de idioma fa).

## Casos de uso

- Dictado por voz en persa: integracion directa con la herramienta Dictate mediante `dictate download --buzz-persian`, permitiendo transcripcion en tiempo real o por lotes en el escritorio del usuario.
- Subtitulado automatico de contenido audiovisual en persa: el modelo puede transcribir audio de 30 segundos por ventana, adecuado para generar subtitulos de videos, podcasts o reuniones en farsi.
- Atencion al cliente en persa: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento, con la ventaja de la cuantizacion INT8 que reduce los requisitos de memoria.
- Investigacion linguistica y corpus en persa: generacion de transcripciones a gran escala para estudios de lenguaje, con la salvedad de que requiere revision humana por el riesgo de alucinacion en silencios.
- Sistemas de accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en entornos de habla persa, desplegable en servidores modestos gracias al formato ONNX INT8.
- Procesamiento de archivos de audio historicos o de archivo en persa: transcripcion por lotes con ONNX Runtime, que permite ejecutar en CPU o GPU sin depender de PyTorch.
- Integracion en pipelines de transcripcion con deteccion de voz: el gate de voice-detector evita decodificar silencios y ruido, reduciendo falsos positivos en entornos con pausas frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que la decodificacion greedy con estos grafos reprodujo palabra por palabra las transcripciones del modelo en fp32 con transformers en los clips comprobados por el autor, pero no se proporcionan cifras de WER, MMLU ni otras metricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,6 GB en disco, y la cuantizacion INT8 reduce la huella de memoria frente al modelo fp32 original (Whisper-large-v3 en fp32 ronda los 6 GB).
- GPU recomendadas: no especificadas en la informacion; por el tamano del modelo, una GPU consumer con 4-8 GB de VRAM deberia ser suficiente, aunque no se confirma.
- Cabe en GPU consumer: probablemente si, dado el tamano INT8 del repositorio (1,6 GB), aunque no hay confirmacion explicita.
- Opciones de despliegue: ONNX Runtime (motor previsto por el autor); no es compatible con whisper.cpp debido al tokenizador propio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BuzzASR Persian ONNX (este) | ~1550M (heredado, no confirmado) | Ventana de 30 s | Persa | MIT | ONNX INT8 |
| Whisper-large-v3 (OpenAI) | ~1550M | Ventana de 30 s | Multilingue | MIT | PyTorch, safetensors, GGUF/whisper.cpp |
| BuzzASR/persian (original) | ~1550M (no confirmado) | Ventana de 30 s | Persa | MIT | PyTorch/safetensors (no confirmado) |

No se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada. La principal diferencia frente a Whisper-large-v3 es la especializacion en persa y el tokenizador propio; frente al modelo original, esta version ofrece cuantizacion INT8 y portabilidad a ONNX Runtime.

## Limitaciones y advertencias

- Alucinacion en silencios y ruido: como otros fine-tunes de Whisper, el modelo inventa texto cuando no hay habla; la model card indica que Dictate solo decodifica ventanas cuando el detector de voz detecta habla, pero fuera de ese entorno el riesgo persiste.
- Incompatibilidad con whisper.cpp: el tokenizador reemplazado impide usar el ecosistema whisper.cpp; es necesario ONNX Runtime.
- Idioma unico: solo persa (fa); no se debe esperar buen rendimiento en otros idiomas.
- Decodificacion greedy sin penalizacion por repeticion: se elimino la penalizacion del modelo original porque borraba repeticiones reales; esto puede producir repeticiones no deseadas en algunos casos.
- Licencia MIT: permite uso comercial, pero se recomienda verificar las condiciones del modelo base BuzzASR/persian y de Whisper-large-v3.
- Sin datos de benchmarks: no hay metricas publicas de WER que permitan evaluar la calidad de forma objetiva.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente y sin validacion comunitaria.
- Fecha de creacion futura (2026-12-08) en los metadatos: dato anomalo que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saostad/buzzasr-persian-onnx
- Modelo base: https://huggingface.co/BuzzASR/persian
- Paper: https://arxiv.org/abs/2609.09554
- Repositorio Dictate: https://github.com/saostad/dictate
- Script de exportacion: https://github.com/saostad/dictate/blob/main/scripts/export-buzzasr-onnx.py
