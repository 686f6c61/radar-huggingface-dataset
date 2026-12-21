# ViuAI/Murli-TTS-V3.0-Code

## Resumen

Murli TTS V3.0 es un repositorio de **codigo fuente entrenable** para un sistema de sintesis de voz (text-to-speech) orientado a narracion en hindi, hinglish e ingles, publicado por ViuAI bajo el identificador `ViuAI/Murli-TTS-V3.0-Code`. No se trata de un modelo con pesos preentrenados: la model card indica explicitamente que el repositorio no incluye pesos entrenados ni puntuaciones de calidad, y que la version 0.3.1 es una "research release" que requiere iniciar un entrenamiento nuevo, ya que los pesos y optimizadores anteriores son incompatibles.

El componente principal es una red acustica de aproximadamente 255,55 millones de parametros en su configuracion completa, con 20 bloques de flujo (flow blocks), atencion rotatoria (rotary attention), activaciones SwiGLU y normalizacion adaptativa compartida. El pipeline cubre desde la recoleccion y revision de datos (motor de coleccion 3, ejecutable en sesiones CPU de Kaggle) hasta el entrenamiento en GPU y la inferencia con escritura de WAV en streaming. La salida de audio se genera a 24 kHz mediante un decodificador Vocos sobre caracteristicas mel de 100 bins.

