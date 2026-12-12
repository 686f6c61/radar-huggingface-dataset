# oteam/proteinmpnn-ca-only

## Resumen

ProteinMPNN es un modelo de diseño de secuencias de proteínas condicionado a una estructura tridimensional fija (inverse folding). Dado un esqueleto proteico, predice la secuencia de aminoácidos que mejor se pliega en esa conformación. El modelo original fue desarrollado por Justas Dauparas y colaboradores en el laboratorio de David Baker (Universidad de Washington) y publicado en Science en 2022. Esta ficha corresponde a una implementación no oficial distribuida por el equipo OFoldX (usuario `oteam` en Hugging Face) bajo el identificador `oteam/proteinmpnn-ca-only`.

La variante `ca-only` se diferencia de las versiones de esqueleto completo en que solo utiliza el átomo de carbono alfa (CA) de cada residuo como entrada geométrica, en lugar de los cuatro átomos de esqueleto (N, CA, C, O). Esto reduce el número de parámetros a 1.641.720 y simplifica el preprocesamiento, a costa de perder información sobre la orientación del plano peptídico. Incorpora ruido de coordenadas de entrenamiento de 0,20 Å, lo que la hace más robusta frente a estructuras experimentales con incertidumbre posicional.

El modelo es relevante para flujos de diseño computacional de proteínas, especialmente en pipelines que combinan generación de esqueleto (por ejemplo, con RFdiffusion) y posterior asignación de secuencia. Su tamaño reducido permite ejecutarlo en CPU o en GPUs de consumo, y su licencia AGPL-3.0 impone obligaciones de copyleft que conviene evaluar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) autorregresiva sobre grafo de vecinos espaciales |
| Parametros totales | 1.641.720 (1,642 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del número de residuos de la proteína; vecinos por residuo: 48) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Atomos de esqueleto de entrada | Solo CA |
| Tamano oculto (hidden size) | 128 |
| Bloques de encoder | 3 |
| Bloques de decoder | 3 |
| Vecinos (k-NN) | 48 |
| Ruido de coordenadas de entrenamiento | 0,20 Å |
| Libreria | ofoldx |
| Pipeline | other (diseño de secuencias / scoring) |

## Arquitectura y entrenamiento

ProteinMPNN representa cada residuo como un nodo en un grafo de vecinos espaciales (k = 48 vecinos más cercanos). La geometría del esqueleto se codifica mediante bloques de paso de mensajes (encoder de 3 capas) que propagan información entre residuos vecinos, y un decoder autorregresivo de 3 capas genera la secuencia en un orden causal muestreado. Esta decodificación autorregresiva con orden aleatorio es una de las innovaciones clave del modelo original: permite condicionar cada posición en las ya generadas sin imponer un orden fijo, lo que mejora la coherencia global de la secuencia.

La variante `ca-only` emplea únicamente las coordenadas del carbono alfa, reduciendo la dimensionalidad de la entrada respecto a las versiones de esqueleto completo. El entrenamiento incorpora ruido gaussiano de 0,20 Å sobre las coordenadas, una técnica de aumento de datos que mejora la robustez frente a estructuras cristalográficas o predichas con error posicional. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque el modelo original se entrenó sobre estructuras del PDB. No se especifica si hubo RLHF/DPO (no aplica en este dominio). El modelo soporta restricciones posicionales: posiciones fijas, identidades ligadas, restricciones por tipo de aminoácido y perfiles de secuencia.

## Capacidades

- Diseño de secuencias de proteínas condicionado a esqueleto (inverse folding) con solo coordenadas CA.
- Scoring de secuencias: calcula la log-verosimilitud negativa (NLL) global y por residuo en nats por residuo.
- Generación autorregresiva con orden causal muestreado (múltiples órdenes de decodificación configurables).
- Soporte de posiciones fijas y restricciones por posición (aminoácidos permitidos).
- Soporte de identidades ligadas (tied identities) entre posiciones.
- Soporte de perfiles de secuencia como sesgo de entrada.
- Integración con pipeline de diseño y empaquetado de cadenas laterales (MPNN Packer) para generar coordenadas de side-chain tras el diseño.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües (no aplica).

## Casos de uso

