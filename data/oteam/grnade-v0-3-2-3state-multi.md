# oteam/grnade-v0.3.2-3state-multi

## Resumen

gRNAde v0.3.2 en su variante `3state-multi` es un modelo de diseño inverso de ARN (inverse folding) que predice la secuencia de nucleótidos compatible con una o varias conformaciones 3D de backbone de ARN. Está desarrollado por el grupo OFoldX (OTeam) como implementación no oficial del método gRNAde descrito por Chaitanya K. Joshi et al. en el artículo "gRNAde: Geometric Deep Learning for 3D RNA inverse design" (arXiv:2305.14749), y se publica en Hugging Face dentro de la librería `ofoldx`.

La variante `3state-multi` condiciona el diseño a tres conformaciones alineadas del mismo ARN, lo que la hace útil para diseñar secuencias que se mantengan estables en múltiples estados conformacionales. El modelo combina un codificador de perceptrón vectorial geométrico (GVP) de 4 bloques con un decodificador autorregresivo de nucleótidos de 4 bloques, con 2,157 millones de parámetros en total.

Su relevancia radica en que permite generar candidatos de secuencia para diseño de ARN (riboswitches, aptámeros, enzimas de ARN) sin necesidad de búsqueda exhaustiva, y la variante multiestado aborda un problema real de los diseños de ARN: la conservación de la función a través de cambios conformacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder GVP (4 bloques) + decoder autorregresivo de nucleotidos (4 bloques), grafo 3D con vecinos mas cercanos y codificaciones posicionales de distancia y offset de backbone |
| Parametros totales | 2.157.052 (~2,157 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la longitud de la estructura de ARN de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gRNAde emplea un codificador de perceptrón vectorial geométrico (GVP) que procesa representaciones de backbone de tres cuentas (P, C4' y N1/N9) y un decodificador autorregresivo de nucleótidos. En la versión v0.3.2, el grafo se construye con aristas de vecinos más cercanos en 3D, codificaciones posicionales de distancia y de offset de backbone, y sin aristas explícitas de pares de bases. La variante multiestado combina varias conformaciones alineadas antes de predecir la secuencia, lo que permite optimizar simultáneamente frente a múltiples estados estructurales.

La arquitectura sigue la especificación de la tabla del autor: 4 bloques de encoder, 4 bloques de decoder, tamaño de nodo 128 escalar / 16 vectorial y tamaño de arista 64 escalar / 4 vectorial, con 131 canales de entrada de arista. Para la v1 se reportan 0,009006 GFLOPs y 0,004482 GMACs en una única pasada hacia delante sobre la entrada sintética pequeña de ejemplo de la API; para la v0.3.2 no se reportan esas cifras. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco especifica si se usó aumentación de datos o ruido estructural.

## Capacidades

- Diseño inverso de secuencias de ARN a partir de estructuras de backbone 3D (PDB/mmCIF).
- Condicionamiento a una o varias conformaciones alineadas del mismo ARN (variante 3state-multi: tres estados).
- Uso opcional de estructura secundaria en notación dot-bracket como restricción de diseño.
- Generación de múltiples candidatos con control de temperatura mediante el pipeline `design`.
- Puntuación de secuencias generadas mediante scores con nombre incluidos en la salida del pipeline.
- Selección de instancia de ARN (`instance_id`) cuando la estructura contiene varias instancias.
- No soporta idiomas naturales, tool calling, agentes, visión ni audio.

## Casos de uso

- **Diseño de riboswitches**: usar las tres conformaciones alineadas para generar secuencias que mantengan la capacidad de conmutar entre estados abierto y cerrado, lo que es adecuado para este modelo por su condicionamiento multiestado.
- **Optimización de aptámeros**: partir de una estructura 3D objetivo y generar candidatos de secuencia con restricciones de pares de bases mediante dot-bracket, evaluando posteriormente la afinidad experimental.
- **Diseño de ARN enzimático (ribozimas)**: diseñar secuencias para conformaciones catalíticas conocidas y filtrar candidatos con ensayos in vitro; el modelo reduce el espacio de búsqueda combinatorio de 4^L secuencias.
- **Ingeniería de termómetros de ARN**: generar secuencias estables en múltiples temperaturas o estados conformacionales usando la variante de tres estados.
- **Complemento a pipelines de predicción estructural**: combinar las secuencias generadas con herramientas de predicción (por ejemplo, AlphaFold3 u otros modelos de ARN) para filtrar candidatos en un bucle de diseño.
- **Generación de bibliotecas de variantes**: producir lotes de candidatos con distinta temperatura para cribado experimental en laboratorio.
- **Análisis de restricciones estructurales**: usar la puntuación de secuencias del propio pipeline para priorizar candidatos antes de pasar a síntesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo tiene ~2,16 M de parámetros, por lo que cabe holgadamente en cualquier GPU de consumo; la VRAM necesaria depende sobre todo del tamaño de la estructura de entrada y del número de candidatos generados, no del modelo.
- GPU recomendadas: cualquier GPU consumer con soporte para PyTorch (por ejemplo, RTX 3060 o superior) es suficiente; GPU profesionales como A100 o H100 solo serían relevantes para procesar lotes grandes.
- Opciones de despliegue: la librería `ofoldx` (instalable con `pip install ofoldx`) y su pipeline `design`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los únicos datos reportados son 0,009006 GFLOPs y 0,004482 GMACs para una pasada hacia delante de la v1 sobre una entrada sintética pequeña.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/grnade-v0.3.2-3state-multi (este) | ~2,16 M | 3 conformaciones alineadas + dot-bracket opcional | AGPL-3.0 | Hugging Face (libreria ofoldx) |
| oteam/grnade (gRNAde v1) | 2,157 M | 1 conformacion + estructura secundaria y pseudoknots | AGPL-3.0 | Hugging Face |
| oteam/grnade-v0.3.2-1state-all | 2,157 M | 1 conformacion | AGPL-3.0 | Hugging Face |
| chaitjo/geometric-rna-design (oficial) | No disponible | No disponible | No disponible | GitHub oficial |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- Es una implementación no oficial; la model card indica explícitamente que el equipo original de gRNAde no la ha escrito ni validado.
- No se publican resultados de benchmarks en la información disponible, por lo que no hay evidencia cuantitativa de precisión en diseño inverso.
- La licencia AGPL-3.0 impone obligaciones de copyleft: si se integra en un servicio en red, puede requerir la publicación del código fuente; conviene revisar el impacto para uso comercial.
- Las conformaciones múltiples deben contener la misma secuencia de ARN; no se documenta cómo gestiona el modelo entradas con secuencias distintas o desalineadas.
- El modelo está entrenado para diseño de ARN; no es aplicable a idiomas naturales, visión, audio ni tareas de texto general.
- No se detalla la composición del dataset de entrenamiento ni posibles sesgos hacia familias de ARN sobrerrepresentadas.
- Riesgo de sobreajuste o de mala generalización a estructuras de ARN atípicas no documentado.
- No se reportan requisitos exactos de VRAM ni tiempos de ejecución para estructuras grandes.
- El número de descargas (14) y de likes (0) es muy bajo, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante 1state-all: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante 1state-das: https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante 1state-multi: https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante 2state-all: https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante 3state-all: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante 3state-das: https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Variante 5state-all: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante 5state-das: https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante 5state-multi: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Repositorio oficial gRNAde: https://github.com/chaitjo/geometric-rna-design
- Paper original: https://arxiv.org/abs/2305.14749
- Paper bioRxiv: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Libreria ofoldx: https://ofoldx.valtech.ai/
