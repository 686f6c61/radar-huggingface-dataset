# stomlvforever/R2G_models

## Resumen

R2G es una familia de modelos de grafos neuronales (GNN) preentrenados para el diseno fisico de circuitos integrados (VLSI), desarrollada por MemLab en la Nanjing University of Science and Technology (NJUST). No es un modelo de lenguaje: se trata de un conjunto de checkpoints PyTorch / PyTorch Geometric que operan sobre grafos de circuito heterogeneos (`HeteroData`) para predecir metricas de calidad de diseno (PPA: power, performance, area) y propiedades a nivel de entidad (celdas y nets) directamente desde representaciones de diseno.

El modelo resuelve un problema concreto de EDA (Electronic Design Automation): estimar de forma rapida y precisa metricas como wirelength total, area total, potencia total, WNS, TNS, porcentaje de GCELL, violaciones DRC y congestion, sin necesidad de ejecutar flujos completos de sintesis y place-and-route. Para ello emplea una arquitectura multi-vista (multi-view) que combina distintas representaciones graficas del diseno (vistas B, C, D, E, F) con arquitecturas GNN heterogeneas (HGT, RGCN, GINE, GAT) y acondicionamiento FiLM sobre un espacio de configuracion fisica de 10 dimensiones normalizado en [0, 1]^10.