- Diseño de secuencias para esqueletos generados por difusión: tras generar un backbone con RFdiffusion u otro generador, se usa ProteinMPNN CA-only para asignar la secuencia que mejor se adapte a esa geometría, con la ventaja de requerir solo coordenadas CA, lo que simplifica el preprocesamiento de estructuras predichas.
- Rediseño de proteínas existentes: dada una estructura experimental (cristalografía o crio-EM), el modelo propone secuencias alternativas que mantienen el pliegue, útil para aumentar la estabilidad o eliminar sitios de unión no deseados.
- Scoring de variantes: calcular la NLL de secuencias candidatas sobre un esqueleto fijo permite rankear mutaciones y filtrar diseños antes de validación experimental.
- Diseño con restricciones funcionales: fijar posiciones del sitio activo o de un epítopo y dejar libres el resto, empleando las restricciones por posición y las identidades ligadas para preservar motivos funcionales.
- Integración en pipelines de diseño de anticuerpos o enzimas: combinar el diseño de secuencia con el empaquetado de cadenas laterales (MPNN Packer) para obtener modelos completos listos para evaluación energética o docking.
- Filtrado en cribados masivos: al ser un modelo de 1,6 M de parámetros, puede ejecutarse en CPU para puntuar miles de candidatos en un cribado, descartando secuencias con alta NLL antes de pasar a métodos más costosos.
- Docencia e investigación metodológica: su tamaño reducido y su implementación en `ofoldx` lo hacen adecuado para reproducir experimentos de inverse folding y estudiar el efecto del ruido de coordenadas en la robustez del diseño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como perplexity, recovery rate ni comparaciones cuantitativas con el modelo original u otras variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (1,6 M de parámetros, ~6,6 MB en FP32); el consumo real vendrá dominado por el grafo de vecinos y el tamaño de la proteína de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1650 pueden ejecutar el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU para proteínas de tamaño moderado.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx) es la vía oficial documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del número de residuos y del número de órdenes de decodificación configurados.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada de esqueleto | Contexto / vecinos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn-ca-only | 1,642 M | Solo CA | 48 vecinos, 3+3 bloques | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn | 1,674 M | N, CA, C, O | 48 vecinos, 3+3 bloques | AGPL-3.0 | Hugging Face (oteam) |
| oteam/solublempnn | 1,674 M | N, CA, C, O | 48 vecinos, 3+3 bloques | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN original (dauparas) | ~1,7 M | N, CA, C, O | 48 vecinos, 3+3 bloques | MIT (repo original) | GitHub (dauparas/ProteinMPNN) |

La comparativa se limita a variantes del mismo modelo, ya que la información proporcionada no incluye otros modelos de inverse folding (como ESM-IF, LigandMPNN o ProteinMPNN con otras implementaciones) con datos verificables. No se dispone de métricas de rendimiento comparadas.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo de ProteinMPNN no escribió esta tarjeta y que se trata de una implementación de OFoldX; la fidelidad respecto al modelo original no está garantizada.
- Entrada solo CA: al prescindir de N, C y O, se pierde información sobre la orientación del plano peptídico, lo que puede degradar la precisión del diseño frente a la variante de esqueleto completo.
- Ruido de entrenamiento de 0,20 Å: orientado a robustez, pero puede introducir sesgos en estructuras de muy alta resolución.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que integre el modelo y su distribución en red; requiere revisión legal antes de uso comercial o en servicios SaaS.
- Riesgo de alucinación: en este dominio se traduce en secuencias plausibles pero no plegables o no funcionales; se recomienda validación con predictores de estructura (AlphaFold, ESMFold) y filtros energéticos.
- Sesgos del dataset: al entrenarse sobre estructuras del PDB (en el modelo original), puede estar sesgado hacia pliegues sobrerrepresentados y hacia proteínas solubles.
- Idiomas: no aplica; no es un modelo lingüístico.
- Sin benchmarks publicados: no hay métricas en la información disponible para estimar recovery rate ni calidad del diseño.
- Dependencia de la librería `ofoldx`: el uso requiere instalar esta librería concreta; no hay pesos en formato GGUF ni integración con herramientas estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/proteinmpnn-ca-only
- Variante de esqueleto completo: https://huggingface.co/oteam/proteinmpnn
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Variante CA-only con ruido 0,02 Å: https://huggingface.co/oteam/proteinmpnn-ca-only-noise002
- Variante CA-only con ruido 0,10 Å: https://huggingface.co/oteam/proteinmpnn-ca-only-noise010
- Checkpoint del ejemplo de entrenamiento oficial: https://huggingface.co/oteam/proteinmpnn-training-example
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Código de la implementación en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Documentación de OFoldX: https://ofoldx.valtech.ai/
- MPNN Packer (empaquetado de cadenas laterales): https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
