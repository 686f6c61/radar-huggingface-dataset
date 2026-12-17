# PSK1123/foldjet-weights

## Resumen

FoldJet converted weights es un repositorio de pesos convertidos de siete modelos de prediccion de estructura biomolecular (proteinas y complejos), empaquetados en un formato propio de PyTorch (ficheros `.pt` de tensores fp32) para su uso con la herramienta FoldJet (`foldjet fold <model> ...`). Lo publica el usuario PSK1123 bajo el identificador `PSK1123/foldjet-weights` y no constituye una release oficial de ninguno de los modelos originales: los autores originales no produjeron ni respaldaron estos ficheros. El repositorio ocupa 11,5 GB en total y agrupa pesos de Boltz-2, Chai-1, IntelliFold-v2, Protenix v1.0.0, RoseTTAFold3, ESMFold2 y ESMFold2-Fast.

La relevancia de este repositorio es practica: centraliza en un unico lugar los pesos convertidos de modelos de prediccion estructural que de otro modo habria que descargar y convertir por separado, siempre que la licencia original permita su redistribucion. No se trata de un modelo de lenguaje ni de un modelo generativo de texto: es un contenedor de checkpoints para inferencia de estructura 3D de biomoleculas. Modelos como AlphaFold 3, Protenix-v2, OpenDDE y OpenFold3 no se alojan aqui porque FoldJet obliga a descargarlos desde sus editoriales originales.

No hay informacion disponible sobre arquitectura interna, numero de parametros, contexto o idiomas de estos pesos en la model card; la ficha se limita a lo que el autor documenta: nombres, licencias, ficheros, hashes SHA-256 y tamanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos convertidos de siete modelos de prediccion estructural; la model card no detalla arquitectura) |
| Parametros totales | no disponible (solo se publican tamanos de fichero en bytes) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se almacenan como tensores fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | per-model (cada modelo conserva su licencia original: MIT, Apache-2.0, BSD-3-Clause) |
| Formato de pesos | PyTorch `.pt` (ficheros `*.miniworld.pt` de tensores fp32) y `.npz` para los language models de ESMFold2 |

Detalle de los siete modelos incluidos:

| Nombre FoldJet | Modelo | Licencia | Fichero | Bytes |
|---|---|---|---|---|
| `boltz2` | Boltz-2 (confidence model, `boltz2_conf.ckpt`) | MIT | `boltz2/boltz2.miniworld.pt` | 2.030.565.350 |
| `chai1` | Chai-1 | Apache-2.0 | `chai1/chai1.miniworld.pt` | 1.294.067.193 |
| `intellifold2` | IntelliFold-v2 | Apache-2.0 | `intellifold2/intellifold2.miniworld.pt` | 3.405.437.883 |
| `protenix1` | Protenix v1.0.0 (`protenix_base_default_v1.0.0`) | Apache-2.0 | `protenix1/protenix1.miniworld.pt` | 1.475.739.493 |
| `rosettafold3` | RoseTTAFold3 (RF3, `rf3_foundry_01_24_latest_remapped`) | BSD-3-Clause | `rosettafold3/rosettafold3.miniworld.pt` | 1.476.142.144 |
| `esmfold2` | ESMFold2 | MIT | `esmfold2/esmfold2.miniworld.pt` | 980.293.529 |
| `esmfold2-fast` | ESMFold2-Fast | MIT | `esmfold2-fast/esmfold2_fast.miniworld.pt` | 795.020.745 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de los modelos subyacentes ni sus datos de entrenamiento. Lo unico documentado es el proceso de conversion: cada fichero es la release original convertida por FoldJet a su propio formato, un fichero PyTorch de tensores fp32, y los valores de los parametros corresponden a la release original tal como los produce el pipeline de conversion de FoldJet. Se incluyen hashes SHA-256 tanto de los ficheros convertidos como de los ficheros fuente originales, lo que permite verificar la integridad de la conversion.

