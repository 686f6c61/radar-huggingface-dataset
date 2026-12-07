# Yuqicheng/CP4KGE-models

## Resumen

CP4KGE-models es un repositorio de checkpoints entrenados de modelos de embedding de grafos de conocimiento (KGE) publicado por Yuqicheng Zhu en Hugging Face. No es un modelo de lenguaje: son pesos de modelos de factorizacion tensorial (DistMult, ComplEx, RESCAL) y de modelos de incertidumbre (UKGE, PASSLEAF, BEUrRE) que sirven como base para experimentos de prediccion conforme en enlaces de grafos de conocimiento. El repositorio acompana a la libreria `kgcp` (CP4KGE), que convierte las puntuaciones de un modelo KGE en conjuntos de prediccion con cobertura garantizada (por ejemplo, el 90 %) y en intervalos de confianza para triples de grafos inciertos.

El paquete contiene 105 modelos en total: 45 modelos de prediccion de enlaces (DistMult, ComplEx y RESCAL sobre Nations, UMLS y Kinship, 5 semillas cada uno, 31 MB) y 60 modelos de grafo de conocimiento incierto (UKGE con dos salidas, PASSLEAF y BEUrRE sobre CN15k, NL27k y PPI5k, semillas 0-4, 843 MB). Los pesos estan empaquetados en formato LibKGE (`.pt`) e incluyen configuracion, pesos e identificadores de entidades y relaciones.

Es relevante ahora porque implementa los metodos de tres articulos recientes (KGCP en NAACL 2025, CondKGCP en Findings of ACL 2025 y UnKGCP en EMNLP 2025), y porque los 60 modelos de grafo incierto son conversiones verificadas de los checkpoints originales en TensorFlow 1 y PyTorch, lo que facilita su reutilizacion sin depender de los frameworks originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de embedding de grafos de conocimiento: DistMult, ComplEx, RESCAL (bilineales/factorizacion tensorial); UKGE, PASSLEAF, BEUrRE (regresion de confianza, cajas probabilisticas) |
| Parametros totales | No disponible (depende de cada modelo y dataset; los checkpoints pesan entre unos pocos MB y decenas de MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante, formato LibKGE `.pt`) |
| Idiomas soportados | No disponible (no es un modelo linguistico; los datasets incluyen UMLS, Kinship, Nations, CN15k, NL27k, PPI5k) |
| Licencia | MIT |
| Formato de pesos | `.pt` empaquetado de LibKGE (pesos, configuracion e identificadores de entidades/relaciones) |

## Arquitectura y entrenamiento

Los 45 modelos de prediccion de enlaces emplean tres funciones de puntuacion clasicas de KGE: DistMult (producto bilineal diagonal), ComplEx (producto bilineal en espacio complejo) y RESCAL (factorizacion tensorial completa). Se entrenaron con LibKGE, parcheado para PyTorch reciente y Apple Silicon, siguiendo el protocolo de ajuste de hiperparametros de Ruffinelli et al. (ICLR 2020) adaptado a grafos pequenos. Cada configuracion se entreno con 5 semillas sobre los benchmarks Nations, UMLS y Kinship.

Los 60 modelos de grafo incierto no son entrenamientos nuevos: son conversiones de los checkpoints originales del articulo UnKGCP. UKGE (Chen et al., AAAI 2019) se entreno en TensorFlow 1 con salida logistica y con rectificador acotado; PASSLEAF (Chen et al., AAAI 2021) es UKGE entrenado con un pool de muestras pseudo-etiquetadas; BEUrRE (Chen et al., NAACL 2021) usa embeddings de cajas probabilisticas en PyTorch. La conversion a LibKGE la realiza el modulo `third_party/unkge` de CP4KGE, que implementa los tres scorers. Cada archivo registra los ficheros originales, sus tamanos y checksums SHA-256 en `checkpoint["source"]`. La verificacion reportada indica que los modelos UKGE y PASSLEAF reproducen la formula de UKGE sobre los arrays originales con diferencias de hasta 2,4e-7 en float32, y que los BEUrRE convertidos dan exactamente las confianzas del codigo original; 17 de los 18 valores de la tabla 2 del articulo coinciden con su redondeo (la MSE de UKGE en PPI5k es 0,004999 frente al 0,01 del articulo).

## Capacidades

