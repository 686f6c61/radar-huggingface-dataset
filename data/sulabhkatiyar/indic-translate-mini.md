# sulabhkatiyar/indic-translate-mini

## Resumen

indic-translate-mini es un modelo de traducción automática desarrollado por sulabhkatiyar que cubre las 22 direcciones de traducción entre inglés y 11 lenguas indias (hindi, bengalí, tamil, telugu, marathi, gujarati, kannada, malayu, punyabí, odia y asamés). Se distribuye como un paquete ONNX cuantizado a int8, con 48,8 millones de parámetros, y está diseñado específicamente para inferencia en CPU sin GPU, con un consumo de memoria de 160-170 MB y un tiempo de carga de 0,3-0,4 segundos.

El modelo resuelve el problema de la traducción inglés-india de baja latencia en entornos sin acelerador hardware: según la model card, es entre 10 y 19 veces más rápido que IndicTrans2-distilled (200M) y entre 42 y 71 veces más rápido que IndicTrans2 (1B) en CPU x86 de un solo hilo. Un único modelo cubre las 22 direcciones mediante una etiqueta de idioma destino, frente a los dos modelos separados que requiere IndicTrans2.

Es relevante ahora porque permite traducción offline en dispositivos de borde, aplicaciones móviles y servidores sin GPU, con una huella de 60 MB en int8 y dependencias mínimas (numpy, onnxruntime y sentencepiece). La model card lo posiciona explícitamente para frases cortas y de uso cotidiano, no para documentos largos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder |
| Parámetros totales | 48,8 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (traducción frase a frase; el input se divide en oraciones) |
| Tipos de cuantización | int8 (por defecto) y fp32 |
| Idiomas soportados | en, hi, ta, bn, te, ml, gu, pa, kn, mr, as, or |
| Licencia | other (upstream-data-licences; cada fuente de datos conserva su propia licencia) |
| Formato de pesos | ONNX (bundle int8 en raíz, fp32 en `fp32/`), tokenizer SentencePiece |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder con d_model de 512, 10 capas de encoder y 2 de decoder, feed-forward con SwiGLU, posiciones rotatorias (RoPE) y grouped-query attention en el decoder. Emplea un vocabulario compartido de SentencePiece de 16k tokens y una máscara de salida por idioma destino, lo que permite cubrir las 22 direcciones con un solo conjunto de pesos. Fue entrenado desde cero (no es un fine-tuning de un modelo existente).

El entrenamiento usó aproximadamente 101 millones de pares de frases deduplicados, explotados en ambas direcciones (unos 213 millones de ejemplos de entrenamiento, incluyendo ejemplos multi-frase y a nivel de documento). Las fuentes principales son BPCC de AI4Bharat (con subcorpus como Samanantar, NLLB-derived bitext y otros), y cada fuente conserva su licencia original. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Traducción automática en 22 direcciones: inglés a cada una de las 11 lenguas indias y viceversa.
- Salida en el script nativo del idioma destino (devanagari, bengalí, tamil, telugu, gujarati, kannada, malayu, gurmukhi, odia, bengalí-asamés).
- Procesamiento por frases: el input se divide en oraciones y se traduce una a una, preservando los saltos de línea.
- Decodificación configurable: beam search de 5 por defecto (con penalización de longitud 1,0) o greedy (`--beam 1`).
- Opción `--native-digits` para escribir los dígitos en el script del idioma destino.
- Inferencia offline en CPU con numpy, onnxruntime y sentencepiece, sin PyTorch ni GPU.
- Soporte de entrada por fichero o stdin en la CLI, y API Python con `Translator.load` y `translate` (acepta cadena o lista de cadenas).
- No se mencionan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Traducción en aplicaciones móviles offline: el bundle int8 de 60 MB y 160-170 MB de RAM pico permite integrar traducción inglés-india en apps sin conexión, con latencia de 25 ms por frase corta en Apple M1.
- Atención al cliente multilingüe en servidores sin GPU: el modelo traduce frases de usuario entre inglés e hindi, tamil, bengalí, etc., en 120-150 ms por frase en CPU x86 de un solo hilo, adecuado para chat de soporte en tiempo real.
- Traducción de contenidos de interfaz y microcopy: para cadenas cortas de UI (botones, mensajes de error, notificaciones) en 11 lenguas indias, donde la velocidad y el tamaño reducido priman sobre la traducción de documentos largos.
- Procesamiento por lotes en pipelines de datos: la API Python acepta listas de frases y permite traducir corpus de frases cortas en CPU, útil para normalización o enriquecimiento de datasets.
- Traducción en dispositivos de borde y sistemas embebidos: al no requerir PyTorch ni GPU y cargar en 0,3-0,4 s, encaja en entornos con recursos limitados donde IndicTrans2 no es viable.
- Baseline de investigación en traducción de lenguas indias: con 48,8 M de parámetros y licencia basada en las fuentes, sirve como referencia compacta para experimentos de traducción automática de bajo coste.
- Traducción de consultas y respuestas en asistentes de voz o chatbots locales: la baja latencia (150 ms indic-inglés en CPU) permite integración en bucles conversacionales sin acelerador.

