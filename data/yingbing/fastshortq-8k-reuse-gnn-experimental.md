# Yingbing/FastShortQ-8K-Reuse-GNN-experimental

## Resumen

FastShortQ-8K-Reuse-GNN-experimental es un componente experimental publicado por el autor Yingbing en Hugging Face. No es un modelo de lenguaje generativo, sino un predictor de reutilizacion futura de cache KV entrenado sobre caracteristicas congeladas del modelo base `Yingbing/FastShortQ-8K-noise` (denominado V18). Su funcion es predecir si un bloque de cache de 512 tokens volvera a ser reutilizado en horizontes de 1, 4 y 16 peticiones, para informar politicas de gestion de cache en lugar de sustituir al modelo de importancia del base.

El modelo emplea una red neuronal de grafos (GNN) dirigida y relacional con una unica capa, anchura oculta 16 y 10.052 parametros. Se entrenó sobre 85 nodos congelados de 256 dimensiones y 154 aristas padre/hijo procedentes de ocho peticiones historicas de omision. La relevancia actual es acotada: se trata de investigacion de replay controlado, no de una integracion lista para produccion, y el propio autor advierte de que no hay superioridad general demostrada frente a LRU ni frente a KVLearn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN dirigida relacional con una capa question-gated; salidas de hazard con Softplus para probabilidades acumuladas monotonas |
| Parametros totales | 10.052 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre bloques de cache de 512 tokens; evaluado en posiciones 256-383) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch (tensores y metadatos basicos, cargables con `weights_only=True`) |

## Arquitectura y entrenamiento

La arquitectura es una GNN con una sola capa relacional dirigida y compuerta por pregunta, anchura oculta de 16 y 10.052 parametros. Las salidas usan hazards de intervalo con Softplus para garantizar probabilidades acumuladas de reutilizacion monotonas. Emplea siete caracteristicas causales: log del numero de accesos, edad pre-actualizacion acotada, log de la longitud de prefijo, EMA de acceso reciente, indicador de acceso actual, edad post-actualizacion acotada y coseno nodo/pregunta.

El entrenamiento parte de ocho peticiones fijas de omision historica que generan 85 nodos V18 congelados de 256 dimensiones y 154 aristas dirigidas padre/hijo, formando ocho cadenas disjuntas sin prefijos compartidos ni ramificacion observada. Se usaron dos escenarios de carga (`independent_null` y `shared_family_burst`), semillas de flujo 20261229/20261230, semillas de inicializacion 42/43 y 24 epocas fijas, con particion cronologica purgada de 176 entrenamiento, 48 validacion y 112 cortes de test etiquetados. Se publican los 24 checkpoints (ocho GNN y dieciseis controles graph-off/MLP emparejado) sin seleccion del mejor seed. La evaluacion de cache puntua 128 peticiones en posiciones 256-383 tras un calentamiento en 255.

## Capacidades

- Prediccion de reutilizacion futura de bloques de cache KV en horizontes de 1, 4 y 16 peticiones.
- Generacion de probabilidades acumuladas monotonas de reutilizacion mediante hazards Softplus.
- Modelado de relaciones dirigidas padre/hijo entre nodos (tipo 0 descendente, tipo 1 ascendente).
- Procesamiento de grafos con mascara de nodos validos y hasta 85 nodos y 154 aristas por checkpoint.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No incluye modo de pensamiento ni etiquetas think.

## Casos de uso

- Investigacion sobre politicas de expulsión de cache KV: el predictor aporta una senal de reutilizacion futura que puede compararse frente a LRU en entornos de replay controlado, como demuestran las metricas publicadas.
- Simulacion de cargas con rafagas compartidas: permite estudiar el impacto de repetir peticiones completas en la tasa de aciertos de bloques a distintas capacidades de cache (11, 22 y 44 bloques de 512 tokens).
- Evaluacion academica de GNN frente a MLP y controles graph-off: el repositorio incluye checkpoints de control para reproducir comparativas de Brier score y tasas de acierto.
- Analisis de coste modelado en infraestructura de inferencia: el autor define unidades de coste (recomputacion a profundidad d = 2d+1, transferencia de acierto 0,25, nueva admision 0,25, retencion 0,001 por bloque/peticion) utiles para estudiar politicas de cache.
- Prototipado de features causales para prediccion de reutilizacion: las siete caracteristicas definidas (edades, EMA de acceso, coseno nodo/pregunta) sirven como base para experimentos propios.
- Docencia y reproduccion de pipelines de evaluacion con particion cronologica purgada y multiples semillas: el repositorio publica manifest, metricas y todos los checkpoints sin seleccion de mejor seed.
- Pruebas de contrato de entrada: el script `example.py` permite validar el formato de entrada (nodos, aristas dirigidas, mascara) antes de construir features reales.

