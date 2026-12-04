# xenix278/Tala-ICD10-gemma-3-4b-pt

## Resumen

Tala-ICD10-gemma-3-4b-pt es un ajuste fino supervisado del modelo base google/gemma-3-4b-pt, desarrollado por el usuario xenix278, orientado a la codificacion clinica automatica segun la clasificacion WHO ICD-10 en el contexto del sistema sanitario filipino. El modelo recibe una nota clinica breve escrita en ingles, tagalo, taglish, cebuano u otras lenguas filipinas, y devuelve exclusivamente un objeto JSON con los hallazgos detectados y su codigo ICD-10 asociado, sin los titulos oficiales de la OMS.

La relevancia del modelo radica en su especializacion: no es un asistente clinico general, sino una herramienta de apoyo a la decision para codificadores, enfermeros y medicos que necesitan traducir texto libre a codigos facturables o notificables, incluyendo las actualizaciones filipinas de 2016 que emplea PhilHealth. El modelo tiene 3.880.263.168 parametros, es de tipo texto unicamente (se elimino la torre de vision del Gemma 3 original) y se distribuye bajo licencia Gemma.

El ajuste se realizo con LoRA de rango 32 fusionado en los pesos del modelo base, e incorpora un conjunto de reglas explicitas de codificacion (no codificar hallazgos negados, codificar sintomas solo si ningun diagnostico los explica, marcar como UNMAPPABLE las enfermedades folkloricas). El modelo se presenta explicitamente como herramienta de apoyo y no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `Gemma3ForCausalLM`) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, tl, ceb, ilo, hil, war (entrenado en taglish, tagalo, ingles y cebuano; ilocano, hiligaynon y waray solo en test) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,8 GB |
| Modelo base | google/gemma-3-4b-pt |
| Pipeline | text-generation |
| Modalidad | texto unicamente (torre de vision eliminada) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Gemma 3 4B PT. Se entreno mediante ajuste fino supervisado con LoRA (r=32, alpha=64, dropout 0,05 sobre todas las proyecciones de atencion y MLP), 5 epocas, learning rate 5e-5 con decaimiento coseno, weight decay 0,01 y calculo de perdida solo sobre las completaciones. El entrenamiento se ejecuto en Adaption AutoScientist, que detuvo el proceso tras 2 de 3 iteraciones cuando el win rate del juez interno alcanzo 0,87 frente al objetivo de 0,70. Posteriormente el LoRA se fusiono en los pesos publicos de Gemma 3 4B PT y se elimino la torre de vision. El `config.json` emplea el formato per-layer rope, probado con transformers 5.13.0 y servido con vLLM 0.10.1.1.

Los datos de entrenamiento son completamente sinteticos. El conjunto v2 contiene 6.864 filas que cubren 146 condiciones y 144 codigos, construidas a partir de un lexico de 440 terminos clinicos y coloquiales, un generador de plantillas que conoce el codigo correcto antes de redactar la nota, y un proceso de reescritura natural (aproximadamente el 70% de las notas) mediante Gemma-SEA-LION-v4-27B-IT de AI Singapore. Un validador rechaza cualquier reescritura que elimine o anada condiciones, pierda negaciones o invente cifras. No se utilizaron datos reales de pacientes, en cumplimiento de la Philippine Data Privacy Act (RA 10173).

## Capacidades

