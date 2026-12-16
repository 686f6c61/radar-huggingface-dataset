# werwedc/medmt-lora-adapters

## Resumen

MedMT LoRA & QLoRA Adapters es un repositorio de adaptadores PEFT y GGUF publicados por el usuario werwedc para una tarea muy concreta: traduccion biomedical de ucraniano a ingles. No es un modelo base, sino un conjunto de adaptadores LoRA/QLoRA entrenados sobre modelos de traduccion existentes (principalmente IndexTeam/Index-Translate-9B y, en menor medida, google/gemma-4-31B-it e INSAIT-Institute/MamayLM-Gemma-3-27B-IT-v2.0) como parte de una pipeline denominada medmt.

El repositorio recopila los pesos de los adaptadores en safetensors (formato PEFT) y en GGUF para llama.cpp, junto con configuraciones de entrenamiento y registros de ejecucion. Su interes radica en que documenta una solucion de traduccion especializada de dominio biomedico con resultados de competicion (puestos #1 y #2 en un leaderboard con puntuaciones de 81.51163 y 81.37796), lo que lo convierte en una referencia reproducible para quien necesite traducir literatura clinica ucraniana al ingles.

El alcance del recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni los requisitos de VRAM. El tamano total del repositorio es de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA/QLoRA (PEFT) sobre modelos transformer de traduccion; no se especifica la arquitectura interna del modelo base |
| Parametros totales | No disponible (alcance del recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA (entrenamiento); adaptadores GGUF para llama.cpp |
| Idiomas soportados | Ucraniano (uk) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) y GGUF (adapter.gguf) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino adaptadores de bajo rango (LoRA y QLoRA) aplicados sobre modelos base de traduccion. La mayoria de las variantes (M1 a M4 y DPO) se construyen sobre IndexTeam/Index-Translate-9B; dos variantes adicionales (g31_A y mamay27_A) se entrenan sobre google/gemma-4-31B-it e INSAIT-Institute/MamayLM-Gemma-3-27B-IT-v2.0 respectivamente, aunque en esos dos casos solo se incluyen configuraciones y registros, no los pesos completos.

El proceso de entrenamiento combina varias etapas: QLoRA de una epoca sobre los conjuntos train_a y train_b (494 pasos para M1), ampliaciones con pares adicionales (extra_pairs.csv, oa_pmc_uk.csv), una etapa de pulido sobre el corpus Visnyk con tasas de aprendizaje de 2e-5 y 5e-5, y una ronda de DPO iterativo (1.500 pares Visnyk) sobre el modelo M4. Para las variantes gemma-4-31B se empleo LoRA en bf16 con rango 16 y alpha 32 durante una epoca, y para MamayLM-Gemma-3-27B se ejecutaron 500 pasos en Modal B200 con una ponderacion de datos 2313-6693:2. No se detalla la composicion completa del dataset ni el numero total de tokens de entrenamiento.

## Capacidades

- Traduccion automatica de dominio biomedico del ucraniano al ingles.
- Aplicacion mediante adaptadores PEFT sobre modelos base de traduccion, lo que permite reutilizar el modelo base y cargar solo los pesos del adaptador.
- Compatibilidad con llama.cpp a traves de adaptadores en formato GGUF (adapter.gguf).
- Entrenamiento con QLoRA, lo que reduce los requisitos de memoria durante el ajuste.
- Ajuste fino adicional mediante DPO iterativo para alinear las traducciones con preferencias.
- No se documentan capacidades de generacion general, razonamiento, codigo, vision, tool calling ni agentes; el pipeline esta orientado exclusivamente a traduccion.

## Casos de uso

- Traduccion de articulos clinicos ucranianos a ingles: los adaptadores M1-M4 permiten traducir literatura medica en ucraniano a ingles manteniendo terminologia especializada, gracias al ajuste sobre corpus biomedicos y al pulido con el corpus Visnyk.
- Localizacion de historiales y notas clinicas: el modelo puede procesar textos medicos ucranianos y generar su equivalente en ingles para equipos internacionales o sistemas de informacion hospitalaria.
- Preparacion de datasets bilingues para investigacion: los adaptadores permiten generar traducciones de referencia que luego se revisan y se incorporan a corpus paralelos de dominio medico.
- Integracion en pipelines de traduccion con llama.cpp: al disponer de adaptadores GGUF, se pueden cargar sobre el modelo base en despliegues locales o en entornos con recursos limitados.
- Reproduccion de resultados de competicion: el repositorio incluye configuraciones y registros que permiten reproducir las puntuaciones del leaderboard (81.51163 y 81.37796) para validar metodologias de ajuste fino.
- Ajuste fino adicional sobre nuevos dominios: al ser adaptadores LoRA/QLoRA, un equipo puede reentrenarlos sobre pares propios de un subdominio medico concreto sin tocar el modelo base.
- Evaluacion comparativa de estrategias de alineacion: las variantes M1-M4 y DPO permiten estudiar el efecto de ampliar datos, pulir con Visnyk y aplicar DPO iterativo sobre la calidad de traduccion.

## Benchmarks y rendimiento

Los datos disponibles son puntuaciones de validacion sobre 90 ejemplos y resultados de leaderboard de Kaggle para algunas variantes:

| Variante | Modelo base | Val (/90) | Kaggle LB |
|---|---|---:|---:|
| M1_index9b_qlora | Index-Translate-9B | 71.46 | 80.04600 |
| M2_index9b_4journals | Index-Translate-9B | 70.47 | No disponible |
| M3_index9b_4journals_synth | Index-Translate-9B | 70.56 | No disponible |
| M4_index9b_visnyk_polish_v1 | Index-Translate-9B | 70.34 | No disponible |
| M4_index9b_visnyk_polish_v2 | Index-Translate-9B | 70.58 | 80.15133 |
| M4_dpo_r1 | Index-Translate-9B | 71.27 | 79.70248 |
| g31_A_metadata | gemma-4-31B-it | 72.52 | 80.60911 |
| mamay27_A_metadata | MamayLM-Gemma-3-27B-IT-v2.0 | 71.98 | 80.48510 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (0,9 GB) corresponde a adaptadores y configuraciones, no a pesos completos del modelo base; no se debe inferir VRAM a partir del recuento de parametros, que esta sin verificar.
- GPU recomendadas: no disponible para los adaptadores; el entrenamiento de las variantes gemma-4-31B y MamayLM-Gemma-3-27B se realizo en Modal B200, lo que indica requisitos de gama alta para el ajuste de los modelos base.
- Cabe en GPU de consumo: no disponible; depende del modelo base sobre el que se cargue el adaptador (Index-Translate-9B, gemma-4-31B-it o MamayLM-Gemma-3-27B-IT-v2.0).
- Opciones de despliegue: llama.cpp mediante los adaptadores GGUF incluidos; PEFT/safetensors para cargar los adaptadores sobre el modelo base en frameworks compatibles con Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar estos adaptadores con alternativas de la misma categoria (traduccion biomedica ucraniano-ingles con ajuste fino). Las unicas referencias internas son las propias variantes del repositorio, comparadas en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El repositorio contiene adaptadores, no modelos completos: para usarlos es imprescindible cargar el modelo base correspondiente (IndexTeam/Index-Translate-9B, google/gemma-4-31B-it o INSAIT-Institute/MamayLM-Gemma-3-27B-IT-v2.0), cada uno con su propia licencia y requisitos.
- Cobertura linguistica limitada a ucraniano e ingles; no se documenta soporte para otros idiomas.
- Dominio restringido a traduccion biomedica; no se documentan capacidades generales de generacion, razonamiento o codigo.
- Riesgo de alucinacion y errores terminologicos en textos medicos: no se han publicado evaluaciones estandar (BLEU, COMET, evaluacion humana) en la informacion disponible.
- El alcance del recuento de parametros no esta verificado y no debe usarse para estimar tamano de pesos ni VRAM.
- Las variantes g31_A y mamay27_A solo incluyen configuraciones y registros, no los pesos de los adaptadores; no son directamente utilizables sin reentrenar.
- La licencia Apache 2.0 cubre los adaptadores publicados, pero el uso comercial depende tambien de la licencia de los modelos base.
- El repositorio tiene un uso muy bajo (5 descargas, 0 likes) y fue creado y actualizado el mismo dia (16 de diciembre de 2026), por lo que no hay evidencia de validacion externa ni mantenimiento continuado.
- Los resultados de leaderboard corresponden a una competicion concreta y no garantizan el rendimiento en otros dominios o distribuciones de datos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/werwedc/medmt-lora-adapters
- Repositorio GitHub del pipeline: https://github.com/werwedc/medmt
- Dataset asociado: https://huggingface.co/datasets/werwedc/medmt-data
- Modelo base principal: https://huggingface.co/IndexTeam/Index-Translate-9B
- Modelo base g31_A: https://huggingface.co/google/gemma-4-31B-it
- Modelo base mamay27_A: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-27B-IT-v2.0
