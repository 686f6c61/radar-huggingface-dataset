# Synapsr/troer-max-v2

## Resumen

Troer Max v2 (identificado internamente como v0.2, release v2.0.2) es un adaptador LoRA para traducción automática entre bretón (incluyendo la variante vannetais o gwenedeg) y gallo, por un lado, y francés por el otro. Lo desarrolla Synapsr, un proyecto centrado en tecnologías lingüísticas para lenguas minorizadas de Bretaña. El modelo se construye sobre `google/translategemma-12b-it`, un transformer decoder-only de 12.000 millones de parámetros de la familia Gemma, y se distribuye en formato MLX cuantizado a 4 bits para ejecución en hardware Apple Silicon.

El problema que aborda es la práctica ausencia de herramientas de traducción de calidad para el bretón y el gallo en los sistemas comerciales: DeepL y NLLB-200 no ofrecen soporte, y Google Translate no cubre el gallo. El modelo se publica como adaptador ligero (unos 67 MB empaquetados, 0,1 GB de repositorio) que se aplica sobre el modelo base cuantizado, lo que reduce drásticamente los requisitos de almacenamiento frente a un ajuste completo.

Esta versión está marcada por el propio autor como legacy o archivada: se mantiene en línea por reproducibilidad, pero Synapsr recomienda sus releases posteriores (Troer Max v0.5, Troer Pro v0.2 y Troer Mini v0.2) por obtener mejores métricas y mayor compatibilidad. La relevancia de esta ficha, por tanto, es documental: describe una iteración intermedia de una suite de traducción para lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma) con adaptador LoRA; inferencia vía MLX |
| Parametros totales | 12 000 millones (modelo base TranslateGemma-12B); el adaptador LoRA añade un número no disponible de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (modelo base `mlx-community/translategemma-12b-it-4bit`); el adaptador se distribuye en formato MLX |
| Idiomas soportados | bretón (peurunvan, KLT oral, gwenedeg/vannetais), gallo y francés |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | MLX (adaptador LoRA sobre base cuantizada a 4 bits) |

## Arquitectura y entrenamiento

El modelo es un ajuste por adaptación de bajo rango (LoRA) sobre TranslateGemma-12B-it, la variante de traducción de la familia Gemma. La arquitectura subyacente es un transformer decoder-only denso de 12.000 millones de parámetros, ejecutado mediante la librería MLX de Apple, que permite inferencia optimizada en chips de la serie M. El adaptador modifica un subconjunto de pesos del modelo base para especializarlo en el par bretón/gallo-francés sin reentrenar la totalidad de la red.

La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del corpus, aunque las evaluaciones mencionan un `Mega-Corpus v6` de 590.449 filas y un mecanismo de auditoría denominado `LeakageFirewall` para descartar solapamiento entre entrenamiento y evaluación. Tampoco se especifica si hubo RLHF o DPO. La innovación destacable es la cobertura multidiálectal explícita (peurunvan estándar, KLT oral, gwenedeg y gallo) y una métrica propia de fidelidad gramatical simbólica orientada a las mutaciones consonánticas del bretón.

## Capacidades

- Traducción bidireccional bretón-francés y gallo-francés.
- Cobertura de variantes del bretón: peurunvan (estándar), KLT oral y gwenedeg (vannetais).
- Manejo de mutaciones consonánticas y sintaxis específica del bretón, evaluado con una métrica simbólica dedicada.
- Traducción de terminología y topónimos.
- Procesamiento de registros orales y radiofónicos (track KLT oral).
- Soporte de gallo de Alta Bretaña, ausente en la mayoría de traductores comerciales.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación administrativa y pública: el modelo permite verter textos institucionales del francés al bretón estándar (peurunvan), donde obtiene su mejor chrF++ (66,95), adecuado para señalética y comunicaciones oficiales.
- Localización de contenidos web y medios digitales: traducción de artículos y notas de prensa al bretón y al gallo, cubriendo un nicho que Google Translate y DeepL no atienden.
- Subtitulado y transcripción de radio en KLT: el track de bretón oral (chrF++ 52,5) lo hace útil para adaptar material radiofónico al texto escrito.
- Preservación de variedades dialectales: traducción al vannetais/gwenedeg para proyectos de documentación lingüística, aunque con menor calidad (chrF++ 38,56) que el estándar.
- Traducción de topónimos y terminología especializada: el track de terminología y topónimos (chrF++ 64,71) respalda su uso en cartografía, turismo y señalización bilingüe.
- Investigación en traducción de lenguas de bajos recursos: sirve como línea base reproducible (release archivada) para comparar adaptadores LoRA sobre modelos grandes en pares lingüísticos minorizados.
- Prototipado local en Mac: al ejecutarse con MLX sobre una base de 4 bits, permite desplegar un traductor bretón-francés en un portátil Apple Silicon sin infraestructura de GPU en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BrezhBench v1 (48 ítems, 6 tracks, sin fuga de datos). Ninguno está verificado de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| chrF++ global (6 tracks, 48 items) | 54,96 |
| BLEU global | 31,98 |
| Fidelidad gramatical simbólica | 98,48 |
| chrF++ Peurunvan (estándar) | 66,95 |
| chrF++ mutaciones y sintaxis | 63,11 |
| chrF++ oral radio / KLT | 52,50 |
| chrF++ vannetais (gwenedeg) | 38,56 |
| chrF++ terminología y topónimos | 64,71 |
| chrF++ gallo (Alta Bretaña) | 42,61 |

