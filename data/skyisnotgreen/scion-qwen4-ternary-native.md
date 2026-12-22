# SkyIsNotGreen/scion-qwen4-ternary-native

## Resumen

Scion-Native-Ternary-Qwen4-35B-A3B es un conjunto de artefactos de investigación publicados por el usuario SkyIsNotGreen que consisten en cuantizaciones ternarias (2 bits, 1,585 bpw de payload) obtenidas mediante ternarización post-hoc del modelo MoE Qwen4-35B-A3B de Qwen. El autor aplica GPTQ ternario centrado sobre los bancos de expertos, empaquetado en base 3 con grupo de 128 valores (`TQ1_0_g128`, tipo GGUF 143), manteniendo el pliegue de rango 1 separado y exacto en el grafo, y añade dos entrenamientos de recuperación distintos: destilación extremo a extremo (distill-b10) y adaptadores de razonamiento en todas las capas con α=0,5 (mixed-a05).

La relevancia del proyecto es metodológica más que práctica: la pregunta de investigación era si la recuperación a escala de calibración (adaptadores, destilación, mejoras de precisión) alrededor de códigos ternarios congelados puede restaurar el razonamiento duro en un MoE que no fue entrenado en ternario. La respuesta medida es negativa: todas las remedios saturan, el fallo se localiza en el error ternario de los expertos tempranos y medios, y la conclusión del estudio es que la ternarización post-hoc de un MoE no ternario llega a un techo y que el camino creíble es el entrenamiento ternario desde el principio.

Los ficheros son artefactos de investigación de diciembre de 2026, no releases de producción: requieren el runtime Loom en la rama `scion-native-ternary` y una tabla Facet PLE separada de 10,56 GB cargada con `--ple`. El llama.cpp estándar no puede cargarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (transformer con mezcla de expertos); expertos ternarios en formato TQ1_0_g128 |
| Parametros totales | 35.123.713.152 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base indica A3B, pero no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario 2-bit, 1,585 bpw de payload, empaquetado base-3 con grupo de 128 valores (TQ1_0_g128, tipo GGUF 143, 28 bytes por 128 valores); alias heredado PTQ1_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere runtime Loom `scion-native-ternary` y tabla Facet PLE externa) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE de 35.123.713.152 parámetros, y sustituye los bancos de expertos por bloques ternarios `TQ1_0_g128` (escala de fila en el bloque `d`) con pre-escala de columna en el lado del grafo y un epílogo de pliegue de rango 1 separado. La conversión centrada con calibración a 32k tokens es el punto óptimo medido: perplejidad Wikitext de 4,989, frente a 6,041 con calibración a 8k y peor resultado a 64k; aritmética base 19/20. La re-cuantización fusionada de códigos más pliegue (export PTQ1_0 fusionado, INT4/INT8, 9 niveles) fue medida y rechazada porque destruye el modelo (perplejidad Loom 9,4–9,6 frente a ~5,0 en PyTorch).

Sobre la base ternaria congelada se aplican dos entrenamientos de recuperación: distill-b10 (escalas, normas y LoRA de atención destiladas extremo a extremo, con códigos congelados) y mixed-a05 (adaptadores en todas las capas, α=0,5, corpus mixto de razonamiento y Wikitext). Existe además un tercer artefacto, resid-r64-g3432, con ramas residuales de rango 64 (out_proj de atención y salida del bloque MoE, 80 pares f16) y 40 routers entrenados con destilación de salida hasta el paso 3.432, que documenta la línea cerrada: la KL en held-out mejora pero el comportamiento no.

## Capacidades

