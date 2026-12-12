# s4n9hyunlee/CentiGraph

## Resumen

CentiGraph (CEll-ceNTrIc GRAPH) es un modelo de representación auto-supervisada para proteómica espacial desarrollado por s4n9hyunlee con el apoyo del programa Advanced GPU Utilization Support Program de NIPA (Corea). El modelo transforma cada célula segmentada de una sección de imagen multiplexada (CODEX, CellDIVE, IBEX, MxIF, CyCIF, IMC) en un vector de 256 dimensiones que combina las intensidades de marcadores de la propia célula, una representación de imagen CNN y el contexto tisular de su vecindario espacial.

El problema que resuelve es la caracterización de fenotipos celulares en tejido: en lugar de depender únicamente de las intensidades de marcadores medidas, CentiGraph aprende un embedding contextual que mejora la conservación de tipos celulares y la corrección de lote en cohortes no vistas durante el preentrenamiento. Se trata de un modelo de grafos (no de lenguaje) orientado a investigación biomédica y análisis de datos de imagen celular multiplexada.

Arquitecturalmente es un Graph Transformer de 8 capas con anchura 512 y 8 cabezas, entrenado con auto-supervisión tipo DINO sobre 64 prototipos y reconstrucción de marcadores. Se preentrenó sobre 204.021.172 células de 598 muestras públicas, con un presupuesto de 311.312 pasos y batch global de 2.048. Su relevancia actual reside en que ofrece un embedding listo para usar en tareas de fenotipado celular con licencia Apache 2.0 y pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Transformer (8 capas, anchura 512, 8 cabezas) con encoder de imagen SimCLR ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; grafo global de 4 saltos k-NN (k=8) hasta 134 células; vista local de 1 salto hasta 9 células |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteómica espacial, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`): `centigraph_e250.pt`, `image_encoder.pt`; configuración en `config.json`; vocabulario en `vocab.tsv` |

## Arquitectura y entrenamiento

CentiGraph procesa cada célula como un nodo en un grafo espacial. La entrada por célula combina las medias de marcadores medidas sobre un vocabulario de 199 marcadores (los ausentes se enmascaran), la geometría celular y características CNN extraídas de un recorte de 64 px de la célula y un mosaico de 256 px a su alrededor, mediante un encoder de imagen SimCLR ResNet-18 con 199 canales de entrada y salida de 256 dimensiones. Se construyen dos vistas: una global con grafo k-NN espacial de 4 saltos (k=8, hasta 134 células) y una local con vecinos de 1 salto (hasta 9 células). El backbone es un Graph Transformer de 8 capas, anchura 512 y 8 cabezas.

El preentrenamiento es auto-supervisado mediante autodestilación de contexto DINO sobre 64 prototipos, complementada con reconstrucción de marcadores y un término de entropía de uso de prototipos. El profesor es una media móvil exponencial (EMA) del estudiante con coeficiente de 0,996 a 1. Se entrenó durante 250 épocas (311.312 pasos, batch global de 2.048) sobre 204.021.172 células de 598 muestras públicas, en 4 GPU H200 con DDP durante 18 horas y una utilización media de GPU del 93,9%. Los datos de preentrenamiento provienen únicamente de splits de entrenamiento de releases públicos: NIH-NIAID CellDIVE, IBEX y MxIF, CODEX de bazo y timo de la University of Florida, y 7 cohortes de la colección spora (ruf2023tumor, lin2023multiplexed, hoefflin2026spatial, hickey2023organization, haist2026lymph, monkman2024spatial, lin2023high).

## Capacidades

- Generación de embeddings de 256 dimensiones por célula a partir de datos de imagen multiplexada y marcadores medidos.
- Integración de múltiples vistas: intensidades de marcadores, geometría celular, características CNN de imagen y contexto espacial del vecindario.
- Manejo de vocabulario fijo de 199 marcadores con enmascaramiento de los ausentes.
- Representación contextual de tejido mediante grafo k-NN espacial de hasta 134 células en la vista global.
- Auto-supervisión DINO con 64 prototipos y reconstrucción de marcadores como objetivos auxiliares.
- Extracción por lotes mediante CLI (`python -m centigraph.evaluate embed`) con salida en `.npz`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo especializado en proteómica espacial.

## Casos de uso

- Fenotipado celular en cohortes nuevas: usar el embedding de 256 dimensiones como entrada para clustering o clasificación de tipos celulares en secciones CODEX o IMC no vistas durante el preentrenamiento, aprovechando la conservación biológica medida (ARI/NMI/ASW de 0,459 frente a 0,336 de KRONOS).
- Corrección de lote entre pacientes: emplear el embedding para mitigar el efecto de lote (batch = paciente) en análisis integrados de múltiples muestras, con una puntuación de corrección de lote de 0,544.
- Análisis de vecindario espacial: explotar la vista global de 4 saltos para estudiar la organización tisular y la superposición de vecinos espaciales (overlap@8 de 0,094, un 48,5% superior a KRONOS).
- Preprocesamiento para modelos downstream: generar representaciones celulares que alimenten clasificadores de fenotipo, análisis de nichos o modelos de supervivencia en estudios de inmunología tumoral.
- Búsqueda y recuperación de células similares: indexar los embeddings para recuperar células con fenotipo y contexto tisular parecidos en biobancos de imágenes multiplexadas.
- Control de calidad y exploración de datos: proyectar los embeddings para detectar artefactos de segmentación o lotes problemáticos antes del análisis biológico.
- Investigación traslacional en tejido linfoide y tumoral: aplicar el modelo a cohortes de bazo, timo y linfoma (haist2026lymph, hickey2023organization) para caracterizar poblaciones inmunes en su contexto espacial.

## Benchmarks y rendimiento

Evaluación sobre 9 splits de test de las cohortes de fenotipado celular de spora-bench (182.842 células), ninguna usada en preentrenamiento. Valores medios sobre las 9 cohortes; mayor es mejor.

| Métrica | CentiGraph | KRONOS | Diferencia |
|---|---|---|---|
| Conservación biológica (ARI, NMI, ASW de tipo celular) | 0,459 | 0,336 | +36,4% |
| Corrección de lote (batch ASW, iLISI, kBET; lote = paciente) | 0,544 | 0,527 | +3,3% |
| scGraph (referencia: marcadores medidos) | 0,811 | 0,798 | +1,7% |
| Solapamiento de vecinos espaciales @8 | 0,094 | 0,063 | +48,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,2 GB, lo que sugiere un modelo compacto apto para GPU de consumo, aunque no se confirma.
- GPU recomendadas: el entrenamiento usó 4 × H200 con DDP; para inferencia no se especifican requisitos mínimos.
- GPU de consumo: no confirmado; por el tamaño del checkpoint (0,2 GB) es plausible que quepa en GPU consumer, pero no hay dato oficial.
- Opciones de despliegue: paquete Python `centigraph` (instalación con `pip install -e .`) y CLI `python -m centigraph.evaluate embed` con `--device cuda:0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Conservación biológica (media 9 cohortes) | Corrección de lote | Licencia |
|---|---|---|---|---|---|
| CentiGraph | Graph Transformer + DINO | Multi-vista (marcadores + CNN + grafo espacial) | 0,459 | 0,544 | Apache 2.0 |
| KRONOS | Modelo de referencia en spora-bench | Extracción con integración de spora-bench | 0,336 | 0,527 | no disponible |
| Marcadores medidos (baseline) | Intensidades directas | Sin aprendizaje | superior en 3 de 9 cohortes según el autor | no disponible | no aplica |

## Limitaciones y advertencias

- La conservación de tipos celulares no siempre supera a la de los marcadores medidos: los marcadores obtienen mejor puntuación biológica en 3 de las 9 cohortes de spora-bench y un scGraph medio superior.
- Los marcadores fuera del vocabulario de 199 entradas se ignoran, lo que puede degradar el rendimiento en paneles no cubiertos.
- El modelo está entrenado exclusivamente con datos públicos de imagen multiplexada; su generalización a paneles privados o protocolos distintos no está validada.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgo por la composición del corpus de preentrenamiento (tejidos y cohortes concretas); no se documentan análisis de sesgo demográfico o técnico.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento originales tienen sus propios términos que deben citarse y respetarse.
- No se han publicado requisitos de hardware, latencias ni cuantizaciones, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/s4n9hyunlee/CentiGraph
- Repositorio de código: https://github.com/s4n9hyun/CentiGraph
- Colección spora (datos de evaluación): no disponible como enlace directo en la información proporcionada
- Releases NIH-NIAID CellDIVE, IBEX y MxIF: no disponible como enlace directo en la información proporcionada
- Paper: no disponible en la información proporcionada
