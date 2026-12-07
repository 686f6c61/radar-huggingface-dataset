# Santi4914/beto-prostata-ner-bs32

## Resumen

beto-prostata-ner-bs32 es un modelo de reconocimiento de entidades nombradas (NER) en espanol, afinado a partir de `dccuchile/bert-base-spanish-wwm-cased` (BETO), el modelo BERT preentrenado en espanol desarrollado por el grupo DCC de la Universidad de Chile. Lo publica el usuario Santi4914 en el contexto del Taller 2 de la asignatura de Procesamiento de Lenguaje Natural de la Universidad del Valle, y su dominio de aplicacion es especifico: la extraccion de entidades sobre un corpus de prostata.

Tecnicamente es un transformer encoder de tipo BERT con 109.276.437 parametros, entrenado durante 6 epocas con un tamano de batch de 32, siendo la sexta epoca la mejor. El autor reporta sobre el conjunto de prueba una precision de 0,9392, un recall de 0,9549 y un F1 de 0,9470, cifras que indican un ajuste fino correcto para la tarea concreta, aunque no hay informacion sobre el esquema de etiquetas ni sobre el volumen del dataset.

Su relevancia es limitada y acotada: se trata de un artefacto academico de dominio muy restringido (texto biomedical sobre prostata), sin model card detallada, sin licencia declarada y sin descargas ni validacion externa. Resulta util como referencia de ajuste fino de BETO para NER biomedico en espanol, pero no como componente listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERT-base, 12 capas) |
| Parametros totales | 109.276.437 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BETO admite 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (el modelo base es monolingue en espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `dccuchile/bert-base-spanish-wwm-cased`, un BERT-base preentrenado con enmascaramiento de palabras completas (whole word masking) sobre corpus en espanol. Sobre esa base se realiza un ajuste fino supervisado para la tarea de NER, con una cabeza de clasificacion token a token. El entrenamiento se ejecuto durante 6 epocas con batch de 32, y la mejor epoca segun la metrica de validacion fue la sexta, lo que sugiere que el modelo aun no habia saturado al final del entrenamiento programado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de prostata, el esquema de etiquetas (BIO/BILUO, tipos de entidad), la estrategia de validacion ni si se aplicaron tecnicas adicionales como DPO, RLHF o decodificacion especulativa (no aplicables en un encoder de clasificacion). Tampoco se documenta el uso de aumentacion de datos ni el desbalance de clases, factores criticos en NER biomedico.

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto en espanol del dominio de prostata.
- Clasificacion token a token: asigna una etiqueta a cada token de la secuencia de entrada.
- Extraccion de menciones de entidades para tareas de estructuración de informacion clinica o biomedica.
- No soporta generacion de texto: es un encoder discriminativo, no un modelo causal.
- No dispone de tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingues: no disponibles; el modelo base es monolingue en espanol.
- No incorpora modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en informes clinicos de urologia: el modelo puede etiquetar terminos relacionados con prostata en textos medicos en espanol, facilitando la estructuración de historiales.
- Preprocesamiento para pipelines de informacion biomedica: uso como primer paso para poblar bases de datos de entidades (enfermedades, tratamientos, pruebas) a partir de corpus textuales.
- Anonimizacion asistida: deteccion de menciones de entidades en documentos clinicos para su posterior enmascaramiento o revision manual.
- Investigacion academica en PLN clinico: punto de partida reproducible para comparar estrategias de ajuste fino de BETO en NER de dominio especifico.
- Etiquetado semiautomatico de corpus: generacion de preanotaciones que un revisor humano corrige, reduciendo el coste de anotacion.
- Clasificacion de menciones para busqueda facetada: indexar documentos por entidades detectadas para mejorar la recuperacion de informacion en repositorios medicos.
- Docencia y talleres de PLN: ejemplo practico de entrenamiento y evaluacion de un modelo NER en espanol con metricas reportadas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de prueba (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Precision | 0,9392 |
| Recall | 0,9549 |
| F1 | 0,9470 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109 M de parametros), mas activaciones y overhead; en la practica, menos de 2 GB para secuencias cortas.
- En fp16: aproximadamente 0,22 GB de pesos; cuantizacion a int8 reduce a unos 0,11 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo e incluso en CPU para cargas moderadas.
- Opciones de despliegue: Hugging Face Transformers (pipeline de token-classification), ONNX Runtime, TorchScript; tambien es posible convertirlo a GGUF para llama.cpp aunque no es el flujo habitual para encoders NER.
- Latencia y throughput: no disponibles; para un BERT-base en GPU moderna se espera un throughput de cientos a miles de secuencias cortas por segundo, pero no hay medicion publicada para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-prostata-ner-bs32 | 109,3 M | no disponible | NER dominio prostata | no disponible | Hugging Face (0 descargas) |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | ~110 M | 512 tokens | LM enmascarado espanol | no disponible en la informacion | Hugging Face, ampliamente usado |
| PlanTL-GOB-ES/bsc-bio-ehr-es | ~110 M | 512 tokens | NER biomedico espanol | no disponible en la informacion | Hugging Face |
| mrm8488/bert-spanish-cased-finetuned-ner | ~110 M | 512 tokens | NER general espanol | no disponible en la informacion | Hugging Face |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible, ya que no se han publicado evaluaciones cruzadas sobre el mismo conjunto de prueba.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre un corpus de prostata; su rendimiento fuera de ese dominio no esta caracterizado.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; es necesario contactar con el autor.
- Sin model card detallada: se desconoce el esquema de etiquetas, el tamano del dataset, la distribucion de clases y el proceso de validacion.
- Riesgo de sobreajuste: la mejor epoca fue la ultima (6), lo que sugiere que el entrenamiento podria no haber convergido o que no se agoto el presupuesto.
- Riesgo de alucinacion de entidades: como todo modelo discriminativo, puede asignar etiquetas erroneas en tokens ambiguos o en texto fuera de distribucion.
- Sesgos: no documentados; los sesgos del corpus de entrenamiento (probablemente limitado en variedad geografica y de registro) se heredan sin analisis.
- Limitacion idiomatica: el modelo base es monolingue en espanol; el rendimiento en otros idiomas no esta soportado.
- Sin validacion externa: cero descargas y cero likes; no hay evidencia de uso independiente ni de reproducibilidad.
- No apto para decisiones clinicas sin supervision humana: las salidas deben revisarse por personal cualificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santi4914/beto-prostata-ner-bs32
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio del proyecto BETO: https://github.com/dccuchile/beto
- Paper de BETO (Canete et al.): no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible
