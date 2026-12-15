# oteam/grnade-v0.3.2-3state-all

## Resumen

gRNAde es un modelo de aprendizaje profundo geométrico para el diseño inverso de ARN (*RNA inverse folding*): dado el esqueleto tridimensional de una molécula de ARN (y opcionalmente su estructura secundaria), predice la secuencia de nucleótidos que probablemente adopte esa conformación. Desarrollado originalmente por Chaitanya K. Joshi y colaboradores (paper arXiv:2305.14749), esta variante concreta —`oteam/grnade-v0.3.2-3state-all`— es una implementación no oficial publicada por el equipo OFoldX, pensada para su uso con la librería `ofoldx`.

La arquitectura combina un codificador GVP (*Geometric-Vector Perceptron*) con un decodificador autorregresivo de nucleótidos. La variante v0.3.2 emplea un grafo espacial sin canales de secuencia ni de pares de bases, con 131 canales de arista, y en esta versión concreta ("3state") condiciona el diseño a tres conformaciones alineadas de la misma molécula. El modelo tiene 2,157 millones de parámetros (2,157 M) y se distribuye en formato safetensors bajo licencia AGPL-3.0.

Su relevancia radica en que permite diseñar secuencias de ARN compatibles con múltiples estados conformacionales simultáneamente, una capacidad útil para riboswitches, aptámeros y ARN con cambios conformacionales funcionales. No es un modelo de lenguaje: es una herramienta especializada de biología computacional, sin capacidades de texto, código ni conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador GVP (Geometric-Vector Perceptron) multi-conformación + decodificador autorregresivo de nucleótidos |
| Parametros totales | 2,157 M (2,157,052 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; opera sobre grafos de estructura de ARN) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gRNAde emplea un codificador GVP de 4 bloques que procesa un grafo molecular del ARN: nodos con características escalares y vectoriales (128 / 16) y aristas con características escalares y vectoriales (64 / 4). En la variante v0.3.2, el grafo se construye a partir de geometría espacial sin canales de secuencia ni de pares de bases explícitos (131 canales de entrada por arista, frente a los 132 de v1, que sí incorpora orden de secuencia y pares de bases de la estructura secundaria). El decodificador autorregresivo de 4 bloques genera la secuencia de nucleótidos posición a posición condicionada por el contexto estructural.

El entrenamiento se realiza mediante recuperación autorregresiva de la identidad de nucleótidos a partir del contexto estructural, con un valor de *label smoothing* de 0,05. Los datos provienen del conjunto RNASolo de los autores originales, compuesto por estructuras de ARN del Protein Data Bank con resolución de 4 Å o mejor y fecha de corte del 31 de octubre de 2023. La versión "3state" condiciona el diseño a tres conformaciones alineadas de la misma molécula, lo que permite obtener secuencias compatibles con varios estados conformacionales.

## Capacidades

- Diseño inverso de secuencias de ARN a partir de una o varias conformaciones del esqueleto tridimensional.
- Condicionamiento multi-conformación: en esta variante, tres estados alineados de la misma molécula de ARN.
- Generación de múltiples candidatos de secuencia con control de temperatura y puntuaciones por candidato.
- Integración con estructura secundaria en notación *dot-bracket*.
- Soporte de cadenas e instancias múltiples dentro de una misma estructura (`instance_id`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Diseño de riboswitches: el modelo puede proponer secuencias de ARN que adopten de forma estable tres conformaciones distintas, aprovechando el condicionamiento "3state" para obtener una molécula con comportamiento conmutable.
- Diseño de aptámeros: a partir de la estructura 3D del esqueleto del aptámero unido a su diana, gRNAde genera secuencias candidatas que preserven la geometría de unión.
- Ingeniería de ARN no codificante: para ARN con función estructural conocida, se parte de su conformación y se obtienen secuencias alternativas que mantengan el pliegue.
- Exploración de variantes conformacionales: al condicionar sobre tres estados, se pueden generar secuencias compatibles con transiciones conformacionales funcionales, útil en el estudio de dinámica de ARN.
- Filtrado y priorización en pipelines de diseño: la salida incluye puntuaciones por candidato, lo que permite integrar el modelo como primer paso de un flujo que después valide con predicción de estructura o simulación.
- Investigación en biología estructural: como referencia para comparar secuencias naturales frente a secuencias diseñadas para una misma conformación.
- Generación de bibliotecas de candidatos: el parámetro `num_candidates` y `temperature` permiten muestrear múltiples secuencias para cribado experimental posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 2,157 M de parámetros, una estimación razonable en precisión completa ronda los 8-9 GB, pero no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por tamaño de parámetros sería plausible en GPUs de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: la librería `ofoldx` (pipeline `design`), instalable con `pip install ofoldx`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gRNAde v0.3.2 3state (este) | Diseño inverso de ARN, GVP + decodificador autorregresivo | 2,157 M | No aplica | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v1 | Diseño inverso de ARN, GVP + decodificador autorregresivo | 2,157 M | No aplica | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v1 (ODesign) | Diseño inverso de ARN con ODesign | 2,157 M | No aplica | AGPL-3.0 | Hugging Face (oteam) |

Otras alternativas de diseño inverso de ARN (como RhoDesign o modelos basados en difusión) no aparecen en la información proporcionada, por lo que no se incluyen datos comparativos.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de gRNAde no escribió esta tarjeta y que se trata de una implementación de OFoldX; la validez de los resultados frente al modelo oficial no está garantizada.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos derivados requiere revisión legal, ya que puede obligar a liberar el código fuente del software que la integre.
- Dependencia de la librería `ofoldx`: el modelo no es utilizable de forma estándar con transformers; requiere el ecosistema específico de OFoldX.
- Riesgo de alucinación estructural: como todo modelo de diseño inverso, las secuencias generadas pueden no plegarse en la conformación deseada; se requiere validación experimental o con predictores de estructura.
- Condicionamiento multi-conformación: las conformaciones deben contener la misma secuencia de ARN y estar alineadas; la primera se usa como objetivo de diseño y las posteriores como contexto estructural.
- Datos de entrenamiento limitados al PDB con corte de octubre de 2023 y resolución ≤4 Å, lo que puede sesgar el rendimiento hacia estructuras bien representadas en el PDB.
- No es un modelo de lenguaje: no soporta texto, código, conversación ni tool calling; cualquier expectativa en ese sentido es incorrecta.
- No se han publicado benchmarks en la información disponible, por lo que no hay evidencia cuantitativa del rendimiento de esta variante concreta.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-3state-all
- Paper original: https://arxiv.org/abs/2305.14749
- Paper posterior (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial: https://github.com/chaitjo/geometric-rna-design
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Librería OFoldX: https://ofoldx.valtech.ai/
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 ODesign: https://huggingface.co/oteam/grnade-odesign
- Variantes v0.3.2: https://huggingface.co/oteam/grnade-v0.3.2-1state-all, https://huggingface.co/oteam/grnade-v0.3.2-1state-das, https://huggingface.co/oteam/grnade-v0.3.2-1state-multi, https://huggingface.co/oteam/grnade-v0.3.2-2state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-das, https://huggingface.co/oteam/grnade-v0.3.2-3state-multi, https://huggingface.co/oteam/grnade-v0.3.2-5state-all, https://huggingface.co/oteam/grnade-v0.3.2-5state-das, https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
