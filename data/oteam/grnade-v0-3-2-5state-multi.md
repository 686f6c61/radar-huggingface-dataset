# oteam/grnade-v0.3.2-5state-multi

## Resumen

gRNAde es un modelo de aprendizaje profundo geometrico disenado para el diseno inverso de secuencias de ARN (RNA inverse folding): dada una o varias conformaciones 3D de un esqueleto de ARN y una estructura secundaria, predice secuencias de nucleotidos compatibles. La implementacion original proviene del trabajo de Chaitanya K. Joshi et al. (arXiv:2305.14749), y esta variante concreta (`oteam/grnade-v0.3.2-5state-multi`) es una implementacion no oficial publicada por el equipo OFoldX dentro de su libreria `ofoldx`, orientada a la investigacion en biologia computacional y diseno de ARN.

El modelo emplea un codificador GVP (Geometric Vector Perceptron) que combina multiples conformaciones alineadas de una misma molecula de ARN y un decodificador autorregresivo de nucleotidos. La variante v0.3.2 utiliza geometria espacial sin canales de secuencia ni de pares de bases en las aristas, a diferencia de la v1. Con aproximadamente 2,157 millones de parametros (2.157 M), es un modelo compacto pensado para ejecutarse en entornos de investigacion, no para generacion de texto ni tareas de lenguaje natural.

Su relevancia radica en que habilita el diseno computacional de secuencias de ARN que adoptan una estructura 3D deseada, una tarea central en biologia sintetica, desarrollo de aptameros y diseno de vacunas de ARN. La condicion de multiples estados conformacionales (5 states) permite disenar secuencias robustas frente a cambios conformacionales de la molecula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GVP encoder (4 bloques) + decodificador autorregresivo de nucleotidos (4 bloques) |
| Parametros totales | 2.157.052 (~2.157 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en grafo estructural) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gRNAde combina un codificador geometrico basado en GVP (Geometric Vector Perceptron) con un decodificador autorregresivo de nucleotidos. El codificador procesa un grafo molecular en el que los nodos representan residuos de ARN y las aristas codifican relaciones espaciales y estructurales. La variante v0.3.2 utiliza geometria espacial pura, sin canales de secuencia ni de pares de bases en las aristas (131 canales de entrada en aristas, frente a los 132 de la v1). El modelo soporta la entrada de multiples conformaciones alineadas de la misma molecula (en esta variante, 5 estados), que se combinan en el codificador antes de predecir las identidades de los nucleotidos.

