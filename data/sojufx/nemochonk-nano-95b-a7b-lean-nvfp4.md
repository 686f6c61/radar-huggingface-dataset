# sojufx/NemoChonk-Nano-95B-A7B-Lean-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Lean-NVFP4 es una variante cuantizada en NVFP4 del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral (arquitectura MoE con 95.000 millones de parametros totales y 7.000 millones activos), publicada por el usuario sojufx y orientada a inferencia en hardware NVIDIA Blackwell, en concreto DGX Spark y GB10. Parte de dos referencias: los pesos originales de Mistral y el fine-tune Mistral-5-Nano-Concise de detectivevoke, que reduce la verbosidad del razonamiento.

La variante Lean interpola el 75 % del cambio introducido por Concise v2 sobre los pesos originales en 312 matrices del tronco, manteniendo el resto de la pila (expertos enrutados en NVFP4, encoder de vision, cabeza de salida y el drafter MTP original). El resultado declarado es una reduccion del 58-64 % en tokens consumidos en tareas de codigo y matematicas, con velocidad por token igual o superior y respuestas entre 2,4 y 2,8 veces mas rapidas en tiempo de escritura.

Su relevancia inmediata es de infraestructura: los pesos usan un layout de expertos NVFP4 que el motor oficial de Mistral todavia no carga, de modo que requieren una receta propia con kernels `sm_121a` para DGX Spark. Ademas, incluye un drafter MTP de 145 MB reentrenado sobre las propias salidas de Lean para aumentar la tasa de aceptacion en decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) enrutado, con encoder de vision y cabezal de decodificacion especulativa MTP |
| Parametros totales | 95B (denominacion del modelo: 95B) |
| Parametros activos | 7B (denominacion A7B) |
| Longitud de contexto | 1M tokens (segun pruebas del autor con contexto completo) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; tronco almacenado en BF16; resto de componentes segun el build NVFP4 base |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (clasificada como `other` con clausulas para Model-as-a-Service y empresas de mas de 1.000 M USD de ingresos) |
| Formato de pesos | Formato consolidado de Mistral (`params.json`, `tekken.json`, safetensors) para 66 GB; drafter adicional en `drafter/drafter5.safetensors` (145 MB) |

## Arquitectura y entrenamiento

El modelo es una mixtura de expertos de 95B totales con 7B activos por token. Los expertos enrutados se almacenan en NVFP4, el tronco en BF16 y se conservan el encoder de vision, la cabeza de salida y el drafter MTP original de Mistral. La variante NVFP4 usa un layout de expertos que los kernels estandar del motor de Mistral no soportan; la receta del autor aporta kernels `moe4` v2 con GDP para `sm_121a`, `w2` disperso y kernels densos NVFP4 no solapados, con soporte de hasta 16 tokens por paso y hasta 8 usuarios concurrentes.

El ajuste Lean es puramente de interpolacion de pesos: en 312 matrices del tronco aplica `Lean = original + 0,75 × (Concise v2 − original)`. No hay entrenamiento adicional del modelo base por parte de sojufx; el unico entrenamiento es el del drafter MTP de 145 MB, afinado sobre las generaciones de Lean para elevar la aceptacion especulativa. El fine-tune Mistral-5-Nano-Concise v2 de detectivevoke es el origen de la reduccion de verbosidad del razonamiento. No se especifican volumen de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en modo conciso: reduce el numero de tokens de razonamiento sin cambiar la tasa de acierto observada en las pruebas del autor.
- Razonamiento y matematicas: evaluado en GSM8K (60 preguntas) con el mismo acierto (59 correctas) que la version original y un 58 % menos de tokens.
- Generacion y edicion de codigo: evaluado en HumanEval (164 tareas) con 160 correctas frente a 159 del original, usando un 64 % menos de tokens; tambien probado en edicion de codigo desde cero y en tareas de multiples pasos con verificaciones ocultas.
- Tool calling / function calling: 64 llamadas de herramienta resueltas correctamente en 2.054 tokens.
- Modo pensamiento controlable mediante `reasoning_effort: high`, con las etiquetas think en el prompt y la salida.
- Vision: el encoder de vision se conserva del modelo base y la receta lo carga junto con tool calling.
- Decodificacion especulativa con drafter MTP reentrenado sobre las salidas de Lean.
- Contexto largo: pruebas con prompt de 19.000 tokens y contexto completo de 1M; lectura en frio a ~5.090 tok/s en un prompt de 19K.
- Servicio multiusuario: hasta 8 usuarios concurrentes segun el kernel, con 4 usuarios medidos.

