# R0W8L/ministral3-8b-bountyforge-triage-lora

## Resumen

Ministral 3 8B BountyForge triage es un adaptador LoRA sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario R0W8L en el contexto de la White Circle Halo Competition (pista `ft-mistral`) y entrenado con el framework Halo. Resuelve un problema muy concreto del dominio de la seguridad ofensiva: el triaje de hallazgos de escáneres de secretos en programas de bug bounty. Según la model card, aproximadamente tres de cada cuatro coincidencias de las expresiones regulares de BountyForge no son credenciales reales, y casi todas las restantes son claves diseñadas para ser públicas.

El adaptador recibe un hallazgo (la regla, el valor y unos 200 caracteres de código circundante) y devuelve una de cuatro etiquetas —`real_secret`, `public_by_design`, `test_or_placeholder` o `false_positive`— junto con una razón de una línea. Se trata de un ajuste supervisado (SFT) con LoRA de rango 32 sobre las proyecciones de atención y MLP del modelo de lenguaje, con un coste de entrenamiento muy bajo (unos 18 minutos en una H100).

Su relevancia actual radica en que demuestra que un modelo de 8B ajustado de forma barata puede acercarse al rendimiento de modelos frontera propietarios en una tarea de clasificación estrecha y ejecutarse localmente, lo que reduce costes y evita enviar fragmentos de código potencialmente sensibles a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral 3 8B Instruct |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso max length 1.024 |
| Tipos de cuantizacion | adaptador en safetensors (BF16); existe un GGUF Q4_K_M fusionado de unos 5 GB en R0W8L/ministral3-8b-bountyforge-triage-GGUF |
| Idiomas soportados | no disponibles (la tarea esta orientada a codigo y texto en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio fusionado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 8B Instruct, un transformer decoder-only de Mistral AI. El ajuste es un LoRA SFT con rango 32 y alpha 64 sobre las proyecciones de atención y MLP del modelo de lenguaje, learning rate 1e-4 con schedule coseno, batch efectivo de 16, una época (827 pasos), longitud máxima de 1.024 tokens, pérdida calculada solo sobre la respuesta y semilla 42. El entrenamiento se ejecutó en una H100 en Modal durante aproximadamente 18 minutos, con una pérdida de entrenamiento que bajó de 2,66 a 0,24 y una pérdida de evaluación de 0,29.

El conjunto de datos es R0W8L/bountyforge-secret-triage, derivado de los hallazgos que reportan las expresiones regulares de BountyForge en JavaScript. El prompt de sistema y el formato del mensaje de usuario son parte integral del adaptador: el modelo espera exactamente los definidos en `bountyforge_triage/prompt.py` del fork de competición de Halo. No se menciona RLHF ni DPO; es SFT puro sobre una tarea de clasificación con justificación.

## Capacidades

- Clasificación de hallazgos de secretos en cuatro etiquetas: `real_secret`, `public_by_design`, `test_or_placeholder` y `false_positive`.
- Generación de una razón breve de una línea que justifica la etiqueta, útil para revisión humana.
- Lectura de contexto de código: procesa la regla del escáner, el valor detectado y unos 200 caracteres de código circundante.
- Especialización en JavaScript y en el formato de salida de BountyForge.
- Capacidades generales heredadas del modelo base (MMLU 68,2%, GSM8K 87,5% tras el ajuste), aunque no son el objetivo del adaptador.
- No se documenta soporte de tool calling, agentes ni multimodalidad específica para este adaptador.

## Casos de uso

- Triaje automatizado en programas de bug bounty: el adaptador filtra los hallazgos de BountyForge antes de que un cazador los revise, reduciendo el ruido en un 99,7% según la prueba en vivo, lo que permite centrar el esfuerzo manual en los candidatos reales.
- Integración en pipelines de CI/CD de seguridad: BountyForge puede invocar cualquier servidor compatible con la API de OpenAI mediante `--ai-triage`, de modo que el adaptador se despliega como servicio local y clasifica hallazgos en cada análisis sin enviar código a terceros.
- Revisión de repositorios públicos antes de reportar: el modelo distingue claves de SDK de cliente (públicas por diseño) de credenciales reales, evitando reportes falsos que dañan la reputación del investigador.
- Despliegue local con llama.cpp u Ollama: el GGUF Q4_K_M de unos 5 GB permite ejecutar el triaje en una estación de trabajo sin GPU dedicada de gama alta.
- Formación de analistas de seguridad: las razones generadas sirven como explicación didáctica de por qué una clave es pública o un marcador de posición.
- Prefiltrado en plataformas de gestión de vulnerabilidades: clasificar automáticamente los hallazgos entrantes para enrutar solo los `real_secret` a revisión humana.
- Investigación sobre ajuste fino eficiente: receta reproducible (LoRA r=32, una época, 18 minutos en H100) para adaptar modelos de 8B a tareas de clasificación de dominio estrecho.

## Benchmarks y rendimiento

Prueba en vivo sobre 349 hallazgos de JavaScript de sitios públicos de HackerOne, Bugcrowd e Intigriti, con etiquetas por voto mayoritario de tres modelos:

| Modelo | Precision | Ruido eliminado |
|---|---|---|
| Gemini 3.8 Flash | 97,7% | 100% |
| Claude Sonnet 5.5 | 96,6% | 100% |
| Este adaptador (8B, local) | 96,0% | 99,7% |
| Mistral Large | 92,6% | 98,6% |
| GPT-5.6 | 90,8% | 92,6% |
| Ministral 8B (API de Mistral) | 64,8% | 80,2% |
| Modelo base sin adaptador | 60,5% | 81,1% |
| Reglas de BountyForge | 18,6% | 22,1% |

Split de test completo (2.095 hallazgos: 1.698 plantados, 48 npm, 349 en vivo), greedy, 3 semillas:

| | Precision | Macro-F1 | Secretos reales detectados | Ruido eliminado |
|---|---|---|---|---|
| Modelo base | 63,7% | 0,612 | 95,6% | 69,5% |
| Este adaptador | 99,3% | 0,992 | 100,0% | 99,9% |

Capacidades generales (muestras con semilla, greedy): MMLU 67,8% → 68,2% (500 preguntas); GSM8K 90,0% → 87,5% (200 problemas, diferencia dentro de un error estándar).

## Requisitos de hardware

- Adaptador LoRA: 0,2 GB en disco; requiere cargar el modelo base BF16 completo (unos 16 GB de pesos) para inferencia con transformers y PEFT.
- VRAM estimada para el modelo base en BF16: alrededor de 16-18 GB, por lo que cabe en una RTX 4090 (24 GB) o A100/H100.
- GGUF Q4_K_M fusionado: unos 5 GB, ejecutable en GPU de consumo con 8 GB o en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers + PEFT, llama.cpp, Ollama y cualquier servidor compatible con la API de OpenAI (BountyForge usa `--ai-triage`).
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo tardó unos 18 minutos en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en vivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ministral 3 8B + LoRA) | 8B | no disponible | 96,0% | apache-2.0 | Hugging Face, local |
| Ministral 8B (API de Mistral) | 8B | no disponible | 64,8% | propietaria (API) | API de Mistral |
| Mistral Large | no disponible | no disponible | 92,6% | propietaria (API) | API de Mistral |
| Claude Sonnet 5.5 | no disponible | no disponible | 96,6% | propietaria (API) | API de Anthropic |
| Gemini 3.8 Flash | no disponible | no disponible | 97,7% | propietaria (API) | API de Google |

