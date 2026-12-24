# UTN-AIR/DUET-DINO

## Resumen

DUET-DINO (Dual-View Encoder Transformer con DINO) es un checkpoint de predictor para modelado del mundo latente aplicado a manipulacion robotica, desarrollado por UTN-AIR. El modelo aprende a predecir representaciones futuras acopladas de dos vistas simultaneas (lateral y de muneca) condicionadas por acciones, lo que permite planificacion en espacio latente sin necesidad de renderizar observaciones futuras en pixeles.

El repositorio incluye dos checkpoints: el predictor principal `duet_dino.pt`, que requiere el encoder DINOv3 ViT-H+/16 LVD-1689M de forma separada, y el baseline `duet_vjepa.pt`, que usa V-JEPA 2 ViT-g. No son politicas autonommas: la inferencia exige el encoder preentrenado correspondiente, el codigo del proyecto y un cliente de evaluacion o robot compatible.

Es relevante ahora porque propone un enfoque de world model cross-view para planificacion latente en manipulacion, una linea de investigacion activa en robotica aprendida, con paper asociado (arXiv:2609.10506), pagina de proyecto y codigo publico. El tamano del repositorio es de 15,6 GB y el modelo no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor transformer con encoders de vista lateral y de muneca en espacio latente (DINOv3 ViT-H+/16 o V-JEPA 2 ViT-g) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, no de lenguaje) |
| Licencia | Other (el codigo del proyecto incluye componentes con licencias distintas; los encoders DINOv3 y V-JEPA 2 tienen sus propios terminos) |
| Formato de pesos | Checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

DUET-DINO codifica observaciones de vista lateral y de muneca en espacio latente mediante encoders visuales preentrenados (DINOv3 ViT-H+/16 LVD-1689M en el modelo principal; V-JEPA 2 ViT-g en el baseline). Sobre esas representaciones, un predictor condicionado por acciones y con condicionamiento cruzado entre vistas aprende a predecir representaciones futuras de ambas vistas de forma fuertemente acoplada, lo que habilita planificacion en el espacio latente.

El repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible en la model card. La innovacion tecnica destacable es el modelado simultaneo cross-view: en lugar de predecir una unica vista o renderizar pixeles, el predictor genera representaciones latentes futuras coherentes entre vista lateral y de muneca, condicionadas por la accion, para su uso en planificacion latente durante manipulacion robotica.

## Capacidades

- Prediccion de representaciones latentes futuras para vistas lateral y de muneca condicionadas por acciones.
- Planificacion en espacio latente para manipulacion robotica.
- Condicionamiento cruzado entre vistas (cross-view conditioning) para mantener coherencia entre observaciones.
- Integracion con encoders visuales preentrenados DINOv3 ViT-H+/16 y V-JEPA 2 ViT-g.
- Servidor de inferencia incluido (`inference.serve_policy`) para despliegue como politica.
- No es un modelo de lenguaje: no se documentan capacidades de generacion de texto, codigo, tool calling, agentes ni multilingue.

## Casos de uso

- Planificacion latente en manipulacion robotica: el predictor genera representaciones futuras de ambas vistas condicionadas por acciones, permitiendo evaluar secuencias de acciones sin renderizar observaciones en pixeles y reducir coste computacional en bucle de planificacion.
- Manipulacion con vista de muneca: el acoplamiento cross-view permite predecir la vista de muneca a partir de la lateral y viceversa, util en tareas donde la camara de muneca se ocluye o tiene campo de vision limitado.
- Investigacion en world models: como referencia reproducible (con baseline DUET-VJEPA) para comparar arquitecturas de modelado del mundo latente en robotica.
- Evaluacion de politicas en simulacion: el servidor `serve_policy` expone el modelo como endpoint HTTP para conectar con clientes de evaluacion compatibles.
- Generacion de datos latentes para entrenamiento: las predicciones futuras pueden usarse como representaciones auxiliares en pipelines de aprendizaje por refuerzo o imitation learning.
- Benchmarking de encoders visuales: permite comparar DINOv3 ViT-H+/16 frente a V-JEPA 2 ViT-g en la misma tarea de prediccion latente cross-view.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 15,6 GB e incluye dos checkpoints, por lo que se requiere ademas espacio para el encoder DINOv3 ViT-H+/16 o V-JEPA 2 ViT-g descargado aparte.
- GPU recomendadas: no disponible. Por el tamano de los encoders (ViT-H+/16 y ViT-g), se espera necesitar GPU de gama alta con memoria suficiente, pero no se documenta una recomendacion concreta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio del proyecto (`python -m inference.serve_policy --cfg-file ... --host ... --port ...`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DUET-DINO (`duet_dino.pt`) | No disponible | No disponible | No disponible | Other | Hugging Face (UTN-AIR/DUET-DINO) |
| DUET-VJEPA baseline (`duet_vjepa.pt`) | No disponible | No disponible | No disponible | Other | Hugging Face (mismo repositorio) |

No se dispone de datos comparativos frente a otros world models de robotica en la informacion proporcionada.

## Limitaciones y advertencias

- No es una politica autonomma: requiere el encoder preentrenado correspondiente, el codigo del proyecto y un cliente de robot o evaluacion compatible.
- Los encoders DINOv3 y V-JEPA 2 se obtienen por separado y estan sujetos a sus propios terminos de licencia; hay que aceptar la licencia de DINOv3 antes de descargarlo.
- La licencia del proyecto es "other" y el codigo incluye componentes con licencias distintas; es necesario revisar el fichero LICENSE del repositorio antes de uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no es linguistico; su aplicacion se limita a robotica y modelado del mundo.
- El repositorio tiene 0 descargas registradas, lo que indica un uso muy limitado y poca validacion comunitaria hasta la fecha.
- No se documentan requisitos de hardware ni latencias, lo que dificulta estimar el coste de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/UTN-AIR/DUET-DINO
- Pagina del proyecto: https://utn-air.github.io/DUET-DINO/
- Paper DUET-DINO: https://arxiv.org/abs/2609.10506
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Paper V-JEPA 2: https://arxiv.org/abs/2506.09985
- Codigo: https://github.com/nisarganc/DUET-DINO
- Licencia del codigo: https://github.com/nisarganc/DUET-DINO/blob/main/LICENSE
- Descargas DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-downloads/
- Encoder V-JEPA 2 ViT-g: https://dl.fbaipublicfiles.com/vjepa2/vitg.pt
