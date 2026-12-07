# Tsengel-mn/nllb-1.3b-mongolian-ct2-int8

## Resumen

NLLB-1.3B Mongolian v3.0 es un modelo de traducción automática neuronal (NMT) especializado en el par inglés-mongol, derivado mediante ajuste fino del modelo multilingüe facebook/nllb-200-1.3B de Meta AI. El autor, Tsengel-mn, lo distribuye convertido a formato CTranslate2 con cuantización INT8, lo que reduce el peso del repositorio a 2,8 GB y permite inferencia en CPU con una latencia declarada de aproximadamente 253 ms. Está pensado como motor de traducción para estaciones de trabajo y APIs de producción.

La relevancia del modelo radica en su enfoque práctico: frente al NLLB-200 base, el autor reporta una mejora sustancial en el benchmark interno de 66 pares retenidos, con ChrF2++ de 43,56 a 49,13 en inglés→mongol y de 41,88 a 45,66 en mongol→inglés, además de eliminar 1966 aciertos de ortografía heredada (legacy spelling). Es, por tanto, una variante optimizada para despliegue real más que un modelo de investigación.

La arquitectura subyacente es la del transformer encoder-decoder de NLLB-200 con 1.300 millones de parámetros, reempaquetada para CTranslate2. El modelo cubre únicamente los idiomas inglés (en) y mongol (mn) y se publica bajo licencia GPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (NLLB-200), convertido a CTranslate2 |
| Parámetros totales | 1.300 millones (1.3B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (CTranslate2) |
| Idiomas soportados | inglés (en), mongol (mn) |
| Licencia | GPL-3.0 |
| Formato de pesos | CTranslate2 (INT8); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/nllb-200-1.3B, un transformer encoder-decoder con atención multi-cabeza estándar y 1.300 millones de parámetros, entrenado originalmente por Meta sobre datos multilingües masivos con tokenizador SentencePiece y etiquetas de idioma para seleccionar el par de traducción. Sobre esa base, el autor aplica un ajuste fino específico para inglés-mongol (versión v3.0), cuyos detalles de dataset, número de tokens y composición no se especifican en la información disponible.

La innovación técnica destacable no está en la arquitectura sino en el empaquetado: la conversión a CTranslate2 con cuantización INT8 reduce el tamaño a 1,35 GB de pesos y habilita inferencia eficiente en CPU. El autor menciona además la eliminación de ortografía heredada (legacy spelling), con cero aciertos en las 1966 entradas de prueba de ese conjunto, lo que sugiere una normalización ortográfica del mongol en los datos de ajuste. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Traducción automática bidireccional inglés→mongol y mongol→inglés.
- Normalización ortográfica del mongol conforme a la ortografía moderna (sin aciertos en el conjunto legacy de 1966 entradas).
- Inferencia en CPU con latencia baja (aproximadamente 253 ms declarados) gracias a la cuantización INT8.
- Despliegue como servicio de traducción vía API o estación de trabajo.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada a los dos idiomas del par; no cubre otros idiomas de NLLB-200 pese a provenir de un modelo multilingüe.

## Casos de uso

- Traducción de documentación técnica: el modelo traduce manuales y guías del inglés al mongol con un ChrF2++ de 49,13 en el benchmark del autor, adecuado para contenido de referencia que luego revisa un traductor humano.
- Localización de interfaces y software: integrado en un pipeline de CI/CD, permite generar cadenas de UI en mongol a partir de los ficheros de recursos en inglés, con la ventaja de la inferencia en CPU y bajo coste por petición.
- Atención al cliente bilingüe: como motor de traducción en un sistema de tickets, convierte mensajes de usuario en mongol a inglés para agentes que no dominan el idioma, y las respuestas al contrario, con latencia de unos 253 ms por segmento en CPU.
- Traducción de contenido web y noticias: procesamiento por lotes de artículos en inglés hacia mongol para medios digitales, aprovechando el formato CTranslate2 para ejecución en servidores sin GPU.
- Subtitulado y transcripción: traducción de transcripciones o subtítulos en inglés a mongol en flujos de postproducción, donde la baja latencia permite procesar segmentos cortos de forma interactiva.
- Investigación lingüística sobre mongol: generación de corpus paralelos y análisis de normalización ortográfica, dado que el modelo está ajustado para eliminar variantes legacy.
- Despliegue en entornos con recursos limitados: estaciones de trabajo sin GPU dedicada pueden servir traducciones gracias al peso de 1,35 GB en INT8 y al soporte de CTranslate2 para CPU.

## Benchmarks y rendimiento

Resultados del benchmark interno de 66 pares retenidos, según la model card del autor:

| Métrica | v1 | v3.0 | Delta |
|---|---|---|---|
| EN→MN ChrF2++ | 43,56 | 49,13 | +5,57 |
| MN→EN ChrF2++ | 41,88 | 45,66 | +3,78 |
| Media ChrF2++ | 42,72 | 47,40 | +4,68 |
| Aciertos de ortografía legacy (1966 entradas) | no disponible | 0 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU en WMT, etc.) en la información disponible. Los datos anteriores proceden de una evaluación propia del autor y no son directamente comparables con métricas publicadas de otros sistemas.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el modelo INT8 de 1,35 GB requiere aproximadamente 2-3 GB de VRAM incluyendo overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, T4); para alto throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más.
- Opciones de despliegue: CTranslate2 (formato nativo del repo), servidor CTranslate2, integración con el ecosistema NLLB; no se documenta soporte directo de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia: aproximadamente 253 ms por segmento en CPU según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NLLB-1.3B Mongolian v3.0 (este) | 1,3B | no disponible | en, mn | GPL-3.0 | CTranslate2 INT8 |
| facebook/nllb-200-1.3B | 1,3B | 512 tokens (según documentación de NLLB) | 200 idiomas | CC-BY-NC-4.0 | safetensors |
| facebook/nllb-200-distilled-600M | 600M | 512 tokens (según documentación de NLLB) | 200 idiomas | CC-BY-NC-4.0 | safetensors |
| Helsinki-NLP/opus-mt-en-mn | no disponible | no disponible | en, mn | CC-BY-4.0 (según el modelo) | safetensors |

El modelo de este repositorio se distingue por su ajuste específico al par en-mn y su empaquetado INT8 para CPU, mientras que el NLLB-200 original ofrece cobertura de 200 idiomas pero con licencia no comercial. La comparación de rendimiento con alternativas no está disponible porque no hay benchmarks comunes publicados.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial es posible pero requiere cumplir las condiciones de la GPL, lo que puede ser incompatible con productos propietarios.
- Solo cubre inglés y mongol; no conserva las capacidades multilingües del NLLB-200 original.
- Riesgo de alucinación y errores de traducción en dominios especializados (legal, médico, técnico) no representados en el ajuste fino.
- Los benchmarks reportados son internos del autor (66 pares retenidos) y no han sido validados de forma independiente; no son comparables con métricas estándar.
- No se documentan sesgos específicos, pero al derivar de NLLB-200 hereda los sesgos de sus datos de entrenamiento originales.
- Longitud de contexto no especificada; para textos largos conviene segmentar.
- El formato CTranslate2 limita la portabilidad a herramientas que no lo soportan (vLLM, llama.cpp, Ollama).
- Número de descargas bajo (33) y ausencia de likes: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Tsengel-mn/nllb-1.3b-mongolian-ct2-int8
- Modelo base: https://huggingface.co/facebook/nllb-200-1.3B
- Paper de NLLB-200: https://arxiv.org/abs/2207.04672
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentación de NLLB en fairseq: https://github.com/facebookresearch/fairseq/tree/nllb
