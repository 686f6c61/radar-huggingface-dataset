# olaphlol/invariantgym-gemma4-26b-smpo

## Resumen

InvariantGym SMPO es un adaptador LoRA de rango 128 desarrollado por el usuario olaphlol sobre el modelo base google/gemma-4-26B-A4B-it. Su propósito es muy específico: dado un contrato inteligente en Solidity y una descripción de tarea, generar un fichero de tests de Foundry capaz de detectar bugs reales en ese contrato. No es un modelo de propósito general, sino una especialización vertical entrenada para una única tarea de ingeniería de software.

El adaptador empaqueta dos etapas de entrenamiento en un mismo fichero. La primera etapa (SFT) es un adaptador de rango 64 destilado del propio modelo, denominado ck12 en la documentación. La segunda etapa (SMPO) aplica una época de optimización de preferencias con el entrenador SMPO de Halo, como un segundo LoRA de rango 64 sobre el modelo base con ck12 fusionado. Ambos LoRA comparten escala (alpha/rango = 2), por lo que se apilan exactamente en un único LoRA de rango 128 con alpha 256.

La relevancia del modelo radica en su metodología de evaluación: InvariantGym puntúa los tests generados mediante mutation testing (24 mutantes por contrato generados con Gambit), sin juez LLM ni llamadas a API. En un conjunto de test pre-registrado de 194 contratos nunca vistos, el adaptador alcanza una tasa media de mutantes detectados del 47,6%, frente al 33,7% del modelo base y el 42,0% del base con prompt fuerte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base es 26B) |
| Parametros activos | no disponible (el base es A4B, ~4B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA, rango 128, alpha 256) |

## Arquitectura y entrenamiento

El adaptador se construye sobre un modelo base de arquitectura transformer con mezcla de expertos (MoE), google/gemma-4-26B-A4B-it, con 26B parámetros totales y aproximadamente 4B activos por token. El adaptador en sí es un LoRA de rango 128 con alpha 256 (escala 2) que fusiona dos entrenamientos secuenciales. Los rangos 1-64 corresponden bit a bit al adaptador SFT ck12 (rango 64, autodestilado), y los rangos 65-128 corresponden al LoRA de SMPO. Servir el adaptador sobre el base computa lo mismo que servir el LoRA SMPO sobre el modelo fusionado, salvo por el redondeo bf16 de los pesos fusionados.

La etapa SFT se entrenó con datos autodestilados (dataset olaphlol/invariantgym-selfdistill-sft). La etapa SMPO se entrenó durante una época con el entrenador SMPO de Halo sobre 377 pares de preferencia (dataset olaphlol/invariantgym-smpo-pref) extraídos de episodios del propio conjunto de entrenamiento del modelo. El entrenamiento se realizó con Halo para la competición White Circle Halo, pista ft-gemma.

## Capacidades