- Prediccion de enlaces en grafos de conocimiento: puntuar triples (cabeza, relacion, cola) para tareas de completado de grafo.
- Generacion de conjuntos de prediccion con cobertura garantizada mediante prediccion conforme (KGCP), incluyendo cobertura condicional por relacion (CondKGCP).
- Cuantificacion de incertidumbre en grafos de conocimiento inciertos: prediccion de la confianza en [0, 1] de un triple (UKGE, PASSLEAF, BEUrRE) y construccion de intervalos con garantia estadistica (UnKGCP).
- Carga directa mediante `kgcp.LibKGE`, que expone los identificadores de entidades y relaciones y permite separar train/valid/test.
- Compatibilidad con el ecosistema LibKGE para reentrenamiento o evaluacion.
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Completado de grafos de conocimiento en dominios biomedicos: usar los modelos UMLS y PPI5k para predecir relaciones ausentes entre entidades y, con KGCP, entregar conjuntos de respuestas con cobertura del 90 % en lugar de una unica prediccion.
- Sistemas de recomendacion basados en grafos: emplear DistMult o ComplEx sobre el grafo de interacciones para puntuar enlaces usuario-item y calibrar los conjuntos de candidatos con prediccion conforme.
- Construccion de bases de conocimiento con control de calidad: aplicar UnKGCP para obtener intervalos de confianza sobre triples extraidos automaticamente y filtrar los que superen un umbral de incertidumbre.
- Investigacion en cuantificacion de incertidumbre: reutilizar los 105 checkpoints como linea base reproducible para comparar metodos de prediccion conforme en KGE.
- Integracion en pipelines de extraccion de conocimiento: cargar los modelos con `kgcp.LibKGE` y generar conjuntos de prediccion para entidades nuevas, usando la separacion train/valid/test que expone la libreria.
- Evaluacion de modelos KGE en grafos pequenos: los 45 modelos sobre Nations, UMLS y Kinship con 5 semillas permiten estimar varianza entre ejecuciones en experimentos academicos.
- Razonamiento sobre grafos inciertos en dominios como NELL (NL27k) o ConceptNet (CN15k): predecir la confianza de relaciones y propagar esa incertidumbre a consultas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la verificacion de las conversiones: los modelos UKGE y PASSLEAF reproducen la formula original con diferencias de hasta 2,4e-7 en float32, los BEUrRE dan exactamente las confianzas del codigo original, y 17 de los 18 valores de la tabla 2 del articulo UnKGCP coinciden con su redondeo (la MSE de UKGE en PPI5k es 0,004999 frente al 0,01 del articulo). Los errores de test de los modelos convertidos estan en `models/unkgcp/verify-<dataset>.md`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los 45 modelos de prediccion de enlaces ocupan 31 MB en total y los 60 modelos de grafo incierto 843 MB en total, por lo que cada checkpoint individual cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente. Los modelos se entrenaron con LibKGE parcheado para Apple Silicon, por lo que tambien funcionan en CPU y en Mac.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1060, RTX 3060, RTX 4090, etc.), dado el reducido tamano de los checkpoints.
- Opciones de despliegue: la libreria `kgcp` (CP4KGE) con `kgcp.LibKGE`; el ecosistema LibKGE para carga y evaluacion. No se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CP4KGE-models (este) | Checkpoints KGE + incertidumbre | No disponible | No aplica | MIT | Hugging Face |
| OpenKE (checkpoints) | Framework KGE | No disponible | No aplica | MIT | GitHub |
| PyKEEN (modelos preentrenados) | Framework KGE | No disponible | No aplica | MIT | GitHub / PyPI |
| DGL-KE (modelos) | Framework KGE | No disponible | No aplica | Apache 2.0 | GitHub |

Los frameworks OpenKE, PyKEEN y DGL-KE ofrecen implementaciones de DistMult, ComplEx y RESCAL, pero no incluyen por defecto checkpoints verificados de UKGE, PASSLEAF o BEUrRE ni la capa de prediccion conforme de CP4KGE. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; cualquier uso en ese sentido es un error de categoria.
- Los pesos no incluyen los triples: requieren el dataset correspondiente, preparado por los scripts de CP4KGE (`scripts/download_data.py` para los modelos de enlace y `third_party/unkge/download.py` para los de grafo incierto).
- Los modelos de grafo incierto son conversiones, no entrenamientos nuevos; su fidelidad esta verificada numericamente, pero dependen de la implementacion de los scorers en `third_party/unkge`.
- Los datasets son de dominio especifico y tamano reducido (Nations, UMLS, Kinship, CN15k, NL27k, PPI5k); el rendimiento fuera de esos grafos no esta caracterizado.
- No hay informacion sobre sesgos: los datasets pueden reflejar sesgos de las fuentes originales (ConceptNet, NELL, STRING), pero no se documentan analisis al respecto.
- Riesgo de alucinacion: no aplica en el sentido de los LLM, pero las predicciones de enlaces pueden ser incorrectas; la prediccion conforme mitiga el riesgo con garantias de cobertura, no con veracidad absoluta.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; conviene revisar las licencias de los datasets subyacentes antes de un uso en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Yuqicheng/CP4KGE-models
- Repositorio CP4KGE: https://github.com/ZhuYuqicheng/CP4KGE
- Modulo de conversion: https://github.com/ZhuYuqicheng/CP4KGE/tree/main/third_party/unkge
- LibKGE: https://github.com/uma-pi1/kge
- Paper KGCP (NAACL 2025): https://aclanthology.org/2025.naacl-long.32/
- Paper CondKGCP (Findings of ACL 2025): https://aclanthology.org/2025.findings-acl.215/
- Paper UnKGCP (EMNLP 2025): https://aclanthology.org/2025.emnlp-main.441/
