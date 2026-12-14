# UTN-AIR/DUET-DINO

## Resumen

DUET-DINO es un modelo de mundo latente (world model) para manipulacion robotica desarrollado por UTN-AIR, presentado en el articulo "DUET-DINO: Simultaneous Cross-View World Modeling for Latent Planning in Robot Manipulation" (arXiv:2609.10506). El repositorio de Hugging Face no contiene un modelo generativo de lenguaje, sino los checkpoints de los predictores que, junto con codificadores visuales preentrenados externos, permiten predecir representaciones futuras en el espacio latente para planificacion en tareas de manipulacion.

El enfoque combina observaciones de dos vistas (lateral y de muneca), las codifica en un espacio latente y entrena predictores condicionados por accion y por la otra vista para anticipar representaciones futuras. El repositorio incluye dos variantes: el predictor DUET-DINO (que requiere el codificador DINOv3 ViT-H+/16 LVD-1689M) y el baseline DUET-VJEPA (que requiere V-JEPA 2 ViT-g). Es relevante porque propone un esquema de modelado del mundo cross-view para planificacion latente sin necesidad de reconstruir píxeles.

El tamano del repositorio es de 15,6 GB y el pipeline declarado es `robotics`. No se dispone de informacion sobre parametros, contexto, idiomas ni cuantizaciones, ya que no se trata de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de mundo latente condicionado por accion y por vista cruzada, sobre codificadores visuales ViT (DINOv3 ViT-H+/16 LVD-1689M o V-JEPA 2 ViT-g) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | other (codigo del proyecto con componentes bajo licencias distintas; los codificadores DINOv3 y V-JEPA 2 tienen sus propios terminos) |
| Formato de pesos | PyTorch (`.pt`: `duet_dino.pt`, `duet_vjepa.pt`) |

## Arquitectura y entrenamiento

DUET-DINO es un modelo de mundo latente para manipulacion robotica. Las observaciones de dos vistas (lateral y de muneca) se codifican en un espacio latente mediante codificadores visuales preentrenados; a partir de ahi, predictores condicionados por accion y por la vista cruzada aprenden a predecir representaciones futuras, que se emplean para planificacion latente. El repositorio contiene unicamente los checkpoints de los predictores, no los codificadores: la inferencia requiere descargar por separado DINOv3 ViT-H+/16 LVD-1689M (para `duet_dino.pt`) o V-JEPA 2 ViT-g (para `duet_vjepa.pt`), ademas del codigo del proyecto y un robot o cliente de evaluacion compatible.

No se ha proporcionado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa o atencion lineal. El baseline DUET-VJEPA se incluye como comparacion arquitectonica dentro del mismo esquema de modelado cross-view.

## Capacidades

- Prediccion de representaciones futuras en espacio latente a partir de observaciones de dos vistas (lateral y de muneca).
- Condicionamiento por accion para anticipar el efecto de comandos del robot.
- Condicionamiento cruzado entre vistas (side-view y wrist-view).
- Planificacion latente para tareas de manipulacion robotica (no genera texto ni imagenes).
- Integracion con codificadores visuales preentrenados DINOv3 y V-JEPA 2.
- Servidor de inferencia mediante `python -m inference.serve_policy` con ficheros de configuracion YAML (por ejemplo `duet_dino_angledtasks.yaml`).
- No se documentan capacidades de tool calling, agentes, razonamiento textual, vision generativa, audio ni multilingue.

## Casos de uso

- Planificacion de manipulacion en laboratorio: el predictor permite evaluar trayectorias candidatas en el espacio latente antes de ejecutarlas en el robot, reduciendo el numero de rollouts fisicos necesarios.
- Investigacion en world models latentes: sirve como implementacion de referencia para estudiar el modelado cross-view frente a baselines como DUET-VJEPA en el mismo entorno de evaluacion.
- Desarrollo de politicas por planificacion: combinado con el codigo del proyecto y un cliente de evaluacion, permite construir pipelines de planificacion latente sobre tareas de manipulacion con vistas laterales y de muneca.
- Benchmarking de codificadores visuales: al soportar DINOv3 ViT-H+/16 y V-JEPA 2 ViT-g, permite comparar el impacto del codificador en la calidad de las predicciones latentes.
- Prototipado de servidores de inferencia robotica: el script `serve_policy` expone el predictor como servicio HTTP (`--host 0.0.0.0 --port 8000`), util para integrarlo en un bucle de control remoto.
- Reproduccion de resultados academicos: los checkpoints publicados permiten reproducir los experimentos del articulo arXiv:2609.10506 con las configuraciones de inferencia incluidas en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 15,6 GB, pero incluye dos checkpoints de predictor; el consumo real depende ademas del codificador (DINOv3 ViT-H+/16 o V-JEPA 2 ViT-g), que se descarga por separado.
- GPU recomendadas: no disponible. Al tratarse de modelos ViT de gran tamano (ViT-H+/16 y ViT-g), se requiere una GPU con memoria suficiente para cargar el codificador y el predictor; no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: servidor propio del proyecto (`python -m inference.serve_policy --cfg-file ... --host ... --port ...`) y ejecucion directa con el codigo del repositorio GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Codificador requerido | Licencia | Disponibilidad |
|---|---|---|---|---|
| DUET-DINO | Predictor de mundo latente cross-view | DINOv3 ViT-H+/16 LVD-1689M | other (componentes con licencias distintas) | Hugging Face (UTN-AIR/DUET-DINO) |
| DUET-VJEPA | Baseline del mismo proyecto | V-JEPA 2 ViT-g | other (sujeto a terminos de V-JEPA 2) | Incluido en el mismo repositorio (`duet_vjepa.pt`) |
| Otros world models roboticos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los checkpoints no son politicas autonomos: requieren el codificador preentrenado correspondiente, el codigo del proyecto y un robot o cliente de evaluacion compatible.
- La licencia es "other" y el codigo del proyecto incluye componentes bajo licencias distintas; los codificadores DINOv3 y V-JEPA 2 estan sujetos a sus propios terminos, por lo que debe revisarse cada licencia antes de cualquier uso, incluido el comercial.
- No se proporcionan datos sobre sesgos, alucinacion, limites de contexto ni cobertura idiomatica; al no ser un modelo de lenguaje, estas categorias no aplican directamente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.
- No se publican benchmarks en la informacion disponible, por lo que el rendimiento real frente a alternativas no puede verificarse con los datos proporcionados.
- El uso previsto es de investigacion en modelado del mundo latente y manipulacion robotica; no se documenta su idoneidad para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/UTN-AIR/DUET-DINO
- Pagina del proyecto: https://utn-air.github.io/DUET-DINO/
- Articulo (arXiv:2609.10506): https://arxiv.org/abs/2609.10506
- Codigo e instrucciones de instalacion: https://github.com/nisarganc/DUET-DINO
- Licencia del proyecto: https://github.com/nisarganc/DUET-DINO/blob/main/LICENSE
- DINOv3 (arXiv:2508.10104): https://arxiv.org/abs/2508.10104
- Descarga de DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-downloads/
- V-JEPA 2 (arXiv:2506.09985): https://arxiv.org/abs/2506.09985
- Descarga de V-JEPA 2 ViT-g: https://dl.fbaipublicfiles.com/vjepa2/vitg.pt
