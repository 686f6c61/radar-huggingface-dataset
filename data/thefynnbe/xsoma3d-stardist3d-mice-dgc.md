# thefynnbe/xsoma3d-stardist3d-mice-dgc

## Resumen

XSoma3D StarDist3D Mouse Neuron Somata - Dodt Gradient Contrast es un modelo de segmentacion de instancias 3D especializado en la deteccion de somas neuronales en cortes cerebrales de raton obtenidos mediante microscopia de contraste de gradiente de Dodt (Dodt gradient contrast, DGC), una modalidad de microscopia de campo claro sin marcaje (label-free). El modelo no es un modelo de lenguaje: es un modelo de vision 3D basado en la arquitectura StarDist3D, que predice poliedros estrellado-convexos (star-convex polyhedra) para delimitar cada soma neuronal en pilas volumetricas. Lo desarrolla el grupo de investigacion de Miroslav Maiurov, Viktor Pal, Zoltan Peterfi y colaboradores del HUN-REN Biological Research Centre de Szeged (Hungria) y la Universidad de Bolonia, en el marco del benchmark XSoma3D.

El paquete que nos ocupa ha sido reempaquetado por Fynn Beuttenmueller (usuario `thefynnbe`) para el ecosistema bioimage.io, con una reexportacion a ONNX que incluye el post-procesado propio de StarDist. Es relevante porque permite ejecutar un modelo de segmentacion neuronal 3D en pipelines de bioimageio.core sin depender del framework original de entrenamiento, y porque forma parte de un esfuerzo mas amplio (XSoma3D) por demostrar generalizacion entre especies en microscopia sin marcaje.

Se trata de un modelo pequeno y muy especializado, no de un modelo fundacional. Su utilidad esta acotada a un tipo de imagen y a un tipo de objeto biologicos concretos, y requiere un reescalado previo de la imagen de entrada para que los somas midan aproximadamente 4 x 29 x 29 voxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StarDist3D (red neuronal convolucional 3D con prediccion de poliedros estrellado-convexos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en (etiqueta de idioma del paquete; sin capacidades linguisticas reales) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado con post-procesado StarDist), empaquetado con bioimageio.spec |
| Version de bioimageio.spec | >= 0.5.12.0 |
| Version de bioimageio.core | >= 0.11.0 |
| Modalidad de entrada | microscopia de campo claro, contraste de gradiente de Dodt (DGC), 3D |
| Tamano de entrada esperado | somas de ~4 x 29 x 29 voxeles (requiere reescalado previo) |
| Salida | etiquetas de instancia (segmentacion de instancias 3D) |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StarDist3D, presentada por Weigert et al. en WACV 2020 ("Star-convex Polyhedra for 3D Object Detection and Segmentation in Microscopy"). StarDist modela cada objeto como un poliedro estrellado-convexo: la red predice, para cada voxel candidato a centro, un conjunto de distancias radiales en direcciones discretas, junto con un mapa de probabilidad de objeto. Esto permite separar instancias que se tocan sin depender de umbrales de watershed clasicos, algo especialmente util en tejido neuronal denso donde los somas aparecen agrupados.

El modelo concreto empaquetado aqui corresponde al checkpoint `stardist_mice_neurons_dodt_noaug_final` del repositorio original `Podtyazhki1337/3d-neurons-segmentation`, es decir, un modelo entrenado sobre somas de raton en pilas DGC sin aumento de datos ("noaug"). El paquete original forma parte del benchmark XSoma3D (Maiurov et al.), un conjunto de datos a gran escala de neuronas en microscopia sin marcaje disenado para evaluar generalizacion entre especies. No se dispone en la informacion proporcionada del numero exacto de tokens, imagenes de entrenamiento, ni de si se aplico algun esquema de ajuste fino posterior; el articulo de XSoma3D no estaba publicado en el momento de redactar esta ficha.

La innovacion practica del paquete es la reexportacion a ONNX con el post-procesado de StarDist incluido, lo que elimina la dependencia del framework Python original durante la inferencia y facilita el despliegue via bioimageio.core.

## Capacidades

- Segmentacion de instancias 3D de somas neuronales en pilas de microscopia de campo claro con contraste de gradiente de Dodt.
- Deteccion y delimitacion simultanea de multiples somas, incluyendo objetos en contacto, gracias al modelado de poliedros estrellado-convexos.
- Inferencia sobre volumenes 3D completos (no solo cortes 2D), con resolucion espacial calibrada para somas de ~4 x 29 x 29 voxeles.
- Ejecucion via `bioimageio.core` en Python o mediante la CLI de `bioimageio`, cargando el recurso directamente desde el Hub.
- Exportacion ONNX con post-procesado integrado, apta para ejecucion en runtimes ONNX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo linguistico a pesar de la etiqueta de idioma.
- Capacidad multilingue: no aplica.

