# sangramrout/Nemotron-3-Nano-4B-BuildOps

## Resumen

Nemotron-3-Nano-4B-BuildOps es un ajuste fino supervisado del modelo NVIDIA Nemotron 3 Nano 4B orientado a la planificación de operaciones de edificios (building operations). Lo publica el usuario sangramrout como participación en la White Circle Halo Competition (track ft-nemotron). El modelo recibe una ficha del edificio (tamaño, construcción, manejadoras de aire, horario, banda de confort), la previsión meteorológica horaria del día siguiente y una nota opcional del operador, y devuelve en JSON el plan de calefacción y refrigeración del día siguiente: diez ajustes sobre el controlador por defecto del edificio.

El modelo parte de una arquitectura híbrida Nemotron-H (atención más capas Mamba) con 3.973.556.832 parámetros en formato safetensors, y se ha especializado mediante LoRA SFT y posteriormente SMPO (preferencia) sobre pares de planes seguros y baratos frente a planes que provocan fallos. El resultado reportado por el autor es un ahorro medio del 26,6 % en coste del simulador frente al plan por defecto, con cero días inseguros en el conjunto de test.

Es relevante ahora porque demuestra que un modelo de 4B puede especializarse en una tarea de control con salida estructurada (JSON) manteniendo capacidades generales razonables (GSM8K 92,3 % con razonamiento activo, IFEval 87,8 %), y porque publica resultados pre-registrados en conjuntos frescos y en un clima no visto (Minneapolis). La contrapartida principal es que solo se ha validado en el simulador Smart Buildings y que ignora las notas del operador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida: atención + capas Mamba), tag `nemotron_h` en transformers |
| Parametros totales | 3.973.556.832 (aprox. 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 8,0 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3 Nano 4B en BF16, una arquitectura Nemotron-H que combina capas de atención con capas Mamba; el checkpoint publicado conserva esa arquitectura y requiere `trust_remote_code` (tag `custom_code`). El ajuste se realizó en cuatro fases según la model card: primero un LoRA SFT (rango 16, aplicado a proyecciones de atención y a las proyecciones de entrada/salida de Mamba, 2 épocas, semilla 0) sobre 2.893 planes generados por un profesor del simulador más 2.423 filas de replay general para preservar capacidades; después se fusionó el adaptador con la herramienta merge-peft-adapters de Halo.

Sobre ese checkpoint se aplicó SMPO (preferencia) con 1.142 pares construidos a partir de un mismo día de entrenamiento: un plan seguro y barato frente a uno que provocaba fallos. El adaptador SMPO se fusionó en los tensores y, finalmente, se mezclaron pesos con el modelo base en proporción 0,9 del modelo ajustado y 0,1 del base, lo que recuperó IFEval hasta quedar a 0,6 puntos del base. No se documentan innovaciones de decodificación (decodificación especulativa, atención lineal adicional, etc.) más allá de la propia arquitectura Nemotron-H.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento activable o desactivable (etiquetas think).
- Razonamiento matemático: GSM8K 92,3 % con razonamiento activo y 81,0 % con razonamiento desactivado.
- Seguimiento de instrucciones: IFEval 87,8 % con razonamiento activo y 83,7 % desactivado.
- Salida estructurada en JSON: produce un plan de diez ajustes sobre el controlador por defecto del edificio.
- Planificación de operaciones de edificios: interpreta ficha del edificio, previsión meteorológica horaria y banda de confort para generar consignas de calefacción y refrigeración.
- Razonamiento multi-paso sobre datos tabulares y series temporales cortas (previsión horaria).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Visión o audio: no disponible.

## Casos de uso

- Planificación diaria de HVAC en edificios comerciales: el modelo recibe la ficha del edificio y la previsión horaria y emite las diez consignas del día siguiente en JSON, listas para inyectar en el BMS o en el controlador por defecto. Es adecuado porque el formato de salida es fijo y verificable.
- Evaluación de estrategias de ahorro energético en simulación: permite comparar el coste del plan generado frente al plan por defecto del simulador Smart Buildings (60 % confort, 20 % energía, 20 % carbono) antes de llevar una política a un edificio real.
- Generación de escenarios contrafactuales para investigación: al ser determinista con decodificación greedy y responder a variaciones de clima, sirve para estudiar cómo cambia el plan óptimo entre climas (el autor valida en Minneapolis como clima no visto).
- Preprocesado de datos sintéticos para entrenar controladores: los planes JSON del modelo pueden usarse como profesor o como datos de arranque para otros modelos de control, dado que el propio autor generó sus datos con un profesor del simulador.
- Prototipado rápido de asistentes de operaciones: con 4B parámetros y pesos safetensors, se puede servir con vLLM para un asistente que traduzca lenguaje natural (ficha y nota del operador) a un plan estructurado, aunque la nota del operador se ignora en la práctica.
- Docencia y demostración de ajuste fino con preferencias: el pipeline completo (LoRA SFT, merge, SMPO, mezcla de pesos) está documentado y con código público, por lo que sirve como caso de estudio reproducible de especialización de un modelo pequeño.
- Verificación de seguridad de planes: el modelo puede usarse como generador de candidatos y un verificador externo (reglas del edificio) filtrar los planes que excedan la banda de confort; el autor reporta 0 % de días inseguros en test, lo que reduce la carga del verificador.

## Benchmarks y rendimiento

Resultados publicados por el autor (una respuesta greedy por día, edificios no vistos en entrenamiento):

| Conjunto | Días (edificios) | Modelo base | Este modelo [IC 95 %] | Días inseguros (base / este) |
|---|---|---|---|---|
| Test (media de 3 ejecuciones) | 193 (18) | -2,5 % | +26,6 % (semilla 0: +26,9 % [+20,5, +33,5]) | 1,0-1,6 % / 0 % |
| Fresh, pre-registrado | 149 (20) | -1,2 % | +30,5 % [+24,2, +37,7] | 0,7 % / 0,7 % |
| Clima no visto (Minneapolis), pre-registrado | 58 (9) | -2,2 % | +24,0 % [+15,5, +33,1] | 0 % / 0 % |

Ahorro = (coste del plan por defecto - coste del plan) / coste por defecto, con coste diario del simulador (60 % confort, 20 % energía, 20 % carbono).

Capacidades generales (comprobación del autor):

| Benchmark | Este modelo (razonamiento on / off) | Base (on / off) |
|---|---|---|
| GSM8K | 92,3 % / 81,0 % | 92,7 % / 71,7 % |
| IFEval | 87,8 % / 83,7 % | 88,4 % / 84,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, los pesos en safetensors ocupan 8,0 GB (BF16), por lo que en BF16 se necesita al menos ese espacio más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible de forma explícita. Por tamaño, una GPU con 16-24 GB en BF16 es suficiente para un único modelo; para mayor concurrencia se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 16 GB o más en BF16 (RTX 4090, RTX 4080, etc.), aunque el dato no está confirmado por el autor.
- Opciones de despliegue: vLLM, con la línea de lanzamiento de `competition/buildops/eval_command.py` (`--print_launch`). El autor no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Configuración de inferencia recomendada: decodificación greedy (temperatura 0) y razonamiento desactivado, que es como se evaluaron los resultados de seguridad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-BuildOps | 3,97B | no disponible | Planificación HVAC en simulador | NVIDIA Nemotron Open Model License | Hugging Face (62 descargas) |
| NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | 4B | no disponible | Propósito general | NVIDIA Nemotron Open Model License | Hugging Face (NVIDIA) |
| Alternativas de planificación HVAC open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos especializados en planificación de edificios en la información proporcionada, por lo que la comparación cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Solo validado en el simulador Smart Buildings; el autor indica explícitamente que no se ha probado en un edificio real.
- Ignora las notas del operador: eliminar la nota del prompt no cambia la salida, lo que limita el control humano sobre el plan.
- La decodificación greedy no es siempre repetible bit a bit: tres ejecuciones de test dieron +26,9 %, +26,45 % y +26,45 %, por lo que los resultados tienen variabilidad entre ejecuciones.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Riesgo de alucinación en la salida JSON: aunque el formato es fijo, no se documenta validación estructural de la salida ni comportamiento ante entradas fuera de distribución.
- Sesgos: no disponible en la información proporcionada.
- Licencia NVIDIA Nemotron Open Model License: es necesario revisar sus términos para uso comercial; no es una licencia permisiva tipo Apache 2.0.
- Los resultados de ahorro dependen de la función de coste del simulador (60 % confort, 20 % energía, 20 % carbono); cambiar esa ponderación altera la utilidad del modelo.
- El checkpoint requiere `trust_remote_code` al usar `custom_code`, lo que implica ejecutar código del repositorio.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con fichas de edificio o previsiones meteorológicas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangramrout/Nemotron-3-Nano-4B-BuildOps
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Writeup de la competición: https://huggingface.co/spaces/sangramrout/buildops-nemotron-writeup
- Código: https://github.com/skr3178/halo/tree/work/competition/buildops
- Publicación en X: https://x.com/skr3178/status/2130658149053124649
- Dataset de entrenamiento: https://huggingface.co/datasets/sangramrout/buildops-nemotron-train
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