Para Chai-1, el language model ESM2 y ESM-C 6B no se alojan en el repositorio: FoldJet los descarga desde sus editoriales. Los directorios de ESMFold2 y ESMFold2-Fast contienen ademas `esmfold2.lm.npz` y `esmfold2_fast.lm.npz`, generados por la misma conversion. No hay informacion disponible sobre innovaciones tecnicas, decodificacion especulativa, atencion lineal ni metodos de entrenamiento (RLHF, DPO) en la informacion proporcionada.

## Capacidades

- Prediccion de estructura de proteinas y complejos biomoleculares (la etiqueta del repositorio es `biomolecular-structure-prediction`).
- Siete modelos distintos invocables mediante la CLI de FoldJet (`foldjet fold <model> ...`), que descarga el fichero correspondiente en el primer uso.
- Modelos con licencias permisivas para uso academico y comercial en el caso de Boltz-2 (MIT), Chai-1, IntelliFold-v2 y Protenix v1.0.0 (Apache-2.0), y BSD-3-Clause en RoseTTAFold3.
- No es un modelo de lenguaje: no hay generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling documentados.
- No hay soporte de agentes, multi-step reasoning ni capacidades multilingues documentadas.
- No se documentan modos especiales (thinking mode, vision, audio) ni function calling.

## Casos de uso

- Prediccion de estructura de proteinas individuales: usar `foldjet fold esmfold2` o `foldjet fold esmfold2-fast` para obtener la estructura 3D de una secuencia de aminoacidos; ESMFold2-Fast (795 MB) es la opcion mas ligera del conjunto para cribados rapidos.
- Prediccion de complejos proteina-ligando: `foldjet fold boltz2` y `foldjet fold chai1` estan orientados a complejos biomoleculares; Boltz-2 incluye un confidence model (`boltz2_conf.ckpt`) que permite filtrar predicciones por confianza.
- Prediccion de complejos proteina-proteina: `foldjet fold protenix1` (Protenix v1.0.0) y `foldjet fold intellifold2` (IntelliFold-v2, el fichero mas grande con 3,4 GB) son los candidatos indicados para complejos multimoleculares.
- Comparacion de metodos de prediccion estructural: al alojar siete modelos bajo una misma interfaz (`foldjet fold`), el repositorio permite ejecutar el mismo target con distintos predictores y comparar resultados sin gestionar siete pipelines de instalacion.
- Integracion en pipelines de biologia estructural: los pesos en formato PyTorch `.pt` pueden cargarse directamente en scripts de Python que usen la libreria `foldjet`, y los hashes SHA-256 publicados permiten verificar la integridad de los ficheros en entornos de produccion.
- Reproducibilidad de experimentos: los hashes de los ficheros fuente originales (por ejemplo, `boltz2_conf.ckpt` en la revision `6fdef46d763fee7fbb83ca5501ccceff43b85607`) permiten auditar que la conversion se hizo sobre una revision concreta del modelo original.
- Uso en entornos con licencias permisivas: los modelos MIT (Boltz-2, ESMFold2, ESMFold2-Fast) y Apache-2.0 (Chai-1, IntelliFold-v2, Protenix v1.0.0) permiten redistribucion y uso comercial segun sus terminos; los modelos con licencia no permitida (AlphaFold 3, Protenix-v2, OpenDDE, OpenFold3) no se alojan aqui y deben descargarse de sus editoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision estructural (RMSD, TM-score, lDDT) ni comparativas de rendimiento entre los siete modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de almacenamiento, los ficheros de pesos van de 795 MB (ESMFold2-Fast) a 3,4 GB (IntelliFold-v2), y los pesos se almacenan en fp32, por lo que la memoria de GPU necesaria sera al menos del orden del tamano del fichero mas las activaciones intermedias.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; no se documenta.
- Opciones de despliegue: FoldJet (`foldjet fold <model> ...`), que descarga el fichero en el primer uso. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Licencia | Alojado en este repo | Fichero | Bytes |
|---|---|---|---|---|
| Boltz-2 | MIT | Si | `boltz2/boltz2.miniworld.pt` | 2.030.565.350 |
| Chai-1 | Apache-2.0 | Si | `chai1/chai1.miniworld.pt` | 1.294.067.193 |
| IntelliFold-v2 | Apache-2.0 | Si | `intellifold2/intellifold2.miniworld.pt` | 3.405.437.883 |
| Protenix v1.0.0 | Apache-2.0 | Si | `protenix1/protenix1.miniworld.pt` | 1.475.739.493 |
| RoseTTAFold3 | BSD-3-Clause | Si | `rosettafold3/rosettafold3.miniworld.pt` | 1.476.142.144 |
| ESMFold2 | MIT | Si | `esmfold2/esmfold2.miniworld.pt` | 980.293.529 |
| ESMFold2-Fast | MIT | Si | `esmfold2-fast/esmfold2_fast.miniworld.pt` | 795.020.745 |
| AlphaFold 3 | no disponible | No (se descarga del editor) | no disponible | no disponible |
| Protenix-v2 | no disponible | No (se descarga del editor) | no disponible | no disponible |
| OpenDDE | no disponible | No (se descarga del editor) | no disponible | no disponible |
| OpenFold3 | no disponible | No (se descarga del editor) | no disponible | no disponible |