## Casos de uso

- Cuantificacion de densidad neuronal en cortes de raton: el modelo permite contar y localizar somas automaticamente en pilas DGC, sustituyendo el conteo manual y reduciendo la variabilidad entre anotadores en estudios de neuroanatomia.
- Analisis morfometrico de somas: a partir de las instancias segmentadas se pueden extraer volumenes y formas de cada soma, utiles para clasificar subpoblaciones neuronales o detectar cambios morfologicos en modelos animales.
- Preprocesado para pipelines de trazado neuronal: las mascaras de somas sirven como semillas para algoritmos de reconstruccion de arborizaciones dendriticas y axonicas en microscopia sin marcaje.
- Integracion en flujos bioimage.io: al cargarse con el identificador `huggingface/thefynnbe/xsoma3d-stardist3d-mice-dgc/1.0`, encaja en entornos que ya usan bioimageio.core para orquestar modelos heterogeneos.
- Evaluacion comparativa de metodos de segmentacion: util como referencia StarDist3D dentro del benchmark XSoma3D para contrastar con otros enfoques sobre las mismas imagenes.
- Despliegue en entornos con restricciones de framework: la exportacion ONNX con post-procesado permite ejecutar el modelo en infraestructura que solo dispone de runtime ONNX, sin instalar el stack completo de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el benchmark XSoma3D y el articulo asociado, pero no incluye metricas numericas (por ejemplo, F1 de deteccion o IoU de segmentacion) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo convolucional 3D pequeno y especializado, es previsible que quepa en GPUs de consumo, pero no se documentan cifras.
- GPU recomendadas: no disponible en la informacion proporcionada. Por la naturaleza del modelo (CNN 3D sobre volumenes de imagen), se espera que funcione en GPUs NVIDIA con soporte CUDA y en CPU via ONNX Runtime, aunque sin cifras confirmadas.
- Cabe en GPU de consumo: probablemente si, pero no confirmado; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `bioimageio.core` (Python), CLI de `bioimageio`, y runtime ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidad | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XSoma3D StarDist3D Mouse DGC (este) | StarDist3D, segmentacion de instancias 3D | DGC, raton | no disponible | MIT | Hugging Face (bioimageio) |
| Repositorio original `Podtyazhki1337/3d-neurons-segmentation` | Conjunto de modelos del benchmark XSoma3D | Multiples modalidades y especies | no disponible | no disponible | Hugging Face |
| StarDist3D generico (Weigert et al., WACV 2020) | StarDist3D | Microscopia de fluorescencia | no disponible | codigo abierto (ver repositorio original) | GitHub / paquetes Python |

No se dispone de datos numericos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo validado para somas de raton en microscopia DGC; no se ha validado para otras modalidades de imagen ni otras especies.
- Requiere reescalado previo de la entrada para que los somas midan ~4 x 29 x 29 voxeles; un reescalado incorrecto degrada la segmentacion.
- Probablemente no apto para uso diagnostico.
- Riesgo de generalizacion erronea a condiciones experimentales no vistas (protocolos de tincion, preparacion de tejido, aumentos distintos).
- Riesgo de confiar en salidas sobreconfiadas sin validacion en el propio conjunto de datos del usuario.
- Sesgos potenciales derivados de la dependencia del protocolo de imagen, del tipo celular y de los datos de una sola especie.
- El paquete ha sido generado por un asistente de IA (Claude, Anthropic) por encargo de Fynn Beuttenmueller y no ha sido revisado por los autores originales; conviene verificar el empaquetado antes de usarlo en produccion.
- La etiqueta de idioma "en" es heredada del empaquetado y no implica capacidades linguisticas.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad de validar el modelo en su contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thefynnbe/xsoma3d-stardist3d-mice-dgc
- Documentacion del paquete: https://huggingface.co/thefynnbe/xsoma3d-stardist3d-mice-dgc/blob/main/package/README.md
- Repositorio original del benchmark: https://github.com/podtyazhki1337/3d-neurons-segmentation
- Modelo original en Hugging Face: https://huggingface.co/Podtyazhki1337/3d-neurons-segmentation
- Dataset XSoma3D (Zenodo): https://www.doi.org/10.5281/zenodo.19812777
- Codigo XSoma3D (Zenodo): https://www.doi.org/10.5281/zenodo.24320772
- Paper StarDist (WACV 2020): https://www.doi.org/10.1109/WACV45572.2020.9093435
- Documentacion de bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad de bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
