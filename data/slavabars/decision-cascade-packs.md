# slavabars/decision-cascade-packs

## Resumen

`slavabars/decision-cascade-packs` es un repositorio de pesos de cabezas de decisión (decision heads) entrenadas para la librería [decision-cascade](https://github.com/slavabars/decision-cascade), desarrollada por el autor slavabars. No se trata de un modelo de lenguaje en el sentido habitual: no es un modelo `transformers` cargable con `AutoModel.from_pretrained` ni un pipeline estándar. El repositorio contiene únicamente los pesos de las cabezas de clasificación y un manifiesto, mientras que el codificador base (encoder) es un modelo separado referenciado mediante la variable de entorno `DECISION_MODEL_ID`.

El paquete resuelve el problema de la toma de decisiones calibrada y selectiva: dado un texto de entrada, produce decisiones tipadas (Noul, Choice, Score) con confianza calibrada, umbrales de escalado y un modelo de riesgo opcional. Está pensado para enrutamiento de modelos (model routing), cascadas de modelos (model cascades) y predicción selectiva con estimación de incertidumbre, lo que lo hace relevante para sistemas que necesitan decidir cuándo responder localmente y cuándo escalar a un modelo mayor o a un humano.

La librería asociada es la versión `v1.16.4`, y los pesos se publican bajo revisión `v1.5.0`. El repositorio ocupa 0.0 GB (solo pesos de cabezas y manifiesto), soporta inglés y ruso, y se distribuye con licencia Apache-2.0 para el código y los pesos de las cabezas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabezas de decisión (decision heads) sobre un codificador transformer externo; no es un modelo transformers autónomo |
| Parámetros totales | No disponible (solo se publican los pesos de las cabezas; el codificador base es externo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del codificador base: GPT-2 tiene 1024 tokens, GPT-2-medium 1024, distilgpt2 1024) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache-2.0 (código y pesos de cabezas); las licencias de los datasets subyacentes son independientes |
| Formato de pesos | Pesos de cabezas más `manifest.json`; no se especifica el formato exacto (probablemente safetensors o binario PyTorch, no confirmado) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo de lenguaje completo, sino un conjunto de cabezas de decisión entrenadas sobre las representaciones de un codificador transformer congelado o externo. Cada pack asocia un codificador base (GPT-2, GPT-2-medium o distilgpt2) con una dimensión de características (768 o 1024) y un conjunto de preguntas tipadas. Las decisiones se modelan en tres tipos: Noul (booleano), Choice (selección entre categorías) y Score (puntuación continua). La confianza se calibra y se exponen umbrales de escalado junto con un modelo de riesgo opcional.

Los packs se entrenan sobre distintos datasets: `email_triage`, `moderation`, `ag_news` (fancyzhx/ag_news), `routerbench_0shot` (withmartian/routerbench), `sql_routing` y un dataset sintético `support` en ruso. Las métricas de test (accuracy, Brier score medio y ECE medio) se almacenan en `manifest.json`, que también fija la versión de la librería, el commit git y el SHA-256 de cada archivo para reproducibilidad. No se detalla el número de tokens de entrenamiento, la composición exacta de los datasets ni si hubo RLHF/DPO; al ser cabezas de clasificación, el entrenamiento es supervisado con etiquetas.

La innovación principal es la integración de predicción selectiva y calibración conformal en un sistema de decisión tipado, con escalado basado en umbrales de confianza y un modelo de riesgo que permite enrutar decisiones costosas o inciertas a un modelo mayor o a revisión humana. El servicio puede servir todos los packs a la vez y selecciona uno según la firma de la pregunta y la dimensión de características.

## Capacidades

- Producción de decisiones tipadas: Noul (booleano), Choice (categoría) y Score (puntuación continua) con confianza calibrada.
- Estimación de incertidumbre y calibración (ECE, Brier score) para predicción selectiva.
- Enrutamiento de modelos (LLM routing) y cascadas de modelos con umbrales de escalado.
- Modelo de riesgo opcional para decisiones con coste asimétrico.
- Soporte de múltiples packs especializados: triaje de email, moderación, clasificación de noticias, enrutamiento SQL, soporte al cliente en ruso y enrutamiento de benchmarks.
- Capacidades multilingües limitadas a inglés y ruso (los packs `support-*` usan preguntas en ruso: `срочность`, `команда`, `причина`, `накал`, `эскалация`, `удержание`).
- Integración con un servicio HTTP (uvicorn + FastAPI) que sirve todos los packs simultáneamente.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto libre; es un sistema de clasificación/decisión, no un generador.

## Casos de uso

- Triaje de correo electrónico: el pack `email-gpt2` decide prioridad, categoría, si requiere respuesta y sentimiento, con confianza calibrada para escalar correos ambiguos a revisión humana. Adecuado por su accuracy de 0.925 en el split de test.
- Moderación de contenido: el pack `moderation-gpt2` clasifica categoría, acción, necesidad de revisión y severidad, con escalado automático de casos inciertos gracias a su ECE de 0.053.
- Enrutamiento de consultas a modelos LLM: el pack `routerbench-gpt2` decide si escalar, a qué ruta enviar y el beneficio esperado, permitiendo cascadas coste-eficientes entre modelos locales y remotos.
- Clasificación de noticias y análisis de negocio: los packs `public-*` sobre `ag_news` determinan tema, si es contenido de negocio y nivel técnico, útiles para filtrado y enrutamiento de contenido editorial.
- Enrutamiento de operaciones SQL: el pack `sql-gpt2` clasifica operación, complejidad, necesidad de revisión y riesgo con accuracy de 1.000 en test, adecuado para validación previa de consultas en pipelines de datos.
- Soporte al cliente en ruso: los packs `support-*` determinan urgencia, equipo, causa, intensidad, escalado y retención, permitiendo priorizar tickets y decidir escalados con confianza calibrada (accuracy 0.926 en `support-gpt2`).
- Predicción selectiva en producción: cualquier pack puede usarse para abstenerse de decidir cuando la confianza cae por debajo de un umbral, delegando en un humano o en un modelo mayor, lo que reduce el coste de errores.

## Benchmarks y rendimiento

Métricas publicadas en la model card (medidas en el split de test de cada pack; no garantizan rendimiento en dominios propios):

| Pack | Codificador | Dim | Dataset | Accuracy test | Brier medio | ECE medio |
|---|---|---:|---|---:|---:|---:|
| email-gpt2 | openai-community/gpt2 | 768 | email_triage | 0.925 | 0.120 | 0.042 |
| moderation-gpt2 | openai-community/gpt2 | 768 | moderation | 0.894 | 0.127 | 0.053 |
| public-distilgpt2 | distilgpt2 | 768 | ag_news | 0.879 | 0.159 | 0.055 |
| public-gpt2 | openai-community/gpt2 | 768 | ag_news | 0.880 | 0.158 | 0.045 |
| public-gpt2-medium | openai-community/gpt2-medium | 1024 | ag_news | 0.873 | 0.162 | 0.056 |
| routerbench-gpt2 | openai-community/gpt2 | 768 | routerbench_0shot | 0.548 | 0.457 | 0.057 |
| sql-gpt2 | openai-community/gpt2 | 768 | sql_routing | 1.000 | 0.000 | 0.000 |
| support-distilgpt2 | distilgpt2 | 768 | support | 0.868 | 0.128 | 0.071 |
| support-gpt2 | openai-community/gpt2 | 768 | support | 0.926 | 0.084 | 0.038 |
| support-gpt2-medium | openai-community/gpt2-medium | 1024 | support | 0.914 | 0.095 | 0.057 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el sistema no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada: muy baja, ya que solo se cargan las cabezas de decisión más el codificador base. Con GPT-2 (124M parámetros) o distilgpt2 (82M), la inferencia cabe en GPUs consumer de gama baja (4-6 GB) o incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para GPT-2; para GPT-2-medium (355M) se recomiendan 6-8 GB. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en GTX 1060 6GB, RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para cargas moderadas.
- Opciones de despliegue: servicio HTTP propio vía `uvicorn api.server.main:app`; la librería `decision-cascade` (pip) y `huggingface_hub` para descarga. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del codificador base y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| slavabars/decision-cascade-packs | Cabezas de decisión sobre codificador externo | No disponible (cabezas) | Depende del codificador (1024 en GPT-2) | Apache-2.0 | Hugging Face |
| Modelos de routing LLM (p. ej. RouteLLM, Martian router) | Enrutadores de consultas | No disponible | No disponible | Varía | No disponible en la información |
| Clasificadores GPT-2 fine-tuned | Clasificación de texto | 124M | 1024 | Varía | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada, por lo que la comparación se limita a categoría y licencia.

## Limitaciones y advertencias

- No es un modelo `transformers`: no se puede cargar con `AutoModel.from_pretrained` ni con `pipeline("decision")`; requiere la librería `decision-cascade` y un codificador base externo.
- Las métricas publicadas corresponden a los splits de test de cada pack y no dicen nada sobre dominios propios; es necesario calibrar con datos etiquetados propios antes de confiar en las tasas de escalado.
- Los packs `public-*` usan el dataset `ag_news`, cuya licencia es desconocida; el pack `routerbench-gpt2` usa un dataset con licencia no declarada, lo que puede limitar el uso comercial.
- Los packs `email-gpt2`, `moderation-gpt2` y `sql-gpt2` dependen de datasets upstream cuyas licencias deben consultarse por separado.
- Soporte lingüístico limitado a inglés y ruso; no hay soporte de castellano en los packs publicados.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí riesgo de calibración incorrecta fuera de distribución, lo que puede provocar escalados erróneos.
- No soporta tool calling, agentes multi-paso ni generación de texto; su uso está acotado a decisiones tipadas.
- El pack `routerbench-gpt2` muestra un accuracy de 0.548 y un Brier de 0.457, lo que indica baja fiabilidad en ese dominio concreto.
- La licencia Apache-2.0 cubre código y pesos de cabezas, pero no los datos de entrenamiento subyacentes.

## Enlaces

- Hugging Face: https://huggingface.co/slavabars/decision-cascade-packs
- Repositorio de la librería: https://github.com/slavabars/decision-cascade
- Dataset ag_news: https://huggingface.co/datasets/fancyzhx/ag_news
- Dataset routerbench: https://huggingface.co/datasets/withmartian/routerbench
- Codificador GPT-2: https://huggingface.co/openai-community/gpt2
- Codificador GPT-2-medium: https://huggingface.co/openai-community/gpt2-medium
- Codificador distilgpt2: https://huggingface.co/distilgpt2
