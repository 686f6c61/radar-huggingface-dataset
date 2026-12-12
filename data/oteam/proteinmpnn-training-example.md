# oteam/proteinmpnn-training-example

## Resumen

ProteinMPNN es un modelo de diseño de secuencias de proteínas condicionado a una estructura tridimensional fija (inverse folding). Dado un esqueleto proteico (backbone), el modelo genera secuencias de aminoácidos que probablemente adopten esa conformación. La implementación original procede del trabajo de Justas Dauparas et al. (Science, 2022) en el laboratorio de David Baker; la versión aquí descrita es una reimplementación no oficial publicada por el equipo OFoldX bajo el identificador `oteam/proteinmpnn-training-example`.

Este checkpoint concreto es el resultado del ejemplo oficial de entrenamiento de la librería `ofoldx`, no un modelo de producción afinado. Con 1.673.592 parámetros (1,674 M), es un modelo muy compacto: una red de paso de mensajes (message-passing neural network) con codificador y decodificador de 3 bloques cada uno, tamaño oculto de 128 y 48 vecinos por grafo espacial. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en tokens.

Su relevancia radica en que forma parte de una familia completa de variantes (modelo de backbone completo, modelo para proteínas solubles y modelo solo-CA, cada uno con distintos niveles de ruido de coordenadas en entrenamiento) distribuidas por el mismo equipo. Este checkpoint sirve como referencia reproducible del pipeline de entrenamiento y como punto de partida para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing) autorregresiva sobre grafo espacial de residuos |
| Parametros totales | 1.673.592 (1,674 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; condicionada al numero de residuos del backbone de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other (diseño y puntuacion de secuencias de proteinas) |
| Tarea | Inverse folding / protein sequence design |
| Atomos de backbone | N, CA, C, O (variante estandar) |
| Tamano oculto | 128 |
| Bloques codificador / decodificador | 3 / 3 |
| Vecinos por grafo | 48 |
| Descargas | 10 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo representa cada residuo como un nodo de un grafo de vecinos espaciales mas cercanos. La geometria del backbone se codifica mediante bloques de paso de mensajes (encoder) y la secuencia se decodifica de forma autorregresiva en un orden causal muestreado, lo que permite generar secuencias condicionadas a la estructura fija. El diseño admite posiciones fijas, identidades ligadas, restricciones de aminoacido por posicion y perfiles de secuencia.

Segun la model card, la variante estandar usa los atomos N, CA, C y O del backbone, con 3 bloques de encoder y 3 de decoder, tamano oculto 128 y 48 vecinos. La familia incluye variantes con ruido de coordenadas de entrenamiento de 0,02, 0,10, 0,20 y 0,30 A, un modelo especifico para proteinas solubles y un modelo solo-CA (1,642 M parametros). Este checkpoint concreto corresponde al ejemplo oficial de entrenamiento de la libreria `ofoldx`. El numero de tokens de entrenamiento, la composicion exacta del dataset y si hubo etapas de RLHF o DPO no se detallan en la informacion disponible.

## Capacidades

- Diseño de secuencias de proteinas condicionado a un backbone fijo (inverse folding).
- Puntuacion de secuencias: calculo de log-verosimilitud negativa (NLL) global y por residuo en nats por residuo.
- Generacion con orden de decodificacion muestreado (parametro `num_decoding_orders` y `seed`).
- Soporte de posiciones fijas, identidades ligadas, restricciones de aminoacido por posicion y perfiles de secuencia.
- Integracion con un pipeline de diseño y empaquetado (`ProteinMpnnDesignAndPackPipeline`) para generar coordenadas de cadenas laterales tras el diseño.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Rediseño de secuencias sobre estructuras resueltas experimentalmente: dado un fichero CIF de backbone, el pipeline `design` genera candidatos de secuencia que estabilizan la conformacion observada, util para ingenieria de proteinas.
- Puntuacion de variantes: usar el pipeline `score` para calcular NLL por residuo y detectar posiciones problematicas en un diseño o en una estructura modelo.
- Generacion de bibliotecas de candidatos para cribado: producir multiples secuencias por backbone con distintas semillas y ordenes de decodificacion para aumentar la diversidad.
- Diseño con restricciones: fijar residuos de sitio activo o motivos funcionales y permitir que el modelo diseñe el resto de la secuencia.
- Flujo diseño-empaquetado: encadenar el diseño de secuencia con el MPNN Packer para obtener coordenadas de cadenas laterales y evaluar la compatibilidad esterica.
- Reproduccion de experimentos: usar este checkpoint de ejemplo de entrenamiento como referencia para validar pipelines propios o comparar contra las variantes afinadas de la familia.
- Filtrado previo en pipelines de protein design: descartar candidatos con NLL alto antes de pasar a validacion experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,674 M parametros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en precision completa, del orden de decenas de MB en fp16).
- GPU recomendadas: cualquier GPU moderna es suficiente; el cuello de botella sera el tamano del grafo de residuos y el numero de ordenes de decodificacion, no la memoria del modelo.
- Cabe en GPU consumer: si, incluidas GTX/RTX de gama baja.
- Opciones de despliegue: libreria `ofoldx` (instalable via `pip install ofoldx`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/proteinmpnn-training-example | 1,674 M | N, CA, C, O | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn | 1,674 M | N, CA, C, O | AGPL-3.0 | Hugging Face (oteam) |
| oteam/solublempnn | 1,674 M | N, CA, C, O | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn-ca-only | 1,642 M | CA | AGPL-3.0 | Hugging Face (oteam) |

Las variantes de la familia comparten arquitectura y tamano; difieren en el conjunto de entrenamiento (proteinas solubles), los atomos de backbone (solo-CA) y el nivel de ruido de coordenadas. La implementacion oficial de referencia es `dauparas/ProteinMPNN` en GitHub. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que no fue escrita por los autores originales de ProteinMPNN.
- Es un checkpoint de ejemplo de entrenamiento, no un modelo afinado para produccion; su calidad puede ser inferior a la de las variantes publicadas de la familia.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y su uso en servicios en red; revisar antes de uso comercial.
- No es un modelo de lenguaje: no admite prompts en texto, tool calling ni razonamiento conversacional.
- Riesgo de secuencias no funcionales o inestables: el modelo optimiza compatibilidad con el backbone, no plegamiento ni funcion in vivo.
- Dependencia de la calidad del backbone de entrada: estructuras ruidosas o modelos predictivos pueden degradar los diseños.
- Sin datos publicados de benchmarks, sesgos ni evaluacion de alucinacion en la informacion disponible.
- Fecha de creacion del repositorio (2026-12-11) y bajo numero de descargas (10): ecosistema y validacion limitados.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/proteinmpnn-training-example
- Variante estandar: https://huggingface.co/oteam/proteinmpnn
- Variante soluble: https://huggingface.co/oteam/solublempnn
- Variante solo-CA: https://huggingface.co/oteam/proteinmpnn-ca-only
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial: https://github.com/dauparas/ProteinMPNN
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Documentacion de la libreria: https://ofoldx.valtech.ai/
- Guia del MPNN Packer: https://github.com/OTeam-AI4S/OFoldX/blob/main/ofoldx/models/mpnn_packer/README.md
