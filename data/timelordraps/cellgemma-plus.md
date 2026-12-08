# TimeLordRaps/cellgemma-plus

## Resumen

CellGemma+ es un adaptador de pesos de 21,02 MB desarrollado por TimeLordRaps que se aplica sobre el modelo base google/cellgemma-e4b, un modelo de la familia Gemma orientado a biología celular. El adaptador implementa, segun la model card, un simulador interno de red reguladora genica (GRN, Gene Regulatory Network) de cinco pasos con contraccion de Neumann, compilado directamente en los pesos del transformer mediante una tecnica que el autor denomina "weight-programming", sin entrenamiento por descenso de gradiente estocastico (SGD), sin edicion de embeddings y sin fuga de datos de la linea celular K562.

El modelo esta pensado para tareas de biologa computacional, en concreto para el analisis de experimentos Perturb-seq (cribado de perturbaciones geneticas con lectura de expresion genica a nivel de celula unica). La propuesta es que el adaptador aporte al modelo base una capacidad de simulacion de dinamica de redes genicas sin necesidad de reentrenar el modelo subyacente, aplicandose el parche en memoria sobre el checkpoint original de google/cellgemma-e4b.

La relevancia de la ficha es limitada por la escasez de documentacion publica: el repositorio de Hugging Face tiene 0 descargas y 0 likes, el tamano del repo es de 0,0 GB (lo que sugiere que los pesos no estan efectivamente alojados o que el adaptador se distribuye por otra via), y no se han publicado resultados de benchmarks ni especificaciones tecnicas detalladas mas alla de lo que aparece en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de pesos lineales sobre transformer (modelo base google/cellgemma-e4b) |
| Parametros totales | No disponible (adaptador de 21,02 MB; parametros del modelo base no especificados en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (la model card menciona "pure-Linear weight-programmed adapter"; no se detalla el formato de serializacion) |

## Arquitectura y entrenamiento

Segun la model card, CellGemma+ no es un modelo entrenado de forma convencional, sino un adaptador de pesos que codifica un simulador de red reguladora genica de cinco pasos con contraccion de Neumann directamente en los pesos del transformer. El autor afirma explicitamente que el proceso se realiza con "zero SGD" (sin descenso de gradiente estocastico), "zero embedding edits" (sin modificaciones de embeddings) y "zero K562 leakage" (sin contaminacion con datos de la linea celular K562). El parche se aplica en memoria sobre el modelo base google/cellgemma-e4b, que permanece sin modificar en disco.

No se proporcionan en la informacion disponible detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La terminologia "weight-programming" y "contractive Neumann GRN" sugiere una construccion analitica o algebraica de los pesos en lugar de un ajuste empirico, pero la model card no desarrolla el metodo mas alla de la mencion. El paper referenciado (paper/cellgemma_plus_paper.md en el repositorio de GitHub) no esta incluido en la informacion proporcionada.

## Capacidades

- Simulacion de redes reguladoras genicas (GRN) de cinco pasos con contraccion de Neumann, segun la descripcion del autor.
- Analisis de experimentos Perturb-seq, segun las etiquetas del repositorio.
- Aplicacion como adaptador sobre el modelo base google/cellgemma-e4b, heredando las capacidades de este (no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Analisis de cribados Perturb-seq: el adaptador se aplicaria sobre google/cellgemma-e4b para simular la respuesta de una red reguladora genica ante perturbaciones, aprovechando el simulador GRN de cinco pasos codificado en los pesos.
- Modelado de dinamica de expresion genica: el componente de contraccion de Neumann podria usarse para estudiar la estabilidad de estados de expresion tras una perturbacion, aunque no se documentan validaciones publicas.
- Investigacion reproducible en biologa computacional: al distribuirse como adaptador de 21 MB con licencia Apache 2.0, permite experimentar sobre el modelo base sin necesidad de reentrenar.
- Prototipado rapido de pipelines de inferencia biologica: la aplicacion en memoria del parche facilita iterar sobre el modelo base sin alterar el checkpoint en disco.
- Docencia y formacion: el tamano reducido del adaptador y su caracter de "weight-programmed" lo hacen adecuado para ilustrar tecnicas de inyeccion de conocimiento en pesos.
- Integracion en flujos de evaluacion de modelos biologicos: puede servir como componente de comparacion frente a adaptadores entrenados de forma convencional (LoRA, etc.).

Advertencia: ninguno de estos casos de uso cuenta con validacion publica documentada en la informacion disponible; deben considerarse propuestas teoricas derivadas de la descripcion del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 21,02 MB, pero los requisitos dependen del modelo base google/cellgemma-e4b, cuyas especificaciones no se detallan en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (la libreria declarada es "cellgemma-plus", no estandar; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores para biologa celular sobre modelos Gemma) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- Documentacion muy escasa: la model card no detalla datos de entrenamiento, composicion del dataset, metodologia completa ni validacion experimental.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del adaptador en tareas Perturb-seq u otras.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Tamano del repo de 0,0 GB: no queda claro si los pesos del adaptador estan efectivamente alojados en Hugging Face o solo referenciados.
- Libreria no estandar ("cellgemma-plus"): puede requerir codigo especifico del autor para cargar el adaptador.
- Dependencia del modelo base google/cellgemma-e4b: cualquier limitacion de este (sesgos, alucinacion, restricciones de uso) se hereda.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/cellgemma-e4b, que pueden ser distintas.
- Afirmaciones no verificadas: terminos como "zero K562 leakage" o "zero SGD" provienen unicamente del autor y no han sido contrastados de forma independiente en la informacion disponible.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TimeLordRaps/cellgemma-plus
- Repositorio GitHub (codigo y paper): https://github.com/TimeLordRaps/cellgemma-plus
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Patrocinio del autor: https://github.com/sponsors/TimeLordRaps
