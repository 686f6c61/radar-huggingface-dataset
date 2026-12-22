# tripleTung/MCwiz

## Resumen

MCwiz es un detector neuronal en dos etapas desarrollado por tripleTung que separa bloques colocados por jugadores de terreno natural y estructuras generadas por el juego en chunks del Overworld de Minecraft. A diferencia de enfoques basados en comparar el mundo con una referencia limpia o con la semilla, MCwiz realiza la inferencia sin necesidad de semilla ni de mundo de referencia, lo que lo hace apto para servidores en produccion donde solo se dispone del estado actual del mundo.

La arquitectura combina una U-Net 2D en proyeccion cenital (BEV) que propone columnas candidatas a contener ediciones, seguida de una U-Net 3D de vóxeles que clasifica cada bloque no aereo en tres clases: natural, generado o jugador. Se distribuye como checkpoints PyTorch y un bundle ONNX listo para produccion, con licencia MIT.

Su relevancia practica radica en el coste computacional: la etapa 1 filtra la mayor parte del mundo y la etapa 2 solo procesa tiles candidatos, permitiendo escanear regiones Anvil completas en CPU. En la evaluacion publicada sobre Hermitcraft 10 detecto 4.961 objetos en 11,2 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: U-Net 2D BEV (etapa 1) + U-Net 3D de vóxeles (etapa 2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de lenguaje); ventanas de 64x64x64 con margen de contexto de 8 vóxeles en la etapa 2 |
| Tipos de cuantizacion | no disponible; exportacion a ONNX para inferencia en Java |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |

## Arquitectura y entrenamiento

MCwiz emplea un pipeline en cascada. La etapa 1, denominada `bev_pairs_v7_ruins_hnw4`, es una U-Net 2D que opera sobre 91 canales de vista cenital (resumenes de materiales y formas de superficie y subsuperficie, gradientes de altura y perfiles verticales) en seis ventanas solapadas de 64x64x64 de altura, y propone columnas X/Z candidatas con umbral 0,2 y puerta de solapamiento 0,1. La etapa 2, `voxel_v6`, es una U-Net 3D que solo se ejecuta sobre tiles candidatos de 64x64x64 (mas tiles sembrados por bloques exclusivos de jugador o desbordamiento de vecinos); recibe un tensor de tipos de bloque de 80x80x80 (nucleo de 64³ mas margen de contexto de 8 vóxeles) y clasifica cada vóxel no aereo como natural, generado o jugador.

