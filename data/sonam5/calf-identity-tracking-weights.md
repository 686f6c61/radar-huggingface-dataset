# Sonam5/Calf-Identity-Tracking-Weights

## Resumen

Calf Identity Tracking Weights es un paquete de dos modelos de vision por computador orientados al seguimiento e identificacion de terneros lactantes en explotaciones ganaderas. Lo publica Sonam5 (Haiyu Yang, con Miel Hostens como coautor en los articulos asociados) y resuelve un problema concreto: mantener la identidad de cada animal a lo largo de varios dias en grabaciones de camara fija, donde los individuos se cruzan, se tapan y desaparecen del plano. El paquete forma parte del proyecto Re-id-for-tracking, que sigue a cuatro terneros durante una semana y reasigna su identidad cada manana.

El primero de los componentes es un backbone TinyViT de 40,66 millones de parametros que sustituye al backbone de imagen de SAM 3 dentro de su tracker de video, destilado a partir de las caracteristicas del propio SAM 3. El segundo es un detector RF-DETR-Seg Small a 624 px, con una unica clase (`calf`), que localiza a los animales al inicio de cada jornada y vuelve a sembrar el tracker cuando se pierde una identidad. Ambos se entrenaron exclusivamente con los dias 18 y 19 de abril de 2024 de la camara FarmA_R1 del Calf Play Behavior Dataset.

La relevancia del paquete es doble. Por un lado, demuestra que es posible destilar un modelo fundacional de segmentacion como SAM 3 en un backbone ligero desplegable en el borde, manteniendo el pipeline de tracking completo. Por otro, publica pesos, mascaras y dataset con licencia y trazabilidad verificables, algo poco habitual en vision aplicada a ganaderia de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tracker: TinyViT (destilado de SAM 3) integrado en el tracker de video de SAM 3. Detector: RF-DETR-Seg Small |
| Parametros totales | Backbone del tracker: 40,66 M. Detector: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | SAM License (license_name: sam-license) |
| Formato de pesos | `.pt` (tracker) y `.pth` (detector), ambos pickle |

## Arquitectura y entrenamiento

El tracker es un estudiante TinyViT inicializado desde `timm/tiny_vit_21m_512.dist_in22k_ft_in1k` y destilado para reproducir las caracteristicas de imagen de SAM 3, de modo que pueda operar dentro del tracker de video de SAM 3 sin necesidad de cargar el backbone original de Meta. El resultado es un modelo de 40,66 M de parametros que sustituye a un componente mucho mas pesado y habilita el despliegue en el borde. El detector es un RF-DETR-Seg Small a resolucion de 624 px con una sola clase, entrenado sobre mascaras generadas por SAM 3; su funcion es inicializar el seguimiento al comienzo de cada dia y recuperar identidades perdidas. El pipeline completo mantiene detecciones por encima de 0,35 y aplica una limpieza posterior descrita en `detector/detector.json`.

El entrenamiento se realizo unicamente con los dias 18 y 19 de abril de 2024 de la camara FarmA_R1 del Calf Play Behavior Dataset, incluyendo imagenes diurnas y nocturnas. La semana de test, del 22 al 28 de abril, no se uso en ningun momento para entrenar. El video de entrenamiento esta publicado bajo CC0 1.0 y el dataset asociado tiene DOI 10.57967/hf/11689. No se detalla en la informacion disponible el numero de tokens, iteraciones, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelos).

## Capacidades

