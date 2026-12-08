# rkstriker10/indictrans2-1B-doi2pan-lora

## Resumen

SetuNLP Dogri-Punjabi LoRA es una colección de dos adaptadores LoRA independientes que especializan el modelo ai4bharat/indictrans2-indic-indic-1B para traducción automática entre dogri (doi, escritura devanagari) y punjabi (pa, escritura gurmukhi). Lo desarrolla el usuario rkstriker10 en el contexto de la tarea SetuNLP, y resuelve un par de traducción de muy bajos recursos para el que los modelos multilingües genéricos rinden de forma insuficiente.

Cada dirección tiene su propio adaptador entrenado desde cero: `doi2pan` para dogri a punjabi y `pan2doi` para punjabi a dogri. El repositorio contiene únicamente los pesos de los adaptadores (unos 0,4 GB en total, en safetensors); el modelo base de 1.310 millones de parámetros se descarga por separado desde el repositorio original de AI4Bharat. Los adaptadores añaden 106.168.320 parámetros entrenables, un 8,08 % del total del modelo base.

La relevancia es doble: por un lado, demuestra que un ajuste LoRA relativamente ligero sobre un corpus paralelo pequeño (23.151 pares tras limpieza) puede dar resultados sólidos en un par de lenguas de bajos recursos; por otro, publica con licencia MIT tanto los pesos como la metodología de limpieza, lo que facilita la reproducibilidad y la reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2), adaptadores LoRA sobre atención y FFN |
| Parametros totales | 1.310 millones (modelo base) + 106.168.320 entrenables en los adaptadores (8,08 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso trunca a 256 tokens; el modelo base admite secuencias más largas, pero no se especifica) |
| Tipos de cuantizacion | No disponible (el autor usa fp16 en GPU y fp32 en CPU) |
| Idiomas soportados | Dogri (doi, devanagari) y punjabi (pa, gurmukhi) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); el base en su formato original |
| Modulos LoRA | `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2` (self-attention de encoder y decoder, cross-attention de decoder y ambas FFN) |
| Rango / alpha / dropout LoRA | 96 / 128 / 0,1 |
| Optimizador | AdamW (β = 0,9 / 0,999) |
| Libreria | peft, transformers (<4.40), accelerate (>=0.28,<0.30) |

## Arquitectura y entrenamiento

El modelo base IndicTrans2-1B es un transformer encoder-decoder diseñado específicamente para lenguas índicas, con código de modelado personalizado que requiere `trust_remote_code=True`. Los adaptadores LoRA se aplican sobre los módulos de atención (self-attention de encoder y decoder, cross-attention del decoder) y sobre las dos capas feed-forward, con rango 96 y alpha 128. El base permanece congelado en fp16 durante el entrenamiento.

El entrenamiento es un ajuste supervisado convencional sobre el corpus paralelo dogri-punjabi de la tarea SetuNLP (28.000 pares alineados de partida). La limpieza es notablemente rigurosa: normalización NFC (no NFKC, para preservar las letras con nukta), comprobaciones de escritura (gurmukhi en punjabi, devanagari en dogri), filtros de longitud (2-120 palabras por lado, ratio máximo 3,0), eliminación de pares idénticos y un filtro semántico con LaBSE que descarta pares con similitud coseno inferior a max(0,55, percentil 5), eliminando 4.798 pares probablemente mal alineados. Tras deduplicación quedan 23.151 pares, divididos en 20.835 de entrenamiento, 1.158 de validación y 1.158 de test (90/5/5 con semilla fija). No se emplean back-translation, datos pivote, datos monolingües, promediado de adaptadores ni decodificación MBR.

Una particularidad importante del pipeline es que IndicTrans2 opera internamente en devanagari, de modo que `IndicProcessor` convierte el punjabi en gurmukhi a devanagari antes de la tokenización y revierte la salida a la escritura destino. Omitir este paso produce salidas en escritura incorrecta o de baja calidad.

## Capacidades

- Traducción automática bidireccional dogri a punjabi y punjabi a dogri, con un adaptador dedicado por dirección.
- Manejo correcto de dos escrituras distintas (devanagari para dogri, gurmukhi para punjabi) mediante el preprocesado y postprocesado de `IndicProcessor`.
- Traducción por lotes con padding y truncado, pensada para integración en pipelines.
- Decodificación por haz (beam search, `num_beams=5` en el ejemplo) con `early_stopping`.
- Carga simultánea de ambos adaptadores en una sola instancia del modelo base, alternando con `set_adapter`.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente de traducción seq2seq.
- Capacidad multilingüe limitada a los dos idiomas del par; no se documenta ningún otro par.

## Casos de uso

