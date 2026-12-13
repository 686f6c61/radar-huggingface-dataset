# Tayhill1/form-study-triposr

## Resumen

Form Study · TripoSR in SafeTensors es una conversion de formato del modelo TripoSR original desarrollado por Tripo AI y Stability AI, publicada por el usuario Tayhill1 en Hugging Face. No se trata de un modelo nuevo ni de un reentrenamiento: el autor lo describe explicitamente como una conversion de pesos a SafeTensors acompanada de una implementacion de inferencia compacta que elimina la dependencia de codigo remoto y de descargas de encoders externos. La tarea que resuelve es image-to-3D: a partir de una fotografia de un objeto aislado genera una malla tridimensional con color.

El modelo conserva los 549 tensores del TripoSR original, incluidos parametros de pooling no utilizados, con un total de 419.275.628 parametros y un repositorio de 1,7 GB. La arquitectura combina un vision transformer que procesa la imagen de entrada con dieciseis bloques de self-attention y cross-attention que condicionan tokens de plano aprendidos, seguidos de una convolucion transpuesta que produce tres rejillas de caracteristicas de 40 canales a resolucion 64 x 64. Un decodificador de puntos consulta las caracteristicas en los planos XY, XZ e YZ y aplica un umbral de densidad de 25 para definir la superficie reconstruida.

Su relevancia es practica mas que cientifica: ofrece una via de ejecucion autocontenida en CPU o GPU con PyTorch, SafeTensors, SciPy, scikit-image y trimesh, sin necesidad de confiar en codigo remoto. La licencia MIT del modelo original se mantiene, lo que facilita su uso en experimentacion y docencia. El autor deja claro que no reclama paridad con las mallas de referencia ni mejora alguna de calidad, y que las metricas publicadas son pruebas de humo sinteticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer con 16 bloques de self-attention y cross-attention, triplanos de caracteristicas y decodificador de puntos |
| Parametros totales | 419.275.628 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D, entrada de imagen 512 x 512) |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura reproduce la de TripoSR: una imagen de 512 x 512 pasa por un vision transformer con posiciones interpoladas; dieciseis bloques de self-attention y cross-attention condicionan tokens de plano aprendidos sobre la imagen; una convolucion transpuesta genera tres rejillas de caracteristicas de 40 canales a 64 x 64; el decodificador de puntos concatena caracteristicas de los planos XY, XZ e YZ; un umbral de densidad de 25 define la superficie y los colores se muestrean en los vertices. La exportacion usa convencion Y-up con la direccion de entrada hacia Z positivo.

No hay entrenamiento adicional en esta publicacion. El autor indica que se trata de una conversion de formato de un modelo ya entrenado, con todos los tensores retenidos y una comprobacion de igualdad de pesos registrada en `conversion.json`, que incluye los digests de ambos ficheros y la revision fijada del modelo base. La model card remite al informe tecnico de TripoSR y a la model card original para informacion sobre los datos de entrenamiento, y senala que no se redistribuyen ejemplos de entrenamiento. No se documentan en la informacion disponible detalles sobre volumen de tokens, composicion del dataset ni fases de RLHF o DPO del modelo original.

## Capacidades

- Reconstruccion image-to-3D de un objeto aislado a partir de una unica fotografia, con malla coloreada de salida.
- Generacion de mallas cerradas: los seis ejemplos exportados en CPU a 64, 96 y 160 muestras por eje superaron la prueba de malla cerrada.
- Exportacion a GLB mediante trimesh.
- Inferencia en CPU en float32 y en GPU CUDA con encoder y transformer en media precision, manteniendo las consultas del campo en float32.
- Ejecucion sin codigo remoto ni descarga de encoder externo.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera de la reconstruccion 3D.

## Casos de uso