## Casos de uso

- Asistente de codigo en local sobre DGX Spark: el modelo genera ediciones de codigo a 126,3 tok/s y un agente de programacion multi-turno (31K tokens, 22 turnos) sostiene 101 tok/s efectivos, adecuado para un equipo que quiera un asistente de programacion sin salida a la nube.
- Automatizacion de CI/CD con tool calling: las 64 llamadas de herramienta correctas en 2.054 tokens permiten que el modelo encadene pasos de lectura de repositorio, ejecucion de tests y aplicacion de parches con un coste en tokens muy contenido.
- Generacion de JSON estructurado para integraciones: 139,2 tok/s en salida JSON estructurada, util para pipelines que necesitan respuestas parseables en sistemas de facturacion, ticketing o extraccion de datos.
- Atencion al cliente multi-turno en servidor propio: con 4 usuarios se obtienen 243,9 tok/s de prosa y 238,7 tok/s de codigo en total, lo que permite atender conversaciones concurrentes en un unico nodo.
- Razonamiento matematico de bajo coste: en GSM8K mantiene 59/60 con 6.706 tokens frente a 16.027 del original, lo que reduce el gasto por consulta en asistentes de resolucion de problemas numericos.
- Procesamiento de documentos largos con vision y contexto extendido: el encoder de vision y la ventana de 1M tokens permiten analizar capturas, PDF renderizado y codigo de repositorio en un unico prompt con lectura en frio de ~5.090 tok/s.
- Agentes de refactorizacion de multiples pasos con verificacion: en 9 trabajos multi-paso con comprobaciones ocultas, la variante al 75 % obtuvo 18 de 18 ejecuciones completas correctas, frente a 16 de 18 de la variante al 100 %, lo que la hace preferible para tareas de codigo largas.

## Benchmarks y rendimiento

Evaluaciones del autor a temperatura 0 con `reasoning_effort: high`, una ejecucion por prueba en un DGX Spark:

| Prueba | Original | Lean | Tokens | Variacion |
|---|---|---|---|---|
| HumanEval (164 tareas de codigo) | 159 correctas, 218.771 tokens | 160 correctas, 79.339 tokens | -64 % | +1 acierto |
| GSM8K (60 preguntas de matematicas) | 59 correctas, 16.027 tokens | 59 correctas, 6.706 tokens | -58 % | igual |
| Tool calls (64) | no ejecutado | 64 correctas, 2.054 tokens | no disponible | no disponible |
| 9 trabajos multi-paso, 2 ejecuciones cada uno | no disponible | 100 %: 16/18 completas; 75 %: 18/18 completas | no disponible | no disponible |

El autor advierte que la mejora de un acierto en HumanEval esta dentro del ruido estadistico y que las pruebas con etiquetas think antes del arreglo del motor del 25 de diciembre de 2026 dieron 156 aciertos con 90.268 tokens para Lean.

Rendimiento medido en un DGX Spark con receta del 30 de diciembre de 2026 (512 tokens de salida, contexto de 1M completo, vision y tool calling):

| Escenario | Rendimiento |
|---|---|
| Un usuario, codigo (ediciones) | 126,3 tok/s (18,3-18,4 ms/paso) |
| Un usuario, JSON estructurado | 139,2 tok/s |
| Un usuario, codigo desde cero | 115,3 tok/s |
| Un usuario, prosa | 114,9 tok/s |
| 4 usuarios, total prosa | 243,9 tok/s |
| 4 usuarios, total codigo | 238,7 tok/s |
| Agente de codigo multi-turno (31K tokens, 22 turnos) | 101 tok/s efectivos |
| Lectura de prompt en frio (19K tokens) | ~5.090 tok/s |

