# Saigonmec2/mammoSGM_weights

## Resumen

mammoSGM_weights es un repositorio de pesos alojado en Hugging Face por el usuario Saigonmec2, orientado a la deteccion de cancer de mama mediante imagen mamografica. Los metadatos lo etiquetan como un sistema de aprendizaje de instancias multiples (multiple-instance learning, MIL) construido sobre arquitecturas convolucionales tipo ConvNeXt y ResNet, lo que sugiere un pipeline en el que una mamografia completa (bolsa) se compone de parches o regiones (instancias) y el modelo aprende a agregar la evidencia local para emitir una prediccion a nivel de estudio.

El repositorio no es un modelo empaquetado al uso: no declara pipeline, no expone idiomas y no publica una model card con especificaciones de entrenamiento, datos o evaluacion. El tamano del repositorio, 78 GB, es coherente con un conjunto de checkpoints de varios backbones y resoluciones, o con pesos en precision completa (fp32) de redes de tamano medio-alto, pero no permite inferir la configuracion exacta sin inspeccionar los ficheros.

La relevancia de este artefacto es acotada y condicionada: se trata de un recurso de acceso restringido (gated), con licencia "other" y sin documentacion publica, por lo que su uso en investigacion o produccion exige aceptar condiciones en Hugging Face y verificar manualmente el contenido del repositorio. Para un desarrollador o investigador, la ficha debe leerse como una descripcion del contenedor de pesos y de su proposito declarado, no como una evaluacion de capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales (ConvNeXt y ResNet) en esquema de multiple-instance learning, segun etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual declarado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (el repositorio contiene checkpoints; no se especifica safetensors, GGUF ni bin) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio apuntan a una combinacion de ConvNeXt y ResNet como extractores de caracteristicas dentro de un esquema de multiple-instance learning. En MIL aplicado a mamografia, lo habitual es dividir el estudio en parches de alta resolucion, extraer embeddings por parche con un backbone convolucional y agregarlos con un operador de pooling aprendido (attention pooling, max pooling o similar) para producir una probabilidad unica por imagen o por mama. La presencia de dos familias de backbone sugiere una comparacion o un ensamblado, pero no hay informacion publicada sobre cual es la configuracion final.

No se dispone de datos sobre volumen de entrenamiento, composicion del dataset (por ejemplo, si se uso CBIS-DDSM, VinDr-Mammo, EMBED u otra cohorte publica), resolucion de entrada, estrategia de aumento de datos, funcion de perdida ni si hubo ajuste fino con supervision debil a nivel de imagen. Tampoco hay evidencia de tecnicas como decodificacion especulativa, atencion lineal o destilacion, que por otra parte no son propias de este tipo de modelo.

## Capacidades

- Clasificacion de imagenes mamograficas orientada a la deteccion de cancer de mama, segun el proposito declarado en las etiquetas del repositorio.
- Extraccion de caracteristicas visuales mediante backbones ConvNeXt y ResNet.
- Agregacion de evidencia a nivel de instancia (parches) para prediccion a nivel de estudio, propio del esquema MIL.
- Capacidad de generacion de texto: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (modelo sin componente textual declarado).
- Modo thinking, vision general, audio u otras modalidades: no disponibles; el alcance declarado se limita a imagen mamografica.

## Casos de uso

- Investigacion en deteccion asistida por ordenador de cancer de mama: el modelo serviria como base para experimentos de clasificacion binaria (maligno/benigno) sobre cohortes mamograficas, siempre que el investigador acepte las condiciones de acceso y valide los pesos con su propio conjunto de test.
- Comparacion de backbones en pipelines MIL: al incluir ConvNeXt y ResNet, permite estudiar el efecto del extractor de caracteristicas en el rendimiento de agregacion por parches dentro de un mismo protocolo experimental.
- Generacion de embeddings para busqueda de casos similares: los mapas de caracteristicas de los backbones pueden emplearse para recuperar estudios morfologicamente parecidos en un visor radiologico, util para revision de casos y formacion.
- Preentrenamiento o inicializacion en tareas derivadas: los pesos podrian servir como punto de partida para clasificacion de densidad mamaria, deteccion de lesiones o segmentacion, con ajuste fino sobre datos locales.
- Analisis de sensibilidad y calibracion en entornos de investigacion clinica: permite estudiar como varian las probabilidades del modelo ante cambios de resolucion, contraste o artefactos de adquisicion, antes de plantear cualquier uso asistencial.
- Docencia y prototipado en imagen medica: util para construir demos de clasificacion mamografica en entornos academicos, dejando claro que no es un dispositivo medico y que sus salidas no tienen validez diagnostica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye model card con metricas de AUC, sensibilidad, especificidad ni comparaciones con otros sistemas, y no se han encontrado datos de evaluacion en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; depende del backbone concreto y de la resolucion de los parches. Como referencia, un ConvNeXt o ResNet de tamano medio en fp32 puede requerir entre 1 y 4 GB de VRAM para inferencia por lotes pequenos, pero esta cifra no esta confirmada para estos pesos.
- GPU recomendadas: no disponible. Para procesar mamografias de alta resolucion por parches se recomienda al menos una GPU con 16 GB o mas (RTX 4090, A100, H100), aunque no hay datos del autor que lo respalden.
- Cabe en GPU de consumo: probablemente si para backbones individuales, pero el repositorio de 78 GB sugiere multiples checkpoints o pesos en precision completa, lo que puede exigir almacenamiento considerable y seleccion manual de ficheros.
- Opciones de despliegue: no disponibles. Al no tratarse de un modelo de lenguaje, no aplican vLLM, llama.cpp, Ollama ni TGI; el despliegue requeriria cargar los pesos con PyTorch o timm y construir el pipeline MIL a mano.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mammoSGM_weights | no disponible | imagen mamografica, parches | no publicado | other (gated) | restringida en Hugging Face |
| Modelos MIL publicos para mamografia (por ejemplo, variantes basadas en ResNet con attention pooling) | variable | imagen mamografica | variable segun publicacion | habitualmente research-only | publica |
| Backbones ConvNeXt preentrenados en ImageNet | 28M-198M segun variante | imagenes 2D | no especifico de mamografia | permisiva (MIT/Apache segun variante) | publica |

La comparativa es cualitativa porque no hay metricas publicadas para mammoSGM_weights ni una identificacion clara de los checkpoints incluidos. Cualquier comparacion numerica exigiria ejecutar una evaluacion propia sobre una cohorte comun.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, metrica de validacion, resolucion de entrada ni procedimiento de agregacion MIL, lo que impide reproducir o auditar el modelo.
- Licencia "other" con acceso restringido: el uso comercial no esta garantizado y requiere revisar las condiciones aceptadas en Hugging Face; no se puede asumir permiso de redistribucion.
- Riesgo de sesgo de cohorte: al desconocerse el dataset de entrenamiento, no puede evaluarse el sesgo por fabricante de mamografo, poblacion, edad o densidad mamaria.
- Riesgo de alucinacion en sentido amplio: el modelo puede producir falsos negativos y falsos positivos con confianza alta; sin calibracion documentada no deben interpretarse las probabilidades como riesgo clinico.
- No es un dispositivo medico: no cuenta con marcado CE ni aprobacion FDA segun la informacion disponible, y su uso en decision clinica seria inadecuado.
- Limitaciones de contexto e idioma: no aplica componente textual; no hay soporte multilingue ni de instrucciones.
- Repositorio de gran tamano (78 GB): el almacenamiento y la seleccion de checkpoints pueden ser un cuello de botella operativo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Saigonmec2/mammoSGM_weights
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos asociados a este modelo.