- Prototipado rapido de assets 3D: convertir una fotografia de un objeto aislado en una malla GLB para previsualizacion en herramientas de modelado, aprovechando la exportacion directa con trimesh.
- Docencia en cursos de ML para 3D: el modelo forma parte del material del curso "ML for 3D" de Hugging Face y su implementacion compacta permite explicar el pipeline completo de triplanos y decodificacion de puntos sin dependencias opacas.
- Visualizacion y exploracion de productos: generar una representacion tridimensional aproximada de un articulo a partir de una foto de catalogo para vistas interactivas, asumiendo que la cara no observada puede ser inventada.
- Pruebas de humo en pipelines de investigacion: verificar el correcto funcionamiento de un entorno de inferencia (PyTorch, SafeTensors, SciPy, scikit-image, trimesh) con ejemplos conocidos antes de escalar a otros modelos.
- Auditoria de conversiones de formato: el registro `conversion.json` con digests y comprobacion de igualdad de tensores sirve como referencia para validar procesos de conversion de pesos en otros proyectos.
- Generacion de mallas para impresion 3D exploratoria: obtener una malla cerrada como punto de partida, verificando despues dimensiones, topologia y requisitos de material de forma independiente.
- Benchmarking local de silhouette IoU: comparar la silueta frontal de la malla generada con la de la imagen de entrada usando las metricas publicadas como linea base.

## Benchmarks y rendimiento

Evidencia local publicada por el autor (pruebas de humo sinteticas, no estimaciones de precision poblacional):

| Entrada | Vertices a 96 | Triangulos | Componentes conexas | IoU de silueta frontal |
|---|---:|---:|---:|---:|
| PNG de pajaro original | 10.884 | 21.764 | 1 | 0,8602 |
| JPEG de taburete original | 9.256 | 18.508 | 1 | 0,7559 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje. El autor advierte que una coincidencia de silueta no establece geometria no observada ni escala real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,7 GB y los pesos suman 419 millones de parametros, por lo que en float32 los pesos rondan 1,7 GB y en media precision en GPU aproximadamente la mitad, mas el coste de activaciones y consultas del campo.
- GPU recomendadas: no disponible; el autor solo menciona que con una GPU NVIDIA y PyTorch compatible se puede fijar el dispositivo a `cuda`, usando media precision en encoder y transformer.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque la informacion proporcionada no confirma modelos concretos como RTX 4090.
- Opciones de despliegue: ejecucion directa con PyTorch y SafeTensors mediante el modulo `engine` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se indica que la extraccion de malla se realiza con `resolution=96` en los ejemplos y que las pruebas se ejecutaron en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Form Study · TripoSR in SafeTensors | 419.275.628 | Imagen 512 x 512 | MIT | Hugging Face, conversion de TripoSR |
| stabilityai/TripoSR | no disponible en la informacion | Imagen | MIT | Hugging Face, modelo base original |
| Otros modelos image-to-3D | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base. No se dispone de datos de rendimiento de alternativas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Procesa un unico sujeto por imagen; la presencia de varios objetos o desorden confunde la reconstruccion.
- Reflexiones, transparencia, manos, soportes finos y puntos de vista extremos degradan el resultado.
- La cara no observada del objeto puede ser inventada por el modelo, sin garantia de fidelidad geometrica.
- No se reclama paridad con las mallas de referencia: diferencias en preprocesado, kernels de atencion, interpolacion de marching cubes y convenciones de coordenadas alteran la salida renderizada.
- Las metricas publicadas son pruebas de humo sinteticas y no estiman la precision sobre una poblacion real.
- Uso previsto para visualizacion y exploracion; antes de cualquier uso posterior deben verificarse de forma independiente dimensiones, topologia, derechos y requisitos de materiales.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, codigo ni multilingues, y las filas correspondientes figuran como no disponibles.
- Licencia MIT heredada del modelo original, con atribucion a Tripo AI y Stability AI segun los terminos recogidos en `LICENSE-upstream.txt`.
- El autor no redistribuye ejemplos de entrenamiento y remite a la model card original para informacion sobre sesgos y datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/form-study-triposr
- Modelo base: https://huggingface.co/stabilityai/TripoSR
- Implementacion de referencia: https://github.com/VAST-AI-Research/TripoSR
- Informe tecnico de TripoSR: https://arxiv.org/abs/2403.02151
- Curso ML for 3D: https://huggingface.co/learn/ml-for-3d-course/unit5/introduction
