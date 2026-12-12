# oteam/proteinmpnn-ca-only-noise010

## Resumen

ProteinMPNN es un modelo de diseño inverso de secuencias proteicas condicionado a una estructura de esqueleto fija (inverse folding). Dado un backbone proteico, predice la secuencia de aminoácidos que mejor se pliega en esa conformación. El modelo original fue desarrollado por Justas Dauparas y colaboradores en el laboratorio de David Baker (Universidad de Washington) y publicado en *Science* en 2022. Esta ficha corresponde a la variante `proteinmpnn-ca-only-noise010`, una implementación no oficial distribuida por el equipo OFoldX dentro de su librería `ofoldx`.

Esta variante concreta se distingue por dos características: solo utiliza el átomo de carbono alfa (CA) de cada residuo como representación del backbone, en lugar de los cuatro átomos N, CA, C y O del modelo estándar, y fue entrenada con ruido de coordenadas de 0,10 Å para hacerla más robusta frente a imprecisiones estructurales. Con 1.641.720 parámetros reales (1,642 M), es un modelo extremadamente compacto que puede ejecutarse en CPU sin dificultad.

Su relevancia actual reside en el contexto del diseño computacional de proteínas: ProteinMPNN se ha convertido en una herramienta de referencia para generar secuencias que se pliegan en estructuras predichas por AlphaFold o RFdiffusion. La variante CA-only simplifica los requisitos de entrada, permitiendo trabajar con estructuras donde solo se dispone de coordenadas CA o donde el backbone completo está mal definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing neural network) autorregresiva sobre grafo de vecinos espaciales |
| Parametros totales | 1.641.720 (1,642 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del número de residuos y vecinos; 48 vecinos por residuo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Atomos de backbone | Solo CA |
| Tamano oculto | 128 |
| Bloques encoder | 3 |
| Bloques decoder | 3 |
| Vecinos por residuo | 48 |
| Ruido de entrenamiento | 0,10 Å |

## Arquitectura y entrenamiento

ProteinMPNN representa cada residuo como un nodo en un grafo de vecinos espaciales (k = 48 vecinos más cercanos). El encoder aplica tres bloques de message-passing que propagan información geométrica entre residuos vecinos, y el decoder genera la secuencia de aminoácidos de forma autorregresiva en un orden causal muestreado aleatoriamente. Esta decodificación en orden aleatorio es una de las innovaciones clave del modelo original: evita el sesgo direccional N-terminal a C-terminal y permite condicionar la generación a posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia.

La variante CA-only reduce la representación de entrada al átomo CA de cada residuo, lo que disminuye el número de parámetros respecto al modelo estándar (1,642 M frente a 1,674 M) y relaja los requisitos de entrada estructural. El entrenamiento con ruido de coordenadas de 0,10 Å busca mejorar la tolerancia a estructuras imperfectas, algo habitual cuando el backbone proviene de predicciones computacionales o de modelos experimentales de baja resolución. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que se trata de un modelo de proteínas y no de lenguaje.

## Capacidades

- Diseño inverso de secuencias proteicas: genera secuencias de aminoácidos compatibles con un backbone dado.
- Puntuación de secuencias: calcula la log-verosimilitud negativa (NLL) en nats por residuo para una secuencia sobre una estructura.
- Condicionamiento flexible: soporta posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia.
- Decodificación en orden causal muestreado, con control de semilla y número de órdenes de decodificación.
- Trabajo con estructuras de solo CA, útil cuando no se dispone del backbone completo.
- Integración con pipelines de diseño y empaquetado de cadenas laterales (MPNN Packer) dentro de la librería ofoldx.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo específico de biología estructural.

## Casos de uso

- Diseño de proteínas de novo: tras generar un backbone con RFdiffusion u otra herramienta de difusión estructural, ProteinMPNN CA-only asigna secuencias que se pliegan en esa conformación, con la ventaja de requerir solo coordenadas CA.
- Rediseño de secuencias sobre estructuras predichas por AlphaFold: la tolerancia al ruido de 0,10 Å permite trabajar con backbones computacionales imperfectos sin degradar excesivamente la calidad del diseño.
- Puntuación de variantes: calcular la NLL de secuencias candidatas sobre una estructura para priorizar mutaciones que mantengan la compatibilidad estructural.
- Ingeniería de proteínas con restricciones: fijar posiciones críticas del sitio activo o de un epítopo y dejar que el modelo diseñe el resto de la secuencia.
- Diseño de bibliotecas de secuencias: generar múltiples candidatos con distintas semillas de decodificación para cribados experimentales.
- Análisis de estabilidad estructural: comparar la NLL de secuencias silvestres frente a variantes para identificar regiones sensibles a mutaciones.
- Integración en pipelines de diseño y empaquetado: combinar el diseño de secuencia con MPNN Packer para obtener coordenadas de cadenas laterales completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 1,642 M de parámetros y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: librería `ofoldx` (pip install ofoldx); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; el coste computacional depende del número de residuos y de los órdenes de decodificación configurados.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn-ca-only-noise010 | 1,642 M | Solo CA | 0,10 Å | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn (estándar) | 1,674 M | N, CA, C, O | Sin ruido | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn-noise010 | 1,674 M | N, CA, C, O | 0,10 Å | AGPL-3.0 | Hugging Face (oteam) |
| oteam/solublempnn-noise010 | 1,674 M | N, CA, C, O | 0,10 Å | AGPL-3.0 | Hugging Face (oteam) |

La diferencia principal entre la variante CA-only y las de backbone completo es el número de átomos de entrada y el consiguiente ahorro en requisitos estructurales. Las variantes solublempnn están entrenadas específicamente para proteínas solubles.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de ProteinMPNN no escribió esta ficha ni validó esta implementación.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que integre el modelo; es necesario revisar su compatibilidad con el uso comercial previsto.
- Modelo biológico, no lingüístico: no procesa texto ni mantiene conversaciones; cualquier expectativa de uso como LLM es incorrecta.
- Dependencia de la calidad del backbone: aunque el ruido de 0,10 Å mejora la robustez, estructuras muy distorsionadas o con coordenadas CA mal definidas pueden producir secuencias no viables.
- Solo CA: al prescindir de N, C y O, se pierde información geométrica del backbone que el modelo estándar sí utiliza; puede afectar a la precisión en casos exigentes.
- Riesgo de secuencias no funcionales: el modelo optimiza compatibilidad estructural, no función biológica, estabilidad in vivo ni expresión.
- Sin datos de benchmarks publicados para esta variante concreta, por lo que no se puede comparar su rendimiento empírico con el modelo original.
- Idiomas: no aplica; no se debe evaluar con métricas lingüísticas.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/proteinmpnn-ca-only-noise010
- Modelo estándar: https://huggingface.co/oteam/proteinmpnn
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Código en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Documentación de OFoldX: https://ofoldx.valtech.ai/
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
