# oteam/ligandmpnn-noise020

## Resumen

LigandMPNN es un modelo de diseño inverso de plegamiento (inverse folding) para el diseño de secuencias de proteínas condicionado por una estructura de backbone fija y por el contexto atómico no proteico circundante (ligandos, ácidos nucleicos, metales). La implementación original corresponde a Justas Dauparas y colaboradores del laboratorio de David Baker, publicada en Nature Methods en 2025. El artefacto que nos ocupa, oteam/ligandmpnn-noise020, es una implementación no oficial distribuida por el equipo OFoldX dentro de su librería ofoldx.

El modelo resuelve un problema central en biología computacional: dada una geometría de esqueleto proteico y la posición de átomos ajenos a la proteína, generar secuencias de aminoácidos compatibles con esa interfaz. A diferencia de modelos de inverse folding puramente proteicos, LigandMPNN incorpora explícitamente el entorno químico local, lo que mejora el diseño en sitios de unión y interfaces.

Con 2.631.800 parámetros (2,632 M), es un modelo extremadamente compacto, adecuado para inferencia en CPU y para integrarse en pipelines de diseño de proteínas. Esta variante concreta (noise020) se entrenó con un ruido de perturbación de coordenadas de 0,20 Å, uno de los cuatro niveles disponibles en la familia (0,05, 0,10, 0,20 y 0,30 Å).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) autorregresiva con contexto atómico |
| Parámetros totales | 2.631.800 (2,632 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto atómico: 25 átomos de contexto, 32 vecinos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Hidden size | 128 |
| Bloques encoder | 3 |
| Bloques de contexto atómico | 2 |
| Bloques de contexto | 2 |
| Bloques decoder | 3 |
| Vecinos (neighbors) | 32 |
| Átomos de contexto | 25 |
| Ruido de coordenadas de entrenamiento | 0,20 Å |

## Arquitectura y entrenamiento

LigandMPNN es una red de paso de mensajes autorregresiva que opera sobre grafos de átomos. La arquitectura se compone de un encoder (3 bloques), dos tipos de bloques de contexto (2 de contexto atómico y 2 de contexto general) y un decoder (3 bloques), con un tamaño oculto de 128. El modelo procesa 32 vecinos por nodo y hasta 25 átomos de contexto no proteicos, lo que le permite condicionar la generación de secuencia en función de la química local de la interfaz. El diseño autorregresivo implica que la secuencia se genera residuo a residuo, condicionando cada paso en los anteriores.

El entrenamiento se realizó sobre ensamblados proteicos del PDB disponibles hasta el 16 de diciembre de 2022, incluyendo estructuras con ligandos, ácidos nucleicos y metales. Las secuencias se agruparon al 30 % de identidad para evitar redundancia. El procedimiento emplea recuperación de secuencia autorregresiva con perturbaciones de coordenadas para mejorar la robustez; esta variante concreta usa un ruido de 0,20 Å, lo que la sitúa en un punto intermedio-alto de la escala de robustez frente a imprecisiones estructurales. No se especifica en la información disponible el uso de RLHF o DPO.

## Capacidades

- Diseño de secuencias de proteínas sobre backbone fijo (inverse folding).
- Condicionamiento por contexto atómico no proteico: ligandos, ácidos nucleicos, metales e iones.
- Puntuación de secuencias: cálculo de log-verosimilitud negativa (NLL) global y por residuo en nats por residuo.
- Generación autorregresiva con múltiples órdenes de decodificación (parámetro num_decoding_orders).
- Diseño y empaquetado combinado con un MPNN Packer independiente para generar coordenadas de cadenas laterales.
- Integración en pipelines de la librería ofoldx mediante ofoldx.pipeline("design", ...) y ofoldx.pipeline("score", ...).
- No soporta tool calling, agentes ni capacidades multilingües; es un modelo biológico especializado.

## Casos de uso

- Diseño de sitios de unión a ligandos: dado un bolsillo con un ligando posicionado, el modelo genera secuencias compatibles con la interfaz química, útil en ingeniería de enzimas y diseño de biosensores.
- Rediseño de interfaz proteína-metal: para metaloproteínas o sitios de coordinación de iones, el contexto atómico de 25 átomos permite generar secuencias que acomoden la geometría de coordinación.
- Puntuación de variantes en silico: usando el pipeline de scoring con num_decoding_orders y semilla fija, se obtiene NLL por residuo para priorizar mutaciones antes de validación experimental.
- Diseño de proteínas de unión a ácidos nucleicos: el modelo incorpora átomos de ácidos nucleicos como contexto, adecuado para diseñar dominios de interacción con ADN o ARN.
- Filtrado en pipelines de diseño generativo: al ser un modelo de 2,6 M de parámetros, puede ejecutarse en CPU para puntuar miles de candidatos generados por otros modelos antes de pasar a docking o simulación.
- Diseño y empaquetado de cadenas laterales: combinado con el MPNN Packer de ofoldx, permite pasar de secuencia a estructura completa con coordenadas de side-chain para su uso en modelado downstream.
- Robustez frente a estructuras ruidosas: la variante noise020 está entrenada con perturbación de 0,20 Å, lo que la hace adecuada cuando los backbones provienen de modelos predictivos (p. ej., AlphaFold) con imprecisión moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB dado el tamaño de 2,632 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en CPU.
- Opciones de despliegue: librería ofoldx (pip install ofoldx); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/ligandmpnn-noise020 | 2,632 M | 25 átomos de contexto, 32 vecinos | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/ligandmpnn-noise005 | 2,632 M | 25 átomos de contexto, 32 vecinos | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/ligandmpnn-noise010 | 2,632 M | 25 átomos de contexto, 32 vecinos | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/ligandmpnn-noise030 | 2,632 M | 25 átomos de contexto, 32 vecinos | AGPL-3.0 | Hugging Face (ofoldx) |
| LigandMPNN oficial (dauparas) | no disponible | no disponible | no disponible | GitHub (dauparas/LigandMPNN) |

Las cuatro variantes de OFoldX comparten arquitectura y solo difieren en el nivel de ruido de coordenadas de entrenamiento (0,05, 0,10, 0,20 y 0,30 Å). La variante noise010 está también publicada como oteam/ligandmpnn. No se dispone de datos de rendimiento comparativo entre variantes en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: el equipo que publicó el modelo original no escribió esta model card; los pesos y la implementación los distribuye OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el código fuente derivado. Verificar compatibilidad antes de integrar en productos propietarios.
- Dependencia de la librería ofoldx: los pesos no son utilizables sin dicha librería, lo que limita la portabilidad frente a implementaciones estándar.
- Riesgo de sobreajuste al PDB: entrenado con estructuras hasta diciembre de 2022 y agrupadas al 30 % de identidad; puede tener sesgos hacia motivos estructurales sobrerrepresentados.
- Robustez limitada por el ruido de entrenamiento: esta variante asume perturbaciones de 0,20 Å; backbones con mayor imprecisión pueden degradar la calidad del diseño.
- Sin datos de benchmarks publicados en esta ficha: no es posible comparar cuantitativamente su rendimiento con otras variantes o con el modelo original.
- Modelo biológico sin capacidades lingüísticas ni de agente; no aplica tool calling ni razonamiento multi-paso.
- Descargas muy bajas (9) y sin likes: comunidad reducida, menor probabilidad de validación independiente y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/ligandmpnn-noise020
- Variante noise005: https://huggingface.co/oteam/ligandmpnn-noise005
- Variante noise010: https://huggingface.co/oteam/ligandmpnn-noise010
- Variante noise030: https://huggingface.co/oteam/ligandmpnn-noise030
- Repositorio oficial LigandMPNN: https://github.com/dauparas/LigandMPNN
- Paper: https://doi.org/10.1038/s41592-025-02626-1
- Código OFoldX (ligandmpnn): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/ligandmpnn
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
- Guía de pipelines OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/pipelines/README.md
- Documentación ofoldx: https://ofoldx.valtech.ai/
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- Issues OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- PDB: https://www.rcsb.org/
