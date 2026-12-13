# saksornr/robot-artist-glimmer-composition

## Resumen

Robot Artist · Composition and brushwork es un adaptador LoRA de tipo rank-32 entrenado sobre el modelo base meta-models/Muse-Glimmer-30B, desarrollado por el usuario saksornr. No se trata de un modelo de lenguaje al uso, sino de un sistema de robotica artistica: el adaptador modifica 60 proyecciones en los bloques 40-51 del transformer base para que, a partir de texto, imagen o ambos, prediga una composicion pictorica sobre un lienzo de 512 pixeles. Un decodificador aprendido y una red de pincel traducen esa composicion en proporciones de pigmento (rojo, amarillo, azul, blanco y negro), direccion, prioridad, alcance y anchura de trazo.

El sistema simula un brazo UR5e de seis articulaciones que deposita mezclas de pigmento en el punto de contacto del pincel; la cinematica inversa proporciona los angulos articulares. La validacion es exclusivamente simulada: no existe validacion con robot fisico y la optica de cobertura y mezcla de oleo es simplificada. El checkpoint publicado corresponde a la version V4, ya que el entrenamiento de V5 esta en curso segun la model card.

El interes del proyecto es acotado pero singular: demuestra como un modelo multimodal grande (30B) puede adaptarse mediante LoRA a una tarea de control motor artistico con un presupuesto de 7.056 trazos, evaluada con CLIP-L/14 y con un juez Glimmer sobre 1.000 obras. No es un modelo generalista ni compite en benchmarks de razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA rank-32 sobre transformer multimodal Muse-Glimmer-30B (bloques 40-51) |
| Parametros totales | no disponible (adaptador LoRA; el base es de 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0.5 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 que actualiza 60 proyecciones en los bloques 40 a 51 de Muse-Glimmer-30B. Los primeros 40 bloques del base permanecen congelados y sus activaciones se cachean. El entrenamiento de V5 comprende 6.000 actualizaciones, cada una con un par sintetico emparejado, cuatro ejemplos de texto adicionales, una imagen y una edicion de imagen. Se entrena conjuntamente un lienzo de 512 pixeles con alineamiento de caption SigLIP, caracteristicas DINOv2, diferencias de layout emparejadas, energia de bordes y perdidas de edicion de imagen. Posteriormente, el controlador de pincel se entrena durante 1.500 actualizaciones con cuatro muestras y tres pasadas de retroalimentacion; en modo texto se aplica RL que recompensa la fidelidad de transferencia de la composicion del propio modelo, mientras que los modos de imagen conservan recompensas basadas en objetivo.

La seleccion de checkpoints se realiza sobre 200 obras de validacion de museo y 48 ejemplos sinteticos. Tras observar un compromiso en el primer checkpoint de validacion, se permitio un adaptador de texto separado. Los criterios exigen que el texto no empeore la distancia SigLIP ni la perdida de escenas emparejadas, con hasta un 8% mas de perdida de reconstruccion de museo; los pesos de ranking son 40% distancia de caption, 37% escenas emparejadas y 23% reconstruccion de texto. Los modos de imagen usan el checkpoint conjunto con un limite del 3,5% de incremento de perdida por modo. El conjunto de test queda excluido de la seleccion. La ruta estandar emplea 7.056 trazos y una segunda pasada opcional selecciona 4.096 marcas de una rejilla de 168 x 168 mediante prioridad aprendida.

## Capacidades

- Generacion de composiciones pictoricas a partir de texto: el adaptador predice un lienzo de 512 pixeles que el sistema traduce en trazos de pincel.
- Generacion a partir de imagen: modo de copia que toma una imagen de entrada como referencia compositiva.
- Edicion de imagen guiada por texto: por ejemplo, desplazar la escena hacia azul y turquesa frio.
- Prediccion de parametros de pincel: cinco proporciones de pigmento, direccion, prioridad, alcance y anchura de trazo.
- Control cinematico simulado: calculo de angulos articulares de un UR5e de seis ejes mediante cinematica inversa.
- Reproduccion inspeccionable: genera un replay.html con la evolucion de cada articulacion.
- Capacidades experimentales: ediciones de objetos arbitrarios, conteos precisos y anatomia fina, segun la propia model card.
- No soporta tool calling, agentes multi-paso ni capacidades de audio.

## Casos de uso

- Investigacion en robotica artistica simulada: el adaptador permite estudiar como un modelo multimodal grande planifica trazos sobre un lienzo virtual sin necesidad de hardware fisico, usando el UR5e simulado y la cinematica inversa incluida.
- Generacion de arte procedural con control de pigmento: util para pipelines que necesitan descomponer una escena en mezclas controladas de rojo, amarillo, azul, blanco y negro con direccion y anchura de trazo definidas.
- Edicion compositiva de imagenes: el modo de edicion con texto permite recolorear o reorientar escenas existentes, adecuado para prototipado de variaciones cromaticas sobre obras de referencia.
- Docencia y divulgacion sobre modelos multimodales: el proyecto ilustra como un LoRA de rango 32 sobre un transformer de 30B puede adaptarse a una tarea de control motor, con scripts de entrenamiento y evaluacion reproducibles.
- Evaluacion de metodos de alineamiento: el uso combinado de SigLIP, DINOv2 y CLIP-L/14 como senales de entrenamiento y juicio ofrece un banco de pruebas para estudiar perdidas multimodales en tareas generativas.
- Reproduccion de obras de museo: la validacion sobre 200 obras de museo permite analizar la fidelidad de reconstruccion compositiva bajo un presupuesto fijo de trazos.
- Prototipado de interfaces de pintura robotica: los replays HTML y los planes de 128 pixeles sirven para inspeccionar paso a paso la ejecucion antes de trasladarla a un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodologia de evaluacion (1.000 obras en tres modos, CLIP-L/14 como metrica de similitud semantica, un juez Glimmer sobre un subconjunto de 12 obras y comparacion contra un control congelado sin LoRA), pero no incluye cifras de resultados en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base Muse-Glimmer-30B requiere descarga separada y el adaptador ocupa 0.5 GB.
- GPU recomendadas: el script de entrenamiento Slurm solicita una GPU de clase 80 GB (A100/H100), seis nucleos de CPU y 96 GiB de memoria host.
- Cabe en GPU de consumo: no disponible; el base de 30B probablemente exige cuantizacion para GPUs de 24 GB, pero no se documenta.
- Almacenamiento: al menos 200 GB libres para pesos base, caches generados, planes y checkpoints durante el reentrenamiento.
- Opciones de despliegue: scripts propios (training/general_paint.py) con Python 3.12 o el entorno Halo Hopper 1.3.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de robotica artistica o adaptadores LoRA equivalentes sobre Muse-Glimmer-30B.

## Limitaciones y advertencias

- Sin validacion con robot fisico: todo el sistema opera en simulacion y la optica de cobertura y mezcla de oleo es simplificada.
- El checkpoint publicado es V4; el entrenamiento de V5 esta en curso y su evaluacion aun no se ha publicado.
- Ediciones de objetos arbitrarios, conteos precisos y anatomia fina se declaran experimentales.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado; la metrica CLIP-L/14 mide similitud semantica, no preferencia humana, segun advierte la propia model card.
- Idioma: solo ingles.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del base Muse-Glimmer-30B.
- El conjunto de validacion sintetico reutiliza sujetos y puede reutilizar captions, lo que limita la generalizacion de las conclusiones.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saksornr/robot-artist-glimmer-composition
- Dataset de composicion V5: https://huggingface.co/datasets/saksornr/robot-artist-composition-v5
- Coleccion Robot Artist with Meta Muse Glimmer: https://huggingface.co/collections/saksornr/robot-artist-with-meta-muse-glimmer-6b1d4e5e09012bdd9f175c15
- Informe de evaluacion V4: general-v4/evaluation/report.md (ruta relativa dentro del repositorio)
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card; no se proporciona URL directa)