## Benchmarks y rendimiento

Tasas medias de acierto de token/bloque en carga de rafagas disenada, promediadas sobre dos flujos y dos semillas de inicializacion:

| Capacidad de cache (bloques de 512 tokens) | GNN | LRU |
|---|---:|---:|
| 11 | 91,160 % | 91,160 % |
| 22 | 91,538 % | 91,520 % |
| 44 | 94,096 % | 93,275 % |

En la mayor capacidad, la ganancia es de 0,821 puntos porcentuales frente a LRU y de aproximadamente 0,144 puntos frente al control graph-off entrenado por separado. El ahorro de coste modelado alli es del 91,762 % frente al 90,863 % de LRU, relativo a no usar cache, con supuestos normalizados que excluyen la sobrecarga del predictor y que no son mediciones de latencia.

Brier scores medios en la prueba de rafagas para horizontes 1/4/16 (menor es mejor):

| Modelo | Horizonte 1 | Horizonte 4 | Horizonte 16 |
|---|---:|---:|---:|
| GNN | 0,025870 | 0,058337 | 0,148122 |
| Graph-off | 0,025672 | 0,058062 | 0,147070 |
| MLP emparejado | 0,025158 | 0,057403 | 0,147202 |

La GNN no mejora la precision de pronostico en este experimento. Los resultados en peticiones independientes son mixtos y no existe una afirmacion de superioridad general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el modelo tiene 10.052 parametros, por lo que el peso de los tensores es minimo; el consumo real depende de las features V18 de 256 dimensiones y del grafo, no cuantificados).
- GPU recomendadas: no disponible; no se especifica hardware de inferencia.
- Compatibilidad con GPU de consumo: no disponible; con 10.052 parametros el modelo cabe en cualquier GPU, pero la informacion no lo confirma.
- Opciones de despliegue: carga directa con PyTorch (`weights_only=True`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta una sobrecarga del modelo GNN en modo burst con 4 hilos de aproximadamente 1,40 ms, y una version posterior con validador de salida exacta midio aproximadamente 1,06 ms entre los modelos evaluados. Estos tiempos excluyen extraccion, construccion de features y operaciones de cache, y no constituyen una medicion de aceleracion neta de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| FastShortQ-8K-Reuse-GNN-experimental | 10.052 | no disponible | 94,096 % hit rate a 44 bloques (vs 93,275 % LRU) | no disponible | Hugging Face, experimental |
| Graph-off (control del mismo autor) | no disponible | no disponible | 0,144 pp por debajo de la GNN a 44 bloques | no disponible | Incluido en el repo |
| TemporalReuseMLP (control del mismo autor) | no disponible | no disponible | Brier score ligeramente mejor que la GNN en horizontes 1/4/16 | no disponible | Incluido en el repo |
| KVLearn | no disponible | no disponible | No se establece ventaja medida frente a KVLearn | no disponible | no disponible |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha demostrado mejora en tasa de acierto de cache en vivo, TTFT, throughput, calidad de respuesta ni memoria fisica.
- Las unidades de coste del replay son supuestos, no mediciones reales de latencia.
- La GNN no mejora la precision de pronostico (Brier score) frente a graph-off ni frente a un MLP emparejado en el experimento de rafagas.
- Los resultados en peticiones independientes son mixtos; no hay superioridad general frente a LRU.
- La carga evaluada es una rafaga disenada con repeticiones de peticiones completas, no trafico natural.
- Pertencer al conjunto de omision historica no implica pertenecer al entrenamiento original de V18.
- El checkpoint limita a 85 nodos y 154 aristas; las features faltantes deben tratarse como pronosticos ausentes explicitos, no como probabilidad cero.
- El modelo no puede detectar informacion futura oculta en las features suministradas; las entradas deben ser conocidas en el corte de pronostico.
- Los checkpoints graph-off requieren `graph_off=True` y los MLP usan `TemporalReuseMLP` con su constructor guardado.
- No se incluyen prompts, token IDs, datasets de features ni credenciales en el repositorio.
- Estado declarado: investigacion de replay controlado, no integracion en produccion.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles: no aplica como modelo de lenguaje.
- No hay sesgos conocidos reportados en la informacion disponible.
- Riesgo de alucinacion: no aplica como modelo generativo; el riesgo relevante es sobreconfianza en probabilidades de reutilizacion no calibradas, con Brier scores de hasta 0,148 en horizonte 16.

## Enlaces

- Hugging Face: https://huggingface.co/Yingbing/FastShortQ-8K-Reuse-GNN-experimental
- Modelo base: https://huggingface.co/Yingbing/FastShortQ-8K-noise
