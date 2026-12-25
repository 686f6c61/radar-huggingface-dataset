# theys/geco2-int8-onnx

## Resumen

GeCo2 int8 (ONNX) es un espejo sin modificar del fichero `geco2-int8.onnx` publicado en la release `model-v1` del proyecto howmany. Se trata de un modelo de conteo de objetos (object-counting) en modalidad few-shot: dada una imagen y unos pocos ejemplos de la clase objetivo, estima cuantos ejemplares hay en la escena. El modelo deriva de GeCo2, desarrollado por Jer Pelhan, Alan Lukežič y Matej Kristan, que construye su encoder visual sobre SAM 2 de Meta.

El artefacto lo aloja el usuario `theys` con un objetivo estrictamente operativo: GitHub Releases no envia cabeceras CORS, de modo que las páginas web no pueden descargar el fichero directamente; este repositorio sirve como origen descargable con CORS habilitado. El autor declara explicitamente que no ha entrenado, exportado ni cuantizado el modelo, sino solo replicado el binario original. Su relevancia es practica para desarrolladores que quieran integrar conteo de objetos few-shot en el navegador o en pipelines ligeros sin depender de un backend con acceso a GitHub Releases.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato ONNX con cuantizacion int8, con licencia MIT y sin libreria de inferencia asociada declarada (solo `onnx`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de conteo de objetos few-shot; el encoder visual deriva de SAM 2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`geco2-int8.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de GeCo2 mas alla de su dependencia de GeCo2 (proyecto de Jer Pelhan, Alan Lukežič y Matej Kristan) y de que el encoder de imagen sobre el que se construye es SAM 2 de Meta (licencia Apache 2.0). El pipeline declarado en las etiquetas es `object-counting` con enfoque `few-shot`, es decir, el modelo recibe una o varias referencias visuales de la clase a contar y una imagen de consulta.

No se dispone de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO (en un modelo de vision, normalmente no aplicables; no se especifica). La cuantizacion a int8 y la exportacion a ONNX fueron realizadas por el proyecto howmany, no por el autor de este espejo. El autor incluye el hash SHA-256 del binario (`d4ca4eb15fd01c58ef993c100eee41883ceb6c766c4b71d472238d4174f9a3ec`) para verificar la integridad de la copia frente al original publicado en GitHub Releases.

## Capacidades

- Conteo de objetos en imagenes mediante enfoque few-shot: se proporcionan ejemplos de la clase objetivo y el modelo estima el numero de instancias en la imagen de consulta.
- Inferencia en formato ONNX con cuantizacion int8, adecuada para ejecucion en entornos ligeros o en el navegador (por ejemplo, mediante ONNX Runtime Web), que es precisamente el motivo del espejo.
- Descarga directa desde web con soporte de CORS, lo que habilita paginas que obtienen el modelo en tiempo de ejecucion.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, audio ni vision generativa (solo conteo).
- No se dispone de informacion sobre modos especiales (por ejemplo, thinking mode); no aplica a un modelo de conteo.

## Casos de uso

- Conteo de productos en imagenes de inventario: el modelo puede recibir unas pocas imagenes de referencia del articulo y contar cuantas unidades aparecen en una foto de estanteria o de palet, util para auditorias visuales rapidas sin entrenamiento especifico por clase.
- Aplicaciones web sin backend de conteo: gracias a que el espejo envia cabeceras CORS, una pagina puede descargar `geco2-int8.onnx` y ejecutar la inferencia en el cliente con ONNX Runtime Web, evitando desplegar un servidor propio.
- Monitorizacion de aforo o aglomeraciones: con referencias de la clase "persona", el modelo puede estimar el numero de personas en una imagen fija o en fotogramas muestreados de una camara, como primer filtro de bajo coste.
- Agricultura y conteo de cultivos: contar frutos, plantas o animales en fotografias de campo usando unos pocos ejemplos anotados, lo que reduce el coste de anotacion frente a un detector clasico.
- Control de calidad en linea de produccion: contar piezas o defectos visibles en imagenes capturadas por camaras industriales, aprovechando la cuantizacion int8 para reducir requisitos de memoria y latencia.
- Prototipado rapido en investigacion: como linea base few-shot para experimentos de conteo en nuevos dominios antes de invertir en un modelo entrenado especificamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa aproximadamente 0,1 GB, por lo que el binario int8 cabe con holgura en memoria de cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU.
- GPU recomendadas: no disponibles; al ser un modelo ONNX de ~0,1 GB, cualquier GPU con soporte de ONNX Runtime (RTX 4090, A100, H100, entre otras) es sobrada, y la ejecucion en CPU es viable.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del fichero (0,1 GB).
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador); no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GeCo2 int8 (ONNX) | Conteo de objetos few-shot, ONNX int8 | ~0,1 GB (repo) | no disponible | no disponible | MIT | Hugging Face y GitHub Releases |
| GeCo2 (original) | Conteo de objetos few-shot | no disponible | no disponible | no disponible | MIT | GitHub (jerpelhan/GECO2) |
| howmany `model-v1` | Exportacion ONNX + cuantizacion int8 | no disponible | no disponible | no disponible | MIT | GitHub Releases (EiSiMo/howmany) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada; la comparativa se limita a origen, formato y licencia.

## Limitaciones y advertencias

- El autor declara explicitamente que no ha entrenado, exportado ni cuantizado el modelo; es un espejo del binario original y no debe atribuirsele ninguna mejora sobre el mismo.
- La cuantizacion int8 puede degradar la precision del conteo respecto al modelo en precision completa; no hay datos publicados que cuantifiquen esa perdida.
- Riesgo de error en escenas con objetos muy solapados, densos o de clases visualmente ambiguas; no se dispone de metricas de error (MAE, RMSE u otras) en la informacion disponible.
- No se especifican sesgos conocidos del modelo; al derivar el encoder de SAM 2, podria heredar sesgos de su dataset de entrenamiento, pero no hay documentacion al respecto en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero el modelo depende de SAM 2 (Apache 2.0) y de GeCo2 (MIT); conviene conservar las licencias incluidas en el repositorio (`LICENSE-GeCo2`, `LICENSE-howmany`, `LICENSE-SAM2`) al redistribuirlo.
- El campo `pipeline` no esta definido y los idiomas no aplican; no es un modelo de texto y no debe usarse para generacion ni comprension de lenguaje.
- No hay garantia de mantenimiento: el repositorio se creo el 2026-12-22 y no registra descargas ni likes en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/theys/geco2-int8-onnx
- Release original howmany `model-v1`: https://github.com/EiSiMo/howmany/releases/tag/model-v1
- Proyecto howmany: https://github.com/EiSiMo/howmany
- Proyecto GeCo2: https://github.com/jerpelhan/GECO2
- SAM 2 (Meta): https://github.com/facebookresearch/sam2