La model card incluye además una comparativa (no específica de esta versión v2.0.2, sino de la suite Troer) frente a OPAB, Google Translate, Apertium, MADLAD-400 3B, M2M-100 418M y TranslateGemma-12B base sobre el mismo conjunto de 48 ítems. En esa tabla, TranslateGemma-12B en zero-shot obtiene 30,02 chrF++ global, frente a los 54,96 de esta ficha, lo que cuantifica la ganancia del adaptador.

## Requisitos de hardware

- El adaptador pesa unos 67 MB; el modelo base cuantizado a 4 bits ocupa aproximadamente 6-7 GB en disco, por lo que el conjunto cabe en un Mac con 16 GB de memoria unificada.
- Diseñado para MLX, es decir, chips Apple Silicon (series M1 a M4); no está pensado para CUDA.
- VRAM/memoria estimada para inferencia: en torno a 8-10 GB con la base a 4 bits, según la longitud de secuencia.
- No cabe en GPU consumer de NVIDIA sin reconvertir el adaptador a otro runtime, lo cual no se documenta.
- Opciones de despliegue: MLX (`mlx-lm`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | chrF++ global (BrezhBench v1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Max v2 (esta ficha) | 12B (LoRA) | br/gwenedeg/gallo ↔ fr | 54,96 | Gemma | MLX, legacy |
| TranslateGemma-12B base (zero-shot) | 12B | multilingüe general | 30,02 | Gemma | MLX/otros |
| Google MADLAD-400 3B | 3B | multilingüe, sin gallo | 26,73 | Apache 2.0 (según autor) | abierto |
| M2M-100 418M (lgrobol) | 418M | br→fr solo | 30,08 | MIT (según autor) | abierto |
| Troer Max v0.5 (release posterior) | 12B (LoRA) | br/gallo ↔ fr | 59,42 | Gemma | MLX, recomendado por el autor |

Los valores de chrF++ de los competidores proceden de la tabla publicada por el autor en la model card y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- Versión legacy: el propio autor recomienda migrar a Troer Max v0.5, Troer Pro v0.2 o Troer Mini v0.2 para mayor precisión y compatibilidad.
- Métricas no verificadas: todos los resultados del model-index tienen `verified: false`; conviene tratarlos como declaraciones del autor.
- Calidad desigual por variedad: el vannetais (38,56) y el gallo (42,61) quedan muy por debajo del bretón estándar (66,95), por lo que no son aptos para producción sin revisión humana en esas variantes.
- Riesgo de alucinación y de deriva en terminología especializada, habitual en modelos de traducción neuronales.
- Dependencia de MLX y Apple Silicon: no hay artefactos para CUDA ni para runtimes estándar de servidor, lo que limita el despliegue en infraestructura convencional.
- Licencia Gemma: sujeta a los Gemma Terms of Use, con restricciones de uso comercial y de redistribución que deben revisarse antes de integrar en producto.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en documentos largos.
- Idiomas limitados a br, gwenedeg, gallo y fr; no debe usarse fuera de ese ámbito.
- Sesgos potenciales derivados del corpus de entrenamiento (no detallado) y de la base TranslateGemma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-max-v2
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Base cuantizada MLX: https://huggingface.co/mlx-community/translategemma-12b-it-4bit
- Release recomendada Troer Max v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Release Troer Pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Release Troer Mini v0.2: https://huggingface.co/Synapsr/troer-mini-v0.2
- Perfil del autor: https://huggingface.co/Synapsr
- Benchmark externo BOUQuET (Meta/Mozilla): https://huggingface.co/datasets/facebook/bouquet
