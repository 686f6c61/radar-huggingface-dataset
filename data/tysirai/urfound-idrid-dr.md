# tysirai/UrFound-IDRiD-DR

## Resumen

UrFound-IDRiD-DR es un modelo alojado (hosted) de clasificación médica multiclase publicado por TysirAI, consistente en el codificador visual UrFound congelado y una cabeza lineal ajustada para predecir el grado de retinopatía diabética (5 clases, de 0 a 4) del conjunto de datos IDRiD. El codificador original proviene del trabajo UrFound (Yu et al., MICCAI 2024), orientado a modelos fundacionales universales de retina mediante modelado enmascarado guiado por conocimiento.

El modelo no se distribuye como pesos completos en el repositorio: estos ocupan 0.0 GB y únicamente contienen la cabeza lineal. El grafo de ejecución carga el fichero `urfound_mm.pth` desde el repositorio externo `yyyyk/UrFound` en el commit `44c2700f9225518259cc18d1e3246478f20af8d0` y verifica su SHA-256. La cabeza es una regresión logística de scikit-learn (C = 0.1) sobre características estandarizadas, ajustada con las 413 imágenes del split oficial de entrenamiento de IDRiD, con el hiperparámetro elegido por kappa cuadrática sobre 41 de ellas.

Su relevancia radica en ser una pieza de referencia reproducible dentro del tablero comparativo `Retina-IDRiD-DR-Leaderboard-results` de TysirAI (versión 2026.1), con métricas declaradas y no verificadas (kappa cuadrática 0.67, accuracy 57.28), y con una nota explícita de uso exclusivamente de investigación y no para diagnóstico. El modelo se presenta como clasificador de imágenes retinianas, no como modelo generativo de texto, por lo que el resto de especificaciones de arquitectura, contexto, idiomas y cuantización no está disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual UrFound (congelado) mas cabeza lineal de regresion logistica multiclase sobre caracteristicas estandarizadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea visual; no aplica de forma directa) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: varios (conjuntos publicos del articulo FLAIR) y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (repositorio); pesos del codificador en `urfound_mm.pth` (`.pth`) cargados desde `yyyyk/UrFound` |

## Arquitectura y entrenamiento

El componente central es el codificador UrFound del articulo "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling" (MICCAI 2024), que se emplea sin modificar y con pesos congelados. Sobre las características que produce dicho codificador se ha ajustado una regresion logistica multiclase de scikit-learn con estandarizacion incorporada en la propia cabeza, regularizacion C = 0.1 y cinco clases correspondientes a los grados de retinopatía diabética de IDRiD (0 a 4).

El ajuste se realizo con 413 imagenes del split oficial de entrenamiento de IDRiD, seleccionando C mediante kappa cuadratica sobre 41 de ellas (semilla 0), dado que el split oficial no incluye particion de validacion. En cuanto a la procedencia de datos, la model card cita como datos de preentrenamiento los conjuntos publicos del articulo FLAIR (segun el README del repositorio) y `tysirai/RFMiD-Cls@v1`, y como datos de ajuste `tysirai/IDRiD-Cls@v1`. No se reporta informacion sobre fases de RLHF, DPO, ni sobre innovaciones de decodificacion especulativa o atencion lineal; no disponible.

## Capacidades

- Clasificacion multiclase de imagenes retinianas en cinco grados de retinopatia diabetica (IDRiD, clases 0 a 4).
- Salida de logits (`cls:logits`, tensor B x C), probabilidades (`cls:probs`, opcional) y etiqueta (`cls:label`, int64, opcional) a partir de una entrada `images` de tipo imagen.
- Inferencia por lotes, segun la forma `Tensor(B, C)` de la salida.
- Ejecucion mediante el cargador `tysirai.load("hf://tysirai/UrFound-IDRiD-DR@v1")`.
- Verificacion de integridad de pesos externos por SHA-256 al cargar el grafo.
- No dispone de generacion de texto, tool calling, capacidades de agente, ni modo de razonamiento explicito; no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de modelos de retinopatia diabetica: el modelo permite obtener una linea base reproducible sobre IDRiD con metricas de kappa cuadratica, accuracy, accuracy balanceada y F1 macro, util para contrastar variantes del propio codificador o de la cabeza.
- Investigacion de sondas lineales (linear probing): al mantener el codificador congelado y publicar la receta exacta de la cabeza, sirve para estudiar la calidad de las representaciones de UrFound sin reentrenar el backbone.
- Experimentacion academica en imagenes medicas: los resultados declarados (kappa 0.67, accuracy 57.28, accuracy balanceada 43.46, F1 macro 44.59) permiten calibrar expectativas sobre tareas de cinco clases con desbalance de clases en retinografia.
- Documentacion y trazabilidad de pipelines reproductibles: la model card fija commits, versiones de datos y comprobaciones SHA-256, lo que facilita auditar resultados en publicaciones o informes tecnicos.
- Prototipado interno de clasificacion de grado de retinopatia: aunque el modelo es de investigacion, puede integrarse en un flujo de pruebas controlado para comparar metricas frente a otras arquitecturas antes de desarrollar modelos clinicos.
- Benchmark de infraestructura de modelos alojados: el modelo permite validar el formato `hosted` de TysirAI (interfaz de entrada/salida, tolerancias de fidelidad atol/rtol y carga de pesos externos) en entornos de desarrollo y CI.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, marcados como no verificados:

