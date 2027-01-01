# SLM-Quant/Supra-Mini-v6-1M-GGUF

## Resumen

Supra-Mini-v6-1M-GGUF es la version cuantizada en formato GGUF del modelo base SupraLabs/Supra-Mini-v6-1M, publicada por el usuario SLM-Quant. El repositorio contiene tres ficheros GGUF (Q4_K_M, Q5_K_M y Q8_0) con tamanos de entre 1,24 y 1,56 MB, lo que indica un modelo extremadamente pequeno, con 1.410.688 parametros en los metadatos del Hub, y un contexto nominal de 1M segun el nombre del modelo.

La relevancia de esta ficha radica en que se trata de una publicacion muy reciente (creada el 1 de enero de 2027), con cero descargas y cero likes en el momento de la consulta, y sin model card detallada sobre arquitectura, entrenamiento o rendimiento. El unico contenido tecnico de la model card es la tabla de cuantizacion y una nota sobre el tokenizador, que se convirtio con el pre-tokenizador `gpt-2` de llama.cpp mediante una copia parcheada del conversor.

Se trata, por tanto, de un modelo de nicho orientado a inferencia en entornos con recursos minimos (dispositivos embebidos, pruebas de concepto, pipelines de cuantizacion) y no de un modelo de proposito general con benchmarks publicados. La licencia Apache 2.0 del modelo base permite uso comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SupraLabs/Supra-Mini-v6-1M; no se detalla transformer, MoE ni hibrida) |
| Parametros totales | 1.410.688 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M segun el nombre del modelo (no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); tipos de tensor: F32, Q8_0, Q5_0/Q5_1, Q4_K, Q5_K, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres ficheros: Q4_K_M 1,24 MB, Q5_K_M 1,30 MB, Q8_0 1,56 MB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base SupraLabs/Supra-Mini-v6-1M en la informacion proporcionada. Los metadatos del Hub indican 1.410.688 parametros de pesos completos, lo que situa al modelo en la categoria de modelos extremadamente pequenos (sub-2M), y el nombre del repositorio sugiere una ventana de contexto de 1M tokens, aunque este dato no esta confirmado en la model card.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica concreta es la relativa a la conversion a GGUF: el tokenizador se convirtio con el pre-tokenizador `gpt-2` de llama.cpp mediante una copia parcheada del conversor, y el autor advierte que los IDs de token coincidieron con Hugging Face en las entradas de prueba, pero que esto no es una prueba para cualquier entrada posible.

## Capacidades

- Generacion de texto: no hay informacion publicada sobre las capacidades concretas del modelo base ni sobre evaluaciones de calidad.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad de despliegue: el formato GGUF y el tag `endpoints_compatible` sugieren compatibilidad con motores de inferencia basados en llama.cpp y con endpoints compatibles, pero no se detalla.

## Casos de uso

- Pruebas de concepto de cuantizacion: el modelo permite validar pipelines de conversion a GGUF y comparar los tres niveles de cuantizacion (Q4_K_M, Q5_K_M, Q8_0) en un caso de tamanos minimos, util para desarrolladores que construyen herramientas de cuantizacion.
- Inferencia en dispositivos con recursos muy limitados: con ficheros de 1,24 a 1,56 MB, el modelo cabe en cualquier dispositivo con unos pocos MB de memoria libre, lo que permite experimentar con generacion de texto en microcontroladores o entornos embebidos siempre que el motor de inferencia lo soporte.
- Evaluacion de comportamiento de modelos sub-2M: investigadores que estudian los limites de los modelos de lenguaje muy pequenos pueden usar este checkpoint como referencia para medir coherencia, repeticion y degradacion con la cuantizacion.
- Integracion en pipelines de CI/CD como modelo de prueba: por su tamano minimo y licencia Apache 2.0, puede usarse como modelo de humo (smoke test) para validar integraciones con llama.cpp, Ollama o servidores compatibles sin coste de recursos.
- Educacion y formacion: sirve para ilustrar el proceso de cuantizacion GGUF, la relacion entre tipos de tensor y tamano de fichero, y las advertencias sobre tokenizadores en conversiones.
- Experimentos de despliegue en edge con llama.cpp: permite probar configuraciones de llama.cpp (pre-tokenizador `gpt-2`, carga de ficheros GGUF) en entornos donde no es viable cargar modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para el fichero Q8_0 (1,56 MB) y a 5 MB para Q4_K_M (1,24 MB), sumando el overhead del motor de inferencia y la cache KV.
- GPU recomendadas: no se requiere GPU; el modelo cabe en CPU y en cualquier acelerador, incluidos dispositivos integrados.
- Cabe en consumer GPU: si, en cualquier GPU consumer y en la mayoria de dispositivos con memoria compartida; el cuello de botella sera el motor de inferencia, no el modelo.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, aunque no se especifica cuales.
- Latencia y throughput estimados: no disponibles; con 1,4M de parametros la latencia vendria dominada por el overhead del runtime y por la longitud de la ventana de contexto si se usa el contexto de 1M nominal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra-Mini-v6-1M-GGUF | 1.410.688 | 1M (segun nombre, no confirmado) | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face (0 descargas) |
| SupraLabs/Supra-Mini-v6-1M | 1.410.688 | no disponible | no disponible | Apache 2.0 (heredada) | Modelo base en Hugging Face |
| Alternativas sub-2M de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion posible es con el modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinacion: con 1,4M de parametros, la capacidad de generar texto factual y coherente es previsiblemente muy limitada, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: el contexto de 1M solo aparece en el nombre del modelo y no esta confirmado en la model card; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el autor pide credito a SupraLabs en la model card.
- Caveat de tokenizador: la conversion uso una copia parcheada del conversor de llama.cpp con pre-tokenizador `gpt-2`; el autor advierte explicitamente que la coincidencia de IDs de token con Hugging Face se comprobo solo en las entradas de prueba y no constituye una garantia para cualquier entrada.
- Madurez del repositorio: creado y actualizado el 1 de enero de 2027, con cero descargas y cero likes; no hay evidencia de uso en produccion ni de mantenimiento.
- No apto para tareas de proposito general: sin benchmarks ni model card detallada, no debe asumirse calidad en generacion, razonamiento o codigo.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/SLM-Quant/Supra-Mini-v6-1M-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra-Mini-v6-1M
- Repositorio de llama.cpp (formato GGUF y pre-tokenizador `gpt-2`): no se proporciona enlace en la informacion disponible.
