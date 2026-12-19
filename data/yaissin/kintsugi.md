# yAissin/kintsugi

## Resumen

Kintsugi es un modelo de red neuronal de grafos equivariante (estilo EGNN) desarrollado por yAissin, orientado a la reconstruccion de regiones ocultas en estructuras de proteinas. Dado el resto de la cadena, predice las posiciones 3D (un punto Cα por residuo) de entre 4 y 12 residuos ocultos, una tarea relacionada con el modelado de bucles (loop modelling) en biologia estructural.

El modelo es muy pequeno: 6 capas y 184.326 parametros, entrenado durante 20.000 pasos en tres ejecuciones independientes (seed0, seed1, seed2), de las que se publican los mejores checkpoints seleccionados por validacion. Se distribuye bajo licencia MIT en formato PyTorch (.pt) y esta pensado para investigacion y docencia, no para conclusiones cientificas.

Su relevancia es limitada pero clara como ejemplo ligero y reproducible de aplicacion de GNNs equivariantes a un problema geometrico concreto. El propio autor advierte que se entreno con solo 54 proteinas y que no se comparo con herramientas establecidas de loop modelling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos equivariante (EGNN), 6 capas |
| Parametros totales | 184.326 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en grafo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), diccionario con `model`, `step` y `score` |

## Arquitectura y entrenamiento

Kintsugi es una red neuronal de grafos equivariante (EGNN) de 6 capas con 184.326 parametros. La entrada es la estructura de una cadena proteica con una region oculta de 4 a 12 residuos; la salida son las coordenadas 3D predichas (un punto Cα por residuo oculto). El caracter equivariante de la arquitectura permite que las predicciones respeten rotaciones y traslaciones del sistema de coordenadas.

El entrenamiento se realizo en tres ejecuciones independientes de 20.000 pasos cada una (`seed0.pt`, `seed1.pt`, `seed2.pt`), seleccionando el mejor checkpoint de cada una segun validacion. El conjunto de entrenamiento consta de solo 54 proteinas. No se indica en la informacion disponible el numero de tokens (no aplica), la composicion del dataset ni el uso de tecnicas como RLHF o DPO (no aplicables a este tipo de modelo). El codigo de arquitectura y carga esta en `src/gnn_model.py` y `src/explorer_model.py` del repositorio de GitHub del autor.

## Capacidades

- Prediccion de coordenadas 3D de residuos ocultos en cadenas proteicas (un punto Cα por residuo).
- Reconstruccion de regiones de 4 a 12 residuos ocultos a partir del resto de la estructura.
- Modelado de bucles (loop modelling) en estructuras de proteinas.
- Inferencia sobre grafos moleculares con arquitectura equivariante.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes.
- No dispone de capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Reconstruccion de bucles faltantes en estructuras cristalograficas: dado un PDB con residuos sin resolver, el modelo predice las posiciones Cα de la region oculta para completar la cadena antes de un refinamiento posterior.
- Docencia en biologia estructural: permite ilustrar como una GNN equivariante aprende geometria 3D con un modelo de solo 184.326 parametros y tres checkpoints reproducibles.
- Prototipado de pipelines de modelado de proteinas: sirve como componente ligero y rapido para experimentar con representaciones de grafos antes de escalar a herramientas mas complejas.
- Investigacion metodologica en GNNs equivariantes: el codigo de arquitectura y carga es publico, lo que facilita reutilizar el bloque EGNN en otros problemas geometricos.
- Evaluacion comparativa academica: los resultados publicados sobre 7 proteinas de validacion (420 regiones) permiten reproducir la comparativa frente a lineas rectas y reparacion geometrica.
- Demostracion interactiva: la Space de Hugging Face permite probar el modelo sin instalacion local, util para validar rapidamente el comportamiento en regiones de 4, 8 y 12 residuos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 7 proteinas de validacion y 420 regiones (error medio en Å, menor es mejor; columna del modelo como media de 3 ejecuciones):

| Residuos ocultos | Linea recta | Reparacion geometrica | Kintsugi (media de 3) |
|---:|---:|---:|---:|
| 4 | 3,17 | 3,59 | 1,96 |
| 8 | 5,10 | 5,53 | 2,85 |
| 12 | 7,62 | 7,75 | 4,39 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a herramientas establecidas de loop modelling) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, dado el tamano de 184.326 parametros (del orden de pocos MB en precision completa; no se proporciona una cifra oficial).
- GPU recomendadas: cualquier GPU consumer es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: PyTorch nativo (los checkpoints son diccionarios PyTorch); el autor no documenta vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con modelos o herramientas de modelado de bucles (loop modelling) ni con otras GNNs equivariantes; el propio autor senala que no se comparo con herramientas establecidas.

## Limitaciones y advertencias

- Entrenado con solo 54 proteinas, lo que limita la generalizacion.
- Evaluado sobre proteinas de validacion, no sobre el conjunto de test bloqueado.
- Las cadenas generadas no son completamente realistas: algunos residuos ocultos quedan demasiado cerca entre si.
- No se comparo con herramientas establecidas de loop modelling.
- Uso previsto para investigacion y docencia; no debe emplearse para extraer conclusiones cientificas.
- Sin sesgos documentados en la informacion disponible (no es un modelo de lenguaje).
- Riesgo de alucinacion no aplicable en el sentido habitual; el riesgo principal es geometrico (posiciones fisicamente poco realistas).
- Licencia MIT: permite uso comercial, pero el autor restringe explicitamente el uso a investigacion y docencia en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/yAissin/kintsugi
- Space de demostracion: https://huggingface.co/spaces/yAissin/kintsugi
- Repositorio GitHub: https://github.com/Yassin-ayedi/Kintsugi
