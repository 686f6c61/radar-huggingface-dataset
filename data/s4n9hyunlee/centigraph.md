# s4n9hyunlee/CentiGraph

## Resumen

CentiGraph (CEll-ceNTrIc GRAPH) es un modelo auto-supervisado de representación celular para proteómica espacial, desarrollado por el autor s4n9hyunlee con el apoyo del programa de utilización de GPU del NIPA (National IT Industry Promotion Agency, Corea). El modelo transforma cada célula segmentada de una sección de imagen multiplexada (CODEX, CellDIVE, IBEX, MxIF, CyCIF, IMC, entre otras) en un vector de 256 dimensiones que combina las intensidades de marcadores de la propia célula, un embedding de imagen CNN y su contexto tisular.

La arquitectura es un Graph Transformer de 8 capas y 512 dimensiones de anchura con 8 cabezas de atención, entrenado con un esquema de autodestilación DINO sobre 64 prototipos, más reconstrucción de marcadores y un término de entropía de uso de prototipos. El entrenamiento se realizó sobre 204.021.172 células procedentes de 598 muestras públicas, durante 250 épocas (311.312 pasos, batch global de 2.048) en 4 GPUs H200 con DDP, en 18 horas.

El modelo es relevante porque aborda la fenotipificación celular en datos de proteómica espacial sin necesidad de etiquetas, superando a KRONOS en conservación biológica (+36,4%) y solapamiento de vecinos espaciales (+48,5%) sobre 9 cohortes de test de spora-bench. Su licencia Apache 2.0 y su empaquetado como paquete Python (`centigraph`) facilitan la integración en pipelines de análisis de imagen tisular.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Graph Transformer (8 capas, anchura 512, 8 cabezas) con encoder de imagen SimCLR ResNet-18 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | grafo global de 4 saltos (k=8, hasta 134 células); vista local de 1 salto (hasta 9 células) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de proteómica espacial, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`centigraph_e250.pt`, `image_encoder.pt`) |

## Arquitectura y entrenamiento

CentiGraph opera sobre un grafo espacial de células. Cada célula se representa mediante medias de marcadores sobre un vocabulario de 199 marcadores (con enmascaramiento de ausentes), geometría celular y características CNN extraídas de un recorte de 64 px de la célula y un mosaico de 256 px a su alrededor. El encoder de imagen es un ResNet-18 SimCLR con 199 canales de entrada y salida de 256 dimensiones. Se definen dos vistas: una global con grafo k-NN espacial de 4 saltos (k=8, hasta 134 células) y una local de 1 salto (hasta 9 células).

El backbone es un Graph Transformer de 8 capas y 512 dimensiones con 8 cabezas. La autosupervisión combina destilación de contexto DINO sobre 64 prototipos, reconstrucción de marcadores y un término de entropía de uso de prototipos; el profesor es una media móvil exponencial del alumno con coeficiente de 0,996 a 1. El entrenamiento se realizó durante 250 épocas (311.312 pasos, batch global de 2.048) sobre 204.021.172 células de 598 muestras públicas (CellDIVE, IBEX y MxIF del NIH-NIAID; CODEX de bazo y timo de la Universidad de Florida; y 7 cohortes de la colección spora), en 4 GPUs H200 con DDP durante 18 horas y una utilización media de GPU del 93,9%.

## Capacidades

- Generación de embeddings celulares de 256 dimensiones para fenotipificación en proteómica espacial multiplexada.
- Integración de múltiples modalidades por célula: intensidades de marcadores, geometría y características de imagen CNN.
- Modelado de contexto tisular mediante grafos espaciales k-NN de hasta 134 células.
- Aprendizaje auto-supervisado sin necesidad de etiquetas de tipo celular.
- Corrección de lote a nivel de paciente (evaluada con batch ASW, iLISI y kBET).
- Conservación de estructura biológica (ARI, NMI, cell-type ASW) y de vecindad espacial (overlap@8).
- Soporte de vocabulario de 199 marcadores canónicos con enmascaramiento de marcadores ausentes.
- No soporta tool calling, agentes ni capacidades lingüísticas: es un modelo de representación, no generativo.

## Casos de uso

