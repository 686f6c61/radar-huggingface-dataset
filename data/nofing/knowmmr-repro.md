# Nofing/knowmmr-repro

## Resumen

KnowMMR-repro es un repositorio de pesos publicado por el usuario Nofing que reproduce el modelo KnowMMR (Liu, Chen y Zhao, IJCAI 2020) para identificacion de causalidad entre eventos. Ante la ausencia de la entrada de ConceptNet en la version liberada, el modelo implementado es la variante de solo enmascaramiento (MMMR): dos codificadores BERT-base-uncased, uno procesa la frase original y otro la frase con los eventos enmascarados.

El repositorio contiene los pesos en fp16 de la epoca concreta cuyos resultados fueron evaluados en cada fold, no todas las epocas. Se cubren cuatro configuraciones de datos: EventStoryLine v1.0 con la preparacion original del autor y con una version corregida de los pares, y Causal-TimeBank con folds por decimos aleatorios y con folds por documento.

Su relevancia es fundamentalmente academica y de reproducibilidad: permite verificar resultados publicados (F1 de 53,3 y 49,4 en ESC; 49,3 y 56,3 en CTB) sobre un modelo de 2 x BERT-base (aproximadamente 220 millones de parametros en total), sin proposito de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos codificadores BERT-base-uncased independientes (frase original y frase con eventos enmascarados) |
| Parametros totales | Aproximadamente 220 millones (2 x BERT-base, 110 M cada uno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de BERT-base) |
| Tipos de cuantizacion | No disponible (pesos liberados en fp16) |
| Idiomas soportados | Ingles (BERT-base-uncased); no se declaran otros |
| Licencia | other |
| Formato de pesos | PyTorch (`epoch<k>_fp16.pt`), diccionario con `epoch`, `model` y `model_mask` |

## Arquitectura y entrenamiento

El modelo sigue la formulacion MMMR de KnowMMR: dos instancias de BERT-base-uncased entrenadas de forma conjunta. La primera codifica la frase completa con los eventos marcados; la segunda codifica la misma frase con las menciones de evento enmascaradas. Las representaciones resultantes se combinan en un clasificador de pares de eventos para predecir si existe una relacion causal y su direccion.

El entrenamiento se realizo con el codigo original de los autores (repositorio EventCausalityIdentification, commit 0adcf22) sobre EventStoryLine v1.0 y Causal-TimeBank. No se especifica el numero de tokens de entrenamiento ni si se uso ajuste fino adicional (RLHF/DPO) mas alla del entrenamiento supervisado clasico. La innovacion metodologica es el enmascaramiento de eventos como senal de atencion contrastiva, sin ConceptNet.

## Capacidades

- Identificacion de causalidad entre pares de eventos en una misma frase (clasificacion binaria y direccional).
- Clasificacion de relaciones causales en dos ordenes (par original y par invertido) en la configuracion `orig`.
- Evaluacion reproducible por folds sobre EventStoryLine y Causal-TimeBank.
- Procesamiento en ingles unicamente.
- No dispone de generacion de texto, razonamiento abierto, codigo, matematicas, vision, tool calling ni modo de pensar (etiquetas think).
- No soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Reproduccion de resultados academicos: cargar los pesos con `torch.load` y evaluar sobre los folds publicados para verificar los F1 reportados (53,3/49,4 en ESC y 49,3/56,3 en CTB).
- Investigacion en extraccion de eventos causales: usar los dos codificadores como linea base en experimentos sobre deteccion de causalidad en noticias y narrativas.
- Analisis de narrativas en periodismo: identificar relaciones causa-efecto entre eventos dentro de una misma frase en articulos en ingles.
- Construccion de datasets etiquetados: emplear el modelo como anotador automatico preliminar de pares causales en corpus de eventos.
- Comparacion de metodologias: contrastar la variante MMMR (solo enmascaramiento) frente a la variante completa con ConceptNet en estudios de ablacion.
- Docencia y formacion: ejemplo practico de arquitectura basada en doble encoder BERT para tareas de clasificacion de relaciones.

## Benchmarks y rendimiento

Resultados F1 en pares dentro de la misma frase, media de folds, segun la model card:

| Dataset | Configuracion | F1 medio |
|---|---|---|
| EventStoryLine v1.0 | `orig` (preparacion del autor, ambos ordenes) | 53,3 |
| EventStoryLine v1.0 | `fix` (cada par una vez, mencion anterior primero) | 49,4 |
| Causal-TimeBank | `orig` (folds = decimos aleatorios) | 49,3 |
| Causal-TimeBank | `fix` (10 folds por documento, 183 documentos) | 56,3 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5-2 GB para los dos BERT-base (440 M parametros en fp16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: PyTorch (carga directa con `torch.load`), exportacion a ONNX o TorchScript; no hay pesos GGUF ni soporte documentado para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KnowMMR-repro (MMMR) | ~220 M (2 x BERT-base) | 512 tokens | Causalidad entre eventos | other | Hugging Face |
| KnowMMR completo (con ConceptNet) | ~220 M + conocimiento externo | 512 tokens | Causalidad entre eventos | no disponible | Codigo de autores en GitHub |
| BERT-base-uncased | 110 M | 512 tokens | Clasificacion general | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se conservan los pesos de una epoca por fold (la mejor segun la metrica indicada); no es posible reproducir el entrenamiento completo.
- El modelo opera unicamente sobre pares de eventos dentro de la misma frase; no cubre relaciones entre frases o documentos.
- Solo ingles; no se declaran otros idiomas.
- Licencia "other": no se especifican condiciones de uso comercial, por lo que debe consultarse el repositorio del autor antes de cualquier uso productivo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos en la clasificacion causal.
- No es un modelo de proposito general: no genera texto ni responde instrucciones.
- Los resultados dependen de la preparacion de datos (diferencias de hasta 7 puntos F1 entre `orig` y `fix` en CTB), lo que limita la comparabilidad directa.

## Enlaces

- Hugging Face: https://huggingface.co/Nofing/knowmmr-repro
- Codigo original de los autores: https://github.com/jianliu-ml/EventCausalityIdentification (commit 0adcf22)
- Paper de referencia: KnowMMR, Liu, Chen y Zhao, IJCAI 2020
