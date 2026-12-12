# olaphlol/invariantgym-gemma4-26b-smpo

## Resumen

InvariantGym SMPO LoRA para Gemma 4 26B-A4B es un adaptador LoRA de rango 128 desarrollado por el usuario olaphlol sobre el modelo base `google/gemma-4-26B-A4B-it`. Su proposito es muy concreto: leer un contrato Solidity y generar una suite de tests de Foundry capaz de detectar bugs en ese contrato. No es un modelo de proposito general, sino una especializacion afinada para una unica tarea dentro del dominio de la seguridad de contratos inteligentes.

El adaptador empaqueta dos etapas de entrenamiento en un solo fichero. La primera es un SFT con un adaptador de rango 64 auto-destilado (ck12), y la segunda es un entrenamiento de preferencias con el trainer SMPO de Halo, tambien de rango 64, sobre el modelo base con ck12 ya fusionado. Como ambas etapas comparten escala (alpha / rank = 2), se apilan exactamente en un unico LoRA de rango 128 con alpha 256, de modo que los rangos 1-64 son ck12 bit a bit y los rangos 65-128 corresponden al LoRA de SMPO.

La relevancia del modelo radica en su metodologia de evaluacion y en los resultados reportados. La puntuacion se obtiene mediante mutation testing sobre 24 mutantes generados con Gambit, sin juez LLM ni llamadas a API, y los resultados provienen de un test pre-registrado sobre 194 contratos de cuatro familias no vistas en entrenamiento. Frente al modelo base, el adaptador eleva la tasa media de mutantes detectados del 33,7 % al 47,6 %, con un intervalo de confianza del 95 % que excluye el cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Gemma 4 26B-A4B |
| Parametros totales | no disponible (adaptador LoRA de rango 128; el modelo base es 26B-A4B) |
| Parametros activos | no disponible (modelo base etiquetado como A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (MoE) segun la nomenclatura A4B del modelo base. El LoRA tiene rango 128 y alpha 256 (escala 2), y se compone de dos sub-adaptadores de rango 64 apilados. La etapa 1 (SFT) parte del adaptador auto-destilado ck12, entrenado sobre el dataset `olaphlol/invariantgym-selfdistill-sft`. La etapa 2 (SMPO) aplica una epoca de entrenamiento de preferencias con el trainer SMPO de Halo sobre 377 pares del dataset `olaphlol/invariantgym-smpo-pref`, construidos a partir de episodios del propio conjunto de entrenamiento del modelo.

La innovacion tecnica principal es la composicion exacta de ambas etapas en un unico fichero LoRA, valida porque comparten escala. El entrenamiento se realizo con Halo (repositorio `whitecircle/halo`) en el marco de la competicion White Circle Halo, track ft-gemma. La evaluacion se basa en mutation testing: la suite generada debe compilar y pasar sobre el contrato original, y despues se ejecuta contra 24 mutantes generados con Gambit; la puntuacion es la proporcion de mutantes detectados, con cero si la suite final no pasa sobre el original. El bucle de generacion permite hasta tres turnos, realimentando al modelo con la salida del compilador o de los tests.

## Capacidades

- Generacion de tests de Foundry (Solidity) a partir de un contrato y una descripcion de tarea.
- Razonamiento sobre invariantes y comportamiento esperado de contratos Solidity.
- Deteccion de bugs mediante construccion de suites que matan mutantes.
- Bucle iterativo de hasta tres turnos con realimentacion de errores de compilacion y de ejecucion de tests.
- Generacion de texto en ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, capacidades de agente general, vision ni audio.
- Modo thinking desactivado en la evaluacion reportada (no se documenta un modo thinking propio del adaptador).

## Casos de uso

- Auditoria automatizada de contratos Solidity: dado un contrato, el adaptador genera una suite de Foundry que se ejecuta contra mutantes para estimar la cobertura real de comportamiento y detectar invariantes no cubiertos.
- Integracion en pipelines de CI/CD de seguridad: la suite generada puede incorporarse como test de regresion en el repositorio del contrato, de modo que futuras modificaciones que rompan invariantes fallen en integracion continua.
- Pre-auditoria antes de una revision manual: el modelo produce una primera bateria de tests que el auditor humano revisa y amplia, reduciendo el tiempo dedicado a escribir casos base.
- Formacion y docencia en seguridad de smart contracts: las suites generadas sirven como ejemplos de tests de mutacion sobre familias concretas como escrow, votacion o matematica de punto fijo.
- Evaluacion comparativa de contratos: ejecutar la suite generada contra distintas versiones de un contrato para medir que cambios introducen regresiones de comportamiento.
- Investigacion en generacion de codigo verificable: el adaptador sirve como caso de estudio de SFT mas optimizacion de preferencias con recompensa objetiva (mutation testing) en lugar de juez LLM.
- Generacion de tests para familias especificas: el modelo muestra mejoras particulares en maquinas de estado de escrow (38,0 % frente al 26,2 % del base) y en vote tally (48,8 % frente al 38,7 %).

## Benchmarks y rendimiento

Resultados del test pre-registrado sobre 194 contratos de cuatro familias no vistas en entrenamiento (semillas 9200-9249), tres semillas de decodificacion por contrato (582 episodios por brazo), temperatura 0,6 y thinking desactivado:

| Metrica | base | base + prompt fuerte | ck12 (etapa 1) | este adaptador |
|---|---|---|---|---|
| Bugs detectados (kill rate medio) | 33,7 % | 42,0 % | 39,8 % | 47,6 % |
| Episodios con suite que pasa | 39,2 % | 46,2 % | 45,4 % | 53,8 % |
| Episodios con fichero que compila | 72,0 % | 82,0 % | 78,4 % | 82,8 % |
| Primer fichero pasa sobre el original | 5,0 % | 8,6 % | 9,3 % | 10,5 % |
| Turnos medios usados | 2,75 | 2,66 | 2,63 | 2,56 |

Diferencias pareadas en kill rate (bootstrap sobre contratos, 10.000 remuestreos, test de sign-flip bilateral):

| Comparacion | Diferencia | IC 95 % | p |
|---|---|---|---|
| este adaptador vs ck12 | +7,8 | +3,1 a +12,4 | 0,0016 |
| este adaptador vs base + prompt fuerte | +5,6 | +0,3 a +10,8 | 0,043 |
| este adaptador vs base | +13,9 | +9,1 a +18,6 | 0,0001 |
| ck12 vs base | +6,1 | +1,6 a +10,5 | 0,0077 |
| ck12 vs base + prompt fuerte | -2,2 | -6,9 a +2,5 | 0,36 |

Kill rate medio por familia (tres semillas de decodificacion):

| Familia | Contratos | base | prompt fuerte | ck12 | este adaptador |
|---|---|---|---|---|---|
| escrow state machine | 50 | 26,2 % | 28,1 % | 29,4 % | 38,0 % |
| fixed-point math | 44 | 33,7 % | 68,2 % | 48,4 % | 58,1 % |
| interval map | 50 | 36,2 % | 39,1 % | 43,3 % | 46,8 % |
| vote tally | 50 | 38,7 % | 35,9 % | 39,1 % | 48,8 % |

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en el repositorio; el coste real de inferencia lo determina el modelo base Gemma 4 26B-A4B.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (depende de la cuantizacion del modelo base de 26B-A4B).
- GPU recomendadas: no disponible; el modelo base requiere GPUs de clase servidor para precision completa.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Despliegue: el autor reporta uso de vLLM con adaptador LoRA, aunque advierte que vLLM con LoRA no devuelve las mismas muestras entre ejecuciones ni con semilla fija.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (kill rate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este adaptador (InvariantGym SMPO) | LoRA rango 128 sobre 26B-A4B | no disponible | 47,6 % | Apache 2.0 | Hugging Face |
| ck12 (etapa 1, self-distill) | LoRA rango 64 sobre 26B-A4B | no disponible | 39,8 % | no disponible | Hugging Face |
| Gemma 4 26B-A4B base | 26B-A4B | no disponible | 33,7 % | no disponible | Hugging Face |
| Gemma 4 26B-A4B + prompt fuerte | 26B-A4B | no disponible | 42,0 % | no disponible | Hugging Face |

No se dispone de comparaciones con otros adaptadores especializados en generacion de tests Solidity en la informacion proporcionada.

## Limitaciones y advertencias

- El prompt fuerte supera al adaptador en la familia de matematica de punto fijo (68,2 % frente a 58,1 %); la ventaja global del adaptador procede de las otras tres familias y su intervalo apenas supera el cero.
- La mayor parte de la mejora frente a ck12 se debe a validez (mas episodios terminan con suite que pasa), no a mejor deteccion por suite: cuando una suite pasa, mata el 88,5 % de mutantes frente al 87,8 % de ck12.
- El adaptador se selecciono sobre un conjunto distinto (191 contratos, una semilla) donde el margen fue menor (48,8 % frente a 43,9 %, IC -3,0 a +13,0); el 47,6 % del test pre-registrado es la cifra que debe citarse.
- El muestreo no es reproducible entre ejecuciones: vLLM con adaptador LoRA no devuelve las mismas muestras con semilla fija; una repeticion con semilla 0 dio 47,3 % frente al 46,4 % del test.
- Tres reentrenamientos de la etapa 2 con semillas 101, 202 y 303 dieron 55,8 %, 50,6 % y 50,4 % con semilla de decodificacion 0, frente al 38,9 % de ck12, lo que indica variabilidad apreciable entre entrenamientos.
- Solo soporta ingles segun la model card.
- Dominio muy restringido: no es un modelo generalista y su utilidad fuera de la generacion de tests Foundry para Solidity no esta documentada.
- Riesgo de alucinacion en la generacion de tests: suites que compilan pero no cubren invariantes relevantes, o que pasan por motivos incorrectos.
- No se documentan sesgos especificos ni evaluaciones de seguridad fuera del dominio de contratos.
- Licencia Apache 2.0 declarada para el adaptador; deben verificarse las condiciones del modelo base Gemma 4 para uso comercial en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaphlol/invariantgym-gemma4-26b-smpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Adaptador etapa 1 (self-distill): https://huggingface.co/olaphlol/invariantgym-gemma4-26b-selfdistill
- Dataset de pares de preferencia (etapa 2): https://huggingface.co/datasets/olaphlol/invariantgym-smpo-pref
- Dataset SFT (etapa 1): https://huggingface.co/datasets/olaphlol/invariantgym-selfdistill-sft
- Writeup: https://huggingface.co/spaces/olaphlol/invariantgym-writeup
- Codigo, comando de evaluacion y generador de contratos: https://github.com/itsolaph/halo/tree/work/competition
- Repositorio Halo: https://github.com/whitecircle/halo
