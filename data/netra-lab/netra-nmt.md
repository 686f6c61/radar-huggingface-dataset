# Netra-Lab/Netra-NMT

## Resumen

Netra NMT es un modelo de traducción automática inglés↔khmer desarrollado por Netra-Lab. Se trata de un transformer encoder-decoder de 77 millones de parámetros entrenado desde cero sobre unos 220 millones de tokens de texto paralelo, capaz de cubrir ambas direcciones (inglés→khmer y khmer→inglés) con un único conjunto de pesos. Su propuesta diferencial es la eficiencia: un modelo dos órdenes de magnitud menor que las alternativas multilingües de NLLB o MADLAD-400, pero con un rendimiento competitivo en la dirección inglés→khmer.

El modelo se distribuye principalmente en formato ONNX Runtime, lo que permite ejecutarlo en CPU sin dependencia de PyTorch, y se acompaña del paquete `netra-nmt` (PyPI), una imagen Docker con aplicación web y API REST, y pesos en safetensors para reentrenamiento. La arquitectura emplea un encoder profundo (12 capas) y un decoder superficial (2 capas), una asimetría deliberada que reduce el coste de decodificación sin sacrificar la representación de la entrada.

Es relevante ahora porque cubre un par de lenguas con poca cobertura en modelos abiertos y lo hace con un coste de inferencia muy bajo en CPU: según la model card, 39,1 ms por frase en modo greedy y 63,5 ms con beam-5 en un Intel i7-13700KF, frente a los 550,8 ms por frase de NLLB-350M. La licencia MIT facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (encoder profundo de 12 capas, decoder superficial de 2 capas), d_model 512, 8 cabezas, FFN 2048 |
| Parametros totales | 77M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | fuentes truncadas a 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) y khmer (km) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx, decoder_step.onnx) y safetensors (fp16 para fine-tuning) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder con asimetría encoder/decoder: 12 capas en el encoder y solo 2 en el decoder, con d_model de 512, 8 cabezas de atención y FFN de 2048. Incorpora embeddings posicionales rotatorios (RoPE), RMSNorm en configuración pre-norm, activación SwiGLU, una única tabla de embeddings compartida entre encoder, decoder y la cabeza de salida (tied), y caché KV para la decodificación. El vocabulario es de 32.000 tokens con tokenizador SentencePiece. La dirección de traducción se controla mediante un marcador de idioma objetivo (`<2km>` o `<2en>`) antepuesto a la fuente; el inglés se normaliza en NFC y se pasa a minúsculas, y el khmer se segmenta en palabras con khmercut.

El entrenamiento se realizó desde cero sobre aproximadamente 220 millones de tokens de texto paralelo, combinando los datasets `Netra-Lab/bilingual-en-km`, `Netra-Lab/khmer-english-pairs-raw`, `lyfeyvutha/nllb-en-km-316K`, `KrorngAI/ParaCrawl-English-Khmer-v2` y `SeyhaLite/Translate-English-Khmer-All`. No se detalla en la información disponible si hubo fases de RLHF o DPO. La innovación técnica destacable está en la decodificación: el beam search se detiene en cuanto ningún haz activo puede superar al mejor haz finalizado, lo que según la model card produce exactamente la misma salida que un beam search de longitud completa (1.018 de 1.018 pares idénticos en el conjunto ALT) pero mucho antes; combinado con ONNX Runtime, reduce el tiempo por frase de 701,1 ms a 63,5 ms en beam-5.

## Capacidades

