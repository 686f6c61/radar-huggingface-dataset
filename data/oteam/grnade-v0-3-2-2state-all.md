# oteam/grnade-v0.3.2-2state-all

## Resumen

gRNAde v0.3.2 (variante de 2 estados, `all`) es un modelo de diseño inverso de ARN (*RNA inverse folding*) desarrollado originalmente por Chaitanya K. Joshi y colaboradores, y empaquetado en Hugging Face bajo el identificador `oteam/grnade-v0.3.2-2state-all` por el equipo de OFoldX (OTeam). El modelo resuelve un problema concreto de biología estructural computacional: dada la geometría 3D de una columna vertebral de ARN (y, opcionalmente, su estructura secundaria en notación dot-bracket), predecir una secuencia de nucleótidos compatible con esa conformación.

La implementación sigue la arquitectura descrita en el artículo *gRNAde: Geometric Deep Learning for 3D RNA inverse design* (arXiv:2305.14749): un codificador de perceptrones vectoriales geométricos (GVP) que procesa grafos de ARN representados con tres beads por nucleótido (P, C4' y N1/N9), seguido de un decodificador autorregresivo de nucleótidos. La variante `2state-all` acepta dos conformaciones alineadas de la misma secuencia de ARN, lo que permite diseñar una única secuencia que sea compatible simultáneamente con ambas geometrías.

Con 2,157 millones de parámetros (2,157 M) y un coste de inferencia muy bajo (0,009006 GFLOPs y 0,004482 GMACs en una única pasada de ejemplo), es un modelo compacto y ejecutable en hardware modesto. Su relevancia actual radica en que el diseño inverso de ARN es un cuello de botella en terapias de ARN, diseño de riboswitches y nanotecnología de ARN, y esta variante multiconformacional aborda explícitamente la necesidad de robustez estructural frente a cambios conformacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (geometric-vector perceptron) de multiples conformaciones + decodificador autorregresivo de nucleotidos; 4 bloques de codificador y 4 de decodificador |
| Parametros totales | 2,157 M (2.157.052 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo biologico, no linguistico; la salida es secuencia de ARN) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Dimensiones internas del grafo (según la model card): tamaño escalar/vectorial de nodo 128/16, tamaño escalar/vectorial de arista 64/4, y 131 canales de entrada por arista en v0.3.2.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de gRNAde adaptada en la biblioteca `ofoldx`. Cada nucleótido se representa mediante tres beads (P, C4' y N1/N9) sobre los que se construye un grafo geométrico. En la versión v0.3.2 el grafo conecta nucleótidos mediante aristas de vecinos más próximos en 3D, con codificaciones posicionales de distancia y de desplazamiento a lo largo de la columna vertebral, y sin aristas explícitas de pares de bases (a diferencia de v1, que combinaba aristas 1D de orden de cadena, 2D de estructura secundaria y pseudoknots, y aristas 3D opcionales). El codificador GVP produce representaciones invariantes a rotaciones y traslaciones, y el decodificador autorregresivo genera la secuencia de nucleótidos de forma secuencial.

En esta variante `2state-all` el codificador combina dos conformaciones alineadas de la misma secuencia de ARN antes de predecir las identidades. La primera conformación actúa como objetivo de diseño y la segunda aporta contexto estructural. La model card remite a la sección *Training Details* para el proceso de entrenamiento, pero el contenido de esa sección está truncado en la información disponible, por lo que no se dispone de datos verificables sobre número de tokens de entrenamiento, composición del conjunto de datos ni uso de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Diseño inverso de ARN (*inverse folding*): predicción de secuencia de nucleótidos a partir de geometría 3D de la columna vertebral.
- Condicionamiento por estructura secundaria: acepta una cadena dot-bracket que cubre la cadena de ARN seleccionada.
- Diseño multiconformacional: condición de una única secuencia sobre dos conformaciones alineadas de la misma molécula (variante `2state`).
- Generación de múltiples candidatos con control de temperatura (`num_candidates`, `temperature`).
- Puntuaciones de secuencia con nombre asociadas a cada candidato, accesibles vía `result.records`.
- Selección de instancia cuando una estructura contiene varias cadenas de ARN (`instance_id`).
- Aprendizaje geométrico profundo (*geometric deep learning*) sobre grafos 3D.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling ni agentes; es un modelo biológico especializado.

## Casos de uso

- Diseño de terapia de ARN: dado el modelo 3D de un ARN terapéutico obtenido por predicción o cristalografía, generar secuencias candidatas optimizadas para plegarse en la conformación diana mediante el pipeline `design`.
- Diseño de riboswitches y elementos reguladores: usar el dot-bracket de estructura secundaria junto con la geometría 3D para proponer secuencias que mantengan el plegado funcional en múltiples estados.
- Robustez conformacional en nanotecnología de ARN: la variante `2state` permite diseñar una secuencia compatible con dos conformaciones (por ejemplo, abierta y cerrada), útil para estructuras reconfigurables.
- Filtrar y priorizar candidatos en pipelines de diseño: la emisión de múltiples candidatos con puntuaciones y temperatura permite explorar el espacio de secuencias antes de validación experimental.
- Análisis de compatibilidad secuencia-estructura: evaluar qué secuencias son plausibles para una conformación dada, como paso de control de calidad en diseños propios o generados por otros métodos.
- Investigación sobre aprendizaje geométrico profundo aplicado a biología: el modelo sirve como línea base reproducible para comparar codificadores GVP frente a otras arquitecturas en tareas de inverso folding.
- Reproducción y extensión por la comunidad: al ser una implementación no oficial bajo AGPL-3.0 y con código público en `ofoldx`, permite a equipos académicos reentrenar o adaptar variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,157 M de parámetros, en precisión FP16 se estima del orden de 4–5 GB de VRAM (pesos más activaciones y grafos); en FP32, del orden de 8–9 GB. No se dispone de mediciones oficiales.
- GPU recomendadas: el tamaño reducido permite ejecutar en GPU de consumo (por ejemplo, RTX 3090, RTX 4080, RTX 4090); también es viable en GPU de数据中心 como A100, H100 o L4, pero no son necesarias.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM en FP16 (estimación, no confirmada por el autor).
- Opciones de despliegue: la dependencia indicada es la biblioteca `ofoldx` (`pip install ofoldx`), con pipeline `ofoldx.pipeline("design", model=...)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los datos de coste computacional de una pasada de ejemplo son 0,009006 GFLOPs y 0,004482 GMACs.

## Comparativa con modelos similares

| Modelo | Parametros | Conformaciones | Contexto / estructura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gRNAde v0.3.2 2state (este) | 2,157 M | 2 estados | Grafo 3D con vecinos proximos + dot-bracket opcional | AGPL-3.0 | HF (`oteam/grnade-v0.3.2-2state-all`) |
| gRNAde v1 | 2,157 M | 1 estado | Grafo 1D/2D/3D con aristas de pares de bases | AGPL-3.0 (segun repo) | HF (`oteam/grnade`) |
| gRNAde v0.3.2 1state-all | 2,157 M | 1 estado | Grafo 3D con vecinos proximos | AGPL-3.0 | HF (`oteam/grnade-v0.3.2-1state-all`) |
| gRNAde v0.3.2 3state-all | 2,157 M | 3 estados | Grafo 3D con vecinos proximos | AGPL-3.0 | HF (`oteam/grnade-v0.3.2-3state-all`) |

No se dispone de datos de rendimiento comparativo entre variantes en la información proporcionada, por lo que no es posible ordenarlas por calidad más allá de su configuración de estados.

## Limitaciones y advertencias

- Implementación no oficial: el equipo original de gRNAde no escribió esta model card; el empaquetado lo realizó OFoldX. El repositorio oficial es `chaitjo/geometric-rna-design`.
- Licencia AGPL-3.0: impone obligaciones de copyleft; su uso en productos propietarios o servicios en red requiere análisis legal, ya que la AGPL obliga a liberar el código modificado en caso de explotación como servicio.
- Datos de entrenamiento no verificables en la información disponible (la sección *Training Details* está truncada): no puede confirmarse la composición del conjunto de datos ni posibles sesgos de representación estructural.
- Riesgo de sesgo estructural: al entrenarse sobre conformaciones de ARN disponibles en bases de datos, el modelo puede favorecer motivos y familias sobreexpresadas en esas fuentes.
- Validación experimental necesaria: las secuencias generadas son predicciones computacionales; la model card no documenta tasas de éxito experimental ni métricas de plegado.
- El condicionamiento multiconformacional exige que las conformaciones alineadas compartan la misma secuencia de ARN y estén correctamente alineadas; alineamientos deficientes degradan el diseño.
- Sin datos publicados de benchmarks ni de latencia/throughput en la información disponible.
- Modelo especializado: no debe interpretarse como un LLM; su salida es una secuencia de nucleótidos con puntuaciones, no lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Articulo original: https://arxiv.org/abs/2305.14749
- Articulo bioRxiv: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Repositorio oficial de gRNAde: https://github.com/chaitjo/geometric-rna-design
- Biblioteca ofoldx: https://ofoldx.valtech.ai/
- Variantes relacionadas en Hugging Face: https://huggingface.co/oteam/grnade , https://huggingface.co/oteam/grnade-odesign , https://huggingface.co/oteam/grnade-v0.3.2-1state-all , https://huggingface.co/oteam/grnade-v0.3.2-1state-das , https://huggingface.co/oteam/grnade-v0.3.2-1state-multi , https://huggingface.co/oteam/grnade-v0.3.2-3state-all , https://huggingface.co/oteam/grnade-v0.3.2-3state-das , https://huggingface.co/oteam/grnade-v0.3.2-3state-multi , https://huggingface.co/oteam/grnade-v0.3.2-5state-all , https://huggingface.co/oteam/grnade-v0.3.2-5state-das , https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