| Dataset | Metrica | Valor |
|---|---|---|
| IDRiD (`tysirai/IDRiD-Cls`, split test, revision v1) | Kappa cuadratica | 0.67 |
| IDRiD (test) | Accuracy | 57.28 |
| IDRiD (test) | Accuracy balanceada | 43.46 |
| IDRiD (test) | F1 macro | 44.59 |
| `retina/idrid-dr@v1` average (2026.1) | Accuracy, media | 57.28 |
| `retina/idrid-dr@v1` average (2026.1) | Accuracy balanceada, media | 43.46 |
| `retina/idrid-dr@v1` average (2026.1) | F1 macro, media | 44.59 |
| `retina/idrid-dr@v1` average (2026.1) | Kappa cuadratica, media | 0.67 |

La model card anade los valores en formato decimal del protocolo `retina/idrid-dr@v1`: kappa cuadratica 0.669 (intervalo del 95%: 0.519 a 0.791), accuracy 0.573, accuracy balanceada 0.435 y F1 macro 0.446. No se proporcionan resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y solo contiene la cabeza lineal; los pesos reales del codificador se descargan de `yyyyk/UrFound` y no se detalla su tamano.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un codificador visual de modelo fundacional de retina, es probable que los pesos superen la VRAM de GPUs de consumo, pero no hay datos para confirmarlo.
- Opciones de despliegue: carga mediante el cliente `tysirai` (`tysirai.load("hf://tysirai/UrFound-IDRiD-DR@v1")`); despliegue con vLLM, llama.cpp, Ollama o TGI no disponible para este modelo (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables con especificaciones o metricas sobre IDRiD.

| Modelo | Parametros | Contexto | Rendimiento en IDRiD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/UrFound-IDRiD-DR | no disponible | no disponible | Kappa cuadratica 0.67, accuracy 57.28, accuracy balanceada 43.46, F1 macro 44.59 | MIT | Hugging Face, modelo alojado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la propia model card indica "Research use only; not for diagnosis", por lo que no debe emplearse en decision clinica ni en diagnostico de pacientes.
- Metricas no verificadas: todos los resultados del `model-index` estan marcados como `verified: false` y proceden de un tablero gestionado por el propio autor.
- Rendimiento moderado: accuracy 57.28 y accuracy balanceada 43.46 en una tarea de cinco clases indican dificultad acentuada con las clases minoritarias; el intervalo de confianza de la kappa cuadratica (0.519 a 0.791) es amplio.
- Capacidad de generalizacion limitada: el conjunto de ajuste son 413 imagenes de un unico dataset (IDRiD) y la seleccion de hiperparametros se hizo sobre 41 de esas mismas imagenes, sin split de validacion oficial.
- Sesgos conocidos: no disponibles en la informacion proporcionada; no obstante, los sesgos de los datos de entrenamiento de FLAIR e IDRiD (poblacion, centros, equipos de adquisicion) se trasladarian al modelo.
- Riesgo de alucinacion: no aplica como tal al ser un clasificador, pero existe riesgo de clasificacion erronea en grados intermedios, agravado por la baja accuracy balanceada.
- Dependencia de pesos externos: el codificador se descarga de `yyyyk/UrFound` en un commit concreto; si ese repositorio cambia, falta o no es accesible, el modelo no puede ejecutarse, aunque la carga verifica el SHA-256.
- Licencias encadenadas: codigo y pesos son MIT, pero los datos de entrenamiento incluyen conjuntos publicos del articulo FLAIR (licencias varias) y CC-BY-4.0 (IDRiD), lo que debe tenerse en cuenta en publicaciones y atribucion.
- Idiomas: no disponible; el modelo no es de lenguaje y no soporta texto multilingue.
- No hay detalle sobre cuantizacion ni formatos optimizados (GGUF, AWQ, etc.), lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-IDRiD-DR
- Repositorio del codificador original UrFound: https://huggingface.co/yyyyk/UrFound
- Pesos del codificador (commit fijado): https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Codigo original UrFound: https://github.com/yukkai/UrFound
- Tablero de resultados Retina-IDRiD-DR (2026.1): https://huggingface.co/datasets/tysirai/Retina-IDRiD-DR-Leaderboard-results/tree/2026.1
- Conjunto de datos IDRiD (clasificacion): https://huggingface.co/datasets/tysirai/IDRiD-Cls
- Conjunto de datos RFMiD (clasificacion): https://huggingface.co/datasets/tysirai/RFMiD-Cls
- Articulo: Yu et al., UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling, MICCAI 2024 (enlace no disponible)
