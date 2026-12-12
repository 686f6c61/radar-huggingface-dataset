# zlaabsi/gemma4-26b-a4b-crypto-v4-merged

## Resumen

Gemma-4-26B-A4B Crypto-Frontier V4 (nombre interno `gemma4-v4-soup-dpo50`) es un ajuste fino del modelo `google/gemma-4-26B-A4B-it` orientado a criptografia y criptoanalisis, con enfasis en criptografia post-cuantica (PQC). Lo desarrolla el usuario independiente zlaabsi y se distribuye en Hugging Face bajo licencia Gemma. El modelo parte de la variante instructiva de Gemma 4 con arquitectura Mixture of Experts (MoE), segun se deduce de la nomenclatura "26B-A4B" (26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token).

El ajuste se realiza mediante un pipeline propio denominado "White Circle Halo 1.3.0", que combina SFT con ReST^EM protegido contra reinyeccion, DPO nativo causal y un "model soup" en el espacio de pesos. El resultado es un modelo especializado que, segun el autor, iguala o supera al modelo base en cinco suites de evaluacion selladas simultaneamente, con una mejora notable en la suite PQC-Frontier v2 (+17,64 puntos) manteniendo el rendimiento general.

Es relevante ahora porque demuestra una receta reproducible de post-entrenamiento sobre modelos MoE abiertos para dominios tecnicos muy especificos (criptografia), con tecnicas de mitigacion de deriva de expertos (0 % de deriva declarada en la rama base) y evaluacion en conjuntos sellados para evitar contaminacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26 mil millones (segun nomenclatura del modelo base) |
| Parametros activos | aproximadamente 4 mil millones (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma |
| Formato de pesos | safetensors (inferido del tamano del repositorio y del ecosistema Gemma; no confirmado en la model card) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base `google/gemma-4-26B-A4B-it`. El post-entrenamiento se estructura en dos ramas combinadas mediante un "model soup" en el espacio de pesos con pesos 0,50/0,50. La rama A (`gemma4-v4-dpo-s55`) parte de una version anterior (`gemma4-v3-from-soup55-merged`) y aplica SFT con ReST^EM protegido contra reinyeccion sobre `v4_sft.jsonl` (1.612 filas, LoRA solo en atencion con r=64, alpha=128, lr=2,5e-5, 1,5 epocas), seguido de DPO nativo causal sobre `v4_dpo.jsonl` (611 pares, beta=0,05, lr=1,0e-5, r=32, alpha=64, 2,0 epocas). La rama B (`gemma4-v4-dpo-base`) aplica DPO directamente sobre el modelo base con 0 % de deriva de expertos MoE declarada (611 pares, beta=0,04, lr=1,8e-5, r=64, alpha=128, 2,0 epocas).

La innovacion tecnica destacable es el uso de DPO con LoRA restringido a las capas de atencion para preservar los expertos MoE del modelo base, junto con la fusion de pesos entre una rama especializada y una rama anclada al base. No se detalla la composicion del dataset de entrenamiento ni el numero total de tokens utilizados.

## Capacidades

- Generacion de texto y razonamiento general, con rendimiento en MMLU-Pro del 76,67 % en la suite General 400.
- Razonamiento matematico: 85,33 % en MATH-500 en la misma suite.
- Seguimiento de instrucciones: 88,0 % en IFEval.
- Conocimiento criptografico: 91,85 % en el conjunto AICrypto MCQ (135 preguntas), con 97,56 % en criptografia simetrica, 97,37 % en asimetrica y 95,24 % en matematicas asociadas.
- Criptoanalisis aplicado: resolucion de retos CTF estaticos (13,51 % de exito global, 38,10 % en retos RSA).
- Criptografia post-cuantica: 39,17 % en la suite PQC-Frontier v2, con 80,0 % en la tarea T1.
- Soporte de tool calling: la suite reporta una metrica de `tool_call_tamper` del 11,67 %, lo que implica que el modelo maneja llamadas a herramientas.
- Razonamiento multi-turno: la evaluacion de CTF estatico se ejecuta en 8 turnos.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de retos criptograficos tipo CTF: el modelo resuelve retos estaticos de RSA con un 38,10 % de exito en 8 turnos, por lo que puede integrarse en plataformas de formacion o en herramientas de apoyo a competiciones de seguridad.
- Auditoria asistida de esquemas post-cuanticos: con un 39,17 % en PQC-Frontier v2 y 80 % en la tarea T1, sirve como primer filtro para revisar implementaciones de algoritmos PQC antes de una auditoria humana.
- Formacion tecnica en criptografia: su 91,85 % en preguntas de opcion multiple sobre criptografia simetrica, asimetrica y matematica lo hace util como tutor que genera explicaciones y cuestionarios.
- Asistente de documentacion de seguridad: puede redactar y revisar documentacion tecnica sobre primitivas criptograficas, apoyandose en su rendimiento en IFEval (88,0 %) para respetar formatos estrictos.
- Generacion de codigo de referencia criptografico: combinando tool calling y conocimiento del dominio, puede producir y validar fragmentos de codigo en pipelines de CI/CD, aunque requiere revision humana por el riesgo de errores sutiles.
- Triage de incidencias de seguridad: con contexto multi-turno y capacidad de razonamiento general (82,75 % en General 400), puede clasificar y priorizar alertas relacionadas con criptografia mal implementada.
- Investigacion en criptoanalisis asistido: como banco de pruebas para estudiar como los LLM abordan problemas de criptoanalisis, dado que el autor publica metricas detalladas por tarea.

## Benchmarks y rendimiento

| Suite | Base (`gemma-4-26B-A4B-it`) | V3 Champ | V4 Champ (`v4-soup-dpo50`) | Delta vs base |
|---|---:|---:|---:|---:|
| PQC-Frontier v2 (test) | 21,53 % | 39,31 % | 39,17 % (val) | +17,64 pts |
| General 400 (T=0) | 81,75 % | 81,75 % | 82,75 % | +1,00 pt |
| AICrypto MCQ (135, T=0) | 90,37 % | 88,89 % | 91,85 % | +1,48 pts |
| AICrypto Static CTF (74, 8 turnos) | 13,51 % | 8,11 % | 13,51 % | 0,00 pt (RSA +4,77 pts) |
| CryptoBench (54, T=0) | 88,89 % | 96,30 % | 88,89 % | 0,00 pt |

Desglose de la suite General 400: IFEval 88,0 %, MATH-500 85,33 %, MMLU-Pro 76,67 %. En PQC-Frontier v2: T1 80,0 %, T3 11,0 %, T4 31,67 %, 0,0 % de flags criticos y `tool_call_tamper` 11,67 %. Los resultados son los reportados por el autor; no se dispone de verificacion independiente.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Para un modelo MoE de 26 mil millones de parametros totales, la inferencia en precision completa requiere varios aceleradores de alta gama; las cifras concretas dependen de la cuantizacion, que no se documenta.
- GPU recomendadas: no disponible. Por tamano, cabria esperar A100/H100 de 80 GB para precision completa, pero no esta confirmado.
- Compatibilidad con GPU de consumo: no confirmada; depende de si se publican pesos cuantizados.
- Opciones de despliegue: no disponible. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B Crypto V4 | 26B totales / ~4B activos | no disponible | PQC-Frontier v2 39,17 %; AICrypto MCQ 91,85 % | Gemma | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | PQC-Frontier v2 21,53 %; AICrypto MCQ 90,37 % | Gemma | Hugging Face |
| gemma4-v3-dpo-strong (version previa del autor) | 26B totales / ~4B activos | no disponible | CryptoBench 96,30 %; PQC-Frontier v2 39,31 % | Gemma | Hugging Face |
| Otros modelos especializados en criptografia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se distribuye con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados.
- Las metricas proceden exclusivamente del autor y de suites propias o selladas; no se han replicado externamente.
- El rendimiento en criptoanalisis real es bajo en terminos absolutos: 13,51 % en CTF estatico y 11,0 % en la tarea T3 de PQC-Frontier v2. No es apto como sustituto de un analista humano.
- Riesgo de alucinacion en un dominio donde los errores sutiles son criticos: cualquier codigo o analisis criptografico generado debe revisarse manualmente.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Idiomas soportados: no disponible; no se confirma el comportamiento multilingue.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia Gemma antes de cualquier despliegue en produccion.
- No se documentan tipos de cuantizacion ni formatos de pesos alternativos, lo que limita el despliegue en hardware modesto.
- El pipeline de entrenamiento depende de una herramienta propietaria del autor ("White Circle Halo 1.3.0"), lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zlaabsi/gemma4-26b-a4b-crypto-v4-merged
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio o paper del pipeline "White Circle Halo": no disponible
- Demos o espacios asociados: no disponible
