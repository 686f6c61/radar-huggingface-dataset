# oteam/grnade-v0.3.2-5state-all

## Resumen

gRNAde es un modelo de diseño inverso de ARN (inverse folding) que predice secuencias de ARN a partir de una o varias conformaciones 3D de esqueleto. La implementación publicada en `oteam/grnade-v0.3.2-5state-all` es una versión no oficial del modelo original de Chaitanya K. Joshi et al., mantenida por el equipo de OFoldX dentro de su librería `ofoldx`. Es relevante porque aborda un problema central en biología sintética y diseño de terapias de ARN: encontrar la secuencia que pliega en una estructura diana, algo que los enfoques basados solo en secuencia no resuelven bien.

La arquitectura combina un codificador de perceptrones vectoriales geométricos (GVP) con un decodificador autorregresivo de nucleótidos. El modelo tiene 2.157.052 parámetros (2,157 M) y esta variante `5state-all` está condicionada a cinco estados conformacionales de la misma molécula, lo que permite diseñar secuencias que toleren movimiento conformacional. Es una pieza técnica pequeña pero especializada, orientada a pipelines de diseño de ARN más que a uso general.

La licencia AGPL-3.0 y el requisito de la librería `ofoldx` son factores determinantes para cualquier integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GVP (Geometric Vector Perceptron) encoder de 4 bloques + decoder autorregresivo de 4 bloques; representación de esqueleto de 3 beads (P, C4', N1/N9) |
| Parametros totales | 2.157.052 (2,157 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionado por la estructura de entrada, no por una ventana de texto) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible (modelo biológico, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `ofoldx`) |

Detalles adicionales de arquitectura: nodos de 128 / 16 (scalar / vector), aristas de 64 / 4, 131 canales de entrada de arista en v0.3.2 (132 en v1).

## Arquitectura y entrenamiento

El modelo usa un codificador GVP que procesa grafos de ARN con representación de tres beads por nucleótido. A diferencia de la versión v1, que construye el grafo con aristas de orden de esqueleto 1D, enlaces de pares de bases 2D y aristas espaciales 3D opcionales, la v0.3.2 construye el grafo con vecinos más cercanos 3D e incorpora codificaciones posicionales de distancia y desplazamiento de esqueleto, sin aristas explícitas de pares de bases. El codificador combina una o varias conformaciones alineadas de la misma molécula antes de que el decodificador autorregresivo prediga la identidad de cada nucleótido.

El dato diferencial de esta variante es la condición sobre cinco estados conformacionales (`5state-all`), que permite diseñar una secuencia compatible con múltiples conformaciones de la misma molécula de ARN. El número y la composición exacta de los datos de entrenamiento, el número de tokens o estructuras procesadas y si se empleó RLHF/DPO no están disponibles en la información proporcionada. La model card se corta en el apartado "Training Details".

## Capacidades

- Diseño inverso de ARN: predice secuencias de nucleótidos a partir de una estructura 3D de esqueleto.
- Condicionamiento estructural múltiple: acepta una o varias conformaciones alineadas de la misma molécula (esta variante, cinco estados), útiles para diseñar secuencias que toleren cambios conformacionales.
- Integración con estructura secundaria: acepta una cadena dot-bracket (`((((....))))`) para guiar el diseño.
- Muestreo estocástico: el pipeline expone `num_candidates` y `temperature` para generar varias propuestas con control de diversidad.
- Puntuación por candidato: cada resultado incluye puntuaciones de secuencia con nombre y registros de diseño accesibles en `result.records`.
- Selección de cadena: soporta `instance_id` para estructuras con varias instancias de ARN.
- No soporta tool calling, agentes, visión, audio ni generación de texto o código en el sentido de un LLM.

## Casos de uso

- Diseño de aptámeros con actividad conformacional: al condicionar a cinco estados, el modelo propone secuencias que preservan la unión al ligando tanto en la conformación abierta como en la cerrada, algo crítico para sensores de ARN.
- Diseño de riboswitches sintéticos: usar dos o más conformaciones del interruptor (activa e inactiva) para generar secuencias candidatas que alternen estados de forma controlada, eligiendo entre las `num_candidates` con mayor puntuación.
- Optimización de ARN terapéutico: partir de una estructura diana de esqueleto obtenida por predicción o cristalografía y generar secuencias candidatas que luego se filtran por estabilidad y por motivos de inmunogenicidad.
- Rediseño de motivos de unión en ribozimas: fijar la estructura 3D de un ribozima y variar regiones no catalíticas mediante el decodificador autorregresivo con `temperature` reducida para conservar la función.
- Generación de bibliotecas de ARN para screening: producir conjuntos de secuencias puntuadas por el propio modelo antes de la síntesis en laboratorio, reduciendo el tamaño de la biblioteca necesaria.
- Validación de pipelines estructurales: usar la puntuación del modelo como señal auxiliar para comprobar si una secuencia predicha pliega en la estructura esperada, comparando contra conformaciones alternativas.
- Investigación sobre ARN dinámico: estudiar cuántas secuencias son compatibles con una familia de conformaciones de una misma molécula mediante muestras con `num_candidates` y distintos valores de temperatura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta estimaciones computacionales de una única pasada: 0,009006 GFLOPs y 0,004482 GMACs para la arquitectura v0.3.2 sobre la entrada sintética pequeña de ejemplo de la API del modelo, medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,157 M de parámetros, los pesos en FP32 ocupan aproximadamente 8,6 MB y en FP16 unos 4,3 MB, por lo que el cuello de botella no será la memoria de pesos sino las estructuras y los grafos de entrada.
- GPU recomendadas: no disponible. Por tamaño de modelo, cualquier GPU con al menos 2-4 GB de VRAM debería poder ejecutarlo; modelos del calibre de RTX 3060, RTX 4090, A100 o H100 son sobrados para esta arquitectura.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; la model card no proporciona VRAM medida.
- Opciones de despliegue: la librería `ofoldx` (`pip install ofoldx`) con su pipeline `design`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje con pesos GGUF.
- Latencia y throughput: no disponibles. La model card solo reporta FLOPs y MACs de una pasada sobre una entrada sintética.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables de inverse folding de ARN, y solo lista variantes del propio gRNAde.

| Variante | Estados | Conjunto | Parametros (M) | Canales de arista de entrada |
|---|---|---|---|---|
| gRNAde v1 | 1 | — | 2,157 | 132 |
| v0.3.2 1state-all | 1 | all | 2,157 | 131 |
| v0.3.2 3state-all | 3 | all | 2,157 | 131 |
| v0.3.2 5state-all | 5 | all | 2,157 | 131 |

No se dispone de tabla comparativa de rendimiento frente a otros modelos de la misma tarea porque la model card no la publica.

## Limitaciones y advertencias

- Es una implementación no oficial: el equipo original de gRNAde no escribió esta model card y no se hace responsable de la versión de OFoldX.
- Licencia AGPL-3.0: cualquier uso, modificación o servicio sobre este modelo obliga a distribuir el código fuente derivado bajo la misma licencia. Es un caveat serio para integraciones comerciales cerradas.
- Dependencia de la librería `ofoldx`: no se detalla la compatibilidad con otras herramientas, y no hay pesos en formatos alternativos (GGUF, ONNX, etc.).
- Número muy bajo de descargas (20) y cero likes en el Hub, lo que dificulta evaluar madurez y mantenimiento.
- No se indica si hay validación experimental de las secuencias generadas ni sobre qué conjuntos de entrenamiento se ha ajustado la variante de 5 estados.
- La model card está cortada antes de completar "Training Details", por lo que no se puede auditar el proceso de entrenamiento ni la procedencia de los datos.
- Riesgo de alucinación en el sentido biológico: como todo modelo de diseño inverso, puede proponer secuencias que encajen en la estructura pero no sean funcionales ni estables *in vivo*. Requiere validación experimental.
- Las conformaciones de entrada deben ser de la misma secuencia de ARN; el propio README advierte de esto.
- No se dispone de información sobre sesgos, cobertura de longitudes de ARN admitidas ni límites de tamaño de la estructura de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/grnade-v0.3.2-5state-all
- Repositorio de código (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/grnade
- Documentación de la librería ofoldx: https://ofoldx.valtech.ai/
- Paper original: https://arxiv.org/abs/2305.14749
- Preprint ampliado: https://www.biorxiv.org/content/10.1101/2025.11.29.691298
- Repositorio oficial de gRNAde: https://github.com/chaitjo/geometric-rna-design
- Variantes en el Hub: https://huggingface.co/oteam/grnade, https://huggingface.co/oteam/grnade-odesign, https://huggingface.co/oteam/grnade-v0.3.2-1state-all, https://huggingface.co/oteam/grnade-v0.3.2-1state-das, https://huggingface.co/oteam/grnade-v0.3.2-1state-multi, https://huggingface.co/oteam/grnade-v0.3.2-2state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-all, https://huggingface.co/oteam/grnade-v0.3.2-3state-das, https://huggingface.co/oteam/grnade-v0.3.2-3state-multi, https://huggingface.co/oteam/grnade-v0.3.2-5state-das, https://huggingface.co/oteam/grnade-v0.3.2-5state-multi