Su relevancia radica en que forma parte de un benchmark publicado en CVPR 2026 (R2G: A Multi-View Circuit Graph Benchmark Suite from RTL to GDSII) que cubre el flujo completo desde RTL hasta GDSII, con codigo, dataset y checkpoints liberados bajo licencia MIT. El repositorio tiene un tamano de 0,0 GB reportado y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN multi-vista sobre grafos heterogeneos (HGT, RGCN, GINE, GAT) con acondicionamiento FiLM y bloques residuales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de grafos, no secuencial) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` en PyTorch, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch / PyTorch Geometric `HeteroData`) |
| Libreria | PyTorch / PyTorch Geometric |
| Pipeline | graph-ml |
| Entrada | Grafo de circuito heterogeneo por vista (`view_B.pt` a `view_F.pt`) + vector de configuracion fisica 10D normalizado en [0, 1]^10 |
| Salida | Metricas a nivel de grafo (wirelength, area, power, WNS, TNS, GCELL %, DRC) y a nivel de entidad (cell power, net routed WL, congestion) |

## Arquitectura y entrenamiento

La familia R2G agrupa varias arquitecturas GNN definidas en el repositorio: `gnn_12_unified.py` (GNN multi-vista unificado y variante +GT), `decoupled_physics_gnn.py` (GNN multi-vista con topologia y fisica desacopladas) y `postgp_dual_graph_gnn.py` (GNN de grafo dual para congestion). Cada checkpoint combina una vista concreta del diseno (vistas B, C, D, E y F) con una arquitectura GNN especifica (HGT, RGCN, GINE o GAT), segun la tarea objetivo. La condicion de configuracion fisica se inyecta mediante bloques FiLM (`film_blocks.py`) sobre un espacio de 10 dimensiones normalizado segun `config_space_10d.yaml`, gestionado por `config_sampler.py`.

El entrenamiento se realizo sobre el dataset R2G (`stomlvforever/R2G_datasets`), un benchmark multi-vista de grafos de circuito que cubre el flujo RTL a GDSII. No se dispone en la informacion proporcionada del numero de tokens, composicion del dataset, ni de si se aplicaron tecnicas de RLHF/DPO (no aplicables a un modelo GNN). Tampoco se detallan innovaciones como decodificacion especulativa o attention linear, por no ser relevantes en este tipo de arquitectura. La innovacion principal es el propio diseno multi-vista con acondicionamiento FiLM sobre configuracion fisica y la separacion topologia-fisica en la variante desacoplada.

## Capacidades

- Prediccion de metricas a nivel de grafo: total wirelength, total area, total power, WNS, TNS, porcentaje de GCELL y violaciones DRC.
- Prediccion de metricas a nivel de entidad: potencia por celda (`cell_power`), longitud de cable ruteado por net (`net_routed_wl`) y congestion.
- Acondicionamiento sobre configuracion fisica de 10 dimensiones normalizada en [0, 1]^10, lo que permite evaluar el efecto de cambios de configuracion sin reentrenar.
- Operacion sobre grafos heterogeneos (`HeteroData`) con multiples vistas del mismo diseno (vistas B, C, D, E, F).
- Inferencia en CPU o GPU mediante `load_model.py`, con carga directa de checkpoints `.pt`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por no ser un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Estimacion rapida de PPA en exploracion de diseno: dado un grafo de circuito y una configuracion fisica candidata, el checkpoint `total_area/viewF_rgcn.pt` o `total_wirelength/viewC_hgt.pt` predice area o wirelength sin ejecutar place-and-route, acelerando la busqueda en el espacio de configuracion 10D.
- Optimizacion de configuracion fisica: usando el vector de configuracion normalizado en [0, 1]^10 como entrada, se pueden barrer configuraciones y seleccionar aquellas que minimicen area, potencia o violaciones DRC antes de lanzar el flujo real.
- Deteccion temprana de problemas de timing: los checkpoints `wns/viewD_gine.pt`, `wns/viewE_gine.pt` y `tns/viewC_hgt.pt` permiten identificar disenos con slack negativo antes de la etapa de signoff.
- Prediccion de congestion en rutado: `postgp_dual_graph_gnn.py` y el checkpoint `entity/congestion/viewC_gat.pt` estiman congestion a nivel de entidad, util para ajustar placement y evitar cuellos de botella en el rutado.
- Analisis de consumo por celda: `entity/cell_power/viewF_hgt.pt` permite localizar celdas con alta contribucion al consumo total, orientando tecnicas de optimizacion como clock gating o redimensionado.
- Verificacion de reglas de diseno (DRC): el checkpoint `drc/viewD_gat.pt` predice el numero de violaciones DRC, util como filtro previo a la ejecucion del DRC fisico completo.
- Integracion en pipelines de investigacion en AI-for-EDA: el codigo y los checkpoints permiten reproducir los resultados del benchmark CVPR 2026 y comparar nuevas arquitecturas GNN frente a las lineas base publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper CVPR 2026 (R2G: A Multi-View Circuit Graph Benchmark Suite from RTL to GDSII) como fuente de resultados, pero los numeros concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio se reporta como 0,0 GB y no se especifica el numero de parametros de cada checkpoint.
- GPU recomendadas: no disponible. Al ser modelos GNN de grafos de circuito, el consumo depende del tamano del grafo de entrada (numero de celdas y nets) mas que del checkpoint.
- Cabe en consumer GPU: probablemente si, dado que los checkpoints son GNN ligeros y el ejemplo de la model card ejecuta inferencia en CPU (`device="cpu"`), pero no se confirma con datos de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch y PyTorch Geometric mediante `load_model.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos GNN).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (GNN multi-vista para EDA) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplicable en el sentido de LLM, pero las predicciones GNN pueden ser inexactas fuera de la distribucion de disenos del dataset R2G.
- Limitaciones de contexto o idioma: no aplicable (modelo de grafos). La entrada debe seguir el formato `HeteroData` de las vistas B-F y el vector de configuracion 10D normalizado en [0, 1]^10.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; sin restricciones adicionales conocidas.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo recien publicado y sin validacion externa. La model card indica que el repositorio contiene solo arquitecturas y checkpoints, no el pipeline completo de extraccion de grafos desde disenos RTL/GDSII. Los checkpoints estan atados a vistas concretas (B, C, D, E o F) y arquitecturas especificas (HGT, RGCN, GINE, GAT), por lo que no son intercambiables. El ejemplo de inferencia usa `weights_only=False` en `torch.load`, lo que implica riesgos de seguridad al cargar ficheros no confiables. Se recomienda verificar `SHA256SUMS.txt` antes de usar los checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stomlvforever/R2G_models
- Dataset en Hugging Face: https://huggingface.co/datasets/stomlvforever/R2G_datasets
- Repositorio de codigo: https://github.com/ShenShan123/R2G
- Pagina del proyecto: https://memlab.njust.edu.cn/project-r2g.html
- Paper (IEEE Xplore): https://ieeexplore.ieee.org/document/11787046/
- DOI: https://doi.org/10.1109/CVPR54509.2026.01757
- arXiv: https://arxiv.org/abs/2604.08810
