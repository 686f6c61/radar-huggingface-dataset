# oteam/grnade-v0.3.2-3state-multi

## Resumen

gRNAde v0.3.2 (variante `3state-multi`) es un modelo de plegamiento inverso de ARN (*RNA inverse folding*) desarrollado originalmente por Chaitanya K. Joshi y colaboradores, y reempaquetado por el equipo OFoldX (OTeam) para la librería `ofoldx`. Su tarea es predecir secuencias de nucleótidos que adopten una conformación 3D de ARN dada, condicionando el diseño a una o varias conformaciones alineadas del mismo ARN. Es relevante porque permite el diseño computacional de moléculas de ARN funcionales (aptámeros, ribosomas sintéticos, sensores) sin necesidad de experimentación masiva.

Arquitectónicamente es una red de aprendizaje profundo geométrico (GVP, *Geometric Vector Perceptron*) con un codificador de 4 bloques y un decodificador autorregresivo de 4 bloques, con aproximadamente 2,157 millones de parámetros. La variante `3state-multi` acepta hasta tres estados conformacionales del ARN como contexto estructural. No es un modelo de lenguaje: no procesa texto ni genera lenguaje natural, sino secuencias de ARN sobre el alfabeto {A, C, G, U}.

La ficha corresponde a una implementación no oficial publicada por OFoldX; el repositorio y paper originales pertenecen al grupo de Joshi et al. La licencia AGPL-3.0 condiciona notablemente su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GVP encoder (4 bloques) + decoder autorregresivo de nucleotidos (4 bloques) |
| Parametros totales | 2.157.052 (~2,16 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud del ARN de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no aplica (modelo biologico; alfabeto A/C/G/U) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Variante | v0.3.2, 3 estados, modo `multi` |
| Canales de arista de entrada | 131 |
| Tamano nodo (escalar/vector) | 128 / 16 |
| Tamano arista (escalar/vector) | 64 / 4 |
| Descargas / likes (Hub) | 12 / 0 |

## Arquitectura y entrenamiento

El modelo emplea un codificador GVP que procesa grafos geometricos derivados de coordenadas 3D del ARN. En la version v0.3.2, el grafo utiliza unicamente geometria espacial, sin canales de secuencia ni de pares de bases en las aristas (a diferencia de v1, que incorpora orden de secuencia, pares de bases de estructura secundaria y geometria opcional de P, C4' y nitrogenos de base). El codificador combina una o varias conformaciones alineadas antes de predecir las identidades de los nucleotidos mediante un decodificador autorregresivo.

El entrenamiento se realiza sobre el dataset RNASolo de Joshi et al., que contiene estructuras de ARN del Protein Data Bank con resolucion de 4 Å o mejor y fecha de corte 31 de octubre de 2023. La tarea es la recuperacion autorregresiva de secuencia a partir del contexto estructural, con un valor de *label smoothing* de 0,05. No se documenta en la informacion proporcionada el numero exacto de tokens ni si hubo RLHF/DPO (no aplica en este dominio). OFoldX proporciona `GrnadeLoss` para entrenamiento y ajuste fino.

## Capacidades

- Diseno de secuencias de ARN (inverse folding) a partir de una o varias conformaciones 3D alineadas.
- Condicionamiento a multiples estados conformacionales (variante `3state-multi` admite hasta tres estados; el primero es el objetivo de diseno y los siguientes aportan contexto estructural).
- Generacion de multiples candidatos con control de temperatura (`num_candidates`, `temperature`).
- Soporte de estructura secundaria mediante cadena *dot-bracket*.
- Seleccion de cadena o instancia de ARN (`instance_id`) en estructuras con multiples cadenas.
- Puntuaciones nombradas por candidato y registros de diseno accesibles via `result.records`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Diseno de aptameros de ARN: dado un plegamiento 3D objetivo, el modelo genera secuencias candidatas que adoptan esa conformacion, acelerando el cribado frente a librerias aleatorias.
- Diseno de riboswitches y sensores de ARN: condicionando a la conformacion abierta y cerrada (multi-estado) se obtienen secuencias capaces de adoptar ambas conformaciones, utiles para sensores de metabolitos.
- Ingenieria de ribozimas y ARN catalitico: se parte de la estructura cristalografica y se proponen secuencias alternativas que preservan el sitio activo.
- Diseno de ARN guia (gRNA) para edicion genomica: el modelo puede generar variantes de secuencia compatibles con la conformacion del complejo, evaluando multiples candidatos con `temperature` baja para mayor conservadurismo.
- Aumento de datos para modelos de prediccion de estructura de ARN: generar secuencias plausibles para un plegamiento permite construir conjuntos de entrenamiento sinteticos.
- Exploracion de diseno multi-conformacion en pipelines de biologia sintetica: la variante `3state-multi` es adecuada cuando la funcion del ARN depende de transiciones conformacionales documentadas por criomicroscopia o cristalografia.
- Analisis de estabilidad conformacional: comparar puntuaciones de candidatos entre estados puede orientar que mutaciones desestabilizan un estado frente a otro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~2,16 M de parametros en safetensors el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer (estimacion orientativa inferior a 1 GB incluyendo activaciones para ARN de longitud tipica).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la documentacion.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 o superiores; no se aporta tabla de compatibilidad.
- Opciones de despliegue: libreria `ofoldx` (`pip install ofoldx`) con pipeline `design`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica, no es un LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / estados | Licencia | Disponibilidad |
|---|---|---|---|---|
| gRNAde v0.3.2 `3state-multi` (este) | ~2,16 M | Hasta 3 estados conformacionales | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v1 | ~2,16 M | 1 estado, con canales de secuencia y pares de bases | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v0.3.2 `5state-multi` | ~2,16 M | Hasta 5 estados conformacionales | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v0.3.2 `1state-multi` | ~2,16 M | 1 estado | AGPL-3.0 | Hugging Face (oteam) |

No se dispone de comparativas con otros modelos de diseno inverso de ARN (por ejemplo, basados en difusion o en modelos de lenguaje especificos de ARN) en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card ha sido redactada por OFoldX, no por los autores originales de gRNAde; posibles divergencias respecto al repositorio oficial.
- Licencia AGPL-3.0: obliga a liberar el codigo fuente de obras derivadas distribuidas y puede impedir su integracion en productos propietarios sin cumplir con la copyleft.
- La variante v0.3.2 elimina los canales de secuencia y de pares de bases en las aristas del grafo respecto a v1, lo que puede afectar al rendimiento en tareas que dependian de esa informacion.
- El diseno multi-conformacion exige que todas las conformaciones correspondan a la misma secuencia de ARN; no se valida automaticamente la coherencia.
- Sesgos derivados del dataset RNASolo: sesgo hacia estructuras del PDB con resolucion <= 4 Å y fecha de corte 31 de octubre de 2023; posible infrarepresentacion de familias de ARN poco cristalizadas.
- Riesgo de sobreajuste a conformaciones cristalograficas y de generar secuencias que no plieguen correctamente in vivo; se recomienda validacion experimental.
- No apto para generacion de texto ni tareas de lenguaje natural.
- Numero de descargas y likes muy bajo (12 / 0): modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-3state-multi
- Paper original: https://arxiv.org/abs/2305.14749
- Paper posterior (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
- Variantes relacionadas: https://huggingface.co/oteam/grnade, https://huggingface.co/oteam/grnade-odesign, https://huggingface.co/oteam/grnade-v0.3.2-1state-all, https://huggingface.co/oteam/grnade-v0.3.2-1state-das, https://huggingface.co/oteam/grnade-v0.3.2-1state-multi, https://huggingface.co/oteam/grnade-v0.3.2-2state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-das, https://huggingface.co/oteam/grnade-v0.3.2-5state-all, https://huggingface.co/oteam/grnade-v0.3.2-5state-das, https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
