# NewSonnet/Android-Tap-Ranker

## Resumen

Android Tap Ranker es un experimento de ranking de acciones para Android desarrollado por el usuario NewSonnet y publicado en Hugging Face bajo licencia Apache 2.0. El modelo recibe una instruccion de paso explicita y un conjunto de elementos clicables visibles en pantalla, y devuelve una sugerencia ordenada de que elemento pulsar. No genera instrucciones, no invoca servidores MCP, no ejecuta pulsaciones ni habilita ningun comportamiento en tiempo de ejecucion: su salida es unicamente una recomendacion ordenada.

Tecnicamente se trata de un perceptron multicapa (MLP) de tan solo 937 parametros, con pesos almacenados en int8 y sesgos y factores de escala en FP32, lo que produce un fichero de pesos de 1.026 bytes. El modelo no procesa texto crudo de la interfaz: utiliza geometria relativa, indicadores de flags de UI, indicadores de clase, caracteristicas de coincidencia lexica y el tipo de accion previa. Los datos provienen de un subconjunto del release AndroidControl de Google Research (Apache 2.0), y el split agrupa por paquete de aplicacion dominante para evitar fuga de informacion.

Su relevancia es metodologica mas que de producto: demuestra un pipeline reproducible de extraccion, entrenamiento y evaluacion de ranking de acciones con un modelo diminuto, y documenta de forma transparente que la mejora frente a reglas lexicas no es estadisticamente significativa, por lo que no debe promoverse a pulsaciones autonomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) |
| Parametros totales | 937 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de caracteristicas tabulares) |
| Tipos de cuantizacion | Pesos int8 con sesgos y factores de escala en FP32; inferencia en coma flotante tras desempaquetado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero propietario `.tpr` de 1.026 bytes; codigo de extraccion y entrenamiento en Python y ranking en Node.js |

## Arquitectura y entrenamiento

El modelo es un MLP de 937 parametros que puntua candidatos clicables frente a una instruccion de paso. La entrada no incluye texto crudo de la pantalla ni identidades de paquete o pestana: se compone de geometria relativa de los rectangulos candidatos, flags de UI, indicadores de clase, caracteristicas de coincidencia lexica y el tipo de accion previa. El extractor trabaja sobre trazas de tareas activas del release AndroidControl, asigna cada episodio al paquete de aplicacion dominante y descarta candidatos de otros paquetes. Para que un ejemplo entre en el benchmark debe haber entre 2 y 160 rectangulos clicables visibles y habilitados distintos, y al menos uno que contenga la coordenada demostrada; el rectangulo mas pequeno que la contiene actua como etiqueta proxy. Un analisis solo con etiquetas inequivocas excluye etiquetas solapadas.

El entrenamiento se realizo con 887 decisiones objetivo procedentes de 122 grupos de paquetes, con validacion de 170 decisiones en 35 grupos y test de 174 decisiones en 33 grupos de paquetes previamente no vistos. El split agrupa por paquete dominante, no por titulo o categoria de aplicacion, y el modelo no puede establecer etiquetas equivalentes para acciones correctas visualmente distintas. El repositorio incluye scripts de extraccion (`extract.py`), entrenamiento (`train.py`), ranking (`rank.mjs`) y pruebas unitarias, con instrucciones para descargar rangos de bytes concretos de los shards 00 a 11 de AndroidControl y verificar los hashes de `shard-prefixes.sha256`. No se distribuyen capturas de pantalla, texto crudo de accesibilidad ni instrucciones.

## Capacidades

- Ranking de elementos clicables visibles frente a una instruccion de paso explicita.
- Salida como sugerencia ordenada (top-1 y top-3 sobre candidatos).
- Uso de caracteristicas tabulares: geometria relativa, flags de UI, indicadores de clase, coincidencia lexica y tipo de accion previa.
- Analisis restringido a etiquetas inequivocas (excluyendo solapamientos) como variante de evaluacion.
- Umbral de margen por modelo calculado sobre el conjunto de validacion para aceptar o rechazar predicciones.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No invoca servidores MCP, no despacha pulsaciones y no habilita comportamiento en tiempo de ejecucion.

## Casos de uso

- Evaluacion offline de ranking de acciones en investigacion de accesibilidad: sirve como linea base reproducible para comparar heuristicas lexicas frente a modelos aprendidos sobre el mismo subconjunto de AndroidControl, con scripts de extraccion y entrenamiento incluidos.
- Prediccion en modo sombra (shadow-only) sobre flujos nuevos de emulador: el modelo puede ejecutarse en paralelo a un agente existente para registrar sugerencias sin despachar pulsaciones, midiendo cobertura a un limite de error fijo.
- Analisis de cobertura y riesgo en pipelines de automatizacion de UI: usando el umbral de margen de validacion, se pueden medir tasas de aceptacion (79% de acierto con 43% de cobertura en el MLP int8) antes de decidir si un componente merece integrarse.
- Filtrado previo de candidatos en sistemas de asistencia a la accesibilidad: dado un conjunto de 2 a 160 rectangulos clicables, el modelo reduce y ordena los candidatos para que un componente posterior (o un humano) revise solo los primeros puestos.
- Prototipado de features para ranking de acciones: el repositorio permite sustituir o ampliar caracteristicas (geometria, flags, coincidencia lexica) y volver a entrenar en segundos gracias al tamano del modelo (937 parametros) y a los conjuntos de entrenamiento y test reducidos.
- Estudio de generalizacion entre aplicaciones: el split por paquete dominante permite medir el rendimiento en 33 grupos de paquetes no vistos durante el entrenamiento, util para investigar transferencia entre apps.
- Referencia docente sobre evaluacion honesta de modelos diminutos: el model card documenta intervalos bootstrap agrupados por aplicacion y compara el MLP frente a reglas lexicas y modelos lineales, lo que lo convierte en un ejemplo de reporte de resultados sin sobreafirmaciones.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test (174 decisiones, 33 grupos de paquetes no vistos):

