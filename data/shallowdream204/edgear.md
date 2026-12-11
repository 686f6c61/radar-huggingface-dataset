# shallowdream204/EdgeAR

## Resumen

EdgeAR es una familia de checkpoints de generacion de imagen a partir de texto (text-to-image) publicada por el usuario shallowdream204 en Hugging Face. El repositorio contiene tres variantes del mismo modelo de 14B parametros con distintos niveles de precision: una version en BF16, otra con pesos de 8 bits y activaciones BF16 (W8A16) y una tercera con pesos de 4 bits y activaciones BF16 (W4A16). El modelo esta pensado para ejecutarse con el paquete de inferencia propietario EdgeAR, que es necesario para cargar los pesos, especialmente en el caso de las variantes cuantizadas, que emplean un formato empaquetado personalizado.

La relevancia de este lanzamiento reside en su enfoque en la eficiencia de despliegue: al ofrecer variantes cuantizadas de 8 y 4 bits, el modelo busca reducir los requisitos de memoria frente a la version BF16, lo que podria facilitar su ejecucion en hardware mas modesto. Sin embargo, la informacion publicada es muy limitada: la model card se limita a listar los directorios y los comandos de descarga y ejecucion, sin detallar la arquitectura interna, los datos de entrenamiento ni resultados de evaluacion.

El modelo soporta los idiomas ingles y chino, se distribuye bajo licencia Apache 2.0 y esta etiquetado con las categorias edgear, quantization y text-to-image. El tamano del repositorio es de 57,6 GB, lo que es coherente con un modelo de 14B parametros almacenado en multiples precisiones. No se han publicado descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para text-to-image, segun el pipeline declarado; detalles internos no publicados) |
| Parametros totales | 14B (segun la nomenclatura EdgeAR-14B-64x) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, W8A16 (pesos 8 bits, activaciones BF16), W4A16 (pesos 4 bits, activaciones BF16) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; las variantes cuantizadas usan un formato empaquetado personalizado que requiere el codigo EdgeAR |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo mas alla de su clasificacion como pipeline de text-to-image y su denominacion "14B-64x". No se especifica si se trata de un transformer de difusion, un modelo de difusion latente, un modelo autorregresivo de imagenes u otra variante. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF, DPO o fine-tuning supervisado.

La unica innovacion tecnica documentada es el soporte de cuantizacion en un formato empaquetado propio: las variantes W8A16 y W4A16 mantienen las activaciones en BF16 mientras reducen los pesos a 8 o 4 bits. Este esquema exige el uso del paquete EdgeAR para la carga y la inferencia, por lo que no es compatible directamente con herramientas genericas de cuantizacion como llama.cpp o bitsandbytes sin adaptacion.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Soporte de dos idiomas de entrada: ingles y chino.
- Tres niveles de precision para adaptar el consumo de memoria al hardware disponible.
- Carga de pesos en formato safetensors para la variante BF16.
- Ejecucion mediante el paquete EdgeAR, que gestiona tanto los pesos completos como los cuantizados.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de generacion de imagenes en local: la variante BF16 permite obtener la maxima fidelidad en un equipo con GPU de suficiente memoria, usando el comando de descarga y el script run_app.sh documentados.
- Despliegue en GPU con memoria limitada: la variante W8A16 reduce el peso de los pesos a la mitad aproximadamente, lo que facilita ejecutar el modelo en tarjetas con menos VRAM manteniendo las activaciones en BF16.
- Experimentacion con cuantizacion agresiva: la variante W4A16 permite probar el modelo en entornos con restricciones severas de memoria, a costa de una posible perdida de calidad que el autor no cuantifica.
- Generacion de ilustraciones para contenido en ingles y chino: el soporte bilingue declarado lo hace adecuado para equipos que producen material grafico en ambos idiomas.
- Investigacion sobre eficiencia de inferencia: al ofrecer tres precisiones del mismo modelo, sirve para comparar calidad frente a consumo de memoria en un mismo pipeline.
- Integracion en flujos de trabajo con el paquete EdgeAR: equipos que ya utilizan ese ecosistema pueden incorporar el modelo descargando los pesos con el comando hf download indicado.
- Evaluacion comparativa de checkpoints cuantizados: util para estudiar el impacto de W8A16 y W4A16 frente a BF16 en tareas de sintesis de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 14B parametros en BF16 requiere del orden de 28 GB solo para los pesos, a los que hay que sumar el coste de activaciones y del decodificador de imagenes; la variante W8A16 reduciria los pesos a unos 14 GB y la W4A16 a unos 7 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no especificadas. Por el tamano, la variante BF16 probablemente requiera GPUs de clase A100 o H100 de 40-80 GB; las variantes cuantizadas podrian caber en GPUs consumer de gama alta como la RTX 4090 (24 GB) o la RTX 3090, si bien no hay confirmacion oficial.
- Compatibilidad con GPU consumer: posible para las variantes cuantizadas segun la estimacion anterior, pero no verificada.
- Opciones de despliegue: exclusivamente el paquete EdgeAR mediante run_app.sh; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta arquitectura, datos de entrenamiento, evaluaciones ni limitaciones conocidas.
- Las variantes cuantizadas usan un formato empaquetado personalizado y solo funcionan con el codigo EdgeAR, lo que limita la portabilidad a otros frameworks.
- No se han publicado resultados de benchmarks, por lo que no es posible evaluar la calidad de las imagenes generadas ni el impacto de la cuantizacion.
- El soporte linguistico se limita a ingles y chino; el rendimiento en castellano no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion visual o contenido inapropiado generado.
- La licencia Apache 2.0 permite uso comercial, pero el requisito de usar el paquete EdgeAR para la inferencia debe tenerse en cuenta en produccion.
- El repositorio no registra descargas ni interacciones, lo que sugiere que el modelo no ha sido validado por la comunidad.
- No se especifican los requisitos minimos de hardware ni el consumo de memoria real de cada variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shallowdream204/EdgeAR
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
