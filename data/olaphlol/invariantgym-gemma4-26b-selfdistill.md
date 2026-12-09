# olaphlol/invariantgym-gemma4-26b-selfdistill

## Resumen

InvariantGym self-distilled LoRA es un adaptador de bajo rango (rank 64) para el modelo base google/gemma-4-26B-A4B-it, publicado por el usuario olaphlol. Su proposito es muy concreto: leer un contrato inteligente en Solidity y generar una suite de tests en Foundry que detecte fallos reales en dicho contrato. El adaptador no modifica la arquitectura del modelo base; se aplica sobre el Gemma 4 26B-A4B instruct ya entrenado y se distribuye en formato PEFT/safetensors con licencia Apache 2.0.

El modelo se entrena mediante un bucle de auto-destilacion (self-distillation) sobre episodios generados por el propio Gemma 4, y se evalua con mutation testing: la suite generada debe compilar y pasar sobre el contrato original, y despues se ejecuta contra 24 mutantes creados con Gambit. La puntuacion es la proporcion de mutantes detectados (kill rate). No interviene ningun juez LLM ni llamada a API en la evaluacion.

La relevancia actual es doble: por un lado, demuestra que un ajuste fino pequeno (262 filas de entrenamiento) puede mejorar de forma medible una tarea de ingenieria de software especializada; por otro, la model card reporta con honestidad estadistica los limites del resultado, incluyendo que gran parte de la mejora se puede obtener tambien con un buen prompt sobre el modelo base. El adaptador es de interes para equipos que trabajen en seguridad de contratos inteligentes y generacion automatizada de tests.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parametros totales | no disponible (adaptador LoRA; el base es 26B-A4B) |
| Parametros activos | no disponible (modelo base MoE con 4B activos segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 64 aplicado sobre el modelo base Gemma 4 26B-A4B-it, un transformer con mezcla de expertos (MoE) segun la nomenclatura del modelo base. El adaptador en si no introduce cambios arquitectonicos: modula los pesos del base mediante matrices de bajo rango entrenadas con SFT (supervised fine-tuning). El repositorio ocupa 0.1 GB, coherente con un adaptador y no con pesos completos.

El entrenamiento se realizo con la herramienta Halo para la competicion White Circle Halo, track ft-gemma. El dataset de SFT contiene 262 filas de entrenamiento y 11 de validacion. De las 262, 236 son episodios de InvariantGym que el propio Gemma 4 26B-A4B genero (rollouts guardados de dos ejecuciones previas de GRPO con Halo sobre este entorno). Es decir, se trata de un bucle de auto-destilacion: el modelo base produce episodios, se filtran y se usan para ajustar un adaptador que luego se evalua sobre contratos nuevos. No se reporta uso de RLHF ni DPO en esta fase; el ajuste es SFT.

## Capacidades

- Generacion de tests en Solidity para Foundry a partir de un contrato y una descripcion de tarea.
- Razonamiento sobre logica de contratos: maquinas de estado de escrow, conteo de votos, interval maps y matematicas de punto fijo.
- Generacion de codigo con ciclo de correccion: si la suite no compila o no pasa, el modelo recibe el error del compilador o del test y puede corregir hasta tres turnos.
- Capacidad general heredada del base: instrucciones (IFEval), matematicas (GSM8K), conocimiento (MMLU) y function calling (BFCL v3 simple), con degradacion minima respecto al base.
- Soporte multilingue limitado al ingles segun la model card.
- No se reporta soporte de vision, audio ni modo thinking recomendado (la model card indica usar thinking off).

## Casos de uso

- Auditoria automatizada de contratos inteligentes: dado un contrato en Solidity, el adaptador genera una suite de tests Foundry que se ejecuta en CI para detectar regresiones antes de un despliegue. Es adecuado porque el entrenamiento esta alineado exactamente con esa tarea y el scoring por mutation testing mide la calidad real de los tests.
- Generacion de tests en pipelines de integracion continua: el adaptador puede integrarse en un paso de CI que, ante cada PR que toque un contrato, produzca tests y los ejecute contra mutantes para estimar cobertura de fallos.
- Formacion de desarrolladores de smart contracts: usar el adaptador como generador de suites de referencia que el equipo revisa y adapta, aprovechando que el modelo corrige errores de compilacion en hasta tres turnos.
- Prototipado rapido de contratos DeFi: para familias como escrow state machine o fixed-point math, donde el adaptador muestra las mayores ganancias (+14.0 y +16.4 puntos de kill rate respectivamente), se puede usar para validar logica antes de escribir tests manuales.
- Investigacion en auto-destilacion: el adaptador y su dataset sirven como caso reproducible de bucle self-distillation con evaluacion por mutation testing, util para estudiar como escalar tecnicas de sintesis de datos en dominios de codigo.
- Evaluacion de modelos base en tareas de seguridad: comparar el kill rate del base frente al adaptador sobre contratos nuevos permite medir cuanto aporta el ajuste fino frente a un prompt cuidado (la model card reporta +2.9 puntos no significativos frente al base con prompt y ejemplo).

## Benchmarks y rendimiento

Resultados sobre 380 contratos de cuatro familias no vistas en entrenamiento, una respuesta por contrato, temperatura 0.6, thinking off:

| Metrica | Base | Adaptador |
|---|---|---|
| Kill rate medio (bugs detectados) | 34.9% | 44.8% |
| Episodios con suite que pasa | 40.5% | 50.8% |
| Episodios con fichero que compila | 73.4% | 80.5% |

Diferencia de kill rate: +9.9 puntos, IC 95% +4.1 a +15.7, p = 0.0008 (permutation test pareado). El adaptador mejora en 140 contratos, empeora en 96 y empata en 144.

Por familia:

| Familia | Contratos | Base | Adaptador | Diferencia | IC 95% |
|---|---|---|---|---|---|
| Escrow state machine | 100 | 24.6% | 38.5% | +14.0 | +3.2 a +24.5 |
| Fixed-point math | 80 | 34.4% | 50.8% | +16.4 | +3.0 a +29.9 |
| Interval map | 100 | 39.5% | 46.4% | +6.9 | -4.8 a +18.5 |
| Vote tally | 100 | 41.2% | 44.7% | +3.5 | -6.9 a +13.8 |

Capacidad general (greedy, thinking off):

| Benchmark | Items | Base | Adaptador |
|---|---|---|---|
| IFEval, prompt-level strict | 541 | 89.3% | 88.9% |
| GSM8K | 500 | 96.8% | 96.4% |
| MMLU | 500 | 84.6% | 83.2% |
| BFCL v3 simple, function calls | 400 | 96.0% | 96.0% |

Comprobaciones adicionales reportadas: base con prompt cuidadoso y un ejemplo resuelto sobre los mismos 380 contratos alcanza 42.0%, frente a 41.5% del adaptador con ese mismo prompt (la ventaja del adaptador sobre el base con prompt es +2.9, IC -3.2 a +8.9, no significativa). Sobre 57 ficheros reales de OpenZeppelin y solmate con 3 semillas, base 7.5%, adaptador 9.7%, base con prompt 8.6%, sin separacion entre modelos. Con thinking on y presupuesto de 16.384 tokens, el adaptador agota el presupuesto mas a menudo y pierde hasta 13 puntos en IFEval y GSM8K.

## Requisitos de hardware

- El adaptador ocupa 0.1 GB, pero requiere cargar el modelo base Gemma 4 26B-A4B-it, por lo que la VRAM necesaria la determina el base, no el adaptador.
- VRAM estimada para el base en precision completa: no disponible en la informacion proporcionada; en cuantizaciones de 4-8 bits el base MoE de 26B requiere del orden de decenas de GB, aunque no se aportan cifras concretas.
- GPU recomendadas: no especificadas en la model card; por tamano del base, orientadas a A100/H100 o GPUs consumer de gama alta con suficiente VRAM.
- Despliegue: la model card menciona vLLM con soporte de adaptadores LoRA (usado en la evaluacion) y advierte que vLLM con adaptador LoRA no devuelve las mismas muestras entre ejecuciones incluso con semilla fija.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (InvariantGym LoRA) | LoRA rank 64 sobre 26B-A4B | no disponible | Tests Foundry para Solidity | apache-2.0 | Hugging Face, 8 descargas |
| Gemma 4 26B-A4B-it (base) | 26B-A4B | no disponible | Generico | no disponible | Hugging Face |
| Base con prompt cuidadoso y ejemplo | 26B-A4B | no disponible | Tests Foundry para Solidity | no disponible | Uso directo sin adaptador |

No se dispone de datos sobre otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ganancia es principalmente de validez, no de tests mas agudos: de los 9.9 puntos, 8.9 provienen de mas episodios que terminan con suite que pasa. Cuando la suite pasa, el kill rate es 86.2% en base y 88.2% en el adaptador.
- Se encontro un bug en el grader despues del scoring y se corrigio; afectaba a 4 de 887 respuestas. Con el grader corregido las cifras son 34.4% y 44.3%, con diferencia +9.86 (IC +4.16 a +15.62).
- El checkpoint se eligio sobre un conjunto distinto (111 contratos) donde el adaptador marcaba 53.7% frente a 35.4% del base; esa cifra esta inflada y no debe citarse. La cifra valida es 44.8%.
- La muestreo no es reproducible entre ejecuciones con vLLM y LoRA incluso con semilla fija.
- La ventaja sobre el modelo base con un buen prompt no es estadisticamente significativa (+2.9, IC -3.2 a +8.9).
- En ficheros reales de OpenZeppelin y solmate el rendimiento es bajo en ambos modelos (7.5% y 9.7%) y solo compilan cerca de un tercio de las veces.
- Con thinking on el adaptador agota el presupuesto mas a menudo y pierde hasta 13 puntos en IFEval y GSM8K; se recomienda thinking off.
- Idioma limitado al ingles.
- Riesgo de alucinacion en logica de contratos no representada en el dataset de entrenamiento (cuatro familias concretas).
- El dataset de entrenamiento es pequeno (262 filas) y generado por el propio modelo, lo que puede amplificar sesgos del base.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Gemma 4 26B-A4B-it, no indicada en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaphlol/invariantgym-gemma4-26b-selfdistill
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup: https://huggingface.co/spaces/olaphlol/invariantgym-writeup
- Codigo, comando de evaluacion y generador de contratos: https://github.com/itsolaph/halo/tree/work/competition
- Dataset de entrenamiento: https://huggingface.co/datasets/olaphlol/invariantgym-selfdistill-sft
- Herramienta Halo: https://github.com/whitecircle/halo