La ventaja diferencial del adaptador es la combinación de precisión cercana a modelos frontera con ejecución local y licencia Apache 2.0, a costa de estar especializado en un único formato de escáner.

## Limitaciones y advertencias

- Entrenado y evaluado solo sobre lo que reportan las expresiones regulares de BountyForge en JavaScript; otros escáneres producen salidas con forma distinta y el adaptador puede degradarse.
- Las etiquetas de la prueba en vivo son un voto de modelos, no revisión humana; en 18 fugas reales sospechosas el adaptador clasificó 14 como `real_secret` y las otras cuatro (dos tokens de bypass de captcha y dos claves de navegador de Google) son casos límite.
- Una etiqueta es una recomendación de triaje, no una prueba: un `real_secret` debe verificarse a mano antes de reportarlo, y las pruebas deben hacerse dentro de las reglas del programa.
- El adaptador espera exactamente el prompt de sistema y el formato de mensaje de `bountyforge_triage/prompt.py`; desviarse de ese formato puede degradar la clasificación.
- Riesgo de alucinación en la razón justificativa: la etiqueta puede ser correcta y la explicación incorrecta o inventada.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas: no se declaran idiomas soportados; la tarea está orientada a código y texto en inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Ministral 3 8B Instruct tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/R0W8L/ministral3-8b-bountyforge-triage-lora
- GGUF fusionado: https://huggingface.co/R0W8L/ministral3-8b-bountyforge-triage-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/R0W8L/bountyforge-secret-triage
- Framework Halo: https://github.com/whitecircle/halo
- Fork de competición con el prompt: https://github.com/romilp619/halo/tree/work/bountyforge_triage
- BountyForge Toolkit: https://github.com/romilp619/BountyForge-Toolkit