El entrenamiento se basa en supervision debil automatizada derivada de diferencias entre mundos con semilla limpia y mundos jugados (PepeLand 9), complementada con negativos duros de estructuras generadas procedentes de mundos no jugados. No se especifica en la informacion disponible el numero de tokens ni de vóxeles de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Segmentacion 3D de vóxeles en chunks del Overworld de Minecraft (rango Y -64..320).
- Clasificacion de bloques no aereos en tres clases: natural, generado y jugador.
- Deteccion de estructuras construidas por jugadores sin requerir semilla del mundo ni mundo de referencia.
- Propuesta de regiones candidatas mediante un pase 2D rapido en vista cenital.
- Inferencia en CPU gracias al filtrado en cascada de la etapa 1.
- Exportacion ONNX con paridad numerica frente a PyTorch (caracteristicas dentro de 6e-8, probabilidades de etapa 1 dentro de 2e-6).
- Integracion con plugin de Paper y visor de Fabric a traves del bundle ONNX.
- No soporta tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Moderacion de servidores de Minecraft: el plugin de Paper embebe el bundle ONNX y puede escanear regiones periodicamente para localizar construcciones no autorizadas o griefing, sin depender de la semilla ni de copias limpias del mundo.
- Auditoria de mundos multijugador: `mcwiz-data build-index` permite indexar regiones Anvil completas en CPU y generar un inventario de objetos construidos por jugadores, util para administracion de comunidades grandes.
- Deteccion de griefing y rollback asistido: al clasificar voxeles como jugador frente a natural o generado, se pueden aislar las zonas modificadas y priorizar restauraciones o revisiones manuales.
- Analisis de redstone: la evaluacion reporta un 99,0 % de cobertura de componentes de redstone en Hermitcraft 10, lo que permite inventariar circuitos y maquinas construidas por jugadores.
- Investigacion sobre vision 3D y segmentacion de vóxeles: el modelo sirve como caso de estudio de pipeline en cascada 2D-3D con supervision debil y exportacion ONNX verificada numericamente.
- Visor interactivo en Fabric: el visor del repositorio permite inspeccionar sobre el mundo las detecciones del modelo, util para validar resultados antes de actuar sobre ellos.
- Generacion de datasets etiquetados: las salidas del modelo pueden usarse para etiquetar automaticamente mundos nuevos y ampliar corpus de entrenamiento o evaluacion.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| PepeLand 9, 9 tiles retenidos (4.369 tiles, 727,4 M de voxeles) | Precision de voxeles de jugador: 94,2 %; recall: 92,5 %; IoU: 87,5 % |
| Estructuras generadas intactas (586 tiles retenidos, 14 tipos) | Recall como `generated`: 99,7 %; solo 0,085 % de voxeles de estructura mal clasificados como `player` |
| Mundo no visto, Hermitcraft 10 (222 regiones Overworld, vanilla 1.21.8) | 4.961 objetos (6,20 M de voxeles) en 11,2 min; cobertura del 99,6 % de tipos de bloque no naturales y del 99,0 % de componentes de redstone |
| Paridad ONNX en Java frente a PyTorch (PepeLand `r.4.0`) | Caracteristicas dentro de 6e-8; probabilidades de etapa 1 dentro de 2e-6; 3 de 57.167 voxeles difieren; 33 objetos identicos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse en CPU, segun la model card.
- Cabe en GPU de consumo: no disponible (no se especifican requisitos de VRAM).
- Opciones de despliegue: plugin de Paper (`mcwiz-plugin`) con bundle ONNX embebido o apuntando `scan.bundle-dir` a `onnx_bundle/`; herramienta `mcwiz-data` para indexado offline y exportacion de bundle; inferencia PyTorch con los checkpoints `.pt`.
- Latencia y throughput: en Hermitcraft 10, 222 regiones Overworld procesadas en 11,2 minutos (aproximadamente 3 segundos por region) en el entorno de evaluacion reportado.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables publicados para deteccion de estructuras construidas por jugadores en Minecraft. Como referencia de categoria, la alternativa habitual es la comparacion directa de chunks contra un mundo limpio o el uso de la semilla del mundo, enfoques que no son modelos neuronales y que requieren acceso a datos que MCwiz evita.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCwiz | no disponible | ventanas 64x64x64 (margen 8) | ver tabla de benchmarks | MIT | Hugging Face + GitHub |
| Comparacion contra mundo limpio | no aplica | no aplica | no disponible | no aplica | requiere mundo de referencia |
| Uso de semilla del mundo | no aplica | no aplica | no disponible | no aplica | requiere semilla |

## Limitaciones y advertencias

- Solo Overworld (Y -64..320); Nether y End no estan soportados.
- Falsos negativos en casos limite: portales del Nether aislados, construcciones hechas casi exclusivamente con el estilo de estructuras generadas intactas y alfombras de sculk en superficie pueden confundirse con terreno generado o natural.
- El entrenamiento usa supervision debil automatizada a partir de diferencias entre mundos con semilla limpia y mundos jugados, por lo que la calidad depende de la fidelidad de esas etiquetas.
- No se han publicado datos sobre sesgos, comportamiento en versiones de Minecraft distintas de las evaluadas (vanilla 1.21.8 en Hermitcraft 10) ni robustez frente a mods que alteren la generacion del mundo.
- Licencia MIT: permite uso comercial y modificacion, pero no se especifican garantias ni condiciones adicionales en la informacion disponible.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling ni capacidades multilingues.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/tripleTung/MCwiz
- Repositorio de codigo, plugin de Paper y visor de Fabric: https://github.com/HTOP-100/MCwiz
