# SZLHOLDINGS/salad-flagship54-v2

## Resumen

`salad-flagship54-v2` es un modelo de generación de texto publicado por SZLHOLDINGS bajo licencia Apache 2.0. Según la model card, se trata de un artefacto interno del "estate" de SZL Holdings derivado del modelo base `SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1`, con pipeline declarado `text-generation` y etiquetas internas `szl-estate` y `flagship`. El repositorio ocupa 27,5 GB e incluye 887 ficheros, de los cuales 364 son ficheros de pesos según la auditoría interna citada en la propia card.

La información pública disponible es muy limitada: la model card no documenta arquitectura, número de parámetros, longitud de contexto, datos de entrenamiento ni idiomas soportados. La auditoría del 2026-12-06 registra cero descargas, algo que el autor describe como esperado por tratarse de un artefacto de linaje interno. Por tanto, esta ficha recoge únicamente los datos verificables y marca como "no disponible" todo aquello que no aparece en la información proporcionada.

Su relevancia actual es reducida fuera del ecosistema del autor: no hay benchmarks publicados, no hay documentación técnica sustantiva y el modelo no parece pensado para distribución pública, sino como pieza de una cadena de gobernanza interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del modelo base sugiere ~4B, no confirmado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (según tags del repositorio) |

Datos adicionales del repositorio: 887 ficheros totales, 364 ficheros de pesos, tamaño del repo 27,5 GB, creado el 2026-11-17 y actualizado el 2026-12-14.

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. El único dato estructural es la filiación declarada a `SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1` como modelo base, lo que sugiere un ajuste o derivación sobre un modelo de la familia Nemotron Mini, pero la card no confirma tipo de transformer, número de capas, dimensiones ni mecanismos de atención.

Tampoco hay información sobre el proceso de entrenamiento: no se indica número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO u otras) ni innovaciones técnicas. La card se limita a describir el artefacto como "TRAINED ESTATE ARTIFACT" con linaje interno y gobernanza de procedencia ("measured truth doctrine"), sin detallar el pipeline de entrenamiento.

## Capacidades

- Generación de texto: capacidad declarada por el pipeline `text-generation` del repositorio.
- Razonamiento, código, matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

La ausencia de documentación técnica y de benchmarks limita seriamente los casos de uso defendibles. Los escenarios realistas, dado el contexto del repositorio, son:

- Evaluación interna de linaje de modelos: el modelo puede emplearse dentro del ecosistema SZL Holdings para verificar la cadena de derivación respecto a `SZL-Nemotron-Mini-4B-Estate-v1`, ya que la card lo describe como artefacto de linaje interno.
- Auditoría de gobernanza de artefactos: sirve como objeto de prueba para el scorecard de gobernanza del estate, que según la card puntúa los activos publicados.
- Pruebas de tooling interno: el repositorio incluye 887 ficheros y 364 ficheros de pesos, lo que lo convierte en un caso de prueba para herramientas de gestión de artefactos y canarios de linaje.
- Generación de texto en entornos controlados: al declarar pipeline `text-generation` y licencia Apache 2.0, podría integrarse en prototipos internos de generación de texto, aunque sin garantías de calidad al no haber benchmarks.
- Reproducción de experimentos internos: útil para reproducir resultados de la cadena de modelos del estate en entornos de investigación cerrados.
- Base para experimentos de ajuste: al estar bajo Apache 2.0 y en formato safetensors, podría servir como punto de partida para fine-tuning interno, siempre que se valide antes su comportamiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa basada en el tamaño del repo (27,5 GB) y en el nombre del modelo base (~4B), la inferencia en fp16 requeriría del orden de 8-10 GB de VRAM, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; si el tamaño real es ~4B, cabría en GPUs de 12-16 GB en cuantizaciones de 4-8 bits, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa. El único punto de referencia es el modelo base declarado, `SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1`, del que tampoco se ofrecen especificaciones en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre datos de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinación: no evaluado; sin benchmarks ni pruebas publicadas.
- Limitaciones de contexto o idioma: no disponible; el campo de idiomas figura como no disponible y no se declara longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin embargo, la card describe el artefacto como interno del estate, lo que puede implicar expectativas de uso restringido no reflejadas en la licencia.
- Cero descargas registradas en la auditoría del 2026-12-06: el autor lo justifica como esperado en artefactos de linaje, pero implica ausencia de validación comunitaria.
- Documentación insuficiente para producción: no hay arquitectura, parámetros, contexto ni benchmarks; no se recomienda su uso en producción sin una evaluación propia previa.
- Procedencia: la card cita una auditoría interna (`SZLHOLDINGS/wave-logs`, `mesh/2026-12-06/ouroboros/lap105-model-audit/`) no verificable públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v2
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio del autor: https://github.com/szl-holdings
