# saksornr/robot-artist-glimmer-composition

## Resumen

Robot Artist · Composition and brushwork es un adaptador LoRA de rango 32 publicado por el usuario saksornr sobre el modelo base meta-models/Muse-Glimmer-30B. No es un modelo de lenguaje generativo al uso: es un componente de un sistema de robot pictorico que combina un modelo multimodal (texto, imagen o ambos) con un decodificador de lienzo y una red de pincel que predice proporciones de pigmento, direccion, prioridad, alcance y anchura de trazo. El repositorio ocupa 0,7 GB e incluye pesos en safetensors, scripts de entrenamiento e inferencia, y artefactos de evaluacion.

El sistema resuelve el problema de convertir una instruccion textual o una imagen de referencia en una secuencia de trazos ejecutables por un brazo robotico simulado de seis articulaciones (UR5e), con cinematica inversa para obtener los angulos de articulacion. La version V5 del adaptador se entrena sobre el dataset saksornr/robot-artist-composition-v5 con 6.000 actualizaciones que combinan pares sinteticos, ejemplos de texto, imagenes y ediciones de imagen, y se evalua con presupuesto fijo de 7.056 trazos.

Su relevancia es acotada pero especifica: es un ejemplo reproducible de adaptacion de un modelo multimodal de 30.000 millones de parametros a una tarea de robotica creativa, con evaluacion cuantitativa mediante similitud CLIP y auditorias de pincel fino. No cuenta con validacion en robot fisico y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 32 sobre el modelo base multimodal meta-models/Muse-Glimmer-30B; actualiza 60 proyecciones en los bloques 40-51 del modelo base |
| Parametros totales | No disponible (el adaptador ocupa 0,7 GB; el modelo base tiene 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse-Glimmer-30B, un modelo multimodal que acepta texto, imagen o ambos. El pipeline completo incluye un adaptador LoRA, un decodificador aprendido que predice un lienzo de 512 pixeles, y una red de pincel que genera cinco proporciones de pigmento (rojo, amarillo, azul, blanco y negro), direccion, prioridad, alcance y anchura. Un UR5e simulado de seis articulaciones deposita las mezclas en el punto de contacto del pincel, y la cinematica inversa proporciona los angulos articulares. El sistema no tiene validacion con robot fisico y la cobertura y mezcla del oleo usan optica simplificada.

El entrenamiento V5 consta de 6.000 actualizaciones; cada una presenta un par sintetico emparejado, cuatro ejemplos de texto adicionales, una imagen y una edicion de imagen. Los primeros 40 bloques de Glimmer estan congelados y cacheados; solo se actualizan los bloques 40-51. El lienzo de 512 pixeles se entrena conjuntamente con alineacion de caption SigLIP, caracteristicas DINOv2, diferencias de layout emparejadas, energia de bordes y perdidas de edicion de imagen. Despues, el controlador de pincel se entrena durante 1.500 actualizaciones con cuatro muestras y tres pasadas de retroalimentacion; en modo texto se usa RL que recompensa la fidelidad con la que el pincel transfiere la composicion del propio modelo, mientras que los modos de imagen mantienen recompensas basadas en el objetivo. La seleccion de checkpoints se hace sobre 200 obras de museo de validacion y 48 ejemplos sinteticos, comparando perdidas respecto al paso cero y permitiendo un maximo del 8% de aumento en reconstruccion de museo para texto y del 3,5% por modo de imagen para el checkpoint conjunto.

## Capacidades

- Generacion de composiciones pictoricas a partir de texto, de imagen o de ambos (modo imagen + texto).
- Edicion de imagen guiada por texto, incluyendo cambios de color y espejado (entrenados explicitamente).
- Control de pincel con cinco proporciones de pigmento, direccion, prioridad, alcance y anchura de trazo.
- Planificacion de trazos en dos pasadas: ruta estandar de 7.056 trazos y segunda pasada opcional que selecciona 4.096 marcas de una rejilla de 168 x 168 con prioridad aprendida.
- Generacion de angulos articulares mediante cinematica inversa para un UR5e simulado de seis articulaciones.
- Inspeccion de resultados mediante replay.html, que permite visualizar cada articulacion.
- Capacidades multilingues: solo ingles.
- No dispone de tool calling, modo de razonamiento explicito ni soporte de audio.

## Casos de uso

- Pintura robotica simulada a partir de una descripcion textual: el modelo recibe un prompt como "A silver whale rises to the left through a midnight garden of coral and flowers" y produce una secuencia de 7.056 trazos con proporciones de pigmento y angulos articulares listos para ejecutar en el UR5e simulado.
- Reproduccion de una imagen de referencia: en modo imagen, el sistema copia una obra objetivo con un presupuesto fijo de trazos, evaluado con similitud CLIP-L/14 de 0,78416 en la version LoRA V5.
- Edicion cromatica de escenas existentes: con imagen y texto de edicion ("Shift the scene toward blue and cool turquoise"), el modelo recompone la obra manteniendo la estructura y desplazando la paleta.
- Investigacion en robotica creativa: el repositorio incluye scripts de entrenamiento en Slurm, evaluacion en tres modos y auditorias de pincel fino, lo que permite reproducir y comparar variantes del adaptador.
- Generacion de datos sinteticos de trazos para entrenar otros controladores de pincel: los planes guardados de 128 pixeles y las rejillas de 168 x 168 sirven como corpus supervisado.
- Evaluacion comparativa de adaptadores LoRA en modelos multimodales de 30B: el diseno experimental con control congelado (sin LoRA) y columnas emparejadas permite aislar el efecto del adaptador frente al modelo base.

## Benchmarks y rendimiento

La model card reporta una comparacion en tres modos con presupuesto fijo de 7.056 trazos y metrica CLIP-L/14 (coseno, mayor es mejor). En modo texto la comparacion es contra el prompt; en modos con imagen, contra la imagen objetivo.

| Modo | V4 selected | Frozen Glimmer | V5 LoRA | V5 selected |
|---|---:|---:|---:|---:|
| Texto | 0,21601 | 0,23213 | 0,23520 | 0,22612 |
| Imagen | 0,78538 | 0,77772 | 0,78416 | 0,78680 |
| Imagen + texto | 0,79064 | 0,78674 | 0,79045 | 0,78931 |

Las columnas Frozen Glimmer y V5 LoRA comparten el decodificador V5 y el pincel supervisado; solo cambia el adaptador de Glimmer. Las columnas "selected" usan el controlador de pincel seleccionado por validacion de cada version. La evaluacion principal cubre 1.000 obras en los tres modos. Un Glimmer sin adaptar puntua un subconjunto de simulacion de 12 obras. La model card advierte explicitamente que ninguna de estas metricas establece preferencia humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 30.000 millones de parametros, por lo que la inferencia en precision completa requiere del orden de 60 GB o mas; el adaptador LoRA ocupa 0,7 GB.
- GPU recomendadas: el script de entrenamiento en Slurm solicita una GPU de clase 80 GB (A100 80GB o H100), seis nucleos de CPU y 96 GiB de memoria de host.
- Cabe en GPU de consumo: no disponible; con un modelo base de 30B y decodificador de lienzo de 512 pixeles, una GPU consumer de 24 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: scripts propios de inferencia (training/general_paint.py) con Python 3.12 y el entorno Halo Hopper 1.3.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: al menos 200 GB libres para pesos base, caches generados, planes y checkpoints en el entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. La unica referencia interna es la version anterior del propio adaptador (V4) y el control congelado sin LoRA, cuyos resultados aparecen en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Robot Artist V5 (LoRA sobre Muse-Glimmer-30B) | Base 30B, adaptador 0,7 GB | No disponible | No disponible | Hugging Face |
| Robot Artist V4 | No disponible | No disponible | No disponible | Hugging Face (checkpoint paso cero) |
| Frozen Glimmer (sin adaptador) | 30B | No disponible | No disponible | No disponible como artefacto separado |

## Limitaciones y advertencias

- Sin validacion en robot fisico: todo el pipeline se evalua en simulacion con un UR5e y optica de oleo simplificada.
- Las ediciones arbitrarias de objetos, los conteos precisos y la anatomia fina siguen siendo experimentales; solo el cambio de color y el espejado estan entrenados.
- Las metricas CLIP-L/14 y las evaluaciones del juez Glimmer no establecen preferencia humana; el propio autor lo advierte.
- Los ejemplos sinteticos de validacion reutilizan sujetos y pueden reutilizar captions, lo que reduce la independencia de la seleccion de checkpoints.
- Idioma limitado a ingles.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- El modelo base se descarga por separado con una revision fijada (1297fd7dfeac4598948a5d15886968435c81c2b7); versiones distintas pueden romper la reproducibilidad.
- Riesgo de alucinacion compositiva: el modo texto evalua la similitud con el prompt, no la fidelidad fisica del resultado.
- Dependencia de un entorno concreto (Halo Hopper 1.3.1, Python 3.12) y de scripts propios; no hay integracion documentada con servidores de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saksornr/robot-artist-glimmer-composition
- Dataset: https://huggingface.co/datasets/saksornr/robot-artist-composition-v5
- Coleccion Robot Artist with Meta Muse Glimmer: https://huggingface.co/collections/saksornr/robot-artist-with-meta-muse-glimmer-6b1d4e5e09012bdd9f175c15
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
