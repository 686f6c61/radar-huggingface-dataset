# oteam/grnade-v0.3.2-1state-das

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico disenado para el diseno inverso de secuencias de ARN (RNA inverse folding): dada una o varias conformaciones 3D de la columna vertebral (backbone) de una molecula de ARN, predice la secuencia de nucleotidos que la estabiliza. Lo desarrollan originalmente Chaitanya K. Joshi y colaboradores (paper arXiv:2305.14749), y la version aqui descrita es una implementacion no oficial publicada por el equipo OFoldX bajo el identificador `oteam/grnade-v0.3.2-1state-das`.

El modelo combina un codificador basado en perceptrones geometrico-vectoriales (GVP) con un decodificador autorregresivo de nucleotidos. La variante v0.3.2 emplea un grafo que codifica unicamente geometria espacial, sin canales de secuencia ni de pares de bases, y esta especializada en una unica conformacion (1 state) con un subconjunto de datos denominado `das`. Con 2,157 millones de parametros, es un modelo compacto orientado a un dominio cientifico muy especifico: el diseno computacional de ARN.

Su relevancia radica en que el diseno inverso de ARN es un problema central en biologia sintetica y desarrollo de farmacos basados en ARN (aptameros, ribozimas, vacunas de ARNm). gRNAde aporta un enfoque geometrico que generaliza a multiples conformaciones, y esta implementacion facilita su uso mediante la libreria `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (geometric-vector perceptron) con decodificador autorregresivo de nucleotidos |
| Parametros totales | 2.157.052 (2,157 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del tamano de la estructura de ARN de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Bloques de codificador / decodificador | 4 / 4 |
| Tamano nodo (escalar / vector) | 128 / 16 |
| Tamano arista (escalar / vector) | 64 / 4 |
| Canales de arista de entrada | 131 (v0.3.2) |
| Libreria | ofoldx |
| Pipeline | other (RNA design) |

## Arquitectura y entrenamiento

gRNAde emplea un codificador de grafos geometricos basado en GVP que procesa la estructura 3D del ARN como un grafo: los nodos representan nucleotidos y las aristas codifican relaciones espaciales. En la variante v0.3.2 el grafo utiliza geometria espacial sin canales explicitos de secuencia ni de pares de bases (a diferencia de v1, que incorpora orden de secuencia, pares de bases de estructura secundaria y geometria opcional de P, C4' y nitrogenos de base). El codificador combina una o varias conformaciones alineadas antes de predecir las identidades de los nucleotidos mediante un decodificador autorregresivo.

El entrenamiento se realiza mediante recuperacion autorregresiva de secuencia de ARN a partir del contexto estructural, con un valor de label smoothing de 0,05. Los datos provienen del dataset RNASolo de los autores originales, que contiene estructuras de ARN del Protein Data Bank con resolucion de 4 A o mejor y fecha de corte del 31 de octubre de 2023. La implementacion OFoldX proporciona `GrnadeLoss` para entrenamiento y ajuste fino.

## Capacidades

- Diseno inverso de secuencias de ARN a partir de una o varias conformaciones 3D del backbone.
- Generacion de multiples candidatos de secuencia con control de temperatura de muestreo.
- Condicionamiento por estructura secundaria mediante cadenas en notacion dot-bracket.
- Diseno multi-conformacion: condiciona una unica secuencia sobre varias conformaciones alineadas de la misma molecula de ARN.
- Puntuacion de secuencias candidatas con metricas nombradas devueltas por el pipeline.
- Soporte de estructuras en formato mmCIF con seleccion de instancia (`instance_id`) en casos con multiples cadenas de ARN.
- No dispone de tool calling, capacidades de agente, vision, audio ni funciones linguisticas: es un modelo puramente biologico-estructural.

## Casos de uso

- Diseno de aptameros de ARN: dado un backbone 3D objetivo, generar secuencias candidatas que adopten esa conformacion, util para desarrollar moleculas de reconocimiento molecular.
- Ingenieria de ribozimas: proponer secuencias que mantengan el plegamiento catalitico de una ribozima conocida a partir de su estructura cristalografica.
- Diseno de ARN para vacunas de ARNm: optimizar secuencias que preserven elementos estructurales relevantes para la estabilidad y traduccion del transcrito.
- Estabilizacion conformacional de ARN terapeutico: usar el modo multi-conformacion para disenar una secuencia compatible con los estados abierto y cerrado de una misma molecula, mejorando la robustez termodinamica.
- Aumento de datos en pipelines de biologia estructural: generar secuencias plausibles para estructuras resueltas y usarlas como punto de partida en simulaciones de dinamica molecular o cribado in silico.
- Investigacion en diseno generativo de ARN: servir como baseline reproducible (implementacion OFoldX) para comparar metodos de inverse folding en publicaciones academicas.
- Filtrado y priorizacion de candidatos: el pipeline devuelve puntuaciones por secuencia que permiten ordenar candidatos antes de validacion experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,157 M de parametros, los pesos ocupan aproximadamente 8,6 MB en precision FP32 (unos 4,3 MB en FP16). El consumo real lo domina el tamano de la estructura de ARN de entrada y el grafo construido, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (por ejemplo, RTX 3060, RTX 4090). Tambien funciona en CPU para estructuras pequenas.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con suficiente memoria para el grafo de entrada.
- Opciones de despliegue: la libreria `ofoldx` (instalable via `pip install ofoldx`) expone el pipeline `design`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Multi-conformacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gRNAde v0.3.2 1state `das` (este) | 2,157 M | GVP + decodificador autorregresivo, geometria espacial | No (1 state) | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v0.3.2 3state `all` | 2,157 M | Igual, con 3 conformaciones | Si | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v1 | 2,157 M | GVP con secuencia y pares de bases | Si | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde original (chaitjo) | no disponible | Implementacion oficial de referencia | Si | no disponible en la informacion | GitHub (chaitjo/geometric-rna-design) |

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo aplica a diseno de secuencias de ARN a partir de estructura 3D; no es un modelo de lenguaje general.
- La variante `1state` no aprovecha el condicionamiento multi-conformacion; para ese caso deben usarse las variantes `2state`, `3state` o `5state`.
- La variante v0.3.2 omite canales de secuencia y pares de bases en el grafo, lo que puede reducir la precision frente a v1 en escenarios donde esa informacion es relevante.
- Es una implementacion NO oficial: el equipo original de gRNAde no escribio la model card ni valido necesariamente esta version; para produccion conviene contrastar con el repositorio oficial.
- Riesgo de secuencias no funcionales o inestables: las predicciones requieren validacion experimental (por ejemplo, sintesis y ensayos de plegamiento); el modelo no garantiza estabilidad termodinamica real.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red puede requerir la publicacion del codigo derivado. Revisar implicaciones legales antes de integrar en productos propietarios.
- Sin datos publicados de benchmarks en esta ficha, por lo que no es posible cuantificar su rendimiento frente a alternativas.
- Numero de descargas muy bajo (10) y ausencia de likes: ecosistema de validacion limitado, lo que reduce la confianza en su robustez practica.
- Idiomas y cuantizaciones no disponibles: no hay variantes optimizadas para despliegue ligero mas alla de los pesos safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-1state-das
- Variante v1: https://huggingface.co/oteam/grnade
- Variante con ODesign: https://huggingface.co/oteam/grnade-odesign
- Variante 1state `all`: https://huggingface.co/oteam/grnade-v0.3.2-1state-all
- Variante 1state `multi`: https://huggingface.co/oteam/grnade-v0.3.2-1state-multi
- Variante 2state `all`: https://huggingface.co/oteam/grnade-v0.3.2-2state-all
- Variante 3state `all`: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Variante 3state `das`: https://huggingface.co/oteam/grnade-v0.3.2-3state-das
- Variante 3state `multi`: https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Variante 5state `all`: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Variante 5state `das`: https://huggingface.co/oteam/grnade-v0.3.2-5state-das
- Variante 5state `multi`: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Paper original: https://arxiv.org/abs/2305.14749
- Paper reciente (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