## Benchmarks y rendimiento

La model card no presenta una tabla de benchmarks de calidad tipo MMLU, HumanEval o GSM8K (no aplicables a un modelo de traducción). Sí incluye datos de velocidad y una afirmación cualitativa de calidad:

| Métrica | Este modelo (int8) | IT2-distilled (200M) | IT2 (1B) |
|---|---|---|---|
| En → Indic (ms/frase, CPU x86, 1 hilo, greedy) | 120-125 | 2.300 | 8.200 |
| Indic → En (ms/frase, CPU x86, 1 hilo, greedy) | 150 | 1.660 | 6.320 |
| Parámetros | 48,8 M | 200 M (por dirección) | 1 B (por dirección) |
| Memoria pico | 160-170 MB | no disponible | no disponible |

En Apple M1: 25 ms por frase corta en greedy y 70 ms con beam 5. La model card afirma que inglés → odia supera a IndicTrans2 (1,1B) en FLORES-200, IN22-Gen e IN22-Conv, pero no se incluyen los números concretos en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU con 160-170 MB de RAM pico.
- GPU recomendadas: no aplica (el modelo está pensado para CPU; no se documenta soporte GPU).
- Cabe en cualquier CPU consumer: Apple M1 (25 ms/frase corta), servidores x86 (120-150 ms/frase en un hilo).
- Despliegue: onnxruntime con numpy y sentencepiece; CLI (`examples/run_cli.sh`) y API Python (`itm.infer.Translator`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 120-125 ms (en→indic) y 150 ms (indic→en) por frase en CPU x86 de un solo hilo en greedy; 25 ms y 70 ms (beam 5) en Apple M1. Carga del modelo en 0,3-0,4 s.
- Tamaño de descarga: 60 MB int8, 238 MB fp32.

## Comparativa con modelos similares

| Modelo | Parámetros | Direcciones | Contexto | Velocidad (CPU x86, 1 hilo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| indic-translate-mini | 48,8 M | 22 (1 modelo) | frase a frase | 120-150 ms/frase | other (upstream) | Hugging Face, ONNX |
| IndicTrans2-distilled | 200 M por dirección | 2 modelos separados | no disponible | 1.660-2.300 ms/frase | no disponible en la información | Hugging Face / AI4Bharat |
| IndicTrans2 | 1 B por dirección | 2 modelos separados | no disponible | 6.320-8.200 ms/frase | no disponible en la información | Hugging Face / AI4Bharat |

No se dispone de datos de calidad comparativa numérica (BLEU, chrF) en la información proporcionada, salvo la afirmación de que inglés → odia supera a IndicTrans2 en FLORES-200, IN22-Gen e IN22-Conv.

## Limitaciones y advertencias

- Orientado a frases cortas y de uso cotidiano; la model card recomienda usar la colección en-indic-translate-v1 para documentos largos o texto complejo.
- Procesa el input oración a oración, por lo que pierde coherencia discursiva en textos largos.
- Solo cubre inglés ↔ 11 lenguas indias; no traduce entre lenguas indias sin pasar por inglés.
- No se documentan sesgos específicos, pero al entrenarse con corpus minados (BPCC, Samanantar, NLLB) puede heredar sesgos de esas fuentes.
- Riesgo de alucinación y de traducciones inexactas en frases ambiguas o dominio especializado; no se aportan métricas de calidad por dominio.
- Licencia "other" basada en las licencias upstream: cada fuente de datos conserva sus términos (por ejemplo, componentes CC-BY-NC-4.0, CC-BY-4.0, CC-BY-SA, ODC-BY), lo que puede restringir el uso comercial según la fuente; es necesario revisar el fichero LICENSE y los términos de cada corpus.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- La fecha de creación indicada (2026-11-22) es posterior a la fecha actual de referencia; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sulabhkatiyar/indic-translate-mini
- Space de demostración: https://huggingface.co/spaces/sulabhkatiyar/indic-translate-mini
- Colección en-indic-translate-v1: https://huggingface.co/collections/sulabhkatiyar/en-indic-translate-v1
- Repositorio IndicTrans2 (AI4Bharat): https://github.com/AI4Bharat/IndicTrans2
- Dataset BPCC: https://huggingface.co/datasets/ai4bharat/BPCC
- Paper de referencia citado (arXiv:2207.04672): https://arxiv.org/abs/2207.04672