El entrenamiento se realiza mediante recuperacion autorregresiva de secuencias de ARN a partir del contexto estructural, con un valor de label smoothing de 0,05. Los datos de entrenamiento provienen del conjunto RNASolo de los autores originales, que contiene estructuras de ARN del Protein Data Bank con resolucion de 4 A o mejor y fecha de corte del 31 de octubre de 2023. La libreria `ofoldx` proporciona `GrnadeLoss` para entrenamiento y ajuste fino. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Diseno inverso de secuencias de ARN: predice secuencias de nucleotidos compatibles con una estructura 3D de esqueleto dada.
- Condicionamiento por estructura secundaria: acepta una cadena en notacion dot-bracket para restringir el diseno.
- Diseno multi-conformacional: condiciona un unico diseno de secuencia sobre multiples conformaciones alineadas de la misma molecula (variante de 5 estados).
- Generacion de multiples candidatos: permite muestrear varias secuencias candidatas con control de temperatura.
- Puntuacion de secuencias: cada candidato incluye puntuaciones nombradas de la secuencia disenada.
- Procesamiento de estructuras en formato mmCIF mediante `read_structure`.
- Soporte de cadenas multiples mediante `instance_id`.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Diseno de aptameros de ARN: el modelo puede generar secuencias que adoptan una estructura 3D concreta a partir de una conformacion de esqueleto, util para disenar aptameros con afinidad por una diana molecular.
- Diseno de ARN con robustez conformacional: gracias a la variante de 5 estados, permite disenar una secuencia que mantenga una estructura funcional a traves de varias conformaciones, relevante para riboswitches y sensores de ARN.
- Biologia sintetica y circuitos de ARN: genera secuencias candidatas para elementos reguladores de ARN (riboswitches, terminatorios) condicionadas a una geometria objetivo, acelerando el diseno de circuitos geneticos.
- Diseno de vacunas de ARN: permite proponer secuencias de ARN que plieguen en estructuras inmunogenicas definidas, como base para candidatos vacunales.
- Aumento de datos para modelos de estructura de ARN: el modelo genera secuencias compatibles con estructuras del PDB, utiles para ampliar conjuntos de entrenamiento de predictores de estructura.
- Analisis de compatibilidad secuencia-estructura: dado un esqueleto experimental, el modelo puntua secuencias candidatas y ayuda a priorizar variantes para validacion experimental.
- Investigacion en diseno geometrico: sirve como referencia y linea base para experimentos de aprendizaje profundo geometrico aplicado a moleculas de ARN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,157 M de parametros en precision completa (fp32) el modelo ocupa aproximadamente 8,6 MB de pesos, por lo que la VRAM necesaria es muy reducida y dominada por el grafo de entrada y los tensores intermedios.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; tambien puede ejecutarse en CPU para inferencia de moleculas pequenas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos unos pocos GB de VRAM.
- Opciones de despliegue: la libreria `ofoldx` (`pip install ofoldx`) con el pipeline `design`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gRNAde v0.3.2 5state multi (este) | 2.157 M | no aplica | Diseno inverso de ARN multi-conformacion | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v1 | 2.157 M | no aplica | Diseno inverso de ARN (1 conformacion, con canales de secuencia y pares de bases) | AGPL-3.0 | Hugging Face (oteam/grnade) |
| gRNAde v0.3.2 1state all | 2.157 M | no aplica | Diseno inverso de ARN (1 estado) | AGPL-3.0 | Hugging Face (oteam) |
| gRNAde v0.3.2 5state all | 2.157 M | no aplica | Diseno inverso de ARN (5 estados, configuracion `all`) | AGPL-3.0 | Hugging Face (oteam) |

Las variantes comparten arquitectura y numero de parametros; difieren en el numero de estados conformacionales soportados y en la configuracion del grafo (`all` frente a `multi` frente a `das`). No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: el equipo OFoldX no es el autor original de gRNAde; la model card lo indica explicitamente. Para resultados de referencia conviene consultar el repositorio oficial `chaitjo/geometric-rna-design`.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial o la integracion en productos propietarios requiere revision legal, ya que puede obligar a liberar el codigo derivado.
- Sesgos de datos: entrenado con estructuras del PDB con resolucion de 4 A o mejor y corte de octubre de 2023; puede tener sesgo hacia familias de ARN sobrerrepresentadas en el PDB.
- Riesgo de alucinacion estructural: como todo modelo de diseno inverso, las secuencias generadas son propuestas computacionales que requieren validacion experimental; no garantiza plegamiento ni funcion.
- Limitaciones de contexto: la entrada es un grafo estructural, no una secuencia de texto; no aplica ventana de contexto en el sentido de modelos de lenguaje.
- Dependencia de la libreria `ofoldx`: el modelo requiere esta libreria para su uso, lo que limita la portabilidad frente a formatos estandar como GGUF o safetensors genericos.
- Multi-conformacion: las conformaciones de entrada deben contener la misma secuencia de ARN y estar alineadas; la primera se trata como objetivo de diseno.
- Sin datos de benchmarks publicados en la informacion disponible, por lo que no es posible evaluar su rendimiento relativo frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
- Repositorio oficial de gRNAde: https://github.com/chaitjo/geometric-rna-design
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Paper original (arXiv): https://arxiv.org/abs/2305.14749
- Paper bioRxiv (gRNAde generativo): https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Dataset RNASolo: https://huggingface.co/datasets/chaitjo/gRNAde_datasets
- Variante v1: https://huggingface.co/oteam/grnade
- Variante v1 con ODesign: https://huggingface.co/oteam/grnade-odesign
