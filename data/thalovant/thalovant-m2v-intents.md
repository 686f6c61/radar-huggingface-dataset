# thalovant/thalovant-m2v-intents

## Resumen

thalovant-m2v-intents es un clasificador de intenciones basado en embeddings estaticos (model2vec) desarrollado por thalovant para el ecosistema del hub Thalovant, construido sobre el pipeline de voz ovos-m2v-pipeline. El modelo mapea una frase de usuario a una de 391 etiquetas con formato `<skill_id>:<intent>`, correspondientes a las skills registradas en la flota y a otros intents de los hubs (persona, lectura, wikihow). No genera texto: es un clasificador puro de text-classification.

Tecnicamente parte de Jarbas/m2v-256-distiluse-base-multilingual-cased-v2, un modelo de embeddings estaticos de 256 dimensiones derivado de distiluse-base-multilingual-cased-v2, afinado con el entrenador de clasificadores de model2vec. El resultado son 30.577.920 parametros en formato safetensors, con inferencia muy barata al no requerir atencion ni decodificacion autoregresiva.

Su relevancia practica esta en el enrutado de intenciones multilingue a gran escala: cubre 68 idiomas con una precision de intencion del 91,7 % y de skill del 96,4 % sobre 101.744 filas retenidas, y se integra en el ecosistema OVOS para asistentes de voz. La licencia Apache 2.0 y su tamano lo hacen desplegable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec) sobre distiluse-base-multilingual-cased-v2, con cabeza de clasificacion |
| Parametros totales | 30.577.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el modelo es de embeddings estaticos) |
| Idiomas soportados | 68 idiomas en la evaluacion (incluye en-US, en-GB, es-ES, es-AR, es-MX, de-DE, fr-FR, pt-BR, it-IT, ca-ES, gl-ES, eu-ES, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria model2vec) |

## Arquitectura y entrenamiento

El modelo es un clasificador sobre embeddings estaticos: en lugar de un transformer autoregresivo, utiliza representaciones de frase precomputadas de 256 dimensiones generadas por el modelo base m2v-256 (destilado de distiluse-base-multilingual-cased-v2). Sobre esas representaciones se entrena una cabeza de clasificacion con el trainer de clasificadores de model2vec, lo que permite inferencia en CPU con coste muy bajo y sin atencion cuadratica.

El entrenamiento se realizo sobre un corpus de la flota de 526.663 filas, con un maximo de 512 frases por etiqueta e idioma (los intents en ingles del pipeline de lectura por si solos superan los miles); `index.json` conserva las 571.576 frases del corpus completo. La evaluacion se hizo sobre 101.744 filas retenidas cuyos textos, en cualquier idioma, y cuya linea de intencion estan ausentes de las 424.919 filas de entrenamiento de un modelo de evaluacion. Los pesos publicados se reentrenaron con la misma receta sobre todas las filas, de modo que las frases existentes de cada skill forman parte del conjunto de entrenamiento del modelo publicado. El autor documenta umbrales por idioma en `training.json` para mantener las falsas alarmas por debajo del 1,0 %.

## Capacidades

- Clasificacion de intenciones: asigna una frase a una de 391 etiquetas `<skill_id>:<intent>` del hub Thalovant.
- Clasificacion a nivel de skill: identifica la skill responsable ademas del intent concreto (96,4 % de precision de skill en retenido).
- Multilingue: evaluado en 68 idiomas, con variantes regionales (en-US, en-GB, en-AU, es-ES, es-AR, fr-FR, fr-CA, de-DE, de-AT, de-CH, pt-BR, pt-PT, etc.).
- Integracion con OVOS: pensado para configurarse con `"mode": "classifier"` en ovos-m2v-pipeline.
- Herramienta de validacion: `thalovant-skillkit check` usa `index.json` para detectar frases duplicadas entre skills y consultar al clasificador sobre el resto, sin que las frases salgan de sus repositorios privados.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de intenciones en asistentes de voz OVOS: el modelo recibe la transcripcion del usuario y devuelve la skill y el intent que deben atenderla, sustituyendo heuristicas o reglas por un clasificador entrenado con el corpus real de la flota.
- Validacion de calidad de skills en CI: `thalovant-skillkit check` emplea `index.json` y el clasificador para fallar una skill que publica una frase ya poseida por otra skill, integrable en pipelines de integracion continua del hub.
- Asistencia multilingue en produccion: con 68 idiomas evaluados y precision mediana del 91,1 %, permite desplegar un mismo enrutador para usuarios en es-ES, ca-ES, gl-ES, eu-ES, en-US, de-DE, fr-FR y pt-BR sin modelos por idioma.
- Clasificacion en dispositivos con recursos limitados: al ser embeddings estaticos de 30,5 M de parametros, la inferencia es viable en CPU y en entornos sin GPU, adecuada para asistentes embebidos o edge.
- Analisis de corpus de dialogos: clasificar grandes volumenes de transcripciones para medir que intenciones se usan, detectar huecos de cobertura y priorizar el desarrollo de nuevas skills.
- Deteccion de solapamientos entre skills: antes de publicar una skill nueva, comparar sus frases contra el indice del corpus para evitar colisiones de enrutado con skills existentes.
- Enrutado previo en pipelines de lectura o persona: las etiquetas incluyen los intents de los pipelines de persona y lectura y de wikihow, lo que permite derivar la peticion al subpipeline correspondiente.

## Benchmarks y rendimiento

Resultados sobre 101.744 filas retenidas (texto e intent ausentes del entrenamiento del modelo de evaluacion):