- Generacion de JSON estructurado con hallazgos clinicos y codigos ICD-10 (solo codigos, sin titulos WHO).
- Codificacion de diagnosticos, impresiones y estados relevantes (fumador, embarazo).
- Aplicacion de reglas de codificacion: no codificar hallazgos negados o descartados, codificar sintomas solo si ningun diagnostico los explica.
- Deteccion de enfermedades folkloricas filipinas (pasma, binat, usog, lamig) y salida `UNMAPPABLE` con codificacion de sus sintomas reales.
- Comprension multilingue de notas en ingles, tagalo, taglish y cebuano (entrenado); ilocano, hiligaynon y waray presentes solo en evaluacion.
- Uso del template de chat `<bos>[INST] … [/INST]` con instruccion y nota en un unico turno de usuario.
- Decodificacion greedy (temperatura 0) recomendada por el autor.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Apoyo a la codificacion clinica en consultas de atencion primaria: el modelo transforma notas breves en taglish o cebuano en codigos ICD-10 verificables, reduciendo el tiempo de codificacion manual por parte de codificadores y enfermeros.
- Facturacion y reclamaciones PhilHealth: al emplear las actualizaciones filipinas de 2016 (por ejemplo, dengue `A97.x`), los codigos generados pueden revisarse y trasladarse a los formularios de case rates.
- Notificacion de enfermedades: las notas con diagnosticos notificables pueden procesarse para extraer codigos que alimenten sistemas de vigilancia epidemiologica, siempre con validacion humana.
- Triaje y preclasificacion en urgencias: dado un conjunto de notas de entrada, el modelo propone codigos que el personal sanitario confirma, agilizando la clasificacion inicial.
- Procesamiento por lotes de registros historicos: la salida JSON estricta permite integrar el modelo en pipelines que normalizan texto libre a codigos para analitica retrospectiva.
- Formacion de codificadores: el modelo sirve como referencia didactica que muestra que hallazgos se codifican y cuales se descartan segun las reglas, util para entrenar personal nuevo.
- Investigacion sobre multilingueismo clinico: permite estudiar como se comporta un modelo pequeno en lenguas filipinas de bajos recursos, con la advertencia de que el test no fue revisado por clinicos.

## Benchmarks y rendimiento

La informacion disponible describe la metodologia de evaluacion pero no incluye los valores numericos de los resultados. El conjunto de test consta de 83 notas y 125 hallazgos codificados, divididos en un slice A (33 extractos en ingles de ACI-Bench, CC BY 4.0) y un slice B (50 notas filipinas escritas por IA en tagalo, taglish, ingles, cebuano, ilocano, waray e hiligaynon, no revisadas por clinicos). La metrica empleada es F1 por hallazgo a nivel de categoria ICD-10 (tres primeros caracteres), junto con F1 de codigo exacto y la proporcion de codigos inexistentes. No se han publicado los valores de estas metricas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB en bfloat16; el autor indica que se ejecuta en una GPU de 16 GB.
- GPU recomendadas: una unica GPU de 16 GB o superior; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo con al menos 16 GB de VRAM; no se confirma su funcionamiento en GPUs de 8 GB sin cuantizacion, que no esta documentada.
- Despliegue: vLLM 0.10.1.1 validado por el autor; transformers 5.13.0 para carga directa. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tala-ICD10-gemma-3-4b-pt | 3,88 B | no disponible | Codificacion ICD-10 Filipinas | Gemma | Hugging Face |
| google/gemma-3-4b-pt (base) | 4 B aprox. | no disponible | Proposito general | Gemma | Hugging Face |
| Gemma-SEA-LION-v4-27B-IT | 27 B | no disponible | Multilingue del sudeste asiatico | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, especializacion y licencia.

## Limitaciones y advertencias

- El modelo es una herramienta de apoyo a la decision: no diagnostica, no es un dispositivo medico y no ha sido validado con registros reales de pacientes.
- No debe emplearse su salida para decisiones clinicas, de facturacion o de seguros automatizadas; toda salida requiere validacion por un codificador, enfermero o medico.
- El conjunto de test del slice B fue escrito por IA y no revisado por clinicos, lo que limita la validez de la evaluacion reportada.
- Riesgo de alucinacion: el autor recomienda parsear el JSON y verificar cada codigo contra una lista ICD-10 antes de usarlo.
- Cobertura limitada a 146 condiciones y 144 codigos; condiciones fuera de ese conjunto pueden no codificarse correctamente.
- Ilocano, hiligaynon y waray no estuvieron presentes en el entrenamiento, solo en test, por lo que su rendimiento en estas lenguas es incierto.
- Los datos de entrenamiento son sinteticos y generados por plantillas y reescritura automatica; pueden no reflejar la variabilidad y los errores de las notas clinicas reales.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use; el modelo es una version modificada no avalada por Google.
- El `config.json` requiere transformers 5.13.0 o superior; versiones 4.x pueden no leerlo.
- No se documentan sesgos especificos ni limitaciones de longitud de contexto en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xenix278/Tala-ICD10-gemma-3-4b-pt
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
- Adaption (plataforma de entrenamiento): https://adaptionlabs.ai
- Gemma-SEA-LION-v4-27B-IT (AI Singapore): no disponible en la informacion proporcionada
- ACI-Bench (origen del slice A): no disponible en la informacion proporcionada