- Generación de texto conversacional en inglés.
- Terminación fiable de secuencias: EOS recuperado y destilación dan 24/24 paradas en pantallas de chat held-out y 12/12 en aritmética con distill-b10.
- Aritmética básica correcta (12/12 en pantalla, 19/20 en aritmética base).
- Razonamiento duro: falla. MATH500 en pantalla con 0–2/6 aciertos; AIME y HMMT con 0/3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; los fallos observados incluyen bucles verbatim desde el 1–5% de la traza y divagación hasta el límite de tokens en ítems difíciles.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Reproducción de la investigación de ternarización post-hoc: los tres GGUF permiten verificar los resultados del estudio (perplejidad, pantallas de chat y aritmética, MATH500) sin repetir la conversión desde Qwen4-35B-A3B, cargándolos en Loom con `--ple` y la tabla Facet PLE.
- Estudio de métodos de recuperación tras cuantización agresiva: comparar distill-b10 (mejor chat y aritmética) frente a mixed-a05 (mejor MATH500, 2/6) y resid-r64-g3432 (KL held-out mejorada sin mejora de comportamiento) permite aislar qué tipo de adaptación ayuda y qué no en un MoE ternario.
- Evaluación de kernels y formatos de cuantización: los bloques TQ1_0_g128 (28 bytes por 128 valores, tipo GGUF 143) sirven como banco de pruebas para kernels vec-dot GPU y para medir el impacto del empaquetado base-3 frente al TQ1_0 estándar (tipo 34, g256, 54 bytes por 256 valores).
- Docencia e investigación sobre límites de la cuantización 2-bit en MoE: el caso documenta de forma cuantitativa que la ternarización post-hoc de un modelo no ternario satura y que el error se localiza en expertos tempranos y medios, útil como material de referencia en seminarios de eficiencia de modelos.
- Experimentos de decodificación en CPU: con el runtime Loom se midió 20,9 tok/s en decodificación frente a 5,7 tok/s en CPU, lo que permite usar los ficheros de 13–15 GB en entornos sin GPU para pruebas de investigación a baja escala.
- Validación de pipelines de carga con tablas PLE externas: el requisito de adjuntar la tabla Facet PLE de 10,56 GB mediante `--ple` sirve para probar integraciones de runtime con componentes separados del grafo principal.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Perplejidad Wikitext | 4,989 | Conversión centrada con calibración a 32k; 6,041 con 8k; peor con 64k |
| Perplejidad Loom (export fusionado PTQ1_0) | 9,4–9,6 | Frente a ~5,0 en PyTorch; export rechazado por destruir el modelo |
| Pantalla de chat (paradas EOS) | 24/24 | Held-out, endpoint distill-b10 |
| Pantalla aritmética | 12/12 | Endpoint distill-b10 |
| Aritmética base | 19/20 | Conversión centrada a 32k |
| MATH500 (pantalla) | 0–2/6 | Mejor con mixed-a05 (2/6) |
| AIME / HMMT | 0/3 | Razonamiento duro falla |
| Decodificación en CPU (Loom) | 20,9 tok/s | Frente a 5,7 tok/s en CPU medido |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño de los ficheros: 12,96 GB (distill-b10), 14,76 GB (mixed-a05) y 13,01 GB (resid-r64-g3432).
- Requisito adicional: tabla Facet PLE de 10,56 GB en un repositorio separado (`SkyIsNotGreen/Facet-Qwen4-35B-A4B`, fichero `Facet-Qwen4-35B-A4B-table-PLE.gguf`), cargada con `--ple`. El total en memoria ronda los 23–25 GB de pesos, más overhead del runtime.
- GPU recomendadas: no disponible en la información proporcionada; el runtime Loom incluye kernels vec-dot GPU para TQ1_0_g128/TQ9_0, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos (12,96–14,76 GB más 10,56 GB de tabla PLE) requiere al menos 24 GB de VRAM si se mantiene todo en GPU, por lo que tarjetas de 24 GB o superiores serían el mínimo razonable, sin dato oficial.
- Opciones de despliegue: únicamente el runtime Loom en la rama `scion-native-ternary` (grafo MoE nativo más kernels TQ1_0_g128/TQ9_0). El llama.cpp estándar no puede cargar estos ficheros.
- Latencia y throughput: decodificación de 20,9 tok/s frente a 5,7 tok/s en CPU medido con Loom; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scion-Native-Ternary-Qwen4-35B-A3B | 35,1B (MoE) | no disponible | Wikitext PPL 4,989; chat 24/24; MATH500 0–2/6 | apache-2.0 | GGUF solo en Loom `scion-native-ternary` |
| Qwen/Qwen4-35B-A3B (base) | 35,1B (MoE) | no disponible | Referencia completa del modelo original | no disponible | Hugging Face, formatos estándar |
| Export PTQ1_0 fusionado (descartado por el autor) | 35,1B (MoE) | no disponible | PPL Loom 9,4–9,6, modelo destruido | apache-2.0 | No publicado como release |

No se dispone de datos de otros modelos ternarios comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefactos de investigación (diciembre de 2026), no releases de producción; el propio autor lo indica explícitamente.
- Razonamiento duro falla de forma consistente: MATH500 con 0–2/6 y AIME/HMMT con 0/3; los ítems difíciles entran en bucles verbatim desde el 1–5% de la traza o divagan hasta el límite de tokens.
- La ternarización post-hoc de un MoE no ternario satura: todas las remedias probadas (adaptadores, destilación, mejoras de precisión, ramas residuales) llegan a un techo.
- El error se localiza en los expertos ternarios tempranos y medios; la conclusión del estudio es que se necesita entrenamiento ternario desde el principio.
- Requiere runtime no estándar (Loom `scion-native-ternary`) y una tabla PLE externa de 10,56 GB; el llama.cpp estándar no carga los ficheros.
- El contenedor `TQ1_0_g128` (tipo GGUF 143) no es el `TQ1_0` estándar (tipo 34, g256); los nombres de fichero llevan `TQ1_0-g128` para que el chip de cuantización del Hub lea `TQ1_0`, lo que puede inducir a confusión.
- Idioma limitado al inglés.
- Riesgo de alucinación y de bucles de repetición elevado en tareas de razonamiento; no apto para uso en producción sin validación exhaustiva.
- La licencia apache-2.0 se hereda del modelo base, pero el uso comercial de artefactos de investigación con runtime experimental no está validado.
- La re-cuantización fusionada de códigos y pliegue destruye el modelo (PPL 9,4–9,6); no debe intentarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyIsNotGreen/scion-qwen4-ternary-native
- Discusiones: https://huggingface.co/SkyIsNotGreen/scion-qwen4-ternary-native/discussions
- Paquete de investigación en GitHub: https://github.com/sky-is-green/scion/tree/scion-test/qwen%204/ternary-research-2026
- Runtime Loom (rama scion-native-ternary): https://github.com/sky-is-green/loom-llama.cpp/tree/scion-native-ternary
- Dataset con pantallas, corpus y checkpoints: https://huggingface.co/datasets/SkyIsNotGreen/scion-qwen4-ternary-data
- Documentación de nombres de contenedor: https://github.com/sky-is-green/scion/blob/scion-test/docs/CONTAINER-NAMES.md
- Repositorio de la tabla Facet PLE: https://huggingface.co/SkyIsNotGreen/Facet-Qwen4-35B-A4B (fichero `Facet-Qwen4-35B-A4B-table-PLE.gguf`)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