| Metrica | Valor |
|---|---|
| Precision de intencion (global) | 91,7 % |
| Precision de skill (global) | 96,4 % |
| Precision de intencion (mediana por idioma) | 91,1 % |
| Idiomas con precision de intencion < 80 % | 8 |
| Frases retenidas asignadas a otra skill con confianza >= 0,9 | 0,7 % |

Resultados por idioma seleccionados:

| Idioma | Filas | Intencion | Skill | Falsas alarmas | Umbral |
|---|---:|---:|---:|---:|---:|
| en-US | 3789 | 95,7 % | 97,6 % | 0,5 % | 0,9 |
| en-GB | 3065 | 95,5 % | 97,6 % | 0,6 % | 0,9 |
| es-ES | 2865 | 97,4 % | 98,6 % | 0,1 % | 0,9 |
| es-AR | 1987 | 98,2 % | 98,7 % | 0,2 % | 0,9 |
| ca-ES | 2172 | 92,7 % | 97,5 % | 0,2 % | 0,9 |
| gl-ES | 2744 | 98,0 % | 99,1 % | 0,1 % | 0,9 |
| eu-ES | 1453 | 85,3 % | 92,4 % | 2,1 % | 0,98 |
| de-DE | 2756 | 91,3 % | 96,2 % | 0,6 % | 0,9 |
| fr-FR | 4017 | 92,8 % | 97,0 % | 0,7 % | 0,9 |
| pt-BR | 823 | 93,9 % | 96,6 % | 0,5 % | 0,9 |
| it-IT | 2768 | 93,1 % | 96,8 % | 0,6 % | 0,9 |
| ar-SA | 831 | 77,5 % | 86,8 % | 3,1 % | 0,98 |
| ko-KR | 1284 | 74,1 % | 94,5 % | 0,6 % | 0,9 |
| hu-HU | 886 | 79,8 % | 92,7 % | 0,9 % | 0,9 |
| lv-LV | 693 | 82,4 % | 88,9 % | 2,5 % | 0,99 |

Idiomas que requieren un umbral superior a 0,9 para mantener las falsas alarmas bajo el 1,0 %: ar-SA (0,98), az-AZ (0,95), cs-CZ (0,94), el-GR (0,95), et-EE (0,96), eu-ES (0,98), he-IL (0,94), lv-LV (0,99), pl-PL (0,94), ro-RO (0,94), sk-SK (0,92), sv-FI (0,92), sv-SE (0,92), sw-KE (0,97), th-TH (0,96), tr-TR (0,92).

## Requisitos de hardware

- VRAM estimada: el modelo tiene 30,5 M de parametros; en fp32 ocupa aproximadamente 122 MB y en fp16 unos 61 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) es mas que suficiente y aporta margen de sobra.
- Cabe en GPU consumer: si, en todas, e incluso en dispositivos de baja potencia.
- Opciones de despliegue: libreria model2vec (`StaticModelPipeline`), integracion en ovos-m2v-pipeline en modo `"classifier"`. El autor no documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible en la informacion proporcionada; al tratarse de embeddings estaticos, el coste por frase es muy bajo comparado con un transformer autoregresivo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable. Comparativa cualitativa con alternativas de la misma categoria (clasificadores de intenciones para asistentes):

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| thalovant-m2v-intents | 30,5 M | no disponible | Apache 2.0 | Embeddings estaticos + cabeza de clasificacion, 391 etiquetas, 68 idiomas |
| Clasificadores basados en transformers (p. ej. fine-tune de distiluse) | mayor (cientos de millones) | limitado por el encoder | variable | Encoder transformer con atencion, mayor coste de inferencia |
| Reglas o heuristicas de enrutado en OVOS | 0 | no aplica | no aplica | Sin aprendizaje; fragil ante variacion linguistica |

## Limitaciones y advertencias

- No existe etiqueta "ninguna de estas": una frase sobre algo que ninguna skill hace recibe igualmente la etiqueta de la skill mas cercana, a menudo con alta confianza. Es un riesgo de enrutado erroneo silencioso.
- Riesgo de falsas alarmas: el 0,7 % de las frases retenidas se asignan a otra skill con confianza >= 0,9; en algunos idiomas (ar-SA, eu-ES, lv-LV) la tasa supera el 1,0 % salvo que se aplique un umbral especifico por idioma.
- Rendimiento desigual por idioma: 8 idiomas quedan por debajo del 80 % de precision de intencion, con casos como ko-KR (74,1 %), ar-SA (77,5 %), lt-LT (77,0 %) y hu-HU (79,8 %). En idiomas de bajos recursos como kab (64,3 %, 42 filas) la fiabilidad es baja.
- Sesgo de dominio: el corpus son frases de la flota Thalovant; el modelo puede degradarse fuera de ese dominio o con vocabulario muy alejado de las skills registradas.
- Fuga de datos en la version publicada: los pesos se reentrenaron sobre todas las filas, incluidas las frases existentes de cada skill, por lo que las metricas de retenido no reflejan el rendimiento sobre frases ya vistas.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso de licencia.
- No disponible: informacion sobre sesgos demograficos especificos, longitud de contexto maxima y cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thalovant/thalovant-m2v-intents
- Modelo base: https://huggingface.co/Jarbas/m2v-256-distiluse-base-multilingual-cased-v2
- Libreria model2vec: https://github.com/MinishLab/model2vec
- Ecosistema OVOS: https://github.com/OpenVoiceOS