- Traducción de documentación administrativa entre dogri y punjabi: el modelo permite convertir avisos, formularios y comunicaciones oficiales entre ambas lenguas, un par con poca cobertura en traductores comerciales.
- Localización de contenido web y aplicaciones: integración en pipelines de publicación para generar versiones en dogri y punjabi de artículos, menús o interfaces, con el adaptador correspondiente según la dirección.
- Subtitulado y transcripción bilingüe: traducción de subtítulos entre ambas lenguas en contextos regionales de Jammu y Cachemira y del Punjab, donde la convivencia de las dos comunidades es habitual.
- Preservación lingüística y digitalización de patrimonio: traducción de textos literarios o etnográficos en dogri a punjabi (y viceversa) para proyectos de archivo y difusión cultural.
- Atención ciudadana en servicios públicos: un chatbot o sistema de tickets puede traducir consultas de hablantes de dogri al punjabi para agentes que solo dominan esta última, y devolver la respuesta en la lengua original.
- Investigación en traducción de bajos recursos: el repositorio sirve como referencia reproducible (corpus, filtros, hiperparámetros) para experimentar con LoRA sobre IndicTrans2 en otros pares de lenguas índicas.
- Generación de material educativo bilingüe: traducción de guías y materiales escolares entre ambas lenguas para escuelas de zonas bilingües.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el conjunto de test reservado de 1.158 pares:

| Dirección | Métrica | Valor |
|---|---|---|
| Dogri a punjabi (doi2pan) | BLEU | 52,93 |
| Dogri a punjabi (doi2pan) | chrF++ | 65,15 |
| Punjabi a dogri (pan2doi) | BLEU | 46,38 |
| Punjabi a dogri (pan2doi) | chrF++ | 58,75 |

No se han publicado en la información disponible resultados comparativos del modelo base sin adaptadores ni de otros sistemas sobre el mismo test.

## Requisitos de hardware

- El modelo base de 1.310 millones de parámetros en fp16 ocupa aproximadamente 2,6 GB de VRAM solo en pesos; los adaptadores añaden unos 0,4 GB en el repositorio (106 millones de parámetros entrenables, que en fp16 rondan 0,2 GB adicionales en memoria).
- En la práctica, con activaciones y caché de atención, se recomienda un mínimo de 6-8 GB de VRAM para inferencia en fp16 con lotes pequeños.
- Cabe en GPU de consumo: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080 y RTX 4090. También funciona en CPU en fp32, aunque con latencia mucho mayor.
- GPU de datacenter recomendadas para producción: A100, H100, L40S o A10G, según el volumen de tráfico.
- Despliegue: la vía documentada es `transformers` + `peft` + `IndicTransToolkit`, con versiones fijadas (`transformers<4.40`, `peft<=0.10.0`, `accelerate>=0.28,<0.30`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el código personalizado del modelo base y su dependencia de versiones antiguas complican estos despliegues.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SetuNLP Dogri-Punjabi LoRA (este) | 1,31B base + 106M adaptadores | No disponible | Traducción específica doi-pa con LoRA | MIT | Hugging Face |
| ai4bharat/indictrans2-indic-indic-1B | 1,31B | No disponible | Traducción multilingüe índica genérica | Consultar repositorio original | Hugging Face |
| NLLB-200 (variante de 1,3B) | 1,3B | No disponible | Traducción multilingüe de 200 lenguas | CC-BY-NC (uso no comercial en la mayoría de variantes) | Hugging Face |
| Modelos comerciales (Google Translate, DeepL) | No disponible | No disponible | Traducción generalista en la nube | Propietaria | API |

La ventaja principal frente a IndicTrans2 sin ajustar es la especialización en un par de muy bajos recursos, con un coste de entrenamiento bajo. Frente a NLLB, la licencia MIT permite uso comercial sin las restricciones de la licencia CC-BY-NC, aunque la cobertura idiomática es mucho menor.

## Limitaciones y advertencias

- Los resultados de BLEU y chrF++ son declarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El corpus de entrenamiento es pequeño (23.151 pares tras limpieza), por lo que el modelo puede generalizar mal fuera de los dominios representados en el corpus SetuNLP.
- No se documentan evaluaciones de sesgo, robustez ante ruido, ni comportamiento con texto coloquial, dialectos o préstamos léxicos.
- Riesgo de alucinación y de omisión o adición de contenido en frases largas o ambiguas, habitual en modelos de traducción neuronales.
- El uso incorrecto de `IndicProcessor` produce salidas en escritura equivocada; es una dependencia crítica del pipeline.
- El modelo base requiere `trust_remote_code=True` y versiones antiguas de `transformers`, lo que puede generar problemas de compatibilidad y de seguridad en producción.
- La longitud de contexto no está documentada; el ejemplo trunca a 256 tokens, por lo que textos largos pueden requerir segmentación manual.
- Solo cubre el par dogri-punjabi; no es un modelo multilingüe general.
- La licencia MIT se aplica a los adaptadores; conviene verificar la licencia del modelo base IndicTrans2 antes de un despliegue comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rkstriker10/indictrans2-1B-doi2pan-lora
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-indic-indic-1B
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- IndicTransToolkit: https://github.com/VarunGumma/IndicTransToolkit