- Traducción bidireccional inglés→khmer y khmer→inglés con un único modelo.
- Decodificación greedy y beam search con parada temprana exacta.
- Ejecución en CPU mediante ONNX Runtime, sin PyTorch.
- Paquete Python (`netra-nmt`) con función `translate()` y CLI (`netra-nmt --text ... --mode beam`).
- Servidor con aplicación web y API REST (`POST /api/translate`) a través de la imagen Docker, funcionando offline.
- Pesos fp16 en safetensors para fine-tuning sobre pares propios (`training/finetune.sh`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente de traducción.
- Capacidades multilingües limitadas a los dos idiomas indicados.

## Casos de uso

- Traducción de documentación técnica y manuales de inglés a khmer: el modelo acepta fuentes de hasta 256 tokens y su decoder de 2 capas permite procesar lotes grandes en CPU, adecuado para pipelines de localización por lotes.
- Localización de interfaces y contenido web: con 39,1 ms por frase en greedy sobre CPU, se puede integrar en un servicio de traducción bajo demanda sin GPU, con la API REST incluida en la imagen Docker.
- Atención al cliente en khmer: traducción de mensajes entrantes al inglés para agentes que no dominan el idioma y de las respuestas de vuelta al khmer, con latencia de decenas de milisegundos por frase.
- Traducción de contenido periodístico o de ONG: el modelo obtiene el mejor TER de todos los sistemas comparados en inglés→khmer (60,47), lo que lo hace útil cuando prima la fidelidad sobre la fluidez estilística.
- Procesamiento de corpus para investigación lingüística: generación de traducciones alineadas a gran escala sobre textos khmer para análisis o aumento de datos, ejecutable en hardware modesto.
- Despliegue en entornos con recursos limitados o aislados: la imagen Docker funciona offline y el modelo corre en CPU, lo que permite usarlo en equipos sin GPU o en redes desconectadas.
- Punto de partida para fine-tuning en dominios específicos: los pesos safetensors fp16 y el script de entrenamiento permiten adaptar el modelo a vocabulario jurídico, médico o técnico con pares propios.

## Benchmarks y rendimiento

Resultados sobre el split de test ALT (`mutiyama/alt`, 1.018 pares), decodificación greedy, spBLEU con tokenizador FLORES-200 (mayor es mejor):

| Modelo | Parámetros | EN → KM | KM → EN |
|---|---:|---:|---:|
| NLLB-350M (EN-KM) | 350M | 18,89 | 0,26 |
| NLLB-200 distilled 600M | 600M | 9,24 | 31,28 |
| NLLB-200 distilled 1.3B | 1,3B | 16,62 | 35,15 |
| MADLAD-400 | 3B | 16,19 | 36,13 |
| Google Translate | — | 28,93 | 34,86 |
| Netra NMT | 77M | 25,83 | 19,47 |

Según la model card, Netra NMT logra el mejor TER de todos los sistemas en inglés→khmer (60,47) y el mejor spBLEU tras Google Translate en esa dirección, mientras que en khmer→inglés queda 15,7 puntos de spBLEU por detrás de NLLB-200 1.3B. La model card incluye además métricas chrF++, COMET (wmt22-comet-da) y BERTScore F1 (xlm-roberta-base) en gráficas, pero sus valores numéricos no se detallan en la información disponible.

Rendimiento de velocidad en inglés→khmer (mediana de ms por frase sobre 20 frases, Intel i7-13700KF de 16 hilos):

| Versión | Greedy ms/frase | Beam-5 ms/frase |
|---|---:|---:|
| netra-nmt 0.1.0 (PyTorch, beam completo) | 62,6 | 701,1 |
| netra-nmt 1.0.0 (ONNX Runtime, parada temprana) | 39,1 | 63,5 |

La model card también compara con NLLB-350M en CPU (65,6 ms frente a 550,8 ms por frase en greedy) y ofrece gráficas de velocidad en CPU y GPU (RTX 3060) sin cifras adicionales en el texto.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU con ONNX Runtime; el encoder ocupa 136 MB y el decoder 52 MB, por lo que cabe holgadamente en memoria de sistema convencional.
- GPU: la model card menciona pruebas en una RTX 3060, de modo que cabe en GPU de consumo; no se detallan requisitos de VRAM.
- VRAM estimada: no disponible; con 77M de parámetros en fp16 los pesos rondan los 154 MB, pero no se publica una cifra oficial.
- Despliegue: paquete `netra-nmt` (extra `[cpu]` o `[gpu]`), CLI, servidor con API REST e imagen Docker `ghcr.io/netra-ai-lab/netra-nmt`; también un Space de demostración. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 39,1 ms por frase en greedy y 63,5 ms en beam-5 sobre i7-13700KF; el throughput agregado no se detalla.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | EN → KM (spBLEU) | KM → EN (spBLEU) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Netra NMT | 77M | en, km | 25,83 | 19,47 | MIT | ONNX y safetensors en Hugging Face |
| NLLB-200 distilled 1.3B | 1,3B | 200 | 16,62 | 35,15 | CC-BY-NC-4.0 (según el modelo original) | Hugging Face |
| MADLAD-400 | 3B | 400+ | 16,19 | 36,13 | Apache 2.0 (según el modelo original) | Hugging Face |
| Google Translate | — | cientos | 28,93 | 34,86 | propietaria | API de pago |

Netra NMT es entre 4 y 40 veces más pequeño que las alternativas abiertas comparadas y gana en inglés→khmer a todas ellas excepto Google Translate, mientras que pierde claramente en khmer→inglés. Su ventaja práctica es el coste de inferencia en CPU y una licencia MIT permisiva; su desventaja, la cobertura limitada a un único par de idiomas.

## Limitaciones y advertencias

- Rendimiento asimétrico: en khmer→inglés queda 15,7 puntos de spBLEU por detrás de NLLB-200 1.3B, por lo que no es recomendable como sistema principal en esa dirección.
- Cobertura lingüística restringida a inglés y khmer; no traduce desde o hacia otros idiomas.
- Fuentes truncadas a 256 tokens: los documentos largos deben dividirse en fragmentos antes de traducir.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez frente a dominios especializados.
- Riesgo de alucinación y de traducciones fluentes pero infieles, habitual en modelos NMT pequeños entrenados sobre corpus paralelos heterogéneos; se recomienda revisión humana en contextos críticos.
- El pipeline asume preprocesado concreto (normalización NFC, minúsculas en inglés, segmentación con khmercut); usar los pesos sin el paquete puede degradar la calidad.
- Aunque la licencia es MIT, los datasets de entrenamiento de terceros pueden tener condiciones propias que conviene revisar antes de un uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la información sobre cuantizaciones y VRAM no está publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Netra-Lab/Netra-NMT
- Repositorio GitHub: https://github.com/netra-ai-lab/Netra-NMT
- Imagen Docker: https://github.com/netra-ai-lab/Netra-NMT/pkgs/container/netra-nmt
- Paquete PyPI: https://pypi.org/project/netra-nmt/
- Demo Space: https://huggingface.co/spaces/Darayut/Netra-NMT
- Conjunto de evaluación ALT: https://huggingface.co/mutiyama/alt
- Dataset Netra-Lab/bilingual-en-km: https://huggingface.co/datasets/Netra-Lab/bilingual-en-km
- Dataset Netra-Lab/khmer-english-pairs-raw: https://huggingface.co/datasets/Netra-Lab/khmer-english-pairs-raw
- Dataset lyfeyvutha/nllb-en-km-316K: https://huggingface.co/datasets/lyfeyvutha/nllb-en-km-316K
- Dataset KrorngAI/ParaCrawl-English-Khmer-v2: https://huggingface.co/datasets/KrorngAI/ParaCrawl-English-Khmer-v2
- Dataset SeyhaLite/Translate-English-Khmer-All: https://huggingface.co/datasets/SeyhaLite/Translate-English-Khmer-All