| Sistema | Test top-1 | Test top-3 |
|---|---:|---:|
| Primer candidato | 15/174 | 49/174 |
| Reglas lexicas | 83/174 | 108/174 |
| Modelo lineal | 86/174 | 124/174 |
| MLP con pesos FP32 | 86/174 | 118/174 |
| MLP con pesos int8 | 84/174 | 119/174 |

Intervalo bootstrap agrupado por aplicacion para int8 menos reglas lexicas en top-1: de -8,8 a +8,2 puntos porcentuales; no se demuestra mejora. Con el umbral de margen propio de cada modelo sobre validacion, el MLP int8 acerto 59 de 75 predicciones aceptadas (79%, cobertura del 43%) y las reglas lexicas 51 de 63 (81%, cobertura del 36%); no son comparaciones de riesgo emparejado. La latencia p95 en host con NumPy fue de aproximadamente 9 microsegundos para puntuar caracteristicas precalculadas y tomar el argmax, sin incluir captura del arbol de UI, extraccion de caracteristicas, transporte, despacho ni tiempo de respuesta de la aplicacion. No se sostiene ninguna afirmacion de latencia extremo a extremo en Android.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el fichero de pesos ocupa 1.026 bytes y el modelo tiene 937 parametros.
- GPU recomendadas: no se requieren; la inferencia se ejecuta en CPU con NumPy (el model card menciona `OPENBLAS_NUM_THREADS=1` y `OMP_NUM_THREADS=1` para el entrenamiento).
- Cabe en cualquier GPU de consumo y en CPU sin requisitos especiales.
- Opciones de despliegue: scripts propios en Python (`extract.py`, `train.py`) y Node.js (`rank.mjs`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: p95 de aproximadamente 9 microsegundos en host para puntuar caracteristicas precalculadas y tomar el argmax; no incluye captura de UI, extraccion, transporte, despacho ni respuesta de la aplicacion. No hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Android Tap Ranker (MLP int8) | 937 | no disponible (entrada tabular) | Test top-1 84/174, top-3 119/174 | Apache 2.0 | Hugging Face |
| Reglas lexicas (linea base del propio estudio) | 0 | no disponible | Test top-1 83/174, top-3 108/174 | no disponible | Implementacion del autor |
| Modelo lineal (linea base del propio estudio) | no disponible | no disponible | Test top-1 86/174, top-3 124/174 | no disponible | Implementacion del autor |
| MLP con pesos FP32 (linea base del propio estudio) | 937 | no disponible (entrada tabular) | Test top-1 86/174, top-3 118/174 | Apache 2.0 | Implementacion del autor |

No se dispone de modelos externos comparables en la informacion proporcionada; las unicas alternativas documentadas son las lineas base evaluadas por el propio autor.

## Limitaciones y advertencias

- La mejora frente a reglas lexicas no es estadisticamente significativa: el intervalo bootstrap agrupado por aplicacion para top-1 va de -8,8 a +8,2 puntos porcentuales.
- El conjunto de test es muy pequeno (174 decisiones en 33 grupos de paquetes) y el subconjunto usado no es el split oficial del benchmark AndroidControl.
- El modelo no establece etiquetas equivalentes para acciones correctas visualmente distintas; el split agrupa por paquete dominante, no por titulo o categoria.
- La etiqueta proxy es el rectangulo mas pequeno que contiene la coordenada demostrada, lo que introduce ruido cuando hay rectangulos solapados.
- El modelo solo maneja caracteristicas tabulares precalculadas; no procesa texto crudo de la interfaz ni capturas de pantalla.
- No debe promoverse a pulsaciones autonomas con esta evidencia: el propio autor recomienda evaluar primero predicciones en modo sombra sobre flujos nuevos de emulador con el formato real de entrada MCP y medir cobertura a un limite de error fijo, incluyendo estados de pantalla sin candidato seguro.
- La latencia de 9 microsegundos es solo de puntuacion en host y no respalda ninguna afirmacion de latencia extremo a extremo en Android.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de AndroidControl.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no ejecuta acciones por si mismo y su salida es solo una sugerencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewSonnet/Android-Tap-Ranker
- Dataset asociado: https://huggingface.co/datasets/NewSonnet/Android-Tap-Ranker-Features
- Release AndroidControl de Google Research: https://github.com/google-research/google-research/tree/master/android_control