- Fenotipificación celular automatizada en secciones CODEX o CyCIF: el modelo genera embeddings de 256 dimensiones por célula que pueden agruparse para descubrir tipos celulares sin etiquetas, aprovechando su entrenamiento auto-supervisado sobre más de 200 millones de células.
- Integración de cohortes multi-paciente: gracias a su corrección de lote a nivel de paciente (batch ASW 0,544), permite comparar muestras de distintos centros o lotes en un espacio latente común.
- Análisis de microambiente tumoral: el grafo espacial de 4 saltos captura el contexto de hasta 134 células, útil para estudiar interacciones entre células inmunes y tumorales en muestras de cáncer.
- Anotación asistida de tipos celulares: los embeddings pueden usarse como entrada a clasificadores supervisados ligeros o para transferencia desde atlas de referencia, reduciendo el coste de anotación manual.
- Búsqueda de vecinos y detección de nichos espaciales: el solapamiento de vecinos espaciales (overlap@8 de 0,094 frente a 0,063 de KRONOS) lo hace adecuado para identificar nichos tisulares recurrentes.
- Control de calidad y exploración de datos: la reconstrucción de marcadores y el uso de prototipos permiten detectar células atípicas o marcadores problemáticos en un pipeline de preprocesado.
- Preentrenamiento para tareas downstream: el paquete `centigraph` permite extraer embeddings en formato `.npz` que sirven como features para modelos de clasificación, clustering o regresión posteriores.

## Benchmarks y rendimiento

Evaluación sobre las cohortes de fenotipificación celular de spora-bench, 9 splits de test (182.842 células), ninguna usada en preentrenamiento. Valores medios sobre las 9 cohortes; mayor es mejor.

| Métrica | CentiGraph | KRONOS | Diferencia |
|---|---|---|---|
| Conservación biológica (ARI, NMI, cell-type ASW) | 0,459 | 0,336 | +36,4% |
| Corrección de lote (batch ASW, iLISI, kBET; lote = paciente) | 0,544 | 0,527 | +3,3% |
| scGraph (referencia: marcadores medidos) | 0,811 | 0,798 | +1,7% |
| Solapamiento de vecinos espaciales @8 | 0,094 | 0,063 | +48,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,2 GB, lo que sugiere un modelo compacto apto para GPU de consumo, aunque no se especifica.
- GPU de entrenamiento: 4 × H200 con DDP (18 h, utilización media del 93,9%).
- GPU recomendadas para inferencia: no disponible; el comando de ejemplo usa `--device cuda:0`, por lo que basta una GPU individual.
- ¿Cabe en GPU de consumo? Probable, dado el tamaño del repo (0,2 GB), pero no confirmado en la información disponible.
- Opciones de despliegue: paquete Python `centigraph` (`pip install -e .`), con comando `python -m centigraph.evaluate embed` para extraer embeddings en `.npz`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Conservación biológica | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CentiGraph | Graph Transformer + DINO | no disponible | grafo de 134 células | 0,459 | Apache 2.0 | Hugging Face + GitHub |
| KRONOS | Modelo de referencia en proteómica espacial | no disponible | no disponible | 0,336 | no disponible | integración en spora-bench |
| scGraph (referencia) | Baseline con marcadores medidos | no disponible | no disponible | 0,811 | no disponible | no disponible |

## Limitaciones y advertencias

- Los 64 prototipos se usan de forma desigual: aproximadamente 9 concentran la mayoría de las células, lo que puede reducir la diversidad de representaciones.
- La conservación de tipos celulares se aproxima al baseline de marcadores medidos en algunos tejidos, sin mejora clara.
- Los marcadores fuera del vocabulario de 199 se ignoran, lo que limita la aplicabilidad a paneles no cubiertos.
- Riesgo de sesgo derivado de los datos públicos de preentrenamiento (tejidos y cohortes concretas); no se documentan análisis de sesgo demográfico o de tejido.
- No se han publicado análisis de alucinación (no aplica a un modelo de representación, pero sí posibles falsos positivos en clustering downstream).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los términos de las fuentes de datos originales citadas en la model card.
- Para producción: verificar el formato de entrada (`cells.npz`, `meta.json`, `cells.parquet`) y la compatibilidad del vocabulario de marcadores antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/s4n9hyunlee/CentiGraph
- Repositorio GitHub: https://github.com/s4n9hyun/CentiGraph
- spora-bench (benchmark de evaluación): no disponible como enlace directo en la información proporcionada
- NIH-NIAID CellDIVE, IBEX y MxIF: no disponible como enlace directo en la información proporcionada
- Programa NIPA (National IT Industry Promotion Agency, Corea): no disponible como enlace directo en la información proporcionada
