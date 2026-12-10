# Synapsr/troer-pro-v1

## Resumen

Troer Pro v1 es un adaptador LoRA (PEFT) sobre el modelo base google/madlad400-3b-mt, desarrollado por Synapsr, especializado en traducción automática entre bretón (incluyendo sus variantes gwenedeg/vannetais y el estándar peurunvan), galó y francés. El modelo aborda un nicho con muy poca cobertura en los sistemas de traducción comerciales: las lenguas regionales de Bretaña, ausentes en DeepL y con rendimiento limitado en Google Translate según las evaluaciones del autor.

El adaptador se distribuye como un paquete de aproximadamente 400 MB sobre una arquitectura T5 de 3.000 millones de parámetros, con licencia Apache 2.0. La model card lo marca explícitamente como versión legacy (v0.1.2), conservada por reproducibilidad, y recomienda las versiones posteriores de la familia Troer (Max, Pro v0.2 y Mini) para producción.

Su relevancia actual radica en que demuestra que un ajuste fino ligero sobre un modelo multilingüe abierto puede superar a sistemas institucionales y comerciales en una pareja lingüística de bajos recursos, con métricas auditadas sobre conjuntos libres de filtración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (base google/madlad400-3b-mt) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | br (bretón: peurunvan, gwenedeg/vannetais, KLT), gallo, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre MADLAD-400 3B, un transformer encoder-decoder de tipo T5 con 3.000 millones de parámetros y cobertura de más de 400 idiomas. El ajuste se orienta a la pareja bretón/francés y galó/francés en ambos sentidos, con atención específica a las variantes dialectales del bretón (peurunvan estándar, gwenedeg/vannetais y registro oral KLT).

La model card menciona un corpus de entrenamiento denominado Mega-Corpus v6 (590.449 filas) y un mecanismo de auditoría de filtración ("LeakageFirewall") aplicado sobre todos sus registros para garantizar que los conjuntos de evaluación no solapan con datos de entrenamiento. No se detallan el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Traducción automática bidireccional bretón-francés y galó-francés.
- Cobertura de variantes del bretón: peurunvan (estándar), gwenedeg/vannetais y registro oral KLT.
- Manejo de mutaciones consonánticas y sintaxis del bretón (chrF++ de 75,01 en la pista específica de mutaciones y sintaxis).
- Fidelidad terminológica y de topónimos (chrF++ de 60,45 en la pista correspondiente).
- Traducción de galó de Alta Bretaña (chrF++ de 36,17).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente de traducción.

## Casos de uso

- Traducción de documentación administrativa y pública: el adaptador puede integrarse en flujos de traducción de textos institucionales bretón-francés, aprovechando su fidelidad terminológica (chrF++ 60,45 en terminología y topónimos) para mantener coherencia en nombres propios y léxico especializado.
- Localización de sitios web y aplicaciones al bretón estándar: con chrF++ de 63,6 en peurunvan, es adecuado para traducir interfaces y contenidos web al estándar, integrándose como servicio de traducción vía la librería PEFT sobre el modelo base.
- Subtitulado y transcripción de medios en bretón oral (KLT): aunque el rendimiento en registro oral radiofónico es más bajo (chrF++ 32,97), puede servir como primera pasada en pipelines de subtitulado que requieran revisión humana posterior.
- Preservación y digitalización de patrimonio lingüístico galó: es uno de los pocos sistemas abiertos que cubre galó-francés, útil para proyectos de archivo y etiquetado de corpus en Alta Bretaña.
- Investigación en traducción de lenguas de bajos recursos: sirve como referencia reproducible (licencia Apache 2.0, pesos abiertos) para experimentos de ajuste fino con LoRA sobre MADLAD-400 en parejas lingüísticas minoritarias.
- Herramientas educativas para aprendizaje del bretón: puede emplearse para generar traducciones de apoyo en aplicaciones de aprendizaje, con la advertencia de que el rendimiento en vannetais (chrF++ 29,39) requiere revisión por hablantes nativos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BrezhBench v1 (48 elementos, 6 pistas, sin filtración). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| chrF++ global (6 pistas, 48 elementos) | 49,3 |
| BLEU global (6 pistas, 48 elementos) | 26,81 |
| Fidelidad gramatical simbólica | 99,19 |
| chrF++ solo bretón (40 elementos) | 51,69 |
| chrF++ peurunvan (estándar) | 63,6 |
| chrF++ mutaciones y sintaxis | 75,01 |
| chrF++ oral radiofónico / KLT | 32,97 |
| chrF++ vannetais (gwenedeg) | 29,39 |
| chrF++ terminología y topónimos | 60,45 |
| chrF++ galó (Alta Bretaña) | 36,17 |

## Requisitos de hardware

- El adaptador ocupa aproximadamente 400 MB; el modelo base MADLAD-400 3B requiere cargarse completo para la inferencia.
- VRAM estimada: en fp16, en torno a 6-7 GB para el modelo base de 3B más overhead; en cuantización de 8 bits, aproximadamente 3-4 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 en una sola GPU consumer.
- Cabe en GPU consumer de gama alta (24 GB) sin problemas y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: la librería PEFT es la vía documentada; el modelo base T5 puede servirse con vLLM, TGI o Hugging Face Transformers. No se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Datos de la comparativa del autor sobre BrezhBench v1 (48 elementos). Las cifras de Troer Max y Troer Pro v0.2 proceden de la misma model card.

| Modelo | Parametros | Cobertura | chrF++ global (48) | Licencia |
|---|---|---|---|---|
| Troer Pro v1 (este modelo) | 3B (LoRA) | br, gwenedeg, gallo, fr | 49,3 | Apache 2.0 |
| Troer Pro v0.2 | 3B (LoRA) | br, gallo, fr | 50,02 | Apache 2.0 |
| Troer Max v0.4 | 12B (PEFT) | br, gallo, fr | 63,73 | no disponible |
| Google MADLAD-400 3B | 3B | multilingüe, sin galó | 26,73 | Apache 2.0 |
| lgrobol/m2m100_418M_br_fr | 418M | solo BR→FR | 30,08 | no disponible |
| Google Translate | propietario | sin galó | 50,09 | propietaria |
| Portail OPAB (éd. 2026) | propietario | sin galó | 54,29 | propietaria |

## Limitaciones y advertencias

- Versión legacy: la model card marca explícitamente v0.1.2 como archivada y recomienda Troer Pro v0.2, Troer Max v0.5 o Troer Mini v0.2 para producción.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (campo "verified: false" en todas las métricas).
- Rendimiento notablemente inferior en vannetais (chrF++ 29,39) y en registro oral radiofónico (32,97), lo que limita su uso sin revisión humana en estos registros.
- El galó presenta un chrF++ de 36,17, claramente por debajo del bretón estándar; la calidad en esta lengua es limitada.
- Riesgo de alucinación y de errores en mutaciones o terminología en textos muy especializados no cubiertos por el corpus.
- Requiere cargar el modelo base MADLAD-400 3B, por lo que el coste computacional real es el de un modelo de 3B, no el de un adaptador ligero.
- Solo cubre bretón, galó y francés; no es un modelo multilingüe general.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base MADLAD-400 (Apache 2.0 según los tags).

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/troer-pro-v1
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Versión recomendada Troer Pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Versión recomendada Troer Max v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Versión recomendada Troer Mini v0.2: https://huggingface.co/Synapsr/troer-mini-v0.2
- Dataset BOUQuET (Meta/Mozilla): https://huggingface.co/datasets/facebook/bouquet
- Perfil del autor: https://huggingface.co/Synapsr
