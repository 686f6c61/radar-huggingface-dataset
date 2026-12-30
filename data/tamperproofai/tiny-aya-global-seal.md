# tamperproofai/tiny-aya-global-seal

## Resumen

tiny-aya-global-seal es una distribucion cifrada del modelo Tiny Aya Global en cuantizacion Q4_K_M, publicada por el usuario tamperproofai en Hugging Face. El repositorio no contiene pesos convencionales en safetensors ni GGUF legibles, sino un paquete protegido con el formato propietario SEALPKG1, generado con el plugin `libseal_plugin.dylib` y cifrado mediante ChaCha8 con escalas cifradas y una tabla GPU denominada `wbctab`. Los metadatos del Hub indican 3.349.227.520 parametros totales y un tamano de repositorio de 2,1 GB.

El modelo base, Tiny Aya Global, pertenece a la familia Aya de Cohere Labs, orientada a cobertura multilingue amplia con un tamano compacto. Esta publicacion anade una capa de proteccion contra manipulacion pensada para despliegues controlados: el unico metodo de ejecucion documentado es `seal serve --seal-file hf://<org>/<repo> --port 8080`, lo que implica una dependencia obligatoria de la herramienta seal y del plugin nativo.

La relevancia de esta ficha es sobre todo de evaluacion: el repositorio no documenta licencia, idiomas soportados, arquitectura, datos de entrenamiento ni benchmarks, y su naturaleza cifrada limita auditar el contenido de los pesos. Cualquier equipo que considere su uso en produccion debe asumir riesgo de procedencia, opacidad del contenedor y dependencia de software binario no verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Tiny Aya Global; arquitectura no detallada en la model card) |
| Parametros totales | 3.349.227.520 (3,35 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (segun el titulo del repositorio); empaquetado en formato SEALPKG1 cifrado |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | SEALPKG1 (cifrado con ChaCha8); etiqueta GGUF en el repositorio, sin fichero GGUF estandar documentado |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, composicion del dataset, numero de tokens de entrenamiento ni proceso de alineacion (RLHF, DPO u otros) en la informacion disponible. Los metadatos del repositorio reflejan 3,35 mil millones de parametros, coherente con un modelo de tamanio pequeno-medio, y el nombre del repositorio lo vincula a Tiny Aya Global, pero no se documenta la arquitectura interna.

La innovacion tecnica declarada en esta publicacion no es de modelado sino de proteccion: los pesos se empaquetan en SEALPKG1 mediante `libseal_plugin.dylib`, con cifrado ChaCha8, escalas de cuantizacion cifradas y una tabla `wbctab` orientada a GPU. La model card indica exclusivamente un comando de ejecucion (`seal serve --seal-file hf://<org>/<repo> --port 8080`), sin detallar el proceso de generacion del paquete ni las garantias criptograficas asociadas.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio sugiere uso en dialogo, aunque no hay ejemplos ni evaluaciones publicadas.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el paquete esta pensado para servirse a traves de la herramienta seal, no como fichero GGUF estandar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el nombre del base sugiere cobertura global, sin confirmacion documental).
- Capacidades especiales: no disponibles. No se documenta vision, audio ni modo de razonamiento.

## Casos de uso

- Despliegue controlado en entornos cerrados: el paquete SEALPKG1 esta disenado para servirse solo a traves de `seal serve`, lo que encaja en escenarios donde se quiere distribuir un modelo sin entregar pesos legibles al consumidor.
- Evaluacion de cadena de suministro de modelos: el repositorio sirve como caso de estudio para equipos de seguridad que auditan repositorios cifrados, plugins nativos y dependencias binarias (`libseal_plugin.dylib`).
- Pruebas de integracion de endpoints: el tag `endpoints_compatible` lo hace candidato para validar pipelines que consumen endpoints compatibles con la herramienta seal.
- Generacion de texto conversacional en prototipos: con 3,35 mil millones de parametros y cuantizacion Q4_K_M, podria ejecutarse en estaciones de trabajo consumer, aunque la licencia no disponible impide confirmar si el uso comercial esta permitido.
- Investigacion sobre proteccion de pesos: util para estudiar esquemas de cifrado de escalas de cuantizacion y su impacto en rendimiento de GPU.
- No se recomienda como base para pipelines de produccion abiertos: no hay benchmarks, licencia ni idiomas documentados, y el formato cifrado impide verificar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 2,1 GB; una cuantizacion Q4_K_M de 3,35 mil millones de parametros suele ocupar entre 2 y 2,5 GB, mas overhead de contexto y del plugin seal (no cuantificado).
- GPU recomendadas: no disponible. Cualquier GPU con al menos 4 GB de VRAM seria candidata teorica para inferencia a baja longitud de contexto, pero el soporte de la tabla `wbctab` solo esta documentado para GPU, sin lista de modelos compatibles.
- Ejecucion en GPU consumer: plausible en RTX 3060 12 GB, RTX 4060 8 GB o superiores por tamano, aunque no confirmado por el autor.
- Opciones de despliegue: exclusivamente `seal serve --seal-file hf://<org>/<repo> --port 8080` segun la model card. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos | Notas |
|---|---|---|---|---|---|
| tiny-aya-global-seal | 3,35 B | no disponible | no disponible | cifrado SEALPKG1 con plugin nativo | Requiere herramienta seal |
| Tiny Aya Global (base) | no disponible en esta busqueda | no disponible | no disponible | no disponible en esta busqueda | Modelo base referenciado por el nombre |
| Modelos GGUF abiertos de ~3 B (p. ej. familia Llama 3.2 3B, Qwen 2.5 3B) | ~3-3,8 B | 8K-128K segun modelo | licencias abiertas especificas | GGUF/safetensors publicos | Comparacion orientativa; datos no verificados en esta busqueda |

La comparativa directa con el base Tiny Aya Global y con alternativas abiertas de 3 B no puede completarse con datos verificados: no hay benchmarks, contexto ni licencia publicados para esta publicacion.

## Limitaciones y advertencias

- Opacidad: los pesos estan cifrados (SEALPKG1, ChaCha8), lo que impide inspeccionar o verificar el contenido del modelo.
- Dependencia de software propietario: la ejecucion exige `libseal_plugin.dylib` (extension dylib sugiere macOS) y la herramienta seal; sin ellas el modelo no es utilizable.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, lo que bloquea su adopcion en produccion.
- Idiomas no documentados: no hay confirmacion de los idiomas soportados pese al nombre del base.
- Sin benchmarks: no existen mediciones de calidad, latencia ni alucinacion publicadas.
- Riesgo de alucinacion: no evaluado.
- Sesgos: no evaluados.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo dia: senal de publicacion reciente y sin validacion comunitaria.
- El origen del cifrado y las garantias criptograficas no estan especificados; no se debe asumir que el paquete sea reproducible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tamperproofai/tiny-aya-global-seal
- No se proporcionan enlaces adicionales (paper, blog, repositorio de codigo o demo) en la informacion disponible.