- Generación de tests de Foundry en Solidity a partir de un contrato y una descripción de tarea.
- Razonamiento iterativo multi-turno: recibe la salida del compilador o de los tests y corrige el fichero, hasta tres turnos en total.
- Detección de bugs mediante suites de test que deben compilar y pasar sobre el contrato original y luego ejecutarse contra mutantes.
- Capacidad de escribir tests que pasan en el contrato original (10,5% de los episodios al primer intento; 53,8% al final del episodio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo general: no disponible; el bucle de corrección está acotado a tres turnos.
- Capacidades multilingües: solo inglés (en).
- Modo thinking: la evaluación se realizó con thinking desactivado; no se documenta comportamiento con thinking activo.

## Casos de uso

- Auditoría automatizada de contratos Solidity: dado un contrato de escrow, el adaptador genera una suite de Foundry que se ejecuta contra mutantes para medir su cobertura real de bugs, integrándose en un pipeline de CI previo a la auditoría manual.
- Generación de tests en pipelines de CI/CD: el adaptador produce ficheros de test que compilan y pasan sobre el contrato original en un 82,8% de los episodios, lo que permite automatizar la puerta de calidad de tests en repositorios Foundry.
- Refuerzo de suites existentes: para contratos con tests escasos, el modelo propone tests adicionales orientados a invariantes y casos límite, útiles en familias como máquinas de estado de escrow o recuento de votos.
- Formación y revisión de desarrolladores: el adaptador sirve como generador de ejemplos de tests de Foundry idiomáticos sobre contratos concretos, útil para revisar patrones de aserción y de fuzzing.
- Evaluación comparativa de modelos: al estar pre-registrado el protocolo de mutation testing, el adaptador puede usarse como referencia (baseline) para medir la calidad de otros modelos en generación de tests de Solidity.
- Investigación en optimización de preferencias: el adaptador documenta el apilamiento exacto de dos LoRA (SFT + SMPO) en un único fichero de rango 128, lo que sirve como caso de estudio reproducible para experimentos de alineamiento sobre modelos MoE.

## Benchmarks y rendimiento

Resultados del test pre-registrado: 194 contratos de cuatro familias nunca vistas en entrenamiento (escrow state machine, vote tally, interval map, fixed-point math), generados con semillas 9200-9249. Tres respuestas muestreadas por contrato (semillas de decodificación 0, 1 y 2; 582 episodios por brazo), temperatura 0,6, thinking desactivado.

| Métrica | base | base + prompt fuerte | ck12 (etapa 1) | este adaptador |
|---|---|---|---|---|
| Bugs detectados (kill rate medio) | 33,7% | 42,0% | 39,8% | 47,6% |
| Episodios con suite que pasa | 39,2% | 46,2% | 45,4% | 53,8% |
| Episodios con fichero que compila | 72,0% | 82,0% | 78,4% | 82,8% |
| Primer fichero pasa sobre el original | 5,0% | 8,6% | 9,3% | 10,5% |
| Turnos medios usados | 2,75 | 2,66 | 2,63 | 2,56 |

Diferencias pareadas en kill rate (bootstrap sobre contratos, 10.000 remuestreos; test de sign-flip pareado bilateral):

| Comparación | Diferencia | IC 95% | p |
|---|---|---|---|
| este adaptador vs ck12 | +7,8 | +3,1 a +12,4 | 0,0016 |
| este adaptador vs base + prompt fuerte | +5,6 | +0,3 a +10,8 | 0,043 |
| este adaptador vs base | +13,9 | +9,1 a +18,6 | 0,0001 |
| ck12 vs base | +6,1 | +1,6 a +10,5 | 0,0077 |
| ck12 vs base + prompt fuerte | -2,2 | -6,9 a +2,5 | 0,36 |

Por familia (kill rate medio sobre las tres semillas de decodificación):

| Familia | Contratos | base | prompt fuerte | ck12 | este adaptador |
|---|---|---|---|---|---|
| escrow state machine | 50 | 26,2% | 28,1% | 29,4% | 38,0% |
| fixed-point math | 44 | 33,7% | 68,2% | 48,4% | 58,1% |
| interval map | 50 | 36,2% | 39,1% | 43,3% | 46,8% |
| vote tally | 50 | 38,7% | 35,9% | 39,1% | 48,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador ocupa 0,2 GB, pero requiere cargar el modelo base google/gemma-4-26B-A4B-it (26B parámetros totales, ~4B activos).
- GPU recomendadas: no disponible para el modelo base en la información proporcionada.
- Cabe en GPU consumer: no disponible; depende de la cuantización del modelo base, que no se documenta.
- Opciones de despliegue: vLLM con soporte de adaptadores LoRA (usado en la evaluación del autor). Otras opciones (llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no disponible. Se documenta que vLLM con adaptador LoRA no devuelve las mismas muestras entre ejecuciones incluso con semilla fija.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Kill rate (mutation testing) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este adaptador (InvariantGym SMPO) | LoRA r128 sobre Gemma 4 26B-A4B | no disponible | 47,6% | apache-2.0 | Hugging Face |
| ck12 (InvariantGym selfdistill) | LoRA r64 sobre Gemma 4 26B-A4B | no disponible | 39,8% | no disponible | Hugging Face |
| base + prompt fuerte | Gemma 4 26B-A4B | no disponible | 42,0% | no disponible | Hugging Face |
| base (Gemma 4 26B-A4B) | 26B totales, ~4B activos | no disponible | 33,7% | no disponible | Hugging Face |

No se dispone de comparación con otros modelos especializados en generación de tests de Solidity en la información proporcionada.

## Limitaciones y advertencias

- El prompt fuerte (1.757 tokens de consejos de escritura de tests) supera al adaptador en la familia fixed-point math: 68,2% frente a 58,1%. La ventaja global del adaptador proviene de las otras tres familias y su intervalo apenas supera cero frente al prompt fuerte.
- La mayor parte de la mejora frente a ck12 es de validez (8,4 puntos más de episodios con suite que pasa); cuando la suite pasa, el kill rate es similar (88,5% frente a 87,8%).
- El adaptador se eligió sobre un conjunto distinto (191 contratos, una semilla de decodificación) donde el margen fue menor: +4,9 puntos sobre ck12 (48,8% vs 43,9%, IC -3,0 a +13,0).
- El muestreo no es reproducible entre ejecuciones: vLLM con adaptador LoRA no devuelve las mismas muestras con semilla fija. Reejecutar con semilla 0 dio 47,3% frente al 46,4% del test. Tres reentrenamientos de la etapa 2 con semillas 101, 202 y 303 dieron 55,8%, 50,6% y 50,4% con semilla 0, frente a 38,9% de ck12.
- Solo soporta inglés (en); no se documenta soporte multilingüe.
- Ámbito de aplicación muy estrecho: generación de tests de Foundry para contratos Solidity. No es un modelo de propósito general.
- Riesgo de alucinación: no cuantificado en la información disponible; el bucle de hasta tres turnos con feedback del compilador mitiga parcialmente los ficheros que no compilan.
- Licencia apache-2.0 para el adaptador; las condiciones del modelo base (google/gemma-4-26B-A4B-it) no se detallan en la información proporcionada y deben verificarse antes de uso comercial.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaphlol/invariantgym-gemma4-26b-smpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Adaptador SFT etapa 1 (ck12): https://huggingface.co/olaphlol/invariantgym-gemma4-26b-selfdistill
- Dataset de pares de preferencia (etapa 2): https://huggingface.co/datasets/olaphlol/invariantgym-smpo-pref
- Dataset SFT (etapa 1): https://huggingface.co/datasets/olaphlol/invariantgym-selfdistill-sft
- Writeup: https://huggingface.co/spaces/olaphlol/invariantgym-writeup
- Código, comando de evaluación y generador de contratos: https://github.com/itsolaph/halo/tree/work/competition
- Entrenador Halo: https://github.com/whitecircle/halo