## Requisitos de hardware

- Repositorio de 66,4 GB en formato consolidado de Mistral; el modelo esta pensado para un unico nodo NVIDIA DGX Spark con GPU GB10, con kernels compilados para `sm_121a`.
- VRAM estimada: no disponible de forma explicita; el tamano de los pesos (66 GB) y la referencia a DGX Spark indican que el objetivo es una GPU Blackwell de esa clase con memoria unificada, no una consumer GPU convencional.
- No cabe en consumer GPU actuales tipo RTX 4090 (24 GB) por el tamano de los pesos.
- Opciones de despliegue: la receta propia del autor en `github.com/sojufx/Mistral5-Nano-Lean-NVFP4-DGX-Spark`, que ejecuta `./build.sh` y `start.sh` con carga automatica del drafter `drafter/drafter5.safetensors`. El motor oficial de Mistral no carga todavia el layout NVFP4 de expertos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,3-18,4 ms por paso en generacion de codigo; 126,3-139,2 tok/s con un usuario; 238,7-243,9 tok/s con cuatro usuarios.
- Parametros de muestreo recomendados por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005` (las pruebas del autor usaron temperatura 0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Lean-NVFP4 (75 %) | 95B totales / 7B activos | 1M | HumanEval 160/164 con 79.339 tokens; GSM8K 59/60 con 6.706 tokens | Mistral 5 Ecosystem Open-Weight License | 111 descargas, 1 like en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview original | 95B totales / 7B activos | 1M | HumanEval 159/164 con 218.771 tokens; GSM8K 59/60 con 16.027 tokens | Mistral 5 Ecosystem Open-Weight License | Modelo base de Mistral |
| Mistral-5-Nano-Concise v2 (detectivevoke) | 95B totales / 7B activos | 1M | no disponible | Mistral 5 Ecosystem Open-Weight License | Fine-tune comunitario en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-NVFP4 (sojufx) | 95B totales / 7B activos | 1M | no disponible | Mistral 5 Ecosystem Open-Weight License | Build NVFP4 previo del mismo autor |

La comparativa se limita a las variantes de la misma familia NemoChonk-Nano 95B-A7B; no hay datos de benchmarks frente a modelos de terceros de tamano o categoria equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License impone condiciones adicionales para negocios de Model-as-a-Service y para empresas con mas de 1.000 M USD de ingresos; el aviso completo esta en `LICENSE.md`.
- Requiere infraestructura especifica: el layout NVFP4 de expertos no lo carga el motor oficial de Mistral; sin la receta del autor y kernels para `sm_121a` los pesos no son directamente utilizables.
- Riesgo de alucinacion: no se han publicado evaluaciones de seguridad, veracidad ni tasas de alucinacion; el autor remite a la model card original de Mistral para uso previsto y seguridad.
- Idiomas no documentados: la ficha no declara idiomas soportados; el rendimiento multilingue no esta evaluado.
- Evaluaciones pequenas y de una sola ejecucion: 164 tareas de codigo, 60 preguntas de matematicas y 64 llamadas de herramienta, a temperatura 0. Las diferencias de uno o dos aciertos no son significativas.
- El propio autor indica que no ha comparado original y Lean en pruebas mas dificiles, y que las cifras originales se tomaron antes del arreglo del motor del 25 de diciembre de 2026.
- La variante al 100 % de la interpolacion, aunque produce menos tokens, resulto menos fiable en trabajos de codigo largos (16/18 frente a 18/18 al 75 %).
- El drafter MTP debe cargarse explicitamente (variable `NEMO_DRAFTER` o el script `start.sh`); sin el, la decodificacion especulativa rinde menos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Lean-NVFP4
- Receta y motor de inferencia (GitHub): https://github.com/sojufx/Mistral5-Nano-Lean-NVFP4-DGX-Spark
- Build NVFP4 base del mismo autor: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Fine-tune Mistral-5-Nano-Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Model card original de Mistral (archivo incluido en el repo): `README.upstream.md`
- Perfil del colaborador del kernel `moe4` para 16 tokens por paso: https://github.com/pos-ei-don
