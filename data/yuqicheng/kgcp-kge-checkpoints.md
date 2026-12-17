# Yuqicheng/KGCP-KGE-Checkpoints

## Resumen

KGCP-KGE-Checkpoints es un repositorio de pesos entrenados de modelos de *knowledge graph embedding* (KGE) publicado por Yuqicheng (Zhu Yuqicheng) como parte de la libreria CP4KGE. No es un modelo de lenguaje: es un conjunto de 105 checkpoints de modelos de representacion de grafos de conocimiento (DistMult, ComplEx y RESCAL para enlaces en grafos ciertos; UKGE, PASSLEAF y BEUrRE para grafos inciertos) que sirven de base a los experimentos de prediccion conforme descritos en tres articulos (KGCP, CondKGCP y UnKGCP, NAACL/ACL/EMNLP 2025).

El problema que resuelve es la cuantificacion de incertidumbre en prediccion de enlaces: a partir de las puntuaciones de un modelo KGE, CP4KGE construye conjuntos de prediccion que contienen la respuesta verdadera con una probabilidad elegida (por ejemplo, el 90 %) y, en grafos de conocimiento inciertos, intervalos que contienen la confianza verdadera de un triple con esa misma cobertura. El repo ocupa 0,9 GB y se distribuye en formato de checkpoints empaquetados de LibKGE, legibles por `cp4kge.load` sin necesidad de instalar LibKGE.

