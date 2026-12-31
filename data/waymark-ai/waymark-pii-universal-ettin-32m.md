# waymark-ai/waymark-pii-universal-ettin-32m

## Resumen

Waymark Universal PII/PHI Redactor es un modelo de etiquetado de tokens (token classification) desarrollado por Waymark AI que detecta y enmascara informacion personal identificable (PII) y datos de salud protegidos (PHI) en texto. Se construye sobre el encoder ModernBERT `jhu-clsp/ettin-encoder-32m` con 32.048.301 parametros y se distribuye en un ONNX INT8 de 31,09 MB pensado para ejecutarse en cliente, incluido navegador via WebAssembly.

El modelo cubre 22 clases canonicas de PII en ocho idiomas (ingles, aleman, frances, espanol, italiano, neerlandes, sueco y polaco) y funciona en dos modos a coste de inferencia nulo: uno universal orientado a GDPR, PCI-DSS y casos financieros, legales y de RRHH, y otro orientado al Safe Harbor de HIPAA (45 CFR § 164.514(b)(2)) que enmascara las 15 clases activas con transformaciones especificas. Su relevancia radica en ofrecer redaccion de PII con licencia MIT, tamano reducido y despliegue local, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) sobre `jhu-clsp/ettin-encoder-32m`, cased |
| Parametros totales | 32.048.301 (32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 por canal en ONNX (31,09 MB); pesos safetensors en precision completa |
| Idiomas soportados | en, de, fr, es, it, nl, sv, pl |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, WebAssembly (INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 M de parametros con carcasa cased, adaptado a token classification para deteccion de entidades sensibles. Se distribuye una version ONNX cuantizada a INT8 por canal de 31,09 MB, con paridad de rendimiento verificada frente a la version full precision en los conjuntos de evaluacion del autor (100/100 y 120/120 casos en Suite A y Suite B).

El entrenamiento se realizo en 10 rondas de Generative Adversarial Recursive Self-Improvement (RSI), con un agente atacante independiente por ronda que expone puntos ciegos en dominios concretos (finanzas, PCI/IBAN/KYC, legal, DevOps/SQL/JSON, RRHH, seguros, salud, multilingue UE, documentos largos de ~2.600 caracteres y escenarios compuestos) y un agente defensor entrenado con datos sinteticos disjuntos. El dataset de entrenamiento es `waymark-ai/waymark-pii-universal-rsi-dataset`. Segun la model card, no se utilizo ningun dato de test o validacion de PIIMB ni datos no comerciales de `ai4privacy` en el entrenamiento, de modo que `ai4privacy-en`, `ai4privacy-multi`, `privy` y `mapa-eur-lex` son evaluaciones zero-shot.

## Capacidades

- Deteccion y redaccion de 22 clases canonicas de PII: nombres, direcciones, estados y paises, codigos postales, fechas, horas, edades, telefonos, correos electronicos, SSN e identificadores nacionales o fiscales, MRN, identificadores de planes de salud, cuentas bancarias/IBAN/SWIFT, tarjetas de credito y CVV, permisos de conducir/VIN/matriculas/pasaportes, URL/IP/MAC/cookies, organizaciones, ocupacion y estudios, demografia/genero/nacionalidad, honorificos y claves de API o secretos bearer.
- Modo dual sin coste extra: `mode="universal"` (GDPR, PCI-DSS, finanzas, legal, seguros, RRHH, DevOps) y `mode="hipaa_safe_harbor"` con transformaciones de Safe Harbor (`90+` para edades superiores a 89, truncado de ZIP a 3 digitos `XYZXX`/`000XX`, fechas solo con ano) preservando atributos clinicos y codigos ICD-10/CPT/DRG/NDC.
- Clasificacion de tokens con 8 idiomas: en, de, fr, es, it, nl, sv, pl.
- Inferencia en navegador: build ONNX INT8 de 31,09 MB compatible con WebAssembly.
- Integracion con la libreria transformers y endpoints compatibles.
- Pipeline `token-classification` y tipo `Token Classification`.

## Casos de uso

- Redaccion de PII en formularios y chats web en cliente: el build ONNX INT8 de 31,09 MB puede ejecutarse en navegador (WebAssembly), de modo que los datos se enmascaran antes de enviarse al servidor, reduciendo exposicion en pipelines sujetos a GDPR.
- Procesamiento de documentos sanitarios bajo HIPAA Safe Harbor: con `mode="hipaa_safe_harbor"`, el modelo aplica las transformaciones exigidas (edad agrupada en `90+`, ZIP truncado, fechas solo con ano) y conserva codigos ICD-10/CPT/DRG/NDC y farmacos biologicos.
- Cumplimiento financiero y PCI-DSS: deteccion de tarjetas de credito, CVV, IBAN/SWIFT y numeros de cuenta en registros de transacciones y correos, manteniendo el modulo dentro de la infraestructura.
- Depuracion de logs y repositorios DevOps: el benchmark `privy` (SQL, JSON, APIs) del que no se dispone como entrenamiento muestra deteccion de secretos bearer, API keys, IP/MAC y cookies para evitar fugas en logs.
- Anonimizacion de CVs y textos de RRHH: el modelo detecta nombres, ocupacion/estudios, demografia, correos y telefonos, permitiendo seudonimizar candidaturas antes de evaluacion.
- Procesamiento de contratos legales y asuntos de seguros: deteccion de direcciones, VIN, permisos de conducir, matricula y organizaciones en un mismo pase para inventariar informacion sensible en expedientes.

## Benchmarks y rendimiento

Datos publicados en la model card. La tarea PIIMB usa F2 oficial por solapamiento de caracteres con beta=2 sobre el split `sentences` (150.022 frases, 100 % del benchmark). El bit "Zero-Shot" indica ausencia de datos del baseline en el entrenamiento segun el autor.

| Tarea PIIMB oficial | Frases | Zero-Shot | F2 | F1 | Precision | Recall | FPR |
|---|---:|---:|---:|---:|---:|---:|---:|
| `gretel` (empresa, en) | 19.601 | No (solo train) | 98,63 % | 98,50 % | 98,27 % | 98,72 % | 0,63 % |
| `nemotron-pii` (multi-dominio, 55 tipos) | 77.907 | No (solo train) | 94,11 % | 95,73 % | 98,55 % | 93,06 % | 0,21 % |
| `ai4privacy-en` (general, en) | 18.538 | Si (100 %) | 93,49 % | 94,46 % | 96,12 % | 92,85 % | 1,07 % |
| `ai4privacy-multi` (6 idiomas UE) | 16.413 | Si (100 %) | 85,37 % | 84,60 % | 83,35 % | 85,89 % | 4,87 % |
| `privy` (Dev / SQL / JSON / API) | 5.363 | Si (100 %) | 73,73 % | 67,14 % | 58,44 % | 78,89 % | 4,11 % |
| `mapa-eur-lex` (legal multilingue UE) | 12.200 | Si (100 %) | 42,22 % | 35,16 % | 27,50 % | 48,74 % | 4,06 % |
| Macro EN4 (F2) | 121.409 | — | 89,99 % | — | — | — | — |
| Macro Avg6 (F2) | 150.022 | — | 81,26 % | — | — | — | — |

Conjuntos propios en holdout (fuente: model card):

| Suite congelada | Modo | Casos | Recall PII/PHI | Preservacion de codigo/no PII | Casos sin fuga |
|---|---|---:|---:|---:|---:|
| Waymark HIPAA Suite A | `hipaa_safe_harbor` | 100 | 100,00 % | 100,00 % | 100/100 (100,0 %) |
| Waymark HIPAA Suite B | `hipaa_safe_harbor` | 120 | 100,00 % | 100,00 % | 120/120 (100,0 %) |
| Waymark Healthcare All-8 Chaos | `hipaa_safe_harbor` | 320 | 100,00 % | 100,00 % | 320/320 (100,0 %) |
| Waymark Healthcare 14-Round Loophole Bank | `hipaa_safe_harbor` | 172 | 99,76 % | 99,54 % | 162/172 (94,2 %) |
| Waymark Universal 10-Round Loophole Bank | Dual | 120 | 98,37 % | 99,65 % | 93/120 (77,5 %) |

Progresion R01 a R10 segun la model card: Avg6 F2 pasa de 79,41 % a 81,22 % (85,37 % en la tabla completa) y EN4 F2 de 87,51 % a 89,81 %, mientras los casos sin fuga del banco universal suben de 4/12 a 93/120.

## Requisitos de hardware

- El artefacto principal es un ONNX INT8 de 31,09 MB, por lo que cabe con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090) y en CPU. No se han publicado requisitos minimos de VRAM especificos.
- Despliegue en navegador: build ONNX INT8 con WebAssembly; no requiere GPU.
- Opciones de despliegue: transformers (`token-classification`), runtime ONNX y WebAssembly, y endpoints compatibles segun la etiqueta `endpoints_compatible`. No se documentan recetas de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Los baselines citados en la model card (`piimb/pii-masking-benchmark`, `ai4privacy-en`, `ai4privacy-multi`, `privy`, `mapa-eur-lex`) son conjuntos de evaluacion, no modelos, y no se ofrecen cifras de competidores para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Rendimiento bajo en dominio legal multilingue UE: F2 de 42,22 % y precision de 27,50 % en `mapa-eur-lex` zero-shot, muy por debajo de las tareas en ingles.
- Rendimiento en `privy` (Dev/SQL/JSON/API) de F2 73,73 % con precision de 58,44 %: adecuado como primera capa pero no como unico control de secretos en produccion.
- Los casos sin fuga del banco adversarial universal son 93/120 (77,5 %), lo que indica que persisten fugas en entradas adversariales compuestas.
- Control de sesgo y evaluation de falsos positivos por clase: la model card no publica sesgos por grupo ni desglose por subseccion; la evaluacion completa solo se reporta por tarea PIIMB.
- Alucinacion: al ser un modelo de etiquetado de tokens, el riesgo no es de generacion de texto sino de falsos positivos y falsos negativos en la deteccion; en entornos regulados requiere validacion en el dominio concreto del usuario.
- Cobertura idiomatica limitada a ocho idiomas; no se anuncia soporte para otros idiomas (confianza no determinada fuera de ese conjunto).
- Licencia MIT: sin restriccion explicita de uso comercial en la informacion disponible, aunque se debe revisar la licencia del modelo base (`jhu-clsp/ettin-encoder-32m`, MIT) y del dataset de entrenamiento antes de produccion.
- Los resultados de las suites HIPAA y del banco adversarial proceden de conjuntos propios del autor (holdout interno), no de un test independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/waymark-ai/waymark-pii-universal-ettin-32m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de entrenamiento: https://huggingface.co/datasets/waymark-ai/waymark-pii-universal-rsi-dataset
- Benchmark PIIMB: https://huggingface.co/datasets/piimb/pii-masking-benchmark
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