Su relevancia actual es limitada pero especifica: sirve como base reproducible para quien quiera construir un TTS multilingue hindi/ingles con control de hablante (512 slots) y estilo (6 IDs), con un flujo de datos auditado y separacion entre candidatos de revision y releases publicos. No es un modelo listo para produccion ni una alternativa directa a sistemas TTS comerciales ya entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red acustica basada en flujo con 20 flow blocks, atencion rotatoria, SwiGLU y normalizacion adaptativa compartida; decodificador Vocos a 24 kHz |
| Parametros totales | Aproximadamente 255,55 M en configuracion completa (la configuracion piloto tiene pesos distintos y menor tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (sintesis por frase o sentencia, sin memoria acustica entre frases) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (`hi`), ingles (`en`) y modo mixto hinglish (`mix`) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`); no se incluyen pesos entrenados en el repositorio |

## Arquitectura y entrenamiento

La red acustica emplea una arquitectura de flujo (flow matching) con 20 bloques, atencion rotatoria, SwiGLU y normalizacion adaptativa compartida, con un total de unos 255,55 millones de parametros en la configuracion completa. El modulo de pronunciacion combina heuristicas de modo automatico, un diccionario CMUdict para ingles, mapeos curados de fonemas hindi y un fallback por caracteres; para ingles se usa la primera entrada del diccionario y la mayoria de palabras hindi se resuelven por caracteres, por lo que el autor recomienda pasar `--reading` en textos ambiguos. El modulo de ritmo predice duraciones positivas por token mediante una expansion gaussiana monotona diferenciable, con supervision de duracion total y pistas de tono y energia; las fronteras internas se aprenden de forma indirecta.

El entrenamiento usa muestreo equilibrado de clips cortos a largos (0,8 a 10 segundos a 24 kHz o superior), acumulacion de gradientes, warmup, decaimiento inverso de raiz cuadrada, BF16 cuando esta soportado y EMA. No hay soporte multi-GPU. El pipeline de datos filtra y transforma audio sintetico de `nameissakthi/hindi-english-bilingual` (CC BY 4.0, generado con la voz Rani de AI4Bharat Indic Parler-TTS) cuando no se proporciona un manifiesto propio; con manifiesto, se exige JSON Lines UTF-8 con campos de audio, texto, modo, hablante, estilo, split, fuente, licencia y flag `approved`. El cargador rechaza duplicados de forma de onda y de texto normalizado, senales silenciosas o con clipping severo, y textos demasiado largos. La configuracion piloto selecciona 32 clips sinteticos cortos por modo (cuatro en held-out) y ejecuta 300 actualizaciones; la configuracion completa realiza cinco actualizaciones de ingenieria con una red mayor. El propio autor advierte que ninguna de las dos representa entrenamiento de produccion.

## Capacidades

- Sintesis de voz (text-to-speech) en hindi, ingles y modo mixto hinglish.
- Control de hablante mediante 512 slots de speaker ID (el piloto sintetico solo entrena el hablante 0 en estilo neutro).
- Control de estilo con seis IDs: neutral, story, calm, happy, sad y excited.
- Generacion de narracion por frase o sentencia con escritura de WAV en streaming, fundidos en fronteras y pausas ajustables.
- Modulo de pronunciacion con diccionario CMUdict para ingles, mapeos de fonemas hindi y fallback por caracteres, con opcion de forma hablada explicita mediante `--reading`.
- Prediccion de ritmo con duraciones por token, duracion total supervisada y pistas de tono y energia.
- Flujo de recoleccion y revision de datos ejecutable en CPU (acciones `check`, `collect`, `report`, `export`).
- Entrenamiento e inferencia en GPU mediante modulos Python (`murli.checks`, `murli.train`, `murli.infer`).
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- **Narracion de contenido educativo en hindi e ingles**: el modelo sintetiza frases independientes con estilos predefinidos (story, calm, happy) y pausas ajustables, adecuado para cursos o audiolibros donde cada frase se genera por separado y no se requiere coherencia acustica entre frases.
- **Prototipado de asistentes de voz bilingues**: con los modos `hi`, `en` y `mix` y 512 slots de hablante, un equipo puede entrenar una voz propia y evaluar la calidad antes de invertir en un sistema TTS comercial.
- **Investigacion sobre TTS hinglish**: el repositorio incluye pipeline de recoleccion, revision y exportacion de clips con manifiesto auditado (`approved`, `license`, `source`, `sha256`), lo que facilita experimentos reproducibles sobre code-switching hindi-ingles.
- **Generacion de voces para videojuegos o personajes**: los seis estilos y los slots de hablante permiten asignar voces y emociones distintas por personaje, siempre que se entrene con ejemplos suficientes de cada combinacion.
- **Construccion de un corpus TTS propio**: el motor de coleccion 3 y el plan de datos permiten recolectar, revisar y exportar clips licenciados desde Kaggle, separando candidatos de revision de releases publicos.
- **Evaluacion de decodificadores de audio**: el pipeline usa Vocos a 24 kHz sobre mel de 100 bins; el autor senala que una ruta nativa a 44,1 kHz requiere un decodificador compatible y evaluacion separada, por lo que el codigo sirve como banco de pruebas para comparar decodificadores.
- **Integracion en pipelines de sintesis por lotes**: la inferencia por frase con escritura de WAV en streaming permite generar narraciones largas fragmentadas sin mantener estado acustico entre frases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no incluye puntuaciones de calidad ni pesos entrenados, y que el piloto de 300 actualizaciones "puede producir ruido".

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. Con unos 255,55 M de parametros en la red acustica completa, la huella en precision completa seria del orden de 1 GB solo en pesos, pero no se documenta el consumo real ni el del decodificador Vocos.
- **GPU recomendadas**: no disponible. El autor menciona ejecucion en GPU de Kaggle para el piloto y BF16 cuando esta soportado, sin especificar modelos de GPU.
- **GPU de consumo**: no disponible; no se confirma que quepa en GPU consumer concretas.
- **Opciones de despliegue**: modulos Python propios (`murli.checks`, `murli.train`, `murli.infer`) y un notebook de Kaggle (`Murli_V3_Kaggle_Pilot.ipynb`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un TTS de este tipo).
- **Latencia y throughput**: no disponible. La model card afirma explicitamente que no hay afirmacion de latencia en tiempo real.
- **Otras restricciones**: sin soporte multi-GPU; el conjunto de trabajo de caracteristicas debe caber en el disco de Kaggle; la recoleccion en CPU se ejecuta en sesiones de Kaggle con Internet habilitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murli TTS V3.0 (ViuAI) | ~255,55 M (red acustica completa) | No disponible (sintesis por frase) | Sin benchmarks publicados | No disponible | Codigo fuente entrenable; sin pesos |
| AI4Bharat Indic Parler-TTS (voz Rani) | No disponible | No disponible | No disponible | No disponible | Usado como fuente de audio sintetico CC BY 4.0 en el piloto |
| Vocos mel 24 kHz (charactr) | No disponible | No disponible | No disponible | No disponible | Decodificador descargado por el pipeline |

La comparativa con alternativas de la misma categoria (TTS hindi/ingles entrenado) no esta disponible en la informacion proporcionada; los unicos sistemas citados son componentes auxiliares del propio pipeline.

## Limitaciones y advertencias

- **Sin pesos entrenados**: el repositorio solo contiene codigo; no hay modelo listo para usar ni puntuaciones de calidad.
- **Incompatibilidad de versiones**: los pesos y optimizadores anteriores a 0.3.1 no son compatibles; hay que iniciar un entrenamiento nuevo.
- **Piloto no representativo**: 32 clips sinteticos y 300 actualizaciones pueden producir ruido; el autor desaconseja aumentar los pasos sobre esa muestra como sustituto de un corpus revisado.
- **Sin memoria acustica entre frases**: cada frase se sintetiza de forma independiente, lo que puede generar discontinuidades en narraciones largas.
- **Sin garantia de tiempo real**: no se reclama latencia en tiempo real.
- **Pronunciacion limitada**: ingles usa la primera entrada de CMUdict y la mayoria de palabras hindi se resuelven por caracteres; textos ambiguos requieren `--reading`.
- **Fronteras internas aprendidas de forma indirecta** en el modulo de ritmo.
- **Cobertura de hablantes y estilos**: el piloto sintetico solo entrena el hablante 0 en estilo neutro; el resto de slots y estilos requiere datos propios.
- **Sin soporte multi-GPU**, lo que limita el escalado del entrenamiento.
- **Licencia no disponible**: no se puede confirmar si el uso comercial esta permitido; el flag `approved` del manifiesto registra una decision humana pero no valida derechos ni exactitud de transcripciones.
- **Riesgo de sesgo**: no se documenta analisis de sesgos; el audio sintetico de partida proviene de una unica voz (Rani de AI4Bharat Indic Parler-TTS).
- **Ruta de audio nativa a 44,1 kHz no soportada**: requiere decodificador compatible y evaluacion separada.
- **Dependencia de Kaggle**: el flujo documentado asume sesiones de Kaggle con Internet y `HF_TOKEN` en Kaggle Secrets.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ViuAI/Murli-TTS-V3.0-Code
- Dataset publico Murli-TTS-V3-Data: https://huggingface.co/datasets/ViuAI/Murli-TTS-V3-Data
- Dataset sintetico hindi-ingles (nameissakthi): https://huggingface.co/datasets/nameissakthi/hindi-english-bilingual
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Decodificador Vocos mel 24 kHz: https://huggingface.co/charactr/vocos-mel-24khz
- Script de recoleccion: https://huggingface.co/ViuAI/Murli-TTS-V3.0-Code/resolve/main/collect.py
- Documentos internos citados en la model card (no verificables desde la informacion proporcionada): `PROJECT_LOG.md`, `DATA_PLAN.md`, `CHANGELOG.md`, `SOURCES.csv`, `AUDIT.md`, `Murli_V3_Kaggle_Pilot.ipynb`