Su relevancia actual es metodologica: ofrece checkpoints reproducibles (5 semillas por configuracion) para evaluar tecnicas de conformal prediction sobre KGE, un area donde la mayoria de resultados publicados no libera pesos. Los pesos son MIT, pero los nombres de entidades y relaciones heredan las licencias de los datasets de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de embedding de grafos de conocimiento: DistMult, ComplEx, RESCAL (link prediction); UKGE, PASSLEAF, BEUrRE (uncertain KG) |
| Parametros totales | No disponible (depende del dataset y del modelo; el repo completo pesa 0,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (checkpoints en float32 de LibKGE) |
| Idiomas soportados | No disponible (no es un modelo linguistico; los grafos usan nombres de entidades en sus datasets de origen) |
| Licencia | MIT para los pesos; nombres de entidades y relaciones bajo las licencias de sus datasets (p. ej. CC BY-NC-ND 3.0 para Alyawarra/Kinship, CC BY-SA 4.0 para ConceptNet/CN15k) |
| Formato de pesos | Checkpoints empaquetados de LibKGE (`.pt`), con `config.yaml` por carpeta y `seed<N>.pt` por semilla |

## Arquitectura y entrenamiento

Los 45 modelos de prediccion de enlaces son DistMult, ComplEx y RESCAL sobre los benchmarks Nations, UMLS y Kinship, con 5 semillas cada uno (45 checkpoints, 32 MB). Se entrenaron con LibKGE parcheado para PyTorch reciente y Apple Silicon, siguiendo el protocolo de ajuste de hiperparametros de Ruffinelli et al. (ICLR 2020) adaptado a grafos pequenos. Cada carpeta `models/<dataset>-<model>/` contiene un `config.yaml` y los ficheros `seed1.pt` a `seed5.pt`, generados con `kge start config.yaml --random_seed.default <N>`.

Los 60 modelos de grafo incierto (884 MB) son UKGE con salida logistica y con rectificador acotado, PASSLEAF y BEUrRE sobre CN15k (ConceptNet), NL27k (NELL) y PPI5k (STRING), semillas 0 a 4. No son entrenamientos nuevos: son conversiones de los checkpoints originales de los autores de UnKGCP (TensorFlow 1 para UKGE y PASSLEAF; modulos PyTorch serializados con pickle para BEUrRE) a formato LibKGE mediante un script no incluido en la libreria. Cada fichero registra en `checkpoint["source"]` los ficheros originales, tamanos y checksums SHA-256. La verificacion reportada: los modelos UKGE y PASSLEAF reproducen la formula de UKGE sobre los arrays originales con diferencias de como maximo 2,4e-7 en float32, y los BEUrRE dan exactamente las confidencias del codigo original; 17 de los 18 valores de la Tabla 2 del articulo coinciden al redondeo (la excepcion es el MSE de UKGE en PPI5k: 0,004999 frente a 0,01).

## Capacidades

- Prediccion de enlaces en grafos de conocimiento ciertos (DistMult, ComplEx, RESCAL) sobre Nations, UMLS y Kinship.
- Prediccion de la confianza en [0, 1] de un triple en grafos de conocimiento inciertos (UKGE, PASSLEAF, BEUrRE) sobre CN15k, NL27k y PPI5k.
- Generacion de conjuntos de prediccion con cobertura garantizada mediante conformal prediction (KGCP).
- Conjuntos de prediccion condicionados por relacion, con cobertura por predicado (CondKGCP).
- Intervalos de confianza con garantia estadistica para triples de grafos inciertos (UnKGCP).
- Carga directa con `cp4kge.load` sin depender de LibKGE.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Prediccion de enlaces con control de error en grafos biomedicos: sobre UMLS, usar los checkpoints DistMult/ComplEx/RESCAL para proponer relaciones entre conceptos medicos y aplicar KGCP para devolver solo conjuntos de candidatos con cobertura del 90 %, reduciendo revisiones manuales.
- Completado de grafos de parentesco y antropologia: sobre Kinship (datos Alyawarra), generar candidatos de relacion con garantia estadistica y auditar los errores de prediccion por semilla para estimar la variabilidad del modelo.
- Razonamiento sobre conocimiento extraido de texto con ruido: sobre CN15k (ConceptNet), usar UKGE o PASSLEAF para estimar la confianza de triples y UnKGCP para producir intervalos que acoten esa confianza, util en pipelines de extraccion automatica.
- Validacion de bases de conocimiento corporativas: sobre NL27k (NELL), filtrar tripletas con intervalos de confianza estrechos antes de incorporarlas a un grafo de produccion, y descartar las de intervalos anchos para revision humana.
- Prediccion de interacciones proteina-proteina: sobre PPI5k (STRING), estimar confidencias de interaccion con BEUrRE (box embeddings probabilisticos) y priorizar experimentos con intervalos de confianza acotados.
- Investigacion en conformal prediction: usar los 105 checkpoints como banco de pruebas reproducible (5 semillas por configuracion) para comparar metodos de cobertura condicional y condicional por predicado sin reentrenar.
- Integracion en pipelines de graph ML: cargar los modelos con `cp4kge` (Python 3.10+, PyTorch 2.0+) y envolver la puntuacion del KGE en un paso de calibracion conforme antes de exponer predicciones a un sistema aguas abajo.

## Benchmarks y rendimiento

No se publican tablas de benchmarks en la informacion disponible de la model card; los resultados completos de todos los modelos se enlazan en la documentacion externa (`cp4kge.readthedocs.io/en/latest/benchmarks.html`), no incluida aqui. La unica verificacion numerica recogida es la comparacion de errores de test de los modelos convertidos frente a la Tabla 2 del articulo UnKGCP: 17 de 18 valores coinciden al redondeo, con la discrepancia citada del MSE de UKGE en PPI5k (0,004999 frente a 0,01).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los modelos de link prediction ocupan 32 MB en total (45 checkpoints) y los de grafo incierto 884 MB (60 checkpoints), por lo que cada checkpoint individual es del orden de megabytes y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento original se hizo con LibKGE parcheado para Apple Silicon, lo que sugiere que el entrenamiento y la inferencia son viables en hardware modesto. No hay requisitos de A100/H100 documentados.
- Cabe en GPU consumer: si, cualquier GPU con unos pocos GB de VRAM es suficiente para cargar un checkpoint individual.
- Opciones de despliegue: `cp4kge` (Python 3.10+, PyTorch 2.0+) con `cp4kge.load`; los checkpoints son de formato LibKGE, por lo que tambien son compatibles con LibKGE. No aplica vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / recurso | Tipo | Tamano | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KGCP-KGE-Checkpoints (este repo) | Checkpoints KGE + conformal prediction | 0,9 GB (105 checkpoints) | Nations, UMLS, Kinship, CN15k, NL27k, PPI5k | MIT (pesos); nombres bajo licencia del dataset | Hugging Face |
| Checkpoints de LibKGE (Ruffinelli et al.) | Checkpoints KGE | No disponible | FB15k-237, WN18RR, FB15k, WN18 (24 modelos) | No disponible | Servidor de los autores de LibKGE (no en este repo) |
| Checkpoints originales de UnKGCP (UKGE, PASSLEAF, BEUrRE) | Modelos en TensorFlow 1 / PyTorch | No disponible | CN15k, NL27k, PPI5k | No disponible | Codigo original de los articulos |
| Libreria CP4KGE | Software de conformal prediction sobre KGE | No aplica | Descarga 129 modelos en total (105 de este repo + 24 de LibKGE) | No disponible en la informacion | PyPI (`pip install cp4kge`) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes, vision ni audio; cualquier uso fuera de graph ML es inadecuado.
- Los 60 modelos de grafo incierto son conversiones, no reentrenamientos; el script de conversion no se ha liberado, lo que limita la reproducibilidad completa del proceso.
- Los nombres de entidades y relaciones almacenados en los ficheros no estan cubiertos por la licencia MIT: heredan las condiciones de sus datasets (CC BY-NC-ND 3.0 para Alyawarra/Kinship, CC BY-SA 4.0 para ConceptNet/CN15k), lo que puede restringir el uso comercial de los datos, aunque no de los pesos.
- El repositorio no incluye los 24 checkpoints de FB15k-237, WN18RR, FB15k y WN18, que CP4KGE descarga del servidor de los autores de LibKGE; sin red, esos experimentos no son reproducibles.
- Los modelos UKGE y PASSLEAF solo puntuan: no hay codigo de entrenamiento para ellos en LibKGE, por lo que no se pueden reentrenar desde este repo.
- Las garantias de cobertura de CP4KGE son estadisticas y dependen del supuesto de intercambiabilidad; no equivalen a correccion determinista de cada prediccion.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de un LLM, pero los grafos de origen (ConceptNet, NELL, STRING) contienen ruido y sesgos propios de sus fuentes, que los embeddings pueden amplificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Requiere Python 3.10 o superior y PyTorch 2.0 o superior.

## Enlaces

- Hugging Face: https://huggingface.co/Yuqicheng/KGCP-KGE-Checkpoints
- Repositorio CP4KGE: https://github.com/ZhuYuqicheng/CP4KGE
- Documentacion de CP4KGE (benchmarks): https://cp4kge.readthedocs.io/en/latest/benchmarks.html
- Licencias de datasets y modelos: https://cp4kge.readthedocs.io/en/latest/guide/datasets-and-models.html#sources-and-terms
- Articulo KGCP (NAACL 2025): https://aclanthology.org/2025.naacl-long.32/
- Articulo CondKGCP (Findings of ACL 2025): https://aclanthology.org/2025.findings-acl.215/
- Articulo UnKGCP (EMNLP 2025): https://aclanthology.org/2025.emnlp-main.441/
- LibKGE: https://github.com/uma-pi1/kge