No hay datos de parametros, contexto ni rendimiento comparativo en la informacion disponible; la comparativa se limita a licencia, disponibilidad y tamano de fichero.

## Limitaciones y advertencias

- No es una release oficial: los autores originales de los siete modelos no produjeron ni respaldaron estos ficheros; la model card lo advierte explicitamente.
- Licencia por modelo: cada modelo conserva su licencia original (MIT, Apache-2.0, BSD-3-Clause) y la licencia del codigo de FoldJet no las modifica. Es necesario revisar cada carpeta (`LICENSE`, `NOTICE`) antes de uso comercial.
- Restricciones de redistribucion: solo se alojan modelos cuya licencia propia permite redistribucion; AlphaFold 3, Protenix-v2, OpenDDE y OpenFold3 no estan disponibles aqui y deben descargarse de sus editoriales.
- Dependencias externas: el language model ESM2 de Chai-1 y ESM-C 6B no se alojan en el repositorio; FoldJet los descarga desde sus editoriales, lo que implica dependencia de disponibilidad de terceros.
- Formato propietario: los pesos estan en el formato de FoldJet (`.pt` de tensores fp32), no en safetensors ni GGUF; su uso fuera de FoldJet requiere conversion adicional.
- Sin datos de rendimiento: no hay benchmarks publicados en la informacion disponible, por lo que no se puede evaluar la precision estructural de estos pesos convertidos frente a las releases originales.
- Sin informacion sobre sesgos, alucinacion, limites de contexto o idioma: no aplica o no disponible, al no ser un modelo de lenguaje.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado y sin validacion comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PSK1123/foldjet-weights
- Licencias del repositorio: https://huggingface.co/PSK1123/foldjet-weights/blob/main/README.md#licences
- FoldJet (codigo): https://github.com/CSSB-SNU/foldjet
- Boltz-2 original: https://huggingface.co/boltz-community/boltz-2
- Chai-1 original: https://github.com/chaidiscovery/chai-lab
- IntelliFold-v2 original: https://huggingface.co/intelligenAI/intellifold
- Protenix original: https://github.com/bytedance/Protenix
- RoseTTAFold3 original: https://github.com/RosettaCommons/foundry/blob/production/models/rf3/README.md
- ESMFold2 original: https://huggingface.co/biohub/ESMFold2
- ESMFold2-Fast original: https://huggingface.co/biohub/ESMFold2-Fast
