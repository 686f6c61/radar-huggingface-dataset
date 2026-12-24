# pandakingpunc/megazeka-sayi-byt5-tr-itn

## Resumen

Megazeka-Sayı (versión 4.0) es un adaptador LoRA sobre `google/byt5-base` desarrollado por el usuario pandakingpunc, diseñado para realizar normalización inversa de texto (ITN) en turco: convierte números escritos con palabras ("bin iki yüz elli") a su representación en cifras ("1.250"), respetando las reglas ortográficas de la TDK y dejando intacto el resto del texto. Resuelve un problema específico de los sistemas ASR (reconocimiento automático del habla) en turco, cuya salida transcribe cifras como palabras y requiere posprocesado para obtener texto útil.

La dificultad técnica central es la desambiguación contextual: palabras turcas como "yedi" (siete/pronombre enclítico), "altı" (seis/debajo) o "bin" (mil/montar) exigen distinguir si son numerales o no, algo que un sistema basado en reglas no puede hacer sin corromper el texto. El modelo se distribuye como adaptador PEFT (safetensors) y como GGUF compatible con llama.cpp para ejecución completamente offline. El repositorio ocupa aproximadamente 0,4 GB y soporta exclusivamente el idioma turco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5 / ByT5) con adaptador LoRA |
| Parámetros totales | No disponible para el adaptador completo; 43,06 M parámetros entrenables (LoRA r=64, alpha=128, all-linear), adaptador de 172,3 MB; base (`byt5-base`) no cuantificado en la ficha |
| Parámetros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF compatible con llama.cpp (la model card describe paquetes "byte-exactos"), no se detallan niveles concretos de cuantización |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY-NC-SA 4.0 (no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/byt5-base`, un transformer encoder-decoder que opera sobre bytes UTF-8 crudos en lugar de tokens subword, lo que lo hace especialmente adecuado para un dominio de manipulación de cadenas. Sobre esa base se aplica un adaptador LoRA con r=64, alpha=128 y configuración `all-linear`, con 43,06 M parámetros entrenables (172,3 MB de adaptador). El entrenamiento se realizó en un NVIDIA L4 de Colab Pro con 242.293 pares de datos durante 2,5 épocas (18.930 pasos, 162,7 minutos), usando batch efectivo de 32, bucketed batching y cosine LR. La mejor pérdida de validación fue de 0,00134 en el paso 18.000, checkpoint seleccionado como `v4-best`.

Los datos de entrenamiento provienen del dataset `pandakingpunc/megazeka-sayi-tr-itn-pairs`. La versión 4.0 añadió cuatro fuentes nuevas (F, G, H, I) focalizadas en casos difíciles: límites y opuestos aritméticos ("dört dörtlük", "dört bir yan"), resistencia a contaminación de contexto, trampas de subcadenas numéricas dentro de palabras ("kahvaltı", "güçte", "kabin", "dert") y positivos faltantes. El modelo se acompaña de un filtro de protección (`koru()`) aplicado de forma consistente en la evaluación.

## Capacidades

- Normalización inversa de texto (ITN) en turco: convierte números escritos como palabras a cifras con formato correcto según las reglas de la TDK ("yüzde on iki buçuk" -> "%12,5").
- Desambiguación contextual para distinguir numerales de homógrafos o palabras relacionadas: "yedi" como cifra frente a "yedi" (pronombre), "altı" como cifra frente a "altında", "bin" como mil frente a "binmek".
- Posprocesado de salida de sistemas ASR (Whisper y otros), con ejemplos de salida que incluyen unidades monetarias (TL), porcentajes, horas, fechas y números de teléfono.
- Preservación del texto no numérico: la model card incluye casos de fraseología y refranes que deben quedar intactos ("dört dörtlük", "altına").
- Capacidad de proceso multi-cadena: la evaluación incluye pasajes de dictado con múltiples frases.
- No se describen capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Posprocesado de transcripciones ASR: un pipeline de reconocimiento de voz en turco (por ejemplo Whisper) produce texto con cifras escritas como palabras; el modelo se aplica como paso posterior para convertirlas a cifras antes de enviar el texto a bases de datos o interfaces.
- Transcripción de llamadas de atención al cliente: la model card muestra el caso de "toplam bin iki yüz elli lira elli kuruş" -> "toplam 1.250,50 TL", que es directamente relevante para extraer importes de conversaciones de atención o de finanzas.
- Extracción de entidades numéricas en documentos escritos: convert ignores los números escritos en palabras de informes o actas para que un extractor downstream pueda procesarlos con parsers.
- Procesamiento de dictados de noticias y reuniones: los pasajes multi-cadena validados en la evaluación (`challenge4.jsonl`) incluyen dictados largos, lo que permite su uso sobre transcripciones de reuniones o notas de voz.
- Normalización de fechas, horas y teléfonos: la model card muestra la conversión de "seis kasım iki bin yirmi altıda" a "8 Kasım 2026'da" y de secuencias de dígitos dictados a números de teléfono.
- Pipelines offline y embebidos: el modelo se distribuye en GGUF compatible con llama.cpp y funciona sin conexión, lo que permite desplegarlo en dispositivos o entornos aislados que no pueden usar APIs externas.

## Benchmarks y rendimiento

La model card publica una evaluación detallada en conjuntos nuevos no vistos durante el entrenamiento y en conjuntos de prueba generados por plantillas. Resultados de la versión 4.0:

| Conjunto | Tipo | v3.0 | v4.0 (`v4-best`) | Tasa de error de conversión v3.0 -> v4.0 |
|---|---|---:|---:|---:|
| `challenge4` (160) | Nuevo, moderno/ASR/trampas | 83,12 % (133/160) | 96,25 % (154/160) | 19,1 % -> 4,3 % |
| `gercek4` (169) | Nuevo, Common Voice turco (CC0), etiquetado a mano | 95,27 % (161/169) | 96,45 % (163/169) | 3,9 % -> 2,6 % |
| Conjunto real 1 (279, desarrollo) | Texto real | 96,1 % (268) | 97,49 % (272) | — (1,2 % sobre n=163) |
| Conjunto real 2 (150, desarrollo) | Texto real | 96,7 % (145) | 97,33 % (146) | — (4,2 % sobre n=96; positivos 54/54) |
| Conjunto real 3 (198, selección v3.0) | Texto real | 95,5 % (189) | 96,97 % (192) | — (4,2 % sobre n=120; positivos 77/78) |
| **Total real 1–4 (796** frases) | Texto real | 95,85 % (763) | 97,11 % (773) | +10 neto |
| Conjunto de dificultad manual 1 (100) | Difícil, inflado | 97,0 % | 100,0 % (100) | 0,0 % (n=28) |
| Conjunto de dificultad oculto 2 (50) | Difícil | 98,0 % | 100,0 % (50) | 0,0 % (n=21) |
| Conjunto de dificultad oculto 3 (83) | Difícil | 97,6 % | 100,0 % (83) | 0,0 % (n=27) |

Conjuntos de prueba generados por plantillas (exact match):

| Conjunto | Kural tabanlı | v2.5 | v3.0 | v4.0 (`v4-best`) | Tasa de error v4.0 |
|---|---:|---:|---:|---:|---:|
| Test v1.0 (2.000) | 59,2 % | 99,1 % | 99,3 % | 99,65 % | 0,12 % |
| Test v1 congelado (2.000) | 53,2 % | 99,7 % | 99,8 % | 99,85 % | 0,00 % |
| Test nuevas fuentes v2.0 (1.400) | 42,3 % | 97,7 % | 98,9 % | 99,93 % (1.399/1.400) | 0,00 % |
| Test real/plantilla v2.5 (5.494) | 35,5 % | 97,6 % | 98,9 % | 99,47 % | 0,04 % (v3.0: 0,84 %) |
| Nuevo test disjunto v4.0 (3.800) | — | — | — | 99,16 % | 1,44 % (CER 0,10 %) |

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo está especializado en una tarea acotada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al tratarse de una base ByT5-base con adaptador de 172,3 MB, cabe con holgura en GPUs de 8–16 GB; los pesos GGUF permiten ejecución en CPU.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA L4; para inferencia basta con una GPU consumer o incluso CPU.
- Capacidad en GPU consumer: previsiblemente en todas las GPUs con al menos 4–8 GB de VRAM, dado el tamaño de la base y el adaptador. El tamaño del repositorio es de 0,4 GB.
- Opciones de despliegue: PEFT (librería `peft` con base `google/byt5-base`), y GGUF compatible con llama.cpp para ejecución offline. La model card menciona "llama.cpp uyumlu bayt-birebir GGUF paketleri".
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Megazeka-Sayı v4.0 | LoRA sobre ByT5-base, ITN turca | 43,06 M entrenables (adaptador 172,3 MB) | no disponible | CC BY-NC-SA 4.0 | Hugging Face, GGUF en el repo del proyecto |
| Megazeka (proyecto hermano) | Corrección ortográfica turca | no disponible | no disponible | no disponible | GitHub `pandakingpunc/megazeka` |
| Sistema basado en reglas (línea base) | Reglas, sin contexto | N/A | N/A | N/A | Evaluado en la model card: 35–59 % en conjuntos de plantilla frente a 99,16–99,85 % del modelo |
| Whisper (ASR) | Reconocimiento de voz | Distintos tamaños | no disponible | MIT (referencial) | Usado en la evaluación como fuente de la salida a posprocesar |

No se han identificado en la información disponible otros modelos ITN específicos para turco con los que comparar directamente. La comparación de mayor valor disponible es con el sistema de reglas sin contexto, que obtiene tasas de acierto muy inferiores en los conjuntos publicados por el propio autor.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial. Compartir adaptaciones requiere la misma licencia y el reconocimiento correspondiente.
- Especialización lingüística estrecha: solo turco; no se debe asumir transferencia a otros idiomas.
- La tarea es de conversión exacta: el conjunto `challenge4` no alcanza el 100 % (96,25 %), por lo que en producción son esperables errores ocasionales de conversión, con un 4,3 % de tasa de conversión errónea en ese conjunto.
- Riesgo de falsos positivos en homógrafos y subcadenas: el propio autor documenta la dificultad de distinguir numerales de palabras como "yedi" (pronombre), "altı" (debajo), "ona" (a él/ella) y trampas de subcadenas como "kahvaltı", "güçte" o "kabin".
- El texto bidireccional puede sufrir problemas de contaminación de contexto (bulaşma), tratados en la fuente de datos F de la versión 4.0.
- El filtro de protección (`koru()`) se aplica en la evaluación; en producción conviene replicar ese paso si no se usa el paquete GGUF preconfigurado.
- No se documenta soporte para tool calling, agentes ni contextos largos; no es un modelo conversacional generalista.
- Los resultados publicados provienen del propio autor y no de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/pandakingpunc/megazeka-sayi-byt5-tr-itn
- Dataset de entrenamiento: `pandakingpunc/megazeka-sayi-tr-itn-pairs` (https://huggingface.co/datasets/pandakingpunc/megazeka-sayi-tr-itn-pairs)
- Modelo base: `google/byt5-base` (https://huggingface.co/google/byt5-base)
- Proyecto hermano Megazeka: https://github.com/pandakingpunc/megazeka
- Informe resumen v4.0: https://github.com/pandakingpunc/megazeka-sayi/blob/v4.0/reports/v4/ozet-v4.md
- JSON de medición Colab v4.0: https://github.com/pandakingpunc/megazeka-sayi/blob/v4.0/reports/v4/v4_colab_summary.json
- Línea base ciega v3.0: https://github.com/pandakingpunc/megazeka-sayi/blob/v4.0/reports/v4/v3_blind_baseline.json
- Informe de auditoría de datos v4.0: https://github.com/pandakingpunc/megazeka-sayi/blob/v4.0/reports/v4-veri-denetimi.md
- Conjunto `challenge4.jsonl`: https://github.com/pandakingpunc/megazeka-sayi/blob/v4.0/evaluation/challenge4.jsonl
- Conjunto `gercek4.jsonl`: https://github.com/pandakingpunc/megazeka-sayi/blob/v4.0/evaluation/gercek4.jsonl