- Deteccion de instancias de la clase `calf` en imagenes de camara fija de establo.
- Segmentacion de instancias de terneros mediante RF-DETR-Seg.
- Seguimiento multiobjeto a lo largo de secuencias de video, apoyado en el tracker de SAM 3.
- Re-identificacion de individuos tras perdidas de seguimiento, re-sembrando el tracker con el detector.
- Extraccion de caracteristicas visuales destiladas de SAM 3 para matching entre frames.
- Funcionamiento en condiciones de iluminacion diurna y nocturna (entrenado con ambos regimenes).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Monitorizacion longitudinal de comportamiento animal: el pipeline permite seguir a cada ternero durante dias y asociar sus mascaras a series temporales de comportamiento, lo que habilita estudios de juego, actividad o interacciones sociales con identidad consistente.
- Re-identificacion diaria en granjas: al inicio de cada jornada el detector localiza a los animales y el tracker recupera sus identidades, evitando reetiquetar manualmente cada manana.
- Analisis de bienestar animal a escala: con un backbone de 40,66 M de parametros es viable desplegar el sistema en hardware de borde junto a la camara, reduciendo el ancho de banda necesario para enviar video a la nube.
- Investigacion en ganaderia de precision: los pesos publicados y las mascaras del dataset permiten reproducir experimentos y comparar metodos de tracking sobre una base comun.
- Deteccion de eventos anomalos: perdidas de seguimiento, cambios de comportamiento o ausencias prolongadas pueden dispararse como alertas a partir de las trayectorias generadas por el tracker.
- Base para transferencia a otras especies o recintos: el esquema detector + tracker destilado es reutilizable como plantilla para nuevos corrales, aunque requiere reentrenamiento y validacion propios.
- Generacion de datasets anotados: el detector puede preanotar nuevas grabaciones y acelerar la creacion de mascaras para futuros entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El backbone del tracker tiene 40,66 M de parametros y el detector es un RF-DETR-Seg Small, por lo que en conjunto el paquete es ligero (repo de 0,5 GB) y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no se especifican en la model card. Por tamano, una RTX 4090 o superior es suficiente; el diseno apunta a despliegue en el borde.
- Cabe en GPU de consumo: si, por el tamano del backbone y del detector, aunque no se publican cifras oficiales.
- Opciones de despliegue: PyTorch con la libreria `rfdetr==1.10.1` para el detector y el loader `bench_core` del repositorio FarmSAM para el tracker. El tracker requiere ademas los pesos oficiales de `facebook/sam3` bajo su gate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Calf Identity Tracking Weights | 40,66 M (tracker) + detector RF-DETR-Seg Small | Deteccion, segmentacion y tracking de terneros | no aplica | SAM License | Hugging Face, con gate para SAM 3 |
| SAM 3 (Meta) | no disponible | Segmentacion y tracking de video generalista | no aplica | SAM License | Hugging Face, con gate |
| RF-DETR-Seg Small | no disponible | Deteccion y segmentacion de objetos | no aplica | Apache-2.0 | Repositorio publico |
| TinyViT 21M (timm) | ~21 M (trunk base) | Clasificacion de imagenes | no aplica | Apache-2.0 (timm) | Hugging Face / timm |

La comparativa es aproximada: los modelos de referencia son generalistas y no estan especializados en ganaderia, mientras que este paquete esta ajustado a un unico corral, camara y cuatro animales concretos.

## Limitaciones y advertencias

- Entrenado con un solo corral, una sola camara (FarmA_R1) y cuatro terneros blancos y negros; la generalizacion a otros recintos, razas o condiciones de iluminacion no esta garantizada.
- La model card recomienda explicitamente validar en el propio corral antes de confiar en los resultados.
- No destinado al seguimiento de personas ni a tomar decisiones sobre animales individuales sin revision humana.
- Riesgo de perdida de identidad en oclusiones prolongadas o cruces; el detector solo re-siembra cuando el tracker falla.
- Los ficheros `.pt` y `.pth` son pickle: deben verificarse los SHA-256 de `CHECKSUMS.sha256` antes de cargarlos.
- La licencia SAM License impone restricciones de control de exportacion y obliga a citar SAM 3 en publicaciones (clausula 1.b.ii); quien redistribuya los pesos debe incluir `LICENSE_SAM.txt`.
- El detector no almacena la resolucion en el fichero: hay que pasar `resolution=624` al cargarlo o el resultado sera incorrecto.
- El tracker necesita los pesos oficiales de `facebook/sam3` bajo su gate, lo que anade una dependencia externa.
- No se publican cifras de latencia, throughput ni benchmarks cuantitativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sonam5/Calf-Identity-Tracking-Weights
- Repositorio del proyecto: https://github.com/Sonam525/Re-id-for-tracking
- Pagina del proyecto: https://sonam525.github.io/Re-id-for-tracking/
- Repositorio FarmSAM: https://github.com/Sonam525/FarmSAM
- Dataset de mascaras: https://huggingface.co/datasets/Sonam5/Calf-Identity-Tracking-Masks
- Dataset de comportamiento: https://huggingface.co/datasets/Sonam5/Calf-Play-Behavior-Dataset
- DOI del dataset: https://doi.org/10.57967/hf/11689
- Articulo del dataset: https://arxiv.org/abs/2611.21706
- Preprint de destilacion: https://arxiv.org/abs/2604.27128
- Pesos SAM 3 (Meta): https://huggingface.co/facebook/sam3
- Licencia SAM: https://huggingface.co/Sonam5/Calf-Identity-Tracking-Weights/blob/main/LICENSE_SAM.txt
- Modelos de cerdos relacionados: https://huggingface.co/Sonam5/FarmSAM
